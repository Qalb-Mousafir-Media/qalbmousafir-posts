"""Qalb Mousafir — décors peints et animés, dessinés en code (style livre illustré peint).

Chaque scène = une pile de calques :
  - calques fixes peints une seule fois (lavis d'aquarelle, bords plus foncés, grain), avec une profondeur
    (parallaxe : le fond bouge peu, le premier plan beaucoup) ;
  - calques animés redessinés à chaque image (flammes, foule, porte, encre, fumée, étoiles…).
Règle de représentation : jamais le Prophète ﷺ ni un Compagnon ; personnes = silhouettes sans visage.
"""
import math
import numpy as np
import cv2
import cairocffi as cairo

W, H = 1080, 1920
CW, CH = int(W * 1.25), int(H * 1.25)
RNG = np.random.default_rng(11)

# ------------------------------------------------------------------ bruits (calculés une fois)
def _fnoise(h, w, base, octaves=4, seed=0):
    r = np.random.default_rng(seed)
    acc, amp, tot = np.zeros((h, w), np.float32), 1.0, 0.0
    for o in range(octaves):
        s = max(2, int(base / (2 ** o)))
        small = r.normal(0, 1, (h // s + 2, w // s + 2)).astype(np.float32)
        acc += cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC) * amp
        tot += amp; amp *= 0.5
    acc /= tot
    return (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)

_N = {}
def noise(kind):
    if kind not in _N:
        if kind == "low": _N[kind] = _fnoise(2 * CH, CW, 260, 4, 1)
        elif kind == "mid": _N[kind] = _fnoise(2 * CH, CW, 60, 3, 2)
        elif kind == "fine": _N[kind] = _fnoise(2 * CH, CW, 4, 2, 3)
        elif kind == "paper":
            fib = _fnoise(H, W, 3, 2, 4) * 0.5 + _fnoise(H, W, 40, 3, 5) * 0.5
            _N[kind] = (0.94 + 0.08 * fib).astype(np.float32)[..., None]
    return _N[kind]

def roll(a, seed):
    """Fenêtre de bruit décalée selon la graine (sans couture)."""
    off = (seed * 397) % (a.shape[0] // 2) if a.shape[0] >= 2 * CH else 0
    return a[off:off + CH]

# ------------------------------------------------------------------ cairo
def surf(w=CW, h=CH):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    return s, cairo.Context(s)

def surf_rgba(s):
    """BGRA prémultiplié (cairo) -> RGBA prémultiplié uint8."""
    s.flush()
    a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, buffer=s.get_data())
    return a[..., [2, 1, 0, 3]].copy()

def mask_of(draw, w=CW, h=CH):
    s, c = surf(w, h)
    c.set_source_rgba(1, 1, 1, 1)
    draw(c)
    s.flush()
    return np.ndarray((h, w, 4), np.uint8, buffer=s.get_data())[..., 3].astype(np.float32) / 255

def poly(c, pts, close=True):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    if close: c.close_path()

def wobble(pts, amp, seed=0):
    r = np.random.default_rng(seed)
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 30))
        for k in range(n):
            t = k / n
            out.append((x0 + (x1 - x0) * t + r.normal(0, amp), y0 + (y1 - y0) * t + r.normal(0, amp)))
    return out

def rgb(c, a=1.0):
    return (c[0] / 255, c[1] / 255, c[2] / 255, a)

# ------------------------------------------------------------------ peinture (aquarelle)
class Canvas:
    def __init__(self, w=CW, h=CH):
        self.w, self.h = w, h
        self.rgb = np.zeros((h, w, 3), np.float32)   # couleur prémultipliée
        self.a = np.zeros((h, w), np.float32)

    def wash(self, mask, color, var=0.07, edge=0.28, gran=0.05, grad=None, seed=0, alpha=1.0):
        """Lavis d'aquarelle limité à la zone de la forme (rapide) : teinte irrégulière, grain, bord plus foncé."""
        rows = np.flatnonzero(mask.max(1) > 0.003); cols = np.flatnonzero(mask.max(0) > 0.003)
        if len(rows) == 0: return self
        pad = 24
        y0, y1 = max(0, rows[0] - pad), min(self.h, rows[-1] + pad + 1)
        x0, x1 = max(0, cols[0] - pad), min(self.w, cols[-1] + pad + 1)
        m = mask[y0:y1, x0:x1]
        rr = np.arange(y0, y1) + (seed * 397) % CH
        def nz(k): return noise(k)[rr][:, x0:x1]
        col = np.asarray(color, np.float32) / 255
        tex = 1 + var * (nz("low") - 0.5) * 2 + 0.5 * var * (nz("mid") - 0.5) * 2
        tex *= 1 + gran * (nz("fine") - 0.5) * 2
        if grad is not None: tex = tex * grad[y0:y1, x0:x1]
        if edge:
            rim = np.clip(m - cv2.GaussianBlur(m, (0, 0), 7), 0, 1) * 2.2
            tex = tex * (1 - edge * np.clip(rim, 0, 1))
        a = m * alpha
        reg = self.rgb[y0:y1, x0:x1]
        self.rgb[y0:y1, x0:x1] = reg * (1 - a)[..., None] + (col[None, None, :] * tex[..., None]) * a[..., None]
        self.a[y0:y1, x0:x1] = self.a[y0:y1, x0:x1] + a * (1 - self.a[y0:y1, x0:x1])
        return self

    def fill(self, color, **kw):
        return self.wash(np.ones((self.h, self.w), np.float32), color, **kw)

    def glow(self, x, y, r, color, strength=0.6):
        yy, xx = np.ogrid[:self.h, :self.w]
        g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r)).astype(np.float32) * strength
        self.rgb += g[..., None] * (np.asarray(color, np.float32) / 255) * self.a[..., None]
        return self

    def shade(self, mult):
        """Assombrit / éclaire (mult : tableau h×w)."""
        self.rgb *= mult[..., None]
        return self

    def done(self):
        return np.dstack([np.clip(self.rgb * 255, 0, 255), np.clip(self.a * 255, 0, 255)]).astype(np.uint8)

def vgrad(h, w, stops):
    """Dégradé vertical : stops = [(y_rel, (r,g,b)), ...] -> tableau h×w×3 (0..1)."""
    ys = np.linspace(0, 1, h)
    out = np.zeros((h, 3), np.float32)
    pos = [s[0] for s in stops]
    for k in range(3):
        out[:, k] = np.interp(ys, pos, [s[1][k] / 255 for s in stops])
    return np.repeat(out[:, None, :], w, 1)

def lingrad(h, w, x0, y0, x1, y1, lo, hi):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((xx - x0) * dx + (yy - y0) * dy) / (dx * dx + dy * dy), 0, 1)
    return lo + (hi - lo) * t

# ------------------------------------------------------------------ éléments récurrents
def sky_layer(stops, clouds=None, seed=0, w=CW, h=CH):
    cv = Canvas(w, h)
    g = vgrad(h, w, stops)
    tex = 1 + 0.04 * (roll(noise("low"), seed)[:h, :w] - 0.5)
    cv.rgb = g * tex[..., None]; cv.a[:] = 1
    if clouds:
        col, y0, y1, amt = clouds
        n = roll(noise("low"), seed + 3)[:h, :w] * 0.6 + roll(noise("mid"), seed + 3)[:h, :w] * 0.4
        band = np.clip(1 - np.abs(np.linspace(0, 1, h) - (y0 + y1) / 2) / ((y1 - y0) / 2), 0, 1)[:, None]
        m = np.clip((n - 0.5) * 3, 0, 1) * band * amt
        cv.rgb = cv.rgb * (1 - m[..., None]) + (np.asarray(col, np.float32) / 255) * m[..., None]
    return cv

def ridge(y, amp, seed, w=CW, h=CH, rough=1.0):
    """Masque d'une chaîne de montagnes dont la crête est à la hauteur y."""
    r = np.random.default_rng(seed)
    xs = np.arange(w)
    prof = np.zeros(w)
    for k, (f, a) in enumerate([(1.3, 1.0), (3.1, 0.45), (7.7, 0.2 * rough), (19, 0.08 * rough)]):
        prof += a * np.sin(xs / w * f * 2 * math.pi + r.uniform(0, 6.28))
    prof = y - prof / 1.7 * amp
    m = (np.arange(h)[:, None] >= prof[None, :]).astype(np.float32)
    return cv2.GaussianBlur(m, (0, 0), 1.2)

