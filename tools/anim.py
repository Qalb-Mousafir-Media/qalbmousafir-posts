#!/usr/bin/env python3
"""Qalb Mousafir — moteur de « film animé » : illustrations peintes -> plans animés, comme un petit dessin animé.

Usage :
    python3 tools/anim.py films/film_umar2_faruq.json --images DIR --voix DIR [--clips DIR] [--out out.mp4]
    python3 tools/anim.py films/film_umar2_faruq.json --images DIR --voix DIR --preview      # planche contact
    python3 tools/anim.py ... --shots s04 s09                                                 # quelques plans seulement

Chaque plan (shots[] du JSON) : une illustration images/<id>.jpg|png (ou un clip vidéo clips/<id>.mp4),
une voix voix/NN.mp3 (NN = numéro du plan), un mouvement de caméra ("camera"), des effets ("fx") et
une ambiance sonore ("sfx").

Animation : caméra (zoom, panoramique, inclinaison) + profondeur estimée (MiDaS small, ONNX) pour un
effet 2,5D (le premier plan bouge plus que le fond), flammes qui vacillent, rayons de lumière, poussière,
braises, étoiles qui scintillent, chaleur ; fondus enchaînés ; sous-titres synchronisés ; calligraphie
arabe qui s'écrit de droite à gauche ; ambiances sonores synthétisées (vent, nuit, feu, foule).
"""
import argparse, glob, json, math, os, re, subprocess, sys, tempfile
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render as R          # polices, pastille, calligraphie arabe, ornements (même identité visuelle)
import scenes as SC         # décors peints et animés dessinés en code

W, H, FPS = 1080, 1920, 30
SR = 48000
CANVAS = 1.25               # l'illustration est plus grande que l'écran : marge pour la caméra et la profondeur
LEAD, TAIL, XF = 0.30, 0.70, 0.50
SUB_Y = 1400                # centre des sous-titres (zone sûre TikTok : rien d'important sous y≈1500)
MIDAS = os.environ.get("QM_MIDAS", os.path.join(HERE, "cache", "midas-small.onnx"))
rng = np.random.default_rng(7)

# ---------------------------------------------------------------- utilitaires
def ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)

def ff_duration(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))

def load_audio(p):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32).copy()

def speech_span(a, thr=0.012):
    """Début et fin de la parole dans un fichier voix (en secondes)."""
    env = np.convolve(np.abs(a), np.ones(480) / 480, "same")
    idx = np.where(env > thr)[0]
    if len(idx) == 0: return 0.0, len(a) / SR
    return idx[0] / SR, idx[-1] / SR

def speech_segments(a, thr=0.012, min_gap=0.22):
    env = np.convolve(np.abs(a), np.ones(480) / 480, "same") > thr
    segs, on, start, gap = [], False, 0, 0
    for i in range(0, len(env), 240):
        if env[i]:
            if not on: start, on = i, True
            gap = 0
        elif on:
            gap += 240
            if gap > min_gap * SR: segs.append((start / SR, (i - gap) / SR)); on = False
    if on: segs.append((start / SR, len(a) / SR))
    return segs

def plain(tts):
    """Texte des sous-titres : noms en français, formule du Prophète en ﷺ (consigne de Karim)."""
    t = re.sub(r"\[ar:[^|\]]+\|([^\]]+)\]", r"\1", tts)
    t = re.sub(r",? paix et salut sur lui,?", " ﷺ", t)
    t = re.sub(r"\s*صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ", " ﷺ", t)
    return re.sub(r"\s+", " ", t).replace(" ﷺ :", " ﷺ :").strip()

_WEAK = {"de", "d'un", "d'une", "du", "des", "le", "la", "les", "l'", "un", "une", "à", "au", "aux", "et", "ou", "qu'", "que", "qui",
         "son", "sa", "ses", "sur", "par", "pour", "dans", "en", "ce", "cette", "ces", "auprès", "depuis", "plus", "très", "a", "est",
         "the", "of", "a", "an", "to", "and", "by", "his", "her", "in", "on", "at",
         "فِي", "مِنْ", "عَلَى", "إِلَى", "عَنْ", "وَ", "بِ", "لِ", "ثُمَّ", "أَوْ", "الَّذِي", "قَدْ", "بَيْنَ"}

