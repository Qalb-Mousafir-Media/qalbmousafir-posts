# Consignes communes : série « Les Compagnons » (Qalb Mousafir)

Dépôt : /home/claude/qalbmousafir-posts. Avant d'écrire, lis : docs/BRIEF.md, docs/SCHEMA.md (scènes hook/story/quote/outro, décors), episodes/comp1_umar_al_faruq.json (épisode modèle, déjà validé : copie son style), docs/RELECTURE_COMP1.md et docs/COMPAGNONS_UMAR_RECHERCHE.md (exigences de sources), docs/RELECTURE_EP18-19.md (conventions récentes).

Calendrier (un épisode par jour, 6 par calife, ordre des califes) :
- Abou Bakr : 11 → 16 décembre (slugs comp_abubakr1 … comp_abubakr6)
- 'Umar : 17 → 22 décembre (comp_umar1, puis l'épisode EXISTANT comp1_umar_al_faruq = 'Umar épisode 2 — NE PAS le réécrire —, puis comp_umar3 … comp_umar6). L'outro existant de l'épisode 2 annonce « Le chemin que le Shaytan évite » (فَجًّا غَيْرَ فَجِّكَ, al-Bukhari 3683) : comp_umar3 DOIT être cet épisode.
- 'Uthman : 23 → 28 décembre (comp_uthman1 … comp_uthman6)
- 'Ali : 29 décembre → 3 janvier (comp_ali1 … comp_ali6)
Chaîne des outros : Abou Bakr 6 → 'Umar 1 ; 'Umar 1 → 'Umar 2 (« 'Umar al-Faruq ») ; 'Umar 6 → 'Uthman 1 ; 'Uthman 6 → 'Ali 1 ; 'Ali 6 → fin de série (remercier, « une nouvelle série arrive bientôt »).

Format de chaque épisode : fichier episodes/<slug>.json avec {"episode": n, "slug", "series": "Les Compagnons", "title", "sources": [liste des sources avec numéros et jugements], "scenes": [...]}. Scènes : 1 hook (pill « <NOM EN MAJUSCULES> · ÉPISODE n/6 », ex. « ABOU BAKR · ÉPISODE 1/6 »), 6 à 8 scènes story (+ au plus une quote), 1 outro. Chaque scène a "narration" et "tts" identiques. Narration totale 150 à 190 mots (séparés par des espaces) ≈ 60–75 s. "caption" ≤ 90 caractères. Décors uniquement parmi : desert_nuit, desert_aube, medine_nuit, kaaba_loin, lanterne, traces_sable, parchemin, palmeraie (varier).

Règles religieuses (impératives, approche sunnite) :
- Seulement des faits bien établis : hadiths authentiques (al-Bukhari, Muslim, ou sahih/hasan avec jugement indiqué) ou faits historiques consensuels (dates, califat). Aucun récit à la chaîne faible présenté comme un fait ; si un récit célèbre est faible, ne pas le raconter, ou dire en une phrase qu'il n'a pas de chaîne sûre (comme comp1). Citer la source à l'écran (caption) et, pour les hadiths, « Rapporté par … » à l'oral.
- Vérifie chaque hadith que tu cites (WebFetch sunnah.com ou beta.sunnah.com ; sinon autres sites sérieux : hadeethenc.com, dorar.net, islamqa) et note dans "sources" ce que tu as réellement lu. Ne présente jamais comme vérifié ce que tu n'as pas lu.
- Formules : à l'oral « paix et salut sur lui » après chaque mention du Prophète ; « qu'Allah l'agrée » (ou « l'agrée » / « les agrée ») à la première mention de chaque Compagnon dans l'épisode, et pour le Compagnon principal au moins une fois dans le hook ; « paix sur lui » pour les prophètes et Jibril ; « Allah, exalté soit-Il » une fois par épisode au plus. À l'écran : ﷺ après le Prophète (jamais dans "subtitle", "caption" courte de recap, jamais collé à une ponctuation) ; رَضِيَ اللهُ عَنْهُ possible dans l'arabe du hook.
- Jamais de ﷺ dans narration/tts. Le Coran n'est jamais lu par la voix : un verset peut être affiché (quote, arabe exact + traduction lue en français).
- Aucune représentation de personne : les décors sont des paysages ; ne décris aucun visuel de personnage.
- Sujets délicats ('Uthman : la fitna et son assassinat ; 'Ali : le Chameau, Siffin, son assassinat) : approche sunnite classique, une ou deux phrases sobres, sans accuser aucun Compagnon, sans détails polémiques ; mettre l'accent sur leurs qualités. Les Compagnons sont tous respectés (« ijtihad », réconciliation recherchée).
- Ton : narratif, sobre, accessible à des débutants francophones ; une phrase finale qui touche le spectateur (leçon pour sa vie), comme comp1.

Ne fais aucun commit git. NE modifie PAS tools/azure/make_textes.py ni aucun fichier hors de tes propres JSON et de ton fichier de recherche. Écris un fichier de recherche docs/COMPAGNONS_<NOM>_RECHERCHE.md (sources lues, URL, jugements, récits écartés et pourquoi). Vérifie tes JSON avec un petit script Python (json valide, tts == narration, caption ≤ 90, text ≤ 110, mots ≤ 190, pas de ﷺ dans narration, décors valides).

Dans ta réponse finale (en français) : liste des épisodes (titre, idée, mots), les sources principales, les récits écartés, la liste des mots arabes de la narration à baliser pour la voix Azure (forme latine exacte telle qu'écrite dans la narration → arabe vocalisé), et les points à faire trancher par Karim.