def figure_path(c, x, y, hgt, arm=0.0, lean=0.0, cloth=0.0):
    """Silhouette sans visage (personne de dos ou lointaine) : tête couverte, robe longue.
    arm : 0 = bras le long du corps, 1 = bras levé."""
    s = hgt / 100.0
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(lean)
    # robe
    c.move_to(-13, -62); c.curve_to(-18, -40, -22, -15, -24 - cloth, 0); c.line_to(24 + cloth, 0)
    c.curve_to(22, -15, 18, -40, 13, -62); c.close_path(); c.fill()
    # épaules + tête couverte (voile qui tombe)
    c.move_to(-15, -60); c.curve_to(-15, -72, -10, -80, 0, -82); c.curve_to(10, -80, 15, -72, 15, -60); c.close_path(); c.fill()
    c.arc(0, -86, 9.5, 0, 2 * math.pi); c.fill()
    c.move_to(-9, -90); c.curve_to(-14, -80, -16, -70, -15, -62); c.line_to(-8, -66); c.close_path(); c.fill()
    # bras
    if arm > 0.02:
        c.save(); c.translate(12, -70); c.rotate(-math.pi * 0.85 * arm)
        c.move_to(-3, 0); c.line_to(3, 0); c.line_to(2.5, 30); c.line_to(-2.5, 30); c.close_path(); c.fill(); c.restore()
    c.restore()