def chunks(text, maxc=44):
    """Découpe en sous-titres naturels : coupure aux ponctuations, jamais après un petit mot (« de », « d'un »…)."""
    clauses, cur = [], []
    for w in text.split(" "):
        cur.append(w)
        if re.search(r"[,;:.!?…»،؛؟]$", w):
            clauses.append(" ".join(cur)); cur = []
    if cur: clauses.append(" ".join(cur))
    pieces = []
    for cl in clauses:                       # une proposition trop longue est coupée au meilleur endroit
        words = cl.split(" ")
        while len(" ".join(words)) > maxc and len(words) > 3:
            best, score = None, 1e9
            for i in range(2, len(words) - 1):
                left = " ".join(words[:i])
                if len(left) > maxc: break
                sc = abs(len(left) - len(" ".join(words)) / 2) + (100 if words[i - 1].lower().strip("«") in _WEAK else 0)
                if sc < score: best, score = i, sc
            best = best or len(words) // 2
            pieces.append(" ".join(words[:best])); words = words[best:]
        pieces.append(" ".join(words))
    out = []
    for pc in pieces:                        # on regroupe les morceaux courts
        if out and len(out[-1]) + 1 + len(pc) <= maxc and (len(out[-1]) < 16 or len(pc) < 12):
            out[-1] += " " + pc
        else:
            out.append(pc)
    return out