def lamp_path(c, x, y, s):
    """Lampe à huile en laiton (forme arrondie avec bec et anse)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-40, 0); c.curve_to(-42, -28, 30, -32, 38, -14); c.line_to(62, -22); c.curve_to(66, -20, 64, -12, 58, -10)
    c.line_to(36, -2); c.curve_to(30, 6, -34, 8, -40, 0); c.close_path(); c.fill()
    c.move_to(-38, -6); c.curve_to(-60, -10, -62, -34, -44, -30); c.curve_to(-52, -26, -52, -14, -36, -12); c.close_path(); c.fill()
    c.rectangle(-14, -32, 22, 8); c.fill()
    c.move_to(-26, 6); c.line_to(22, 6); c.line_to(16, 16); c.line_to(-20, 16); c.close_path(); c.fill()
    c.restore()

def draw_flame(c, x, y, s, t, k=1.0, seed=0):
    """Flamme vivante : goutte qui vacille + halo. k = intensité (0 = éteinte)."""
    if k <= 0.01: return
    f = 1 + 0.10 * math.sin(t * 9.1 + seed) + 0.06 * math.sin(t * 15.3 + 2 * seed) + 0.04 * math.sin(t * 23.7 + seed)
    sway = 3.5 * math.sin(t * 2.3 + seed) + 1.5 * math.sin(t * 7.1 + seed)
    hgt = 34 * s * f * k; wid = 11 * s * (0.8 + 0.2 * k)
    g = cairo.RadialGradient(x, y - hgt * 0.4, 0, x, y - hgt * 0.4, 170 * s * k)
    g.add_color_stop_rgba(0, 1, 0.82, 0.45, 0.42 * k); g.add_color_stop_rgba(0.4, 1, 0.6, 0.25, 0.14 * k); g.add_color_stop_rgba(1, 1, 0.5, 0.2, 0)
    c.set_source(g); c.arc(x, y - hgt * 0.4, 170 * s * k, 0, 2 * math.pi); c.fill()
    for scale, col in ((1.0, (1, 0.55, 0.15, 0.85 * k)), (0.62, (1, 0.85, 0.4, 0.95 * k)), (0.32, (1, 0.98, 0.85, k))):
        hh, ww = hgt * scale, wid * scale
        c.move_to(x, y); c.curve_to(x - ww * 1.4, y - hh * 0.2, x - ww * 0.6, y - hh * 0.75, x + sway * scale, y - hh)
        c.curve_to(x + ww * 0.6, y - hh * 0.75, x + ww * 1.4, y - hh * 0.2, x, y); c.close_path()
        c.set_source_rgba(*col); c.fill()

def draw_smoke(c, x, y, s, t, k):
    for i in range(6):
        ph = (t * 0.35 + i / 6) % 1
        yy = y - ph * 160 * s; xx = x + math.sin(ph * 6 + i) * 18 * s * ph
        c.set_source_rgba(0.75, 0.72, 0.7, 0.18 * k * (1 - ph))
        c.arc(xx, yy, (8 + 30 * ph) * s, 0, 2 * math.pi); c.fill()

def stars_list(n, x0, y0, x1, y1, seed):
    r = np.random.default_rng(seed)
    return [(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(0.8, 2.6), r.uniform(0, 6.28), r.uniform(0.6, 2.4)) for _ in range(n)]

def draw_stars(c, stars, t, T, k=1.0):
    for (x, y, sz, ph, w) in stars:
        a = (0.45 + 0.55 * (0.5 + 0.5 * math.sin(t * w + ph))) * k
        X, Y, S = T(x, y)
        c.set_source_rgba(1, 0.97, 0.88, a * 0.35); c.arc(X, Y, sz * 2.6 * S, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(1, 0.98, 0.92, a); c.arc(X, Y, sz * S, 0, 2 * math.pi); c.fill()

def house_block(cv, x, y, w, h, base, seed, lit=None, door=True, roof=True, light_side=1):
    """Façade de maison en briques de terre : corps, parapet, fenêtre, porte. (x,y) = coin bas gauche."""
    seed = abs(int(seed)); r = np.random.default_rng(seed)
    body = wobble([(x, y), (x, y - h), (x + w, y - h), (x + w, y)], 2.0, seed)
    m = mask_of(lambda c: poly(c, body) or c.fill(), cv.w, cv.h)
    sh = lingrad(cv.h, cv.w, x + (0 if light_side > 0 else w), y - h, x + (w if light_side > 0 else 0), y, 1.08, 0.82)
    cv.wash(m, base, grad=sh, seed=seed, edge=0.32)
    if roof:
        par = [(x - 4, y - h), (x - 4, y - h - 14), (x + w + 4, y - h - 14), (x + w + 4, y - h)]
        cv.wash(mask_of(lambda c: poly(c, par) or c.fill(), cv.w, cv.h), [v * 0.85 for v in base], seed=seed + 1, edge=0.2)
    if door:
        dw, dh = w * 0.26, h * 0.42
        dx = x + w * r.uniform(0.15, 0.6)
        dm = mask_of(lambda c: (c.move_to(dx, y), c.line_to(dx, y - dh * 0.8), c.curve_to(dx, y - dh, dx + dw, y - dh, dx + dw, y - dh * 0.8),
                                c.line_to(dx + dw, y), c.close_path(), c.fill()), cv.w, cv.h)
        cv.wash(dm, (88, 58, 40), seed=seed + 2, edge=0.4)
    if lit is not None:
        wx, wy = x + w * r.uniform(0.55, 0.8), y - h * 0.72
        wm = mask_of(lambda c: (c.rectangle(wx, wy, w * 0.13, h * 0.13), c.fill()), cv.w, cv.h)
        cv.wash(wm, (255, 196, 110) if lit else (40, 32, 40), seed=seed + 3, edge=0.15, var=0.03)
        return (wx + w * 0.065, wy + h * 0.065)
    return None

# ------------------------------------------------------------------ base des scènes
class Scene:
    """stack : [("s", rgba_uint8_premult, parallaxe) | ("d", fonction(ctx, t, T), parallaxe), ...]"""
    bg = (10, 12, 24)
    def __init__(self, dur):
        self.dur = dur; self.stack = []; self.build()
    def build(self): pass

    def T_for(self, cam, f):
        z, dx, dy = cam
        S = 1 + (z - 1) * f
        cx, cy = CW / 2 + dx * CW * f, CH / 2 + dy * CH * f
        def T(x, y): return ((x - cx) * S + W / 2, (y - cy) * S + H / 2, S)
        return T, S, cx, cy

    def render(self, t, cam):
        out = np.empty((H, W, 3), np.float32); out[:] = np.asarray(self.bg, np.float32)
        for kind, obj, f in self.stack:
            T, S, cx, cy = self.T_for(cam, f)
            if kind == "s":
                M = np.float32([[S, 0, W / 2 - cx * S], [0, S, H / 2 - cy * S]])
                lay = cv2.warpAffine(obj, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if f < 0.5 else cv2.BORDER_CONSTANT)
            else:
                s, c = surf(W, H)
                obj(c, t, T)
                lay = surf_rgba(s)
            a = lay[..., 3:4].astype(np.float32) / 255
            out = out * (1 - a) + lay[..., :3].astype(np.float32)
        return np.clip(out, 0, 255).astype(np.uint8)

def P(t, dur, a, b):
    """Progression 0..1 entre les fractions a et b de la durée du plan (adoucie)."""
    x = min(1.0, max(0.0, (t / dur - a) / max(1e-6, b - a)))
    return x * x * (3 - 2 * x)

# ================================================================== scènes du pilote 'Umar al-Faruq
class MeccaAerial(Scene):
    """s01 : vue aérienne de La Mecque au crépuscule, la Kaaba au centre."""
    def build(self):
        sky = sky_layer([(0, (24, 28, 70)), (0.22, (70, 60, 110)), (0.34, (226, 140, 92)), (0.40, (246, 196, 130)), (1, (246, 196, 130))],
                        clouds=((250, 180, 140), 0.12, 0.32, 0.5), seed=1)
        self.stack.append(("s", sky.done(), 0.15))
        far = Canvas()
        far.wash(ridge(CH * 0.36, 90, 3), (120, 84, 110), seed=4, edge=0.1, grad=lingrad(CH, CW, 0, CH * 0.3, 0, CH * 0.5, 1.1, 0.8))
        self.stack.append(("s", far.done(), 0.3))
        mid = Canvas()
        mid.wash(ridge(CH * 0.43, 150, 5), (92, 62, 70), seed=6, edge=0.2, grad=lingrad(CH, CW, 0, CH * 0.35, 0, CH * 0.7, 1.15, 0.7))
        self.stack.append(("s", mid.done(), 0.5))
        city = Canvas()
        floor = np.clip((np.arange(CH, dtype=np.float32)[:, None] - CH * 0.47) / (CH * 0.06), 0, 1) * np.ones((1, CW), np.float32)
        city.wash(floor, (176, 128, 86), seed=7, edge=0, grad=lingrad(CH, CW, 0, CH * 0.5, 0, CH, 0.85, 1.05))
        r = np.random.default_rng(8)
        kx, ky = CW * 0.5, CH * 0.66
        self.windows = []
        houses = []
        for row in range(26):
            yb = CH * 0.5 + row * row * 1.55 + row * 14
            sc = 0.35 + row / 26 * 1.0
            x = -40 + r.uniform(0, 30)
            while x < CW + 40:
                w = r.uniform(70, 130) * sc; hh = r.uniform(38, 70) * sc
                if math.hypot((x + w / 2 - kx) / 1.0, (yb - ky) * 2.2) > 300 * (0.6 + 0.4 * sc):
                    houses.append((x, yb, w, hh, sc))
                x += w + r.uniform(4, 26) * sc
        faces = {k: [[], [], []] for k in ("side", "front", "top")}
        for (x, yb, w, hh, sc) in houses:
            depth = 18 * sc
            b = int(r.integers(0, 3))
            faces["top"][b].append([(x, yb - hh), (x + depth, yb - hh - depth * 0.6), (x + w + depth, yb - hh - depth * 0.6), (x + w, yb - hh)])
            faces["front"][b].append([(x, yb), (x, yb - hh), (x + w, yb - hh), (x + w, yb)])
            faces["side"][b].append([(x + w, yb), (x + w, yb - hh), (x + w + depth, yb - hh - depth * 0.6), (x + w + depth, yb - depth * 0.6)])
            if r.uniform() < 0.22:
                self.windows.append((x + w * r.uniform(0.2, 0.7), yb - hh * 0.55, 6 * sc, r.uniform(0, 6)))
        # on peint de l'arrière vers l'avant par bandes, pour que les maisons proches recouvrent les lointaines
        base = {"side": (120, 78, 60), "front": (190, 130, 84), "top": (226, 176, 118)}
        for band in range(6):
            for kind in ("side", "front", "top"):
                for b, tone in enumerate((0.88, 1.0, 1.1)):
                    sel = [pp for pp in faces[kind][b] if band * CH / 12 + CH * 0.5 <= pp[0][1] < (band + 1) * CH / 12 + CH * 0.5 or (band == 5 and pp[0][1] >= CH)]
                    if sel:
                        city.wash(mask_of(lambda c: [poly(c, pp) or c.fill() for pp in sel]), [v * tone for v in base[kind]], seed=9 + b, edge=0.18)
        # cour et Kaaba (cube simple couvert d'un tissu sombre)
        court = mask_of(lambda c: (c.save(), c.translate(kx, ky), c.scale(1, 0.45), c.arc(0, 0, 250, 0, 2 * math.pi), c.restore(), c.fill()))
        city.wash(court, (214, 176, 126), seed=12, edge=0.15)
        k = 70
        kf = [(kx - k, ky + 10), (kx - k, ky - k), (kx + k * 0.6, ky - k), (kx + k * 0.6, ky + 10)]
        ks = [(kx + k * 0.6, ky + 10), (kx + k * 0.6, ky - k), (kx + k * 1.1, ky - k - 22), (kx + k * 1.1, ky - 12)]
        kt = [(kx - k, ky - k), (kx - k + 34, ky - k - 22), (kx + k * 1.1, ky - k - 22), (kx + k * 0.6, ky - k)]
        city.wash(mask_of(lambda c: poly(c, ks) or c.fill()), (22, 20, 26), seed=13, edge=0.1)
        city.wash(mask_of(lambda c: poly(c, kf) or c.fill()), (34, 30, 36), seed=14, edge=0.1)
        city.wash(mask_of(lambda c: poly(c, kt) or c.fill()), (52, 46, 50), seed=15, edge=0.1)
        city.glow(kx, ky - 30, 260, (255, 190, 120), 0.12)
        self.stack.append(("s", city.done(), 1.0))
        self.hearths = [(r.uniform(80, CW - 80), r.uniform(CH * 0.56, CH * 0.95), r.uniform(0, 6)) for _ in range(7)]
        self.stars = stars_list(60, 0, 0, CW, CH * 0.2, 21)
        self.stack.append(("d", self.dyn, 1.0))

    def dyn(self, c, t, T):
        draw_stars(c, self.stars, t, lambda x, y: T(x, (y - CH / 2) * 0.85 + CH / 2), 0.8)
        for (x, y, s, ph) in self.windows:
            X, Y, S = T(x, y)
            a = 0.75 + 0.25 * math.sin(t * 3 + ph)
            c.set_source_rgba(1, 0.78, 0.4, a); c.rectangle(X - s * S / 2, Y - s * S / 2, s * S, s * S * 1.3); c.fill()
            c.set_source_rgba(1, 0.7, 0.3, 0.15 * a); c.arc(X, Y, s * 4 * S, 0, 2 * math.pi); c.fill()
        for (x, y, ph) in self.hearths:
            for i in range(5):
                p = (t * 0.12 + i / 5 + ph) % 1
                X, Y, S = T(x + math.sin(p * 5 + ph) * 30 * p, y - p * 260)
                c.set_source_rgba(0.85, 0.8, 0.8, 0.10 * (1 - p)); c.arc(X, Y, (10 + 50 * p) * S, 0, 2 * math.pi); c.fill()

class RidgeTitle(Scene):
    """s02 : crête au-dessus de La Mecque au crépuscule, grand ciel pour le titre."""
    def build(self):
        sky = sky_layer([(0, (20, 24, 62)), (0.35, (66, 58, 112)), (0.55, (214, 128, 96)), (0.68, (246, 190, 124)), (1, (246, 190, 124))],
                        clouds=((255, 196, 140), 0.38, 0.62, 0.8), seed=31)
        self.stack.append(("s", sky.done(), 0.12))
        for i, (y, amp, col, f) in enumerate([(0.62, 110, (126, 86, 106), 0.35), (0.70, 160, (96, 62, 72), 0.6), (0.80, 120, (58, 40, 48), 1.0)]):
            cv = Canvas(); cv.wash(ridge(CH * y, amp, 40 + i), col, seed=41 + i, edge=0.2, grad=lingrad(CH, CW, 0, CH * y - amp, 0, CH, 1.15, 0.7))
            if i == 2:   # sentier qui monte
                path = mask_of(lambda c: (c.set_line_width(10), c.move_to(CW * 0.2, CH), c.curve_to(CW * 0.45, CH * 0.92, CW * 0.38, CH * 0.86, CW * 0.6, CH * 0.8), c.stroke()))
                cv.wash(path, (214, 170, 120), seed=50, edge=0.1, alpha=0.8)
            self.stack.append(("s", cv.done(), f))
        self.clouds = [(RNG.uniform(0, CW), RNG.uniform(CH * 0.38, CH * 0.58), RNG.uniform(160, 320), RNG.uniform(6, 14)) for _ in range(6)]
        self.stack.insert(1, ("d", self.dyn, 0.2))

    def dyn(self, c, t, T):
        for (x, y, r, v) in self.clouds:
            X, Y, S = T((x + t * v) % (CW + 400) - 200, y)
            c.save(); c.translate(X, Y); c.scale(1.8, 0.5)
            g = cairo.RadialGradient(0, 0, 0, 0, 0, r * S)
            g.add_color_stop_rgba(0, 1, 0.85, 0.65, 0.22); g.add_color_stop_rgba(1, 1, 0.8, 0.6, 0)
            c.set_source(g); c.arc(0, 0, r * S, 0, 2 * math.pi); c.fill(); c.restore()

class NightLane(Scene):
    """s03 : ruelle de La Mecque la nuit, une seule fenêtre éclairée."""
    bg = (12, 16, 36)
    def build(self):
        sky = sky_layer([(0, (10, 14, 40)), (0.35, (26, 36, 82)), (0.5, (40, 52, 100)), (1, (40, 52, 100))], seed=61)
        sky.glow(CW * 0.62, CH * 0.16, 26, (240, 238, 220), 1.4).glow(CW * 0.62, CH * 0.16, 160, (150, 170, 230), 0.22)
        self.stack.append(("s", sky.done(), 0.15))
        far = Canvas()
        r = np.random.default_rng(62)
        x = CW * 0.3
        while x < CW * 0.7:
            w = r.uniform(80, 130); h = r.uniform(140, 260)
            house_block(far, x, CH * 0.62, w, h, (78, 70, 96), int(x), lit=False, light_side=-1)
            x += w + 6
        self.stack.append(("s", far.done(), 0.45))
        near = Canvas()
        # mur gauche en perspective + mur droit
        L = [(0, CH * 0.06), (CW * 0.34, CH * 0.36), (CW * 0.34, CH * 0.64), (0, CH * 1.0)]
        R = [(CW, CH * 0.0), (CW * 0.66, CH * 0.34), (CW * 0.66, CH * 0.64), (CW, CH * 1.0)]
        near.wash(mask_of(lambda c: poly(c, wobble(L, 3, 63)) or c.fill()), (70, 62, 90), seed=63, edge=0.35,
                  grad=lingrad(CH, CW, 0, 0, CW * 0.34, 0, 0.75, 1.05))
        near.wash(mask_of(lambda c: poly(c, wobble(R, 3, 64)) or c.fill()), (92, 78, 104), seed=64, edge=0.35,
                  grad=lingrad(CH, CW, CW, 0, CW * 0.66, 0, 0.8, 1.05))
        ground = [(0, CH), (CW * 0.34, CH * 0.64), (CW * 0.66, CH * 0.64), (CW, CH)]
        near.wash(mask_of(lambda c: poly(c, ground) or c.fill()), (64, 58, 74), seed=65, edge=0.1,
                  grad=lingrad(CH, CW, 0, CH * 0.64, 0, CH, 0.8, 1.1))
        # portes fermées
        for pts, col in [([(CW * 0.06, CH * 0.86), (CW * 0.06, CH * 0.6), (CW * 0.18, CH * 0.53), (CW * 0.18, CH * 0.76)], (60, 40, 34)),
                         ([(CW * 0.9, CH * 0.86), (CW * 0.9, CH * 0.58), (CW * 0.79, CH * 0.5), (CW * 0.79, CH * 0.74)], (66, 44, 36))]:
            near.wash(mask_of(lambda c: poly(c, pts) or c.fill()), col, seed=66, edge=0.4)
        # fenêtre éclairée sur le mur droit
        self.win = [(CW * 0.74, CH * 0.36), (CW * 0.74, CH * 0.27), (CW * 0.69, CH * 0.24), (CW * 0.69, CH * 0.33)]
        near.wash(mask_of(lambda c: poly(c, self.win) or c.fill()), (255, 194, 104), seed=67, edge=0.1, var=0.03)
        self.stack.append(("s", near.done(), 1.0))
        self.stars = stars_list(50, CW * 0.3, 0, CW * 0.75, CH * 0.3, 68)
        self.stack.insert(1, ("d", self.dyn_sky, 0.15))
        self.stack.append(("d", self.dyn, 1.0))

    def dyn_sky(self, c, t, T):
        draw_stars(c, self.stars, t, T, 0.9)

    def dyn(self, c, t, T):
        f = 0.82 + 0.12 * math.sin(t * 6.1) + 0.06 * math.sin(t * 13.7)
        cx = sum(p[0] for p in self.win) / 4; cy = sum(p[1] for p in self.win) / 4
        X, Y, S = T(cx, cy)
        g = cairo.RadialGradient(X, Y, 0, X, Y, 420 * S)
        g.add_color_stop_rgba(0, 1, 0.75, 0.38, 0.35 * f); g.add_color_stop_rgba(1, 1, 0.7, 0.3, 0)
        c.set_source(g); c.arc(X, Y, 420 * S, 0, 2 * math.pi); c.fill()
        # flaque de lumière au sol
        X2, Y2, _ = T(CW * 0.62, CH * 0.78)
        g = cairo.RadialGradient(X2, Y2, 0, X2, Y2, 260 * S)
        g.add_color_stop_rgba(0, 1, 0.72, 0.36, 0.16 * f); g.add_color_stop_rgba(1, 1, 0.7, 0.3, 0)
        c.set_source(g); c.save(); c.translate(X2, Y2); c.scale(1.6, 0.45); c.arc(0, 0, 260 * S, 0, 2 * math.pi); c.restore(); c.fill()

class RopeRoom(Scene):
    """s04 : intérieur sombre, une corde enroulée près d'un pilier, une lampe au sol."""
    bg = (16, 12, 12)
    def build(self):
        wall = Canvas(); wall.fill((96, 70, 56), var=0.12, edge=0, gran=0.08, seed=81)
        floor = mask_of(lambda c: (c.rectangle(0, CH * 0.62, CW, CH), c.fill()))
        wall.wash(floor, (70, 50, 40), seed=82, edge=0.05, grad=lingrad(CH, CW, 0, CH * 0.62, 0, CH, 0.9, 1.1))
        mat = mask_of(lambda c: poly(c, [(CW * 0.12, CH * 0.92), (CW * 0.3, CH * 0.68), (CW * 0.95, CH * 0.68), (CW * 0.98, CH * 0.92)]) or c.fill())
        wall.wash(mat, (104, 76, 48), seed=83, edge=0.3)
        stripes = mask_of(lambda c: [ (c.set_line_width(5), c.move_to(CW * (0.15 + i * 0.06), CH * 0.92), c.line_to(CW * (0.32 + i * 0.05), CH * 0.68), c.stroke()) for i in range(13)])
        wall.wash(stripes * mat, (118, 84, 52), seed=84, edge=0, alpha=0.6)
        pil = mask_of(lambda c: poly(c, wobble([(CW * 0.2, CH * 0.8), (CW * 0.2, 0), (CW * 0.29, 0), (CW * 0.29, CH * 0.8)], 2, 85)) or c.fill())
        wall.wash(pil, (84, 56, 38), seed=85, edge=0.35, grad=lingrad(CH, CW, CW * 0.2, 0, CW * 0.29, 0, 0.7, 1.15))
        # corde enroulée (spirale épaisse)
        rx, ry = CW * 0.56, CH * 0.79
        def coil(c):
            c.set_line_width(40)
            for k in range(6):
                c.save(); c.translate(rx, ry - k * 22); c.scale(1, 0.42); c.arc(0, 0, 230 - k * 26, 0, 2 * math.pi); c.restore(); c.stroke()
            c.move_to(rx + 220, ry - 10); c.curve_to(rx + 300, ry + 60, rx + 260, ry + 200, rx + 380, ry + 260); c.stroke()
        rope = mask_of(coil)
        wall.wash(rope, (70, 46, 26), seed=86, edge=0.2)
        def coil_in(c, wdt, dash=None):
            c.set_line_width(wdt)
            if dash: c.set_dash(dash)
            for k in range(6):
                c.save(); c.translate(rx, ry - k * 22); c.scale(1, 0.42); c.arc(0, 0, 230 - k * 26, 0, 2 * math.pi); c.restore(); c.stroke()
            c.move_to(rx + 220, ry - 10); c.curve_to(rx + 300, ry + 60, rx + 260, ry + 200, rx + 380, ry + 260); c.stroke()
        inner = mask_of(lambda c: coil_in(c, 28))
        wall.wash(inner, (214, 176, 112), seed=87, edge=0.35, gran=0.18)
        twist = mask_of(lambda c: coil_in(c, 22, [5, 9]))
        wall.wash(twist * inner, (150, 112, 64), seed=88, edge=0, alpha=0.7)
        # ombre portée longue de la corde et du pilier
        sh = cv2.GaussianBlur(np.roll(rope, -60, 1) * 0.0 + mask_of(lambda c: poly(c, [(CW * 0.29, CH * 0.8), (CW * 0.62, CH * 0.62), (CW * 0.7, CH * 0.62), (CW * 0.29, CH * 0.86)]) or c.fill()), (0, 0), 20)
        wall.shade(1 - 0.35 * sh)
        lamp = mask_of(lambda c: lamp_path(c, CW * 0.72, CH * 0.9, 1.6))
        wall.wash(lamp, (196, 146, 70), seed=89, edge=0.4, grad=lingrad(CH, CW, CW * 0.66, CH * 0.84, CW * 0.78, CH * 0.92, 1.25, 0.75))
        self.lamp = (CW * 0.72 + 1.6 * 58, CH * 0.9 - 1.6 * 20)
        dark = lingrad(CH, CW, self.lamp[0], self.lamp[1], 0, 0, 1.15, 0.45)
        wall.shade(dark)
        self.stack.append(("s", wall.done(), 1.0))
        self.stack.append(("d", self.dyn, 1.0))

    def dyn(self, c, t, T):
        X, Y, S = T(*self.lamp)
        f = 0.85 + 0.1 * math.sin(t * 7.7) + 0.05 * math.sin(t * 17.3)
        g = cairo.RadialGradient(X, Y, 0, X, Y, 900 * S)
        g.add_color_stop_rgba(0, 1, 0.7, 0.35, 0.22 * f); g.add_color_stop_rgba(1, 1, 0.6, 0.3, 0)
        c.set_source(g); c.arc(X, Y, 900 * S, 0, 2 * math.pi); c.fill()
        draw_flame(c, X, Y, 1.5 * S, t, 1.0, 1)

class KaabaNight(Scene):
    """s05 : la Kaaba au loin sous un immense ciel étoilé (lumière d'étoiles, aucune lumière surnaturelle)."""
    bg = (8, 10, 26)
    def build(self):
        sky = sky_layer([(0, (6, 8, 26)), (0.4, (18, 24, 62)), (0.62, (40, 50, 96)), (1, (40, 50, 96))], seed=101)
        mw = np.clip((roll(noise("low"), 7) - 0.45) * 2.5, 0, 1) * np.clip(1 - np.abs((np.arange(CW)[None, :] - np.arange(CH)[:, None] * 0.35 - CW * 0.2) / 260), 0, 1)
        sky.rgb += (mw * 0.18)[..., None] * np.float32([0.8, 0.82, 1.0])
        self.stack.append(("s", sky.done(), 0.2))
        ground = Canvas()
        ground.wash(ridge(CH * 0.66, 70, 102), (34, 32, 54), seed=103, edge=0.1)
        r = np.random.default_rng(104)
        x = -20
        while x < CW:
            w = r.uniform(60, 120); h = r.uniform(50, 110)
            if abs(x + w / 2 - CW / 2) > 210:
                house_block(ground, x, CH * 0.72, w, h, (58, 54, 80), int(x) + 7, lit=bool(r.uniform() < 0.18) if r.uniform() < 0.5 else False)
            x += w + 4
        court = mask_of(lambda c: poly(c, [(0, CH), (0, CH * 0.72), (CW, CH * 0.72), (CW, CH)]) or c.fill())
        ground.wash(court, (54, 56, 86), seed=105, edge=0.05, grad=lingrad(CH, CW, 0, CH * 0.72, 0, CH, 1.1, 0.45))
        kx, ky, k = CW / 2, CH * 0.73, 90
        ground.wash(mask_of(lambda c: (c.rectangle(kx - k, ky - k * 1.25, k * 1.4, k * 1.25), c.fill())), (24, 22, 30), seed=106, edge=0.1)
        ground.wash(mask_of(lambda c: poly(c, [(kx + k * 0.4, ky), (kx + k * 0.4, ky - k * 1.25), (kx + k * 0.75, ky - k * 1.36), (kx + k * 0.75, ky - k * 0.1)]) or c.fill()), (16, 14, 22), seed=107, edge=0.1)
        ground.wash(mask_of(lambda c: (c.rectangle(kx - k, ky - k * 0.95, k * 1.4, 10), c.fill())), (150, 120, 70), seed=108, edge=0, alpha=0.7)
        ground.glow(kx, ky - k, 300, (170, 180, 230), 0.08)
        self.stack.append(("s", ground.done(), 0.7))
        self.stars = stars_list(160, 0, 0, CW, CH * 0.62, 109)
        self.stack.insert(1, ("d", lambda c, t, T: draw_stars(c, self.stars, t, T), 0.2))