# ---------------------------------------------------------------- profondeur (MiDaS small)
_midas = None
def depth_map(rgb):
    global _midas
    import onnxruntime as ort
    if _midas is None:
        _midas = ort.InferenceSession(MIDAS, providers=["CPUExecutionProvider"])
    x = cv2.resize(rgb, (256, 256), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
    x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    d = _midas.run(None, {_midas.get_inputs()[0].name: x.transpose(2, 0, 1)[None].astype(np.float32)})[0][0]
    d = cv2.resize(d, (rgb.shape[1], rgb.shape[0]), interpolation=cv2.INTER_CUBIC)
    lo, hi = np.percentile(d, 2), np.percentile(d, 98)
    d = np.clip((d - lo) / max(1e-6, hi - lo), 0, 1)
    d = cv2.GaussianBlur(d, (0, 0), rgb.shape[1] / 60)
    return d.astype(np.float32)            # 1 = proche, 0 = lointain

# ---------------------------------------------------------------- caméra
def camera(spec):
    s = spec.lower()
    c = dict(z0=1.02, z1=1.10, x0=0.0, x1=0.0, y0=0.0, y1=0.0, kz=0.05, kx=0.0, ky=0.0, shake=0.0)
    if "aerial" in s or "glide" in s: c.update(z0=1.0, z1=1.24, y0=0.03, y1=-0.02, kz=0.10)
    elif "pull" in s: c.update(z0=1.16, z1=1.02, kz=0.07)
    elif "push" in s: c.update(z0=1.0, z1=1.15, kz=0.08)
    if "pan" in s or "track" in s or "lateral" in s:
        c.update(x0=-0.055, x1=0.055, z0=1.10, z1=1.12, kx=0.035)
    if "tilt up" in s: c.update(y0=0.07, y1=-0.07, z0=1.12, z1=1.14, ky=0.03)
    if "drift upward" in s: c.update(y0=0.02, y1=-0.025, z0=1.06, z1=1.10, ky=0.015)
    if "top-down" in s: c.update(z0=1.0, z1=1.12, kz=0.03)
    if "handheld" in s: c["shake"] = 1.0
    return c

# ---------------------------------------------------------------- particules
class Particles:
    def __init__(self, kind, n):
        self.kind, self.n = kind, n
        self.p = rng.uniform([0, 0], [W, H], (n, 2)).astype(np.float32)
        self.ph = rng.uniform(0, 6.28, n); self.sz = rng.uniform(1.0, 3.2, n); self.sp = rng.uniform(0.4, 1.2, n)
        if kind == "embers":
            self.p[:, 1] = rng.uniform(H * 0.45, H * 1.05, n); self.sz = rng.uniform(1.5, 3.5, n)

    def draw(self, ov, t, dt, lum):
        if self.kind == "dust":
            self.p[:, 0] += (np.sin(t * 0.6 + self.ph) * 6 + 4) * dt * self.sp
            self.p[:, 1] += (np.cos(t * 0.5 + self.ph) * 5 - 6) * dt * self.sp
        else:  # braises : montent en ondulant
            self.p[:, 0] += np.sin(t * 2.2 + self.ph) * 30 * dt
            self.p[:, 1] -= 90 * dt * self.sp
        self.p[:, 0] %= W
        dead = self.p[:, 1] < -10
        self.p[dead, 1] = H * 1.02 if self.kind == "embers" else H
        self.p[:, 1] %= (H + 20)
        for (x, y), s, ph in zip(self.p, self.sz, self.ph):
            xi, yi = int(x), int(y)
            if not (0 <= xi < W and 0 <= yi < H): continue
            if self.kind == "dust":
                a = (0.25 + 0.75 * lum[yi // 4, xi // 4]) * (0.55 + 0.45 * math.sin(t * 1.7 + ph))
                a = float(a); col = (255 * a * 0.55, 240 * a * 0.55, 210 * a * 0.55)
            else:
                life = min(1.0, max(0.0, (y - H * 0.25) / (H * 0.5)))
                a = life * (0.6 + 0.4 * math.sin(t * 9 + ph))
                a = float(a); col = (255 * a, 150 * a, 50 * a)
            cv2.circle(ov, (xi, yi), max(1, int(round(s))), col, -1, cv2.LINE_AA)

# ---------------------------------------------------------------- un plan
class Shot:
    def __init__(self, spec, img_path, clip_path, dur):
        self.s, self.dur = spec, dur
        self.cam = camera(spec.get("camera", ""))
        self.fx = set(spec.get("fx", []))
        self.clip = None
        self.stars = []
        self.scene = SC.SCENES[spec["scene"]](dur) if spec.get("scene") in SC.SCENES else None
        self.parts = [Particles(k, 110 if k == "dust" else 45) for k in ("dust", "embers") if k in self.fx]
        if clip_path:
            self.clip = self._load_clip(clip_path)
        if img_path:
            src = cv2.cvtColor(cv2.imread(img_path), cv2.COLOR_BGR2RGB)
            BW, BH = int(W * CANVAS), int(H * CANVAS)
            sc = max(BW / src.shape[1], BH / src.shape[0])
            im = cv2.resize(src, (int(src.shape[1] * sc + 1), int(src.shape[0] * sc + 1)), interpolation=cv2.INTER_LANCZOS4)
            y0, x0 = (im.shape[0] - BH) // 2, (im.shape[1] - BW) // 2
            self.img = np.ascontiguousarray(im[y0:y0 + BH, x0:x0 + BW])
            self.BW, self.BH = BW, BH
            self.depth = depth_map(self.img)
            self._prep_fx()
        self.grid_u, self.grid_v = np.meshgrid(np.arange(W, dtype=np.float32) - W / 2, np.arange(H, dtype=np.float32) - H / 2)

    def _load_clip(self, p):
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-vf",
                                       f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}",
                                       "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
        return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)

    def _prep_fx(self):
        hsv = cv2.cvtColor(self.img, cv2.COLOR_RGB2HSV)
        hh, ss, vv = hsv[..., 0], hsv[..., 1], hsv[..., 2]
        warm = ((hh <= 30) & (ss > 80) & (vv > 175)).astype(np.float32)
        self.glow = cv2.GaussianBlur(warm, (0, 0), self.BW / 45)
        self.glow /= max(1e-3, self.glow.max())
        # rayons : flou radial des zones très claires, vers leur centre
        q = cv2.resize(self.img, (self.BW // 4, self.BH // 4), interpolation=cv2.INTER_AREA)
        lumq = cv2.cvtColor(q, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
        br = np.clip((lumq - 0.72) / 0.28, 0, 1)
        if br.max() > 0.05:
            ys, xs = np.nonzero(br > br.max() * 0.6)
            cx, cy = xs.mean(), ys.mean()
            acc = np.zeros_like(br)
            for k in range(18):
                s = 1 + k * 0.035
                M = np.float32([[s, 0, cx * (1 - s)], [0, s, cy * (1 - s)]])
                acc += cv2.warpAffine(br, M, (br.shape[1], br.shape[0]))
            rays = acc / 18
            self.rays = cv2.resize(cv2.GaussianBlur(rays, (0, 0), 3), (self.BW, self.BH))
        else:
            self.rays = None
        # ciel pour les étoiles : lointain, sombre, moitié haute
        lum = cv2.cvtColor(self.img, cv2.COLOR_RGB2GRAY)
        sky = (self.depth < 0.35) & (lum < 95)
        sky[int(self.BH * 0.62):] = False
        ys, xs = np.nonzero(sky[::6, ::6])
        k = min(90, len(xs))
        sel = rng.choice(len(xs), k, replace=False) if k else []
        self.stars = [(xs[i] * 6, ys[i] * 6, rng.uniform(0.8, 2.2), rng.uniform(0, 6.28), rng.uniform(0.8, 2.6)) for i in sel]

    # ------------------------------------------------------------ image à l'instant t (0..dur)
    def frame(self, t):
        p = ease(t / self.dur) if self.dur > 0 else 0
        if self.clip is not None:
            return self._clip_frame(t, p)
        c = self.cam
        if self.scene is not None:
            z = c["z0"] + (c["z1"] - c["z0"]) * p
            dx = c["x0"] + (c["x1"] - c["x0"]) * p + math.sin(t * 0.7) * 0.002
            dy = c["y0"] + (c["y1"] - c["y0"]) * p + math.cos(t * 0.53) * 0.0015
            if c["shake"]:
                dx += (math.sin(t * 1.9) + 0.5 * math.sin(t * 3.7)) * 0.004; dy += (math.cos(t * 2.3) + 0.5 * math.sin(t * 4.1)) * 0.003
            return self._overlay(self.scene.render(t, (z, dx, dy)), t, z, None, None)
        z = c["z0"] + (c["z1"] - c["z0"]) * p
        cx = self.BW / 2 + (c["x0"] + (c["x1"] - c["x0"]) * p) * self.BW
        cy = self.BH / 2 + (c["y0"] + (c["y1"] - c["y0"]) * p) * self.BH
        # respiration très légère : même un plan fixe reste vivant
        cx += math.sin(t * 0.7) * 3; cy += math.cos(t * 0.53) * 2
        if c["shake"]:
            cx += (math.sin(t * 1.9) + 0.5 * math.sin(t * 3.7)) * 5; cy += (math.cos(t * 2.3) + 0.5 * math.sin(t * 4.1)) * 4
        q = (p - 0.5) * 2
        bx = cx + self.grid_u / z; by = cy + self.grid_v / z
        D = cv2.remap(self.depth, bx, by, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) - 0.5
        zz = z * (1 + c["kz"] * D * q)
        mx = cx + self.grid_u / zz - c["kx"] * D * q * W
        my = cy + self.grid_v / zz - c["ky"] * D * q * H
        if "heat" in self.fx:
            mx += (np.sin(self.grid_v * 0.045 + t * 4.0) * 1.4 * (D + 0.5))
        fr = cv2.remap(self.img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if "lamp_flicker" in self.fx and self.glow.max() > 0:
            g = cv2.remap(self.glow, mx, my, cv2.INTER_LINEAR)
            f = 0.07 * (math.sin(t * 7.3) + 0.6 * math.sin(t * 12.9 + 1) + 0.4 * math.sin(t * 19.7 + 2)) + 0.05 * math.sin(t * 1.3)
            fl = fr.astype(np.float32)
            fl *= (1 + g * f * 1.6)[..., None]
            fl += (g * (0.10 + f))[..., None] * np.float32([255, 170, 80])
            fr = np.clip(fl, 0, 255).astype(np.uint8)
        if "light_rays" in self.fx and self.rays is not None:
            r = cv2.remap(self.rays, mx, my, cv2.INTER_LINEAR)
            a = 0.30 + 0.08 * math.sin(t * 0.9)
            add = (r[..., None] * a * np.float32([255, 225, 170])).astype(np.uint8)
            fr = cv2.add(fr, add)
        return self._overlay(fr, t, z, cx, cy)

    def _clip_frame(self, t, p):
        n = len(self.clip)
        speed = min(1.0, max(0.55, n / FPS / max(0.1, self.dur)))
        i = min(n - 1, int(t * speed * FPS))
        fr = self.clip[i]
        hold = max(0.0, t * speed * FPS - (n - 1)) / FPS    # clip trop court : on continue en zoom lent
        z = 1.0 + 0.03 * p + 0.02 * hold
        if z > 1.001:
            M = np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H / 2 * (1 - z)]])
            fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return self._overlay(fr.copy(), t, z, None, None)

    def _overlay(self, fr, t, z, cx, cy):
        if self.stars and "stars" in self.fx and cx is not None:
            ov = np.zeros_like(fr)
            for (x, y, s, ph, w) in self.stars:
                u, v = int((x - cx) * z + W / 2), int((y - cy) * z + H / 2)
                if 0 <= u < W and 0 <= v < H:
                    a = float(0.5 + 0.5 * math.sin(t * w + ph))
                    cv2.circle(ov, (u, v), int(s + 1), (255 * a, 250 * a, 235 * a), -1, cv2.LINE_AA)
            fr = cv2.add(fr, cv2.GaussianBlur(ov, (0, 0), 1.2))
        if self.parts:
            ov = np.zeros_like(fr)
            lum = cv2.resize(cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY), (W // 4, H // 4)).astype(np.float32) / 255
            for pt in self.parts: pt.draw(ov, t, 1 / FPS, lum)
            fr = cv2.add(fr, cv2.GaussianBlur(ov, (0, 0), 1.0))
        return fr

# ---------------------------------------------------------------- textes (calques RGBA)
def sub_font(size, ar=False):
    return R.F(R.AMIRI if ar else R.INTER % "Bold", size)

def subtitle_img(text, size=58, max_w=880):
    """Sous-titre façon TikTok : blanc, contour noir épais ; mots arabes (ﷺ) en Amiri ; ligne arabe de droite à gauche."""
    words = text.split(" ")
    rtl_text = sum(1 for w in words if R.is_ar(w)) * 2 > len(words)
    if rtl_text: size = int(size * 1.15)
    fl, fa = sub_font(size), sub_font(int(size * (1.0 if rtl_text else 1.1)), True)
    def wl(w): return (fa if R.is_ar(w) else fl).getlength(w, direction="rtl" if R.is_ar(w) else None)
    sp = fl.getlength(" ")
    lines, cur, cw = [], [], 0
    for w in words:
        l = wl(w)
        if cur and cw + sp + l > max_w: lines.append((cur, cw)); cur, cw = [w], l
        else: cw += (sp if cur else 0) + l; cur.append(w)
    if cur: lines.append((cur, cw))
    lh = int(size * 1.22); st = 6
    img = Image.new("RGBA", (int(max(l[1] for l in lines)) + 4 * st, lh * len(lines) + 4 * st), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, (ws, lw) in enumerate(lines):
        x, y = (img.width - lw) / 2, 2 * st + i * lh
        if rtl_text: ws = ws[::-1]
        for w in ws:
            f = fa if R.is_ar(w) else fl
            dy = -int(size * 0.18) if f is fa else 0
            d.text((x, y + dy), w, font=f, fill=(255, 255, 255, 255), stroke_width=st, stroke_fill=(0, 0, 0, 230),
                   direction="rtl" if R.is_ar(w) else None)
            x += wl(w) + sp
    return img

def paste(fr, im, cx, cy, alpha=1.0, reveal=None):
    """Colle un calque RGBA centré en (cx, cy). reveal (0..1) : écriture de droite à gauche."""
    if alpha <= 0.002: return fr
    a = np.asarray(im, np.float32)
    x0, y0 = int(cx - a.shape[1] / 2), int(cy - a.shape[0] / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + a.shape[1]), min(H, y0 + a.shape[0])
    if xa >= xb or ya >= yb: return fr
    a = a[ya - y0:yb - y0, xa - x0:xb - x0]
    al = a[..., 3:4] / 255 * alpha
    if reveal is not None:
        wpx = a.shape[1]
        edge = wpx * (1 - reveal)
        ramp = np.clip((np.arange(wpx) - edge) / 40.0 + 0.5, 0, 1).astype(np.float32)
        al = al * ramp[None, :, None]
    reg = fr[ya:yb, xa:xb].astype(np.float32)
    fr[ya:yb, xa:xb] = (reg * (1 - al) + a[..., :3] * al).astype(np.uint8)
    return fr

def scrim(fr, y0, y1, strength=0.55):
    """Dégradé sombre derrière un texte, pour qu'il reste lisible sur une illustration claire."""
    h = y1 - y0
    a = np.interp(np.arange(h), [0, h * 0.3, h * 0.7, h], [0, strength, strength, 0]).astype(np.float32)[:, None, None]
    fr[y0:y1] = (fr[y0:y1].astype(np.float32) * (1 - a)).astype(np.uint8)
    return fr

class Texts:
    """Tous les calques texte d'un plan et leur minutage."""
    def __init__(self, sp, voice_t0, voice):
        self.sp, self.items = sp, []
        kind = "title" if sp.get("title") else "outro" if sp.get("outro") else "story"
        self.kind = kind
        if kind == "title":
            self.items += [(R.pill(sp["pill"]), 330, 0.2, None), (R.arabic_fit(sp["on_screen_ar"], 150, min_scale=0.6), 470, 0.5, "rtl")]
            tt = sp.get("title_text", sp.get("on_screen", ""))
            if tt: self.items.append((R.text_block(tt, R.SERIF % "SemiBold", 112, R.CREAM, max_w=900), 640, 1.2, None))
            self.items.append((R.line_ornament(), 740 if tt else 640, 1.6, None))
            sub = sp.get("title_sub", "L'homme par qui Allah a renforcé l'islam")
            self.items.append((R.text_block(sub, R.INTER % "Medium", 48, R.MUTED, max_w=860, ar_size=64), 810 if tt else 720, 1.9, None))
        elif kind == "outro":
            self.items += [(R.text_block(sp.get("outro_label", "Prochain épisode"), R.INTER % "Medium", 46, R.MUTED, ar_size=60), 330, 0.3, None),
                           (R.text_block(sp.get("outro_title", "Le chemin que le Shaytan évite"), R.SERIF % "SemiBold", 88, R.CREAM, max_w=880, ar_size=96), 450, 0.6, None),
                           (R.arabic_fit(sp["on_screen_ar"], 120, min_scale=0.6), 590, 1.0, "rtl"),
                           (R.line_ornament(), 690, 1.4, None)]
            cta = sp.get("outro_cta", "Abonne-toi pour ne pas le rater")
            if cta: self.items.append((R.text_block(cta, R.INTER % "SemiBold", 50, R.GOLD, ar_size=62), 760, 1.6, None))
            self.items += [
                           (R.arabic("قلب مسافر", 96, color=R.CREAM, glow=False), 880, 2.0, None),
                           (R.text_block("Qalb Mousafir", R.INTER % "Medium", 40, R.MUTED, shadow=False), 950, 2.2, None)]
        else:
            if sp.get("on_screen_ar"):
                ink = sp.get("ar_style") == "ink"
                im = (R.arabic_fit(sp["on_screen_ar"], 96, max_w=760, max_lines=2, min_scale=0.7, color=(58, 36, 22), glow=False) if ink
                      else R.arabic_fit(sp["on_screen_ar"], 104, max_w=880, max_lines=2, min_scale=0.7))
                self.items.append((im, sp.get("ar_y", 520), voice_t0 + 0.2, "ink" if ink else "rtl"))
            if sp.get("source"):
                self.items.append((R.pill(sp["source"], size=28), 300, 0.4, None))
        # sous-titres synchronisés sur la parole
        self.subs = []
        if kind == "story" and not sp.get("no_subs"):
            txt = plain(sp["tts"])
            ch = chunks(txt)
            segs = speech_segments(voice) or [speech_span(voice)]
            s0, s1 = segs[0][0], segs[-1][1]
            tot = sum(len(c) for c in ch)
            # répartition proportionnelle au nombre de lettres, recalée sur les pauses détectées
            t, bounds = s0, []
            for c in ch:
                d = (s1 - s0) * len(c) / tot
                bounds.append([t, t + d]); t += d
            pauses = [b for (a, b), (c, d) in zip(segs, segs[1:]) for b in [(b + c) / 2]] if len(segs) > 1 else []
            for i in range(len(bounds) - 1):
                if pauses:
                    j = int(np.argmin([abs(pp - bounds[i][1]) for pp in pauses]))
                    if abs(pauses[j] - bounds[i][1]) < 0.6:
                        bounds[i][1] = bounds[i + 1][0] = pauses[j]
            self.subs = [(subtitle_img(c), voice_t0 + a, voice_t0 + b) for c, (a, b) in zip(ch, bounds)]

    def draw(self, fr, t, dur, fade=1.0):
        if self.kind in ("title", "outro"):
            fr = scrim(fr, 200, 1060, 0.45)
        elif any(r == "rtl" for _, _, _, r in self.items) and not self.sp.get("no_scrim"):
            fr = scrim(fr, 360, 700, 0.35)
        for im, y, t0, mode in self.items:
            a = ease((t - t0) / 0.6) * fade
            if mode in ("rtl", "ink"):
                fr = paste(fr, im, R.CX, y, a, reveal=ease((t - t0) / (1.4 if mode == "rtl" else 3.0)))
            else:
                fr = paste(fr, im, R.CX, y + (1 - ease((t - t0) / 0.6)) * 18, a)
        for im, a0, a1 in self.subs:
            if a0 - 0.05 <= t <= a1 + 0.05:
                a = min(ease((t - a0 + 0.05) / 0.12), ease((a1 + 0.05 - t) / 0.12)) * fade
                fr = paste(fr, im, R.CX, SUB_Y + (1 - ease((t - a0) / 0.15)) * 10, a)
        return fr

# ---------------------------------------------------------------- finitions image
_vig = None; _grain = None
def finish(fr, k):
    global _vig, _grain
    if _vig is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
        _vig = np.clip(1 - 0.38 * np.clip(r - 0.55, 0, 1) ** 1.4, 0, 1).astype(np.float32)[..., None]
        _grain = [cv2.resize(rng.normal(0, 3.0, (H // 2, W // 2)).astype(np.float32), (W, H))[..., None]]   # grain fixe : léger et compressible
    small = cv2.resize(fr, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    bloom = cv2.GaussianBlur(np.clip(small.astype(np.int16) - 170, 0, 255).astype(np.uint8), (0, 0), 6)
    fl = fr.astype(np.float32) * _vig * SC.noise("paper") + cv2.resize(bloom, (W, H)).astype(np.float32) * 0.35 + _grain[0]
    return np.clip(fl, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- ambiances sonores (synthèse)
def _bp(x, lo, hi):
    b, a = signal.butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"); return signal.lfilter(b, a, x)
def _lp(x, f):
    b, a = signal.butter(2, f / (SR / 2)); return signal.lfilter(b, a, x)

def sfx(kind, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    if kind == "wind":
        x = _lp(np.cumsum(rng.normal(0, 1, n)) * 0.02, 600)
        x = _bp(rng.normal(0, 1, n), 200, 900) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * t + 1)) + x * 0.3
        g = 0.05
    elif kind == "night":
        x = _bp(rng.normal(0, 1, n), 150, 500) * 0.25
        chirp = np.zeros(n)
        for s in np.arange(rng.uniform(0, 0.5), dur, rng.uniform(0.7, 1.0)):
            for k in range(3):
                a = int((s + k * 0.065) * SR); b = min(n, a + int(0.035 * SR))
                if a < n: chirp[a:b] += np.sin(2 * np.pi * 4300 * t[a:b]) * np.hanning(b - a)
        x += chirp * 0.5; g = 0.045
    elif kind == "fire":
        x = _lp(rng.normal(0, 1, n), 250) * 0.8
        cr = np.zeros(n); idx = rng.integers(0, n, int(dur * 25)); cr[idx] = rng.uniform(-1, 1, len(idx))
        x += _bp(cr, 1500, 6000) * 6; g = 0.05
    elif kind == "crowd":
        x = np.zeros(n)
        for _ in range(14):
            f0 = rng.uniform(350, 1400)
            v = _bp(rng.normal(0, 1, n), f0 * 0.7, f0 * 1.4)
            env = np.clip(np.sin(2 * np.pi * rng.uniform(2.5, 5.5) * t + rng.uniform(0, 6)), 0, 1) ** 2
            env *= 0.6 + 0.4 * np.sin(2 * np.pi * rng.uniform(0.1, 0.3) * t + rng.uniform(0, 6))
            x += v * env
        x = _lp(x, 2500); g = 0.06
    else:
        return np.zeros(n, np.float32)
    x = x / (np.abs(x).max() + 1e-6) * g
    return x.astype(np.float32)

def whoosh():
    n = int(0.6 * SR); t = np.arange(n) / SR
    x = rng.normal(0, 1, n)
    out = np.zeros(n)
    for i, f in enumerate(np.linspace(300, 1800, 12)):
        a, b = i * n // 12, (i + 1) * n // 12
        out[a:b] = _bp(x, f * 0.8, f * 1.25)[a:b]
    return (out * np.hanning(n) * 0.035).astype(np.float32)

# ---------------------------------------------------------------- montage
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("film"); ap.add_argument("--images", required=True); ap.add_argument("--voix", required=True)
    ap.add_argument("--clips"); ap.add_argument("--out"); ap.add_argument("--preview", action="store_true")
    ap.add_argument("--shots", nargs="*")
    ap.add_argument("--parts", type=int, default=2, help="processus en parallèle (une tranche du film chacun)")
    ap.add_argument("--part", type=int, help=argparse.SUPPRESS)
    a = ap.parse_args()
    film = json.load(open(a.film))
    shots = film["shots"]
    if a.shots: shots = [s for s in shots if s["id"] in a.shots]
    out = a.out or os.path.join(HERE, "out", film["slug"], film["slug"] + ".mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)

    plan, T = [], 0.0
    for sp in shots:
        k = [s["id"] for s in film["shots"]].index(sp["id"]) + 1
        vp = os.path.join(a.voix, f"{k:02d}.mp3")
        voice = load_audio(vp)
        lead = LEAD + (0.6 if k == 1 else 0) + (0.5 if sp.get("title") else 0)
        tail = TAIL + (0.6 if sp.get("title") else 0) + (2.8 if sp.get("outro") else 0)
        dur = lead + len(voice) / SR + tail
        img = next(iter(sorted(glob.glob(os.path.join(a.images, sp["id"] + ".*")))), None)
        clip = os.path.join(a.clips, sp["id"] + ".mp4") if a.clips and os.path.exists(os.path.join(a.clips, sp["id"] + ".mp4")) else None
        if not img and not clip and sp.get("scene") not in SC.SCENES: sys.exit(f"image manquante pour {sp['id']} dans {a.images}")
        plan.append(dict(sp=sp, k=k, voice=voice, lead=lead, dur=dur, start=T, img=img, clip=clip))
        T += dur - XF
    total = T + XF
    print(f"{len(plan)} plans, durée {total:.1f} s")

    if a.preview:
        tiles = []
        for p in plan:
            sh = Shot(p["sp"], p["img"], p["clip"], p["dur"]); tx = Texts(p["sp"], p["lead"], p["voice"])
            for tt in (p["dur"] * 0.25, p["dur"] * 0.75):
                fr = finish(tx.draw(sh.frame(tt), tt, p["dur"]), 0)
                tiles.append(cv2.resize(fr, (270, 480)))
        rows = [np.hstack(tiles[i:i + 8] + [np.zeros_like(tiles[0])] * (8 - len(tiles[i:i + 8]))) for i in range(0, len(tiles), 8)]
        cv2.imwrite(out.replace(".mp4", "_contact.jpg"), cv2.cvtColor(np.vstack(rows), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85])
        print("planche :", out.replace(".mp4", "_contact.jpg")); return

    # ---- audio : voix + ambiances + souffles de transition
    n = int(total * SR) + SR
    vo, amb = np.zeros(n, np.float32), np.zeros(n, np.float32)
    for i, p in enumerate(plan):
        s = int((p["start"] + p["lead"]) * SR); vo[s:s + len(p["voice"])] += p["voice"]
        a0 = int(p["start"] * SR); bed = sfx(p["sp"].get("sfx", ""), p["dur"])
        ramp = min(len(bed) // 2, int(XF * SR))
        if ramp: bed[:ramp] *= np.linspace(0, 1, ramp); bed[-ramp:] *= np.linspace(1, 0, ramp)
        amb[a0:a0 + len(bed)] += bed[: n - a0]
        if i:
            w = whoosh(); b0 = max(0, a0 - len(w) // 2); amb[b0:b0 + len(w)] += w[: n - b0]
    mix = np.clip(vo + amb, -1, 1)
    nf = int(total * FPS)
    if a.part is None and a.parts > 1:
        wav = out + ".wav"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", wav], input=mix.tobytes(), check=True)
        procs = [subprocess.Popen([sys.executable, __file__] + sys.argv[1:] + ["--part", str(i)]) for i in range(a.parts)]
        if any(pr.wait() for pr in procs): sys.exit("un processus de rendu a échoué")
        lst = out + ".txt"
        open(lst, "w").write("".join(f"file '{os.path.abspath(out)}.part{i}.mp4'\n" for i in range(a.parts)))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
        for i in range(a.parts): os.remove(f"{out}.part{i}.mp4")
        os.remove(lst); os.remove(wav)
        print("vidéo :", out); return
    f_from, f_to = 0, nf
    if a.part is not None:     # coupures au début d'un plan (pas de saut des particules au raccord)
        starts = [int(round(p["start"] * FPS)) for p in plan]
        cuts = [0] + [min(starts, key=lambda st: abs(st - nf * k / a.parts)) for k in range(1, a.parts)] + [nf]
        f_from, f_to = cuts[a.part], cuts[a.part + 1]
    # ---- image
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                            f"{out}.part{a.part}.mp4" if a.part is not None else out + ".noaudio.mp4"], stdin=subprocess.PIPE)
    cache = {}
    def get(i):
        if i not in cache:
            p = plan[i]
            cache[i] = (Shot(p["sp"], p["img"], p["clip"], p["dur"]), Texts(p["sp"], p["lead"], p["voice"]))
            for j in list(cache):
                if j < i - 1: del cache[j]
        return cache[i]
    for f in range(f_from, f_to):
        t = f / FPS
        act = [i for i, p in enumerate(plan) if p["start"] <= t < p["start"] + p["dur"]]
        frames = []
        for i in act[:2]:
            p = plan[i]; sh, tx = get(i); lt = t - p["start"]
            fade_t = min(1.0, lt / 0.4, (p["dur"] - lt) / 0.4)
            frames.append((tx.draw(sh.frame(lt), lt, p["dur"], fade=max(0.0, fade_t)), lt, p))
        if len(frames) == 2:
            mixk = ease((t - frames[1][2]["start"]) / XF)
            fr = cv2.addWeighted(frames[0][0], 1 - mixk, frames[1][0], mixk, 0)
        else:
            fr = frames[0][0]
        if f < FPS * 0.5: fr = (fr.astype(np.float32) * ease(f / (FPS * 0.5))).astype(np.uint8)
        if f > nf - FPS * 0.8: fr = (fr.astype(np.float32) * ease((nf - f) / (FPS * 0.8))).astype(np.uint8)
        enc.stdin.write(finish(fr, f).tobytes())
        if f % (FPS * 10) == 0: print(f"  [{a.part}] {t:5.1f} s / {total:.1f}", flush=True)
    enc.stdin.close(); enc.wait()
    if a.part is None:
        wav = out + ".wav"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", wav], input=mix.tobytes(), check=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", out + ".noaudio.mp4", "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
        os.remove(out + ".noaudio.mp4"); os.remove(wav)
        print("vidéo :", out)

if __name__ == "__main__":
    main()