class SkyCalligraphy(Scene):
    """s06 : ciel de nuit profond au-dessus des montagnes (la calligraphie s'écrit par-dessus)."""
    bg = (6, 8, 24)
    def build(self):
        sky = sky_layer([(0, (5, 7, 22)), (0.5, (16, 22, 56)), (0.72, (54, 50, 90)), (0.78, (150, 100, 90)), (1, (150, 100, 90))], seed=121)
        self.stack.append(("s", sky.done(), 0.15))
        m = Canvas(); m.wash(ridge(CH * 0.76, 110, 122), (22, 20, 38), seed=123, edge=0.15)
        m.wash(ridge(CH * 0.84, 90, 124), (12, 12, 24), seed=125, edge=0.15)
        self.stack.append(("s", m.done(), 0.6))
        self.stars = stars_list(190, 0, 0, CW, CH * 0.74, 126)
        self.stack.insert(1, ("d", lambda c, t, T: draw_stars(c, self.stars, t, T), 0.15))

class TwoLamps(Scene):
    """s07 : deux lampes sur un muret ; celle de gauche faiblit et fume, celle de droite grandit."""
    bg = (10, 10, 18)
    def build(self):
        sky = sky_layer([(0, (8, 10, 26)), (0.6, (24, 28, 56)), (1, (34, 30, 48))], seed=141)
        self.stack.append(("s", sky.done(), 0.15))
        d = Canvas(); d.wash(ridge(CH * 0.55, 60, 142), (20, 20, 34), seed=143, edge=0.1)
        self.stack.append(("s", d.done(), 0.35))
        wall = Canvas()
        wm = mask_of(lambda c: poly(c, wobble([(0, CH), (0, CH * 0.66), (CW, CH * 0.64), (CW, CH)], 3, 144)) or c.fill())
        wall.wash(wm, (104, 88, 80), seed=145, edge=0.3, grad=lingrad(CH, CW, 0, CH * 0.64, 0, CH, 1.1, 0.6))
        stones = mask_of(lambda c: [(c.set_line_width(4), c.move_to(0, CH * (0.72 + i * 0.07)), c.line_to(CW, CH * (0.70 + i * 0.07)), c.stroke()) for i in range(5)]
                         + [(c.set_line_width(4), c.move_to(CW * ((j * 0.17 + i * 0.08) % 1), CH * (0.66 + i * 0.07)), c.line_to(CW * ((j * 0.17 + i * 0.08) % 1), CH * (0.72 + i * 0.07)), c.stroke()) for i in range(5) for j in range(6)])
        wall.wash(stones * wm, (60, 50, 48), seed=146, edge=0, alpha=0.6)
        self.L, self.R = (CW * 0.25, CH * 0.656), (CW * 0.63, CH * 0.646)
        for (x, y) in (self.L, self.R):
            lm = mask_of(lambda c: lamp_path(c, x, y, 2.8))
            wall.wash(lm, (200, 150, 72), seed=147, edge=0.4, grad=lingrad(CH, CW, x - 80, y - 60, x + 80, y + 20, 1.3, 0.7))
        self.stack.append(("s", wall.done(), 1.0))
        self.stack.append(("d", self.dyn, 1.0))

    def dyn(self, c, t, T):
        kL = 1 - 0.92 * P(t, self.dur, 0.15, 0.75)
        kR = 0.75 + 0.45 * P(t, self.dur, 0.2, 0.8)
        for (x, y), k, sd in ((self.L, kL, 3), (self.R, kR, 5)):
            X, Y, S = T(x + 2.8 * 58, y - 2.8 * 22)
            draw_flame(c, X, Y, 2.8 * S * (0.8 + 0.3 * k), t, k, sd)
        X, Y, S = T(self.L[0] + 2.8 * 58, self.L[1] - 2.8 * 30)
        draw_smoke(c, X, Y, 1.6 * S, t, P(t, self.dur, 0.3, 0.8))

class DoorDawn(Scene):
    """s08 : une lourde porte en bois s'ouvre sur la lumière dorée de l'aube."""
    bg = (14, 10, 10)
    def build(self):
        self.x0, self.x1, self.y0, self.y1 = CW * 0.3, CW * 0.7, CH * 0.28, CH * 0.78
        light = Canvas(); light.fill((255, 214, 140), var=0.05, edge=0, seed=161)
        light.glow(CW / 2, CH * 0.5, 500, (255, 250, 220), 0.6)
        self.stack.append(("s", light.done(), 0.4))
        wall = Canvas()
        hole = mask_of(lambda c: (c.move_to(self.x0, self.y1), c.line_to(self.x0, self.y0 + 80), c.curve_to(self.x0, self.y0 - 40, self.x1, self.y0 - 40, self.x1, self.y0 + 80),
                                  c.line_to(self.x1, self.y1), c.close_path(), c.fill()))
        wall.fill((84, 62, 50), var=0.12, gran=0.08, edge=0, seed=162)
        wall.a = 1 - hole; wall.rgb *= wall.a[..., None]
        fl = mask_of(lambda c: (c.rectangle(0, self.y1, CW, CH), c.fill())) * (1 - hole)
        wall.wash(fl, (60, 44, 36), seed=163, edge=0)
        self.stack.append(("s", wall.done(), 1.0))
        self.stack.append(("d", self.dyn, 1.0))

    def dyn(self, c, t, T):
        op = P(t, self.dur, 0.05, 0.6)
        x0, y0, s0 = T(self.x0, self.y0); x1, y1, _ = T(self.x1, self.y1)
        # rayons qui s'étirent au sol quand la porte s'ouvre
        g = cairo.LinearGradient(0, y1, 0, y1 + 700 * s0)
        g.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.55 * op); g.add_color_stop_rgba(1, 1, 0.8, 0.5, 0)
        c.set_source(g); poly(c, [(x0, y1), (x1, y1), (x1 + (x1 - x0) * 0.9 * op, y1 + 900 * s0), (x0 - (x1 - x0) * 0.9 * op, y1 + 900 * s0)]); c.fill()
        # battant de porte (pivote vers la droite : se rétrécit en perspective)
        w = (x1 - x0) * (1 - 0.88 * op)
        skew = 60 * s0 * op
        pts = [(x1 - w, y0 + 60 * s0 + skew), (x1, y0 + 60 * s0), (x1, y1), (x1 - w, y1 + skew * 0.3)]
        c.set_source_rgba(0.34, 0.22, 0.14, 1); poly(c, pts); c.fill()
        c.set_source_rgba(0.24, 0.15, 0.1, 1); c.set_line_width(3 * s0)
        for k in range(1, 5):
            xx = x1 - w + w * k / 5
            c.move_to(xx, y0 + 60 * s0 + skew * (1 - k / 5)); c.line_to(xx, y1 + skew * 0.3 * (1 - k / 5)); c.stroke()
        c.set_source_rgba(0.12, 0.1, 0.1, 0.9)
        for k in range(3):
            for yy in (0.35, 0.7):
                xx = x1 - w + w * (k + 0.5) / 3
                c.arc(xx, y0 + (y1 - y0) * yy, 5 * s0, 0, 2 * math.pi); c.fill()

class _LaneBase(Scene):
    """Ruelle de La Mecque en journée (plans de la foule)."""
    bg = (200, 160, 110)
    def lane(self, vy=0.5, warm=1.0):
        sky = sky_layer([(0, (150, 190, 220)), (0.4, (236, 214, 176)), (1, (236, 214, 176))], seed=181)
        self.stack.append(("s", sky.done(), 0.15))
        cv = Canvas()
        ground = mask_of(lambda c: (c.rectangle(0, CH * vy, CW, CH), c.fill()))
        cv.wash(ground, (214, 170, 116), seed=182, edge=0, grad=lingrad(CH, CW, 0, CH * vy, 0, CH, 0.9, 1.08))
        r = np.random.default_rng(183)
        for side in (-1, 1):
            x = CW * 0.5 + side * 80
            for k in range(6):
                w = r.uniform(140, 220) * (1 + k * 0.25); h = r.uniform(260, 420) * (1 + k * 0.3)
                xx = x if side > 0 else x - w
                house_block(cv, xx, CH * vy + k * 40, w, h, [v * r.uniform(0.9, 1.05) for v in (206, 150, 98)], 190 + k + side * 10,
                            lit=None, door=True, light_side=-side)
                x += side * (w + 10)
        return cv

class CrowdHigh(_LaneBase):
    """s09 : vue plongeante depuis un toit : une foule de silhouettes s'agite devant une maison."""
    def build(self):
        cv = self.lane(vy=0.42)
        self.stack.append(("s", cv.done(), 0.8))
        r = np.random.default_rng(201)
        self.people = [(r.uniform(CW * 0.22, CW * 0.78), r.uniform(CH * 0.58, CH * 0.88), r.uniform(0, 6.28), r.uniform(0.7, 1.3)) for _ in range(46)]
        self.people.sort(key=lambda p: p[1])
        self.stack.append(("d", self.dyn, 0.8))

    def dyn(self, c, t, T):
        for (x, y, ph, sp) in self.people:
            X, Y, S = T(x + math.sin(t * 1.3 * sp + ph) * 6, y)
            hgt = (60 + (y - CH * 0.58) / CH * 160) * S
            arm = max(0.0, math.sin(t * 2.2 * sp + ph)) ** 3
            c.set_source_rgba(0, 0, 0, 0.18)
            c.save(); c.translate(X + hgt * 0.15, Y); c.scale(1, 0.25); c.arc(0, 0, hgt * 0.3, 0, 2 * math.pi); c.restore(); c.fill()
            tone = 0.16 + 0.1 * ((ph * 7) % 1)
            c.set_source_rgba(tone * 1.1, tone * 0.85, tone * 0.7, 1)
            figure_path(c, X, Y - abs(math.sin(t * 3 * sp + ph)) * 3 * S, hgt, arm=arm, lean=math.sin(t * sp + ph) * 0.05)

class RooftopPOV(CrowdHigh):
    """s10 : point de vue d'un enfant derrière le parapet du toit (l'enfant n'est jamais montré)."""
    def build(self):
        super().build()
        fg = Canvas()
        par = mask_of(lambda c: poly(c, wobble([(0, CH), (0, CH * 0.78), (CW, CH * 0.76), (CW, CH)], 4, 211)) or c.fill())
        fg.wash(par, (178, 124, 80), seed=212, edge=0.4, grad=lingrad(CH, CW, 0, CH * 0.76, 0, CH, 1.1, 0.7))
        roof = mask_of(lambda c: (c.rectangle(0, CH * 0.86, CW, CH), c.fill()))
        fg.wash(roof, (150, 104, 68), seed=213, edge=0.1)
        jug = mask_of(lambda c: (c.save(), c.translate(CW * 0.78, CH * 0.8), c.move_to(-50, 0), c.curve_to(-90, -90, -40, -150, -22, -170), c.line_to(22, -170),
                                 c.curve_to(40, -150, 90, -90, 50, 0), c.close_path(), c.restore(), c.fill()))
        fg.wash(jug, (170, 96, 60), seed=214, edge=0.45, grad=lingrad(CH, CW, CW * 0.72, 0, CW * 0.84, 0, 1.2, 0.7))
        top = mask_of(lambda c: (c.move_to(CW * 0.2, CH * 0.8), c.line_to(CW * 0.26, CH * 0.73), c.line_to(CW * 0.32, CH * 0.8), c.line_to(CW * 0.26, CH * 0.815), c.close_path(), c.fill()))
        fg.wash(top, (130, 80, 50), seed=215, edge=0.4)
        self.stack.append(("s", fg.done(), 1.6))

class NotableBack(_LaneBase):
    """s11 : al-'As ibn Wa'il, de dos (jamais de visage), manteau de brocart, lève le bras ; la foule face à lui."""
    def build(self):
        cv = self.lane(vy=0.5)
        self.stack.append(("s", cv.done(), 0.7))
        r = np.random.default_rng(221)
        self.people = [(r.uniform(CW * 0.15, CW * 0.85), r.uniform(CH * 0.56, CH * 0.66), r.uniform(0, 6.28), r.uniform(0.7, 1.3)) for _ in range(30)]
        self.people.sort(key=lambda p: p[1])
        self.stack.append(("d", self.dyn_crowd, 0.7))
        self.stack.append(("d", self.dyn_man, 1.25))

    def dyn_crowd(self, c, t, T):
        calm = P(t, self.dur, 0.7, 0.95)
        for (x, y, ph, sp) in self.people:
            X, Y, S = T(x, y)
            hgt = (70 + (y - CH * 0.56) / CH * 300) * S
            arm = (1 - calm) * max(0.0, math.sin(t * 2.0 * sp + ph)) ** 3
            c.set_source_rgba(0.2, 0.15, 0.13, 1)
            figure_path(c, X, Y - abs(math.sin(t * 3 * sp + ph)) * 2 * S * (1 - calm), hgt, arm=arm)

    def dyn_man(self, c, t, T):
        X, Y, S = T(CW * 0.40, CH * 1.0)
        hgt = 1120 * S
        arm = P(t, self.dur, 0.55, 0.7)
        s = hgt / 100
        c.save(); c.translate(X, Y); c.scale(s, s)
        # manteau long (qabā') ouvert devant, sombre : épaules à -80, tête à -100 (proportions réelles)
        c.set_source_rgba(0.24, 0.10, 0.12, 1)
        c.move_to(-19, -82); c.curve_to(-23, -50, -26, -20, -28, 0); c.line_to(28, 0); c.curve_to(26, -20, 23, -50, 19, -82)
        c.curve_to(12, -86, -12, -86, -19, -82); c.close_path(); c.fill()
        # bras levé (manche large)
        c.save(); c.translate(16, -79); c.rotate(-math.pi * (0.12 + 0.66 * arm))
        c.move_to(-4.5, 0); c.line_to(4.5, 0); c.line_to(6, 34); c.line_to(-6, 34); c.close_path(); c.fill(); c.restore()
        # voile clair sur la tête, qui tombe sur les épaules (vu de dos : aucun visage)
        c.set_source_rgba(0.84, 0.78, 0.68, 1)
        c.move_to(-15, -80); c.curve_to(-12, -86, -9, -90, -8.5, -95); c.curve_to(-8, -103, 8, -103, 8.5, -95)
        c.curve_to(9, -90, 12, -86, 15, -80); c.curve_to(8, -78, -8, -78, -15, -80); c.close_path(); c.fill()
        c.set_source_rgba(0.14, 0.1, 0.1, 1); c.set_line_width(1.3)
        c.move_to(-8.2, -97); c.curve_to(-3, -98.5, 3, -98.5, 8.2, -97); c.stroke()
        # motifs tissés du brocart (losanges dorés)
        c.set_source_rgba(0.88, 0.68, 0.32, 0.6); c.set_line_width(0.5)
        for yy in range(-70, -2, 6):
            half = 16 + (yy + 80) / 80 * 11
            for xx in np.arange(-half + 3, half - 2, 5):
                c.move_to(xx, yy); c.line_to(xx + 1.6, yy - 2.2); c.line_to(xx + 3.2, yy); c.line_to(xx + 1.6, yy + 2.2); c.close_path(); c.stroke()
        c.set_source_rgba(0.88, 0.68, 0.32, 0.8); c.set_line_width(1.0)
        c.move_to(0, -76); c.line_to(0, 0); c.stroke()
        c.restore()

class LaneEmpty(_LaneBase):
    """s12 : la foule s'éloigne, la poussière retombe, des traces de pas devant la porte."""
    def build(self):
        cv = self.lane(vy=0.5)
        fp = mask_of(lambda c: [(c.save(), c.translate(CW * (0.4 + 0.05 * math.sin(i)), CH * (0.95 - i * 0.03)), c.scale(1, 0.5), c.arc(0, 0, 14 - i * 0.6, 0, 6.3), c.restore(), c.fill()) for i in range(12)])
        cv.wash(fp, (170, 128, 84), seed=231, edge=0.2, alpha=0.8)
        self.stack.append(("s", cv.done(), 0.75))
        r = np.random.default_rng(232)
        self.people = [(r.uniform(CW * 0.3, CW * 0.7), r.uniform(CH * 0.6, CH * 0.8), r.uniform(0, 6.28), r.uniform(0.7, 1.2)) for _ in range(14)]
        self.stack.append(("d", self.dyn, 0.75))

    def dyn(self, c, t, T):
        p = t / self.dur
        for (x, y, ph, sp) in self.people:
            yy = y - (y - CH * 0.51) * min(1, p * sp * 1.1)
            X, Y, S = T(x + (x - CW / 2) * -0.4 * p, yy)
            hgt = (50 + (yy - CH * 0.5) / CH * 500) * S
            if hgt < 8: continue
            c.set_source_rgba(0.22, 0.16, 0.13, max(0.0, 1 - p * 0.7))
            figure_path(c, X, Y - abs(math.sin(t * 5 * sp + ph)) * 3 * S, hgt)

class ParchmentDesk(Scene):
    """s13 : parchemin sur un bureau, calame, encrier, lampe ; la parole d'Ibn Mas'ud s'écrit à l'encre."""
    bg = (40, 26, 18)
    text = None
    def build(self):
        desk = Canvas(); desk.fill((96, 60, 36), var=0.1, edge=0, seed=241)
        grain = mask_of(lambda c: [(c.set_line_width(2), c.move_to(0, y), c.curve_to(CW * 0.3, y + 20, CW * 0.7, y - 20, CW, y + 6), c.stroke()) for y in range(0, CH, 38)])
        desk.wash(grain, (70, 42, 24), seed=242, edge=0, alpha=0.5)
        self.px0, self.py0, self.px1, self.py1 = CW * 0.13, CH * 0.24, CW * 0.87, CH * 0.62
        pm = mask_of(lambda c: poly(c, wobble([(self.px0, self.py0), (self.px1, self.py0), (self.px1, self.py1), (self.px0, self.py1)], 3, 243)) or c.fill())
        desk.wash(pm, (236, 214, 170), seed=244, edge=0.45, var=0.1, gran=0.08)
        for yy in (self.py0, self.py1):
            desk.wash(mask_of(lambda c: (c.rectangle(self.px0 - 30, yy - 18, self.px1 - self.px0 + 60, 36), c.fill())), (120, 80, 44), seed=245, edge=0.4)
        pen = mask_of(lambda c: (c.set_line_width(14), c.move_to(CW * 0.6, CH * 0.8), c.line_to(CW * 0.9, CH * 0.68), c.stroke()))
        desk.wash(pen, (180, 140, 80), seed=246, edge=0.4)
        ink = mask_of(lambda c: (c.arc(CW * 0.3, CH * 0.75, 70, 0, 6.3), c.fill()))
        desk.wash(ink, (30, 28, 36), seed=247, edge=0.3)
        self.lamp = (CW * 0.18 + 1.3 * 58, CH * 0.9 - 1.3 * 20)
        desk.wash(mask_of(lambda c: lamp_path(c, CW * 0.18, CH * 0.9, 1.3)), (200, 150, 72), seed=248, edge=0.4)
        desk.shade(lingrad(CH, CW, self.lamp[0], self.lamp[1], CW, 0, 1.15, 0.6))
        self.stack.append(("s", desk.done(), 1.0))
        self.stack.append(("d", self.dyn, 1.0))

    def dyn(self, c, t, T):
        X, Y, S = T(*self.lamp)
        g = cairo.RadialGradient(X, Y, 0, X, Y, 800 * S)
        f = 0.85 + 0.1 * math.sin(t * 7.1) + 0.05 * math.sin(t * 16.1)
        g.add_color_stop_rgba(0, 1, 0.72, 0.38, 0.18 * f); g.add_color_stop_rgba(1, 1, 0.6, 0.3, 0)
        c.set_source(g); c.arc(X, Y, 800 * S, 0, 2 * math.pi); c.fill()
        draw_flame(c, X, Y, 1.3 * S, t, 1.0, 7)

class DawnSplit(Scene):
    """s14 : l'aube sépare la nuit et le jour au-dessus des dunes (al-Faruq : celui qui sépare)."""
    bg = (20, 20, 40)
    def build(self):
        night = sky_layer([(0, (8, 10, 30)), (0.5, (24, 30, 70)), (1, (40, 44, 80))], seed=261)
        day = sky_layer([(0, (120, 150, 200)), (0.4, (250, 200, 130)), (0.55, (255, 226, 160)), (1, (255, 226, 160))], seed=262)
        self.night, self.day = night.done(), day.done()
        dunes = Canvas()
        for i, (y, amp, col) in enumerate([(0.58, 70, (196, 140, 90)), (0.68, 110, (176, 118, 74)), (0.8, 90, (150, 96, 60))]):
            dunes.wash(ridge(CH * y, amp, 263 + i, rough=0.2), col, seed=264 + i, edge=0.15, grad=lingrad(CH, CW, 0, CH * y - amp, CW, CH * y, 1.15, 0.8))
        self.dunes = dunes.done()
        self.stars = stars_list(120, 0, 0, CW, CH * 0.55, 267)
        self.stack = [("d", self.dyn_sky, 0.15), ("s", self.dunes, 0.8), ("d", self.dyn_line, 0.8)]

    def edge_x(self, t):
        return CW * (0.15 + 0.55 * P(t, self.dur, 0.05, 0.9))

    def dyn_sky(self, c, t, T):
        ex = self.edge_x(t)
        X0, _, S = T(0, 0)
        Xe, _, _ = T(ex, 0)
        for img, side in ((self.night, 0), (self.day, 1)):
            src = cairo.ImageSurface.create_for_data(bytearray(img[..., [2, 1, 0, 3]].tobytes()), cairo.FORMAT_ARGB32, CW, CH)
            c.save()
            if side == 0: c.rectangle(0, 0, Xe, H)
            else: c.rectangle(Xe, 0, W - Xe, H)
            c.clip()
            _, Y0, _ = T(0, 0)
            c.translate(X0, Y0); c.scale(S, S); c.set_source_surface(src, 0, 0); c.paint(); c.restore()
        c.save(); c.rectangle(0, 0, Xe, H); c.clip(); draw_stars(c, self.stars, t, T); c.restore()
        g = cairo.LinearGradient(Xe - 120, 0, Xe + 120, 0)
        g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0); g.add_color_stop_rgba(0.5, 1, 0.95, 0.75, 0.55); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
        c.set_source(g); c.rectangle(Xe - 120, 0, 240, H); c.fill()

    def dyn_line(self, c, t, T):
        ex = self.edge_x(t)
        Xe, _, S = T(ex, 0)
        c.set_source_rgba(0.05, 0.05, 0.15, 0.45); c.rectangle(0, 0, Xe, H); c.fill()
        g = cairo.LinearGradient(Xe - 60, 0, Xe + 60, 0)
        g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0); g.add_color_stop_rgba(0.5, 1, 0.9, 0.6, 0.35); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        c.set_source(g); c.rectangle(Xe - 60, 0, 120, H); c.fill()

class LampsRow(Scene):
    """s15 : une lampe allume, une à une, toute une rangée de lampes sur un long muret."""
    bg = (8, 8, 18)
    def build(self):
        sky = sky_layer([(0, (6, 8, 24)), (0.6, (20, 24, 52)), (1, (30, 28, 46))], seed=281)
        self.stack.append(("s", sky.done(), 0.15))
        wall = Canvas()
        vp = (CW * 0.95, CH * 0.5)
        wm = mask_of(lambda c: poly(c, [(0, CH * 0.62), vp, (vp[0], vp[1] + 30), (0, CH * 0.95)]) or c.fill())
        wall.wash(wm, (96, 82, 76), seed=282, edge=0.3, grad=lingrad(CH, CW, 0, 0, CW, 0, 1.0, 0.6))
        top = mask_of(lambda c: poly(c, [(0, CH * 0.62), vp, (vp[0], vp[1] + 6), (0, CH * 0.645)]) or c.fill())
        wall.wash(top, (130, 112, 100), seed=283, edge=0)
        self.lamps = []
        for i in range(8):
            u = 1 - (0.78 ** i)
            x = CW * 0.1 + (vp[0] - CW * 0.1) * u
            y = CH * 0.625 + (vp[1] - CH * 0.625) * u
            s = 1.9 * (1 - u * 0.92)
            wall.wash(mask_of(lambda c: lamp_path(c, x, y, s)), (196, 148, 72), seed=284 + i, edge=0.4)
            self.lamps.append((x + 58 * s, y - 22 * s, s))
        self.stack.append(("s", wall.done(), 1.0))
        self.stars = stars_list(110, 0, 0, CW, CH * 0.5, 290)
        self.stack.insert(1, ("d", lambda c, t, T: draw_stars(c, self.stars, t, T, 0.8), 0.15))
        self.stack.append(("d", self.dyn, 1.0))

    def dyn(self, c, t, T):
        n = len(self.lamps)
        for i, (x, y, s) in enumerate(self.lamps):
            on = 1.0 if i == 0 else P(t, self.dur, 0.08 + i * 0.09, 0.14 + i * 0.09)
            X, Y, S = T(x, y)
            draw_flame(c, X, Y, s * S, t, on, i)
            if 0 < on < 1 and i:       # étincelle qui voyage de la lampe précédente
                px, py, ps = self.lamps[i - 1]
                X0, Y0, _ = T(px, py)
                c.set_source_rgba(1, 0.85, 0.5, 0.9); c.arc(X0 + (X - X0) * on, Y0 + (Y - Y0) * on - 20 * S * math.sin(on * math.pi), 5 * S, 0, 6.3); c.fill()

class ForkPaths(Scene):
    """s16 : un sentier de sable se sépare en deux ; l'un sous la lune, l'autre vers l'obscurité."""
    bg = (8, 10, 24)
    def build(self):
        sky = sky_layer([(0, (6, 8, 24)), (0.45, (20, 26, 60)), (0.6, (36, 40, 76)), (1, (36, 40, 76))], seed=301)
        self.stack.append(("s", sky.done(), 0.15))
        g = Canvas()
        g.wash(ridge(CH * 0.6, 60, 302, rough=0.2), (70, 62, 84), seed=303, edge=0.1, grad=lingrad(CH, CW, 0, CH * 0.6, 0, CH, 1.0, 0.7))
        left = mask_of(lambda c: (c.move_to(CW * 0.42, CH), c.curve_to(CW * 0.45, CH * 0.8, CW * 0.48, CH * 0.75, CW * 0.47, CH * 0.72),
                                  c.curve_to(CW * 0.42, CH * 0.66, CW * 0.3, CH * 0.63, CW * 0.2, CH * 0.61), c.line_to(CW * 0.23, CH * 0.605),
                                  c.curve_to(CW * 0.36, CH * 0.63, CW * 0.5, CH * 0.66, CW * 0.53, CH * 0.71), c.curve_to(CW * 0.56, CH * 0.75, CW * 0.6, CH * 0.85, CW * 0.62, CH), c.close_path(), c.fill()))
        right = mask_of(lambda c: (c.move_to(CW * 0.5, CH * 0.71), c.curve_to(CW * 0.6, CH * 0.66, CW * 0.7, CH * 0.63, CW * 0.8, CH * 0.6), c.line_to(CW * 0.83, CH * 0.605),
                                   c.curve_to(CW * 0.72, CH * 0.64, CW * 0.62, CH * 0.68, CW * 0.55, CH * 0.73), c.close_path(), c.fill()))
        g.wash(left, (196, 186, 190), seed=304, edge=0.2, alpha=0.75)
        g.wash(right, (110, 100, 116), seed=305, edge=0.2, alpha=0.6)
        g.shade(lingrad(CH, CW, CW * 0.2, 0, CW * 0.9, 0, 1.05, 0.6))
        self.stack.append(("s", g.done(), 0.9))
        self.stars = stars_list(120, 0, 0, CW, CH * 0.55, 306)
        self.stack.insert(1, ("d", self.dyn_sky, 0.15))
        self.stack.append(("d", self.dyn, 0.9))

    def dyn_sky(self, c, t, T):
        draw_stars(c, self.stars, t, T)
        X, Y, S = T(CW * 0.72, CH * 0.14)
        g = cairo.RadialGradient(X, Y, 0, X, Y, 180 * S)
        g.add_color_stop_rgba(0, 0.9, 0.92, 1, 0.25); g.add_color_stop_rgba(1, 0.9, 0.92, 1, 0)
        c.set_source(g); c.arc(X, Y, 180 * S, 0, 6.3); c.fill()
        c.save(); c.arc(X, Y, 46 * S, 0, 6.3); c.clip()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.arc(X, Y, 46 * S, 0, 6.3); c.new_sub_path(); c.arc(X + 22 * S, Y - 12 * S, 42 * S, 0, 6.3)
        c.set_source_rgba(1, 0.97, 0.86, 1); c.fill(); c.restore()

    def dyn(self, c, t, T):
        for i in range(30):
            p = (t * 0.25 + i / 30) % 1
            X, Y, S = T(CW * (p * 1.2 - 0.1), CH * (0.66 + 0.3 * ((i * 0.37) % 1)) - math.sin(p * 9 + i) * 10)
            c.set_source_rgba(0.85, 0.8, 0.75, 0.25 * math.sin(p * math.pi)); c.arc(X, Y, 2.5 * S, 0, 6.3); c.fill()

SCENES = {"mecca_aerial": MeccaAerial, "ridge_title": RidgeTitle, "night_lane": NightLane, "rope_room": RopeRoom,
          "kaaba_night": KaabaNight, "sky_calligraphy": SkyCalligraphy, "two_lamps": TwoLamps, "door_dawn": DoorDawn,
          "crowd_high": CrowdHigh, "rooftop_pov": RooftopPOV, "notable_back": NotableBack, "lane_empty": LaneEmpty,
          "parchment_desk": ParchmentDesk, "dawn_split": DawnSplit, "lamps_row": LampsRow, "fork_paths": ForkPaths}

def paper(fr):
    """Grain de papier (fixe à l'écran) : donne l'aspect d'une page de livre illustré."""
    return np.clip(fr.astype(np.float32) * noise("paper"), 0, 255).astype(np.uint8)
