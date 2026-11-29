# Relecture religieuse — « Les Compagnons », série 'Umar ibn al-Khattab (épisodes 1, 3, 4, 5, 6)

Relecteur indépendant (sunnite, toutes écoles), 28/11/2026. Je n'ai pas écrit ces scripts.
Fichiers relus : `episodes/comp_umar1.json`, `comp_umar3.json`, `comp_umar4.json`, `comp_umar5.json`, `comp_umar6.json`.
Épisode 2 (`comp1_umar_al_faruq.json`) : lu pour éviter les répétitions. Il n'a **pas** été modifié.
Copies d'origine : `episodes/comp_umar1.orig.json`, `comp_umar4.orig.json`, `comp_umar5.orig.json`, `comp_umar6.orig.json`. `comp_umar3.json` n'a pas été modifié, donc il n'a pas de copie.
Aucun autre fichier n'a été modifié (ni `make_textes.py`, ni les fichiers de recherche). Aucun commit.

## Verdict

| Ép. | Titre | Verdict | Mots (avant → après) |
|---|---|---|---|
| 1 | 'Umar ibn al-Khattab avant l'islam | **Publiable après 2 corrections** (appliquées) | 189 → 190 |
| 3 | Le chemin que le Shaytan évite | **Publiable tel quel** | 190 |
| 4 | Le calife au vêtement rapiécé | **Publiable après 2 corrections** (appliquées) | 186 → 185 |
| 5 | Jérusalem et l'honneur de l'islam | **Publiable après 3 corrections** (appliquées) | 186 → 182 |
| 6 | Sa mort : l'invocation exaucée | **Publiable après 2 corrections** (appliquées) | 190 → 189 |

Aucune erreur de fond grave n'a été trouvée. Je n'ai trouvé aucune citation inventée ni aucune attribution faible au Prophète ﷺ. Aucun récit sans chaîne sûre n'est présenté comme un fait. Les corrections portent sur deux choses : l'ordre ou la précision de certains faits (ép. 4, 5, 6), et deux affirmations qui allaient au-delà des sources (ép. 1).

Contrôles techniques après correction (script `check.py`, dans le scratchpad du relecteur) :
- JSON valide. `tts` = `narration` dans toutes les scènes.
- Narration : 150 à 190 mots partout. Les mots sont comptés séparés par des espaces, ponctuation isolée comprise.
- Légendes : 90 caractères au plus. Décors valides, sans deux décors identiques à la suite.
- Aucun ﷺ dans `narration`, `tts` ou `subtitle`. Aucun ﷺ collé à une ponctuation.
- Pills : « 'UMAR · ÉPISODE n/6 », de 1 à 6.
- « Allah, exalté soit-Il » : absent de tous les épisodes, ce qui est conforme (au plus une fois).
- Aucun verset n'est lu par la voix. Coran 2:125 est seulement affiché (ép. 3).

## Vérification des sources

| Ép. | Point | Texte vérifié (extrait) | Référence | Jugement | Fidélité du script | URL lue |
|---|---|---|---|---|---|---|
| 1 | Le vœu de la Jahiliyya | « كُنْتُ نَذَرْتُ فِي الْجَاهِلِيَّةِ أَنْ أَعْتَكِفَ لَيْلَةً فِي الْمَسْجِدِ الْحَرَامِ » ; « Fulfill your vow » | al-Bukhari 2032 | Sahih (al-Bukhari) | Fidèle | https://sunnah.com/bukhari:2032 |
| 1 | Le veau, le cri, « هَذَا نَبِيٌّ » | « لم أسمع صارخا قط أشد صوتا منه » ; « يا جليح، أمر نجيح » ; 1er cri « يَقُولُ لَا إِلَهَ إِلَّا أَنْتَ » (« إلا الله » chez al-Kushmihani, Fath al-Bari) ; 2e cri « لَا إِلَهَ إِلَّا اللهُ » ; « فَوَثَبَ الْقَوْمُ » ; « لَا أَبْرَحُ » ; « هَذَا نَبِيٌّ » | al-Bukhari 3866 (chaîne : Yahya ibn Sulayman → Ibn Wahb → 'Umar ibn Muhammad → Salim → Ibn 'Umar) | Sahih (al-Bukhari) | Fidèle. C'est bien 'Umar qui a entendu le cri : il le raconte lui-même (« بينما أنا عند آلهتهم »). L'arabe affiché reprend le premier cri | https://sunnah.com/bukhari:3866 ; https://hadithunlocked.com/bukhari:3866 |
| 1 | Lignée (Ka'b ibn Lu'ayy), Banu 'Adi | — | Généalogie consensuelle ; al-Bukhari 3700 (« Banu 'Adi ») | Consensuel ; sahih | Fidèle | https://en.tohed.com/hadith/bukhari/3700/ (Banu 'Adi). L'article de Dar al-Ifta n'a pas été relu, mais la généalogie est classique |
| 3 | Les femmes de Quraych, le Shaytan | Elles parlaient au Prophète ﷺ et lui demandaient davantage, d'une voix plus haute que la sienne ; 'Umar demande à entrer ; elles se hâtent de se couvrir ; « يَضْحَكُ » ; « Vous me craignez, et pas le Messager d'Allah ? » ; « plus dur et plus sévère » ; serment ; « مَا لَقِيَكَ الشَّيْطَانُ سَالِكًا فَجًّا قَطُّ إِلَّا سَلَكَ فَجًّا غَيْرَ فَجِّكَ » | al-Bukhari 3683 ; Muslim 2396 | Sahih, muttafaq 'alayh | Fidèle, dans l'ordre du texte. « a juré » est justifié par « وَالَّذِي نَفْسِي بِيَدِهِ » | https://sunnah.com/bukhari:3683. Muslim 2396 n'a pas été relu par moi : il avait été vérifié le 22/11 (RELECTURE_COMP1, https://sunnah.com/muslim:2396) |
| 3 | « J'ai été en accord avec mon Seigneur en trois choses » | 1) le Maqam Ibrahim, puis la révélation de 2:125 ; 2) le voile des épouses ; 3) l'avertissement aux épouses (66:5) | al-Bukhari 402 (Anas, de 'Umar) | Sahih | Fidèle. C'est **'Umar** qui s'est trouvé en accord avec son Seigneur, ce qui est le bon sens. L'avis de 'Umar précède la révélation (« puis le verset est descendu ») | https://sunnah.com/bukhari:402 (traduction anglaise ; l'arabe « وَافَقْتُ رَبِّي فِي ثَلَاثٍ » avait été lu par l'auteur sur hadithunlocked) |
| 3 | Coran 2:125 | « وَاتَّخِذُوا مِن مَّقَامِ إِبْرَاهِيمَ مُصَلًّى » | Coran 2:125 | — | Le verset est affiché avec sa référence, mais n'est jamais lu. La voix dit seulement le souhait de 'Umar (« qu'on prie près de la station d'Ibrahim »), et non le verset : c'est acceptable. Traduction affichée fidèle | (texte du Mushaf, conforme) |
| 4 | Trois pièces entre les épaules | « رَأَيْتُ عُمَرَ بْنَ الْخَطَّابِ وَهُوَ يَوْمَئِذٍ أَمِيرُ الْمَدِينَةِ » ; « رقع بين كتفيه برقائع ثلاث، لبّد بعضها فوق بعض » | Malik, al-Muwatta' 48/20 (arabe n° 1673) ; chaîne Malik → Ishaq ibn 'Abdallah ibn Abi Talha (thiqa) → Anas | hadithunlocked : « صحيح (مالك) ». La page le classe aussi « mursal » (classement automatique : Ishaq est le neveu d'Anas et a entendu de lui). Pas de jugement sur sunnah.com | Fidèle. « alors qu'il gouvernait » rend bien « أمير ». Ibn 'Abd al-Barr (al-Istidhkar) le place « فِي خِلَافَتِهِ ». La variante « وَهُوَ أَمِيرُ المُؤْمِنِينَ » se trouve chez al-Bayhaqi (Shu'ab) d'après as-Suyuti. Le hook (« il dirigeait un État immense ») est donc justifié | https://sunnah.com/malik/48/20 ; https://hadithunlocked.com/malik:48-20 ; https://hadithunlocked.com/suyuti:2-1892b |
| 4 | Hunayy et le pâturage | Ordre du texte : « اضْمُمْ جَنَاحَكَ عَنِ الْمُسْلِمِينَ » → « وَاتَّقِ دَعْوَةَ الْمَظْلُومِ فَإِنَّ دَعْوَةَ الْمَظْلُومِ مُسْتَجَابَةٌ » → laisser entrer « رَبّ الصُّرَيْمَةِ وَرَبّ الْغُنَيْمَةِ » → pas les troupeaux d'Ibn 'Awf et d'Ibn 'Affan → raison : palmiers et champs | al-Bukhari 3059 (Aslam, de 'Umar) | Sahih (al-Bukhari ; parole de 'Umar, mawquf) | Contenu fidèle. **L'ordre était inversé** dans le script (« Et il ajoute : … invocation ») : corrigé | https://hadithunlocked.com/bukhari:3059 (sunnah.com/bukhari:3059 : permission refusée) |
| 4 | Calendrier de l'Hégire | « مَا عَدُّوا إِلَّا مِنْ مَقْدَمِهِ الْمَدِينَةَ » (Sahl ibn Sa'd ; 'Umar n'est pas nommé) | al-Bukhari 3934 + historiens (an 16 à 18, sous 'Umar) | Sahih ; consensuel | Fidèle (« vers l'an seize », « les Compagnons ») | https://sunnah.com/bukhari:3934 |
| 4 | Succession en l'an 13, titre Amir al-Mu'minin | « لَا تَقُلْ أَمِيرُ الْمُؤْمِنِينَ » (3700) | Consensuel ; al-Bukhari 3700 | — | Fidèle | https://en.tohed.com/hadith/bukhari/3700/ |
| 5 | Le rêve du puits | Le Prophète ﷺ tire l'eau, puis Abu Bakr (« نَزْعًا ضَعِيفًا »), puis 'Umar (« فَاسْتَحَالَتْ غَرْبًا ») ; « حَتَّى رَوِيَ النَّاسُ وَضَرَبُوا بِعَطَنٍ » | al-Bukhari 3682 (Ibn 'Umar) | Sahih | Fidèle pour la partie sur 'Umar. Abu Bakr est omis, ce qui est un choix de récit sans erreur. L'arabe affiché a été changé pour correspondre à la légende | https://sunnah.com/bukhari:3682 |
| 5 | Expansion (Cham, Irak, Perse, Égypte) | — | Histoire consensuelle | — | Fidèle | — |
| 5 | Jérusalem | — | Historiens (Ibn Kathir, al-Bidaya) | La reddition sous 'Umar (an 15 ou 16), sa venue et l'aman sont rapportés par l'ensemble des historiens. La « condition que le calife vienne » appartient au récit de Sayf ibn 'Umar | **Corrigé** : le détail de Sayf est retiré ; seuls les faits consensuels restent, présentés « selon les historiens » | Le lien ar.wikisource cité par l'auteur n'a pas été relu par moi |
| 5 | Le gué | « خرج عمر بن الخطاب إلى الشام ومعنا أبو عبيدة » ; « فنزل عنها وخلع خفيه فوضعهما على عاتقه، وأخذ بزمام ناقته فخاض بها المخاضة » ; « يا أمير المؤمنين، أأنت تفعل هذا » ; Abu 'Ubayda n'aimerait pas que les gens du pays le voient ainsi ; « إنا كنا أذل قوم فأعزنا الله بالإسلام » (+ « فمهما نطلب العزة بغير ما أعزنا الله به أذلنا الله ») | al-Hakim, al-Mustadrak 208 (Tariq ibn Shihab) | Sahih selon les conditions d'al-Bukhari et Muslim, selon al-Hakim ; adh-Dhahabi est d'accord ; éditeurs : isnad sahih ; témoin d'al-A'mash | Fidèle. Le script dit bien « un voyage au Cham », sans le situer à Jérusalem. La parole d'Abu 'Ubayda a été rendue plus fidèle | https://en.tohed.com/hadith/mustadrak-hakim/208/ |
| 6 | L'invocation du martyre | « اللَّهُمَّ ارْزُقْنِي شَهَادَةً فِي سَبِيلِكَ، وَاجْعَلْ مَوْتِي فِي بَلَدِ رَسُولِكَ » | al-Bukhari 1890 (Zayd ibn Aslam → Aslam → 'Umar) | Sahih (al-Bukhari) | Fidèle | https://sunnah.com/bukhari:1890 |
| 6 | La mort de 'Umar | Ordre : l'impôt de l'Irak (quatre jours avant) → la prière de l'aube, le takbir, les coups de couteau (13 hommes, dont 7 meurent) → il prend la main de 'Abd ar-Rahman et le fait avancer, prière courte → l'esclave d'al-Mughira, la louange à Allah → les dettes → 'Abdallah chez 'A'isha, « لَا تَقُلْ أَمِيرُ الْمُؤْمِنِينَ », sa réponse → Hafsa, il nomme les six → sa mort, la nouvelle permission, l'enterrement → la choura | al-Bukhari 3700 ('Amr ibn Maymun) | Sahih | Fidèle, et **dans l'ordre des faits**. Le récit est sobre : ni le nom de l'agresseur, ni son suicide, ni « le chien ». Une précision a été corrigée : 'Abd ar-Rahman ne « termine » pas la prière, il la dirige | https://en.tohed.com/hadith/bukhari/3700/ (résumé complet) ; extraits arabes lus par l'auteur sur prophetmuhammad.com |

## Corrections appliquées (avant → après, pourquoi)

### Épisode 1 (`comp_umar1.json`)
1. **Scène 6, narration**
   - Avant : « Mais 'Umar devient l'un des adversaires les plus durs de l'islam. »
   - Après : « Mais 'Umar devient d'abord un adversaire de l'islam. »
   - Pourquoi : le superlatif ne figure dans aucun texte cité. L'hostilité de 'Umar est établie (al-Bukhari 3862 et 3867), pas un classement. La phrase garde le contraste qui prépare la leçon et l'épisode 2.
2. **Outro, narration**
   - Avant : « Prochain épisode : comment cet adversaire est devenu musulman. »
   - Après : « Prochain épisode : cet adversaire devient musulman, et Allah renforce l'islam par lui. »
   - Pourquoi : l'épisode 2, déjà publié, dit justement que le « comment » (les récits détaillés) n'a pas de chaîne sûre. L'ancien teaser promettait ce que l'épisode 2 refuse de raconter. La nouvelle formule reprend son sous-titre.
3. **Sources** : ajout du texte exact des deux cris (« إلا أنت » puis « إلا الله ») et de la variante d'al-Kushmihani. Ajout de la confirmation que c'est 'Umar qui a entendu le cri.
- Titre « 'Umar ibn al-Khattab avant l'islam » : gardé tel quel, comme demandé. Aucun récit sans chaîne sûre n'a été ajouté.

### Épisode 3 (`comp_umar3.json`) : aucune correction
- al-Bukhari 3683 : l'ordre et les paroles sont fidèles. al-Bukhari 402 : le sens est correct (« J'ai été en accord avec mon Seigneur »). Coran 2:125 : affiché avec sa référence, jamais lu.

### Épisode 4 (`comp_umar4.json`)
1. **Scènes 4 à 6 : ordre d'al-Bukhari 3059 rétabli**
   - Avant : 4 = les troupeaux, 5 = la raison, 6 = « Et il ajoute : « Crains l'invocation… » »
   - Après : 4 (lanterne) = « Il confie un pâturage à Hunayy et lui dit : « Crains l'invocation de celui qui subit une injustice : elle est exaucée. » » ; 5 (palmeraie) = « Il doit laisser entrer ceux qui ont peu de bêtes, mais pas les troupeaux d'Ibn 'Awf et d'Ibn 'Affan, qu'Allah les agrée. » ; 6 (désert, aube) = la raison + « Rapporté par al-Bukhari. »
   - Pourquoi : dans le texte, l'avertissement sur l'invocation de l'opprimé vient **avant** la consigne sur les troupeaux. « Et il ajoute » inversait l'ordre. Les légendes et l'arabe de chaque scène ont été déplacés avec elle.
2. **Scène 8, narration et légende**
   - Avant : « Le pouvoir l'a rendu plus attentif aux faibles. »
   - Après : « Au pouvoir, il pensait d'abord aux faibles. »
   - Pourquoi : « l'a rendu plus » suppose un changement de caractère que les textes ne décrivent pas. La nouvelle phrase décrit seulement ce que montre al-Bukhari 3059.
3. **Sources** : ajout du jugement du Muwatta' (« صحيح (مالك) », hadithunlocked), de la lecture d'Ibn 'Abd al-Barr (« pendant son califat ») et de la variante « أمير المؤمنين » (al-Bayhaqi). Confirmation de « فَإِنَّ دَعْوَةَ الْمَظْلُومِ مُسْتَجَابَةٌ ».
- La marmite de pierres n'est pas racontée, ce qui est conforme.

### Épisode 5 (`comp_umar5.json`)
1. **Scène 4 (Jérusalem), narration et légende : détail de Sayf retiré**
   - Avant : « Selon les historiens, Jérusalem se rend vers l'an seize, à condition que le calife vienne. 'Umar vient, et accorde la sécurité aux habitants. »
   - Après : « Selon les historiens, Jérusalem capitule vers l'an seize. 'Umar s'y rend et accorde la sécurité aux habitants. » (légende : « Jérusalem capitule vers l'an 15 ou 16 ; 'Umar y accorde la sécurité (historiens) »)
   - Pourquoi : la condition posée par les habitants vient du récit de Sayf ibn 'Umar (faible). Il reste des faits consensuels : la reddition sous 'Umar en l'an 15 ou 16, sa venue et l'aman. Le reste n'est pas dit.
2. **Scène 6 (Abu 'Ubayda), narration et légende**
   - Avant : « …s'inquiète : les gens du pays le regardent ! » (légende : « « Les gens du pays te regardent ! » »)
   - Après : « …s'inquiète : les gens du pays vont le voir ainsi ! » (légende : « Abou 'Ubayda : « Je n'aimerais pas que les gens du pays te voient ainsi » »)
   - Pourquoi : dans al-Hakim 208, Abu 'Ubayda dit qu'il **n'aimerait pas** que les habitants voient le calife ainsi. Il ne dit pas qu'ils le regardent déjà.
3. **Scène 2 (rêve du puits), arabe affiché**
   - Avant : « فَلَمْ أَرَ عَبْقَرِيًّا يَفْرِي فَرِيَّهُ »
   - Après : « حَتَّى رَوِيَ النَّاسُ »
   - Pourquoi : l'ancienne phrase n'était ni traduite ni lue. La nouvelle correspond à la légende (« 'Umar abreuve tous les gens ») et au texte vérifié d'al-Bukhari 3682.
4. **Sources** : l'entrée « Jérusalem » a été réécrite (détail de Sayf retiré) et la parole d'Abu 'Ubayda précisée.
- Gardé : la scène « Le chameau partagé…, le refus de prier dans l'église : récits célèbres, sans chaîne sûre ». Elle ne vient pas de Sayf : le chameau n'est pas dans son récit, et l'église vient d'Eutychius. Elle est présentée honnêtement, comme dans l'épisode 2 (voir le point 2 pour Karim).

### Épisode 6 (`comp_umar6.json`)
1. **Scène 4, narration et légende**
   - Avant : « Il prend la main de 'Abd ar-Rahman ibn 'Awf, qu'Allah l'agrée, qui termine par une prière courte. » (légende : « …termine la prière, une prière courte »)
   - Après : « Il fait avancer 'Abd ar-Rahman ibn 'Awf, qu'Allah l'agrée, qui dirige une prière courte. » (légende : « 'Umar fait avancer 'Abd ar-Rahman ibn 'Awf, qui dirige une prière courte »)
   - Pourquoi : le texte dit « فَقَدَّمَهُ… فَصَلَّى بِهِمْ… صَلَاةً خَفِيفَةً » : il l'a placé devant, et 'Abd ar-Rahman a **dirigé** les gens. « Termine » est inexact, et « prend la main… qui termine » ne disait pas qu'il l'avait fait avancer.
2. **Scène 9, leçon**
   - Avant : « Demande une belle fin. »
   - Après : « Demande à Allah une belle fin. »
   - Pourquoi : on demande à Allah. C'est plus clair à l'oral, et cela fait écho à l'invocation du hook.
- Gardé : l'ordre d'al-Bukhari 1890 puis 3700 est respecté (l'Irak, la prière, 'Abd ar-Rahman, la louange, 'A'isha, les six, l'enterrement). L'outro annonce « 'Uthman ibn 'Affan : le riche qui a répondu à l'appel », avec next_arabic « عُثْمَانُ بْنُ عَفَّانَ ». C'est identique au titre de `comp_uthman1.json`.

## Formules et ton (5 épisodes)
- Le Prophète : « paix et salut sur lui » à chaque mention orale, y compris dans les citations (ép. 3, scène 4 : « le Messager d'Allah, paix et salut sur lui »). « lui » renvoie seulement à lui par un pronom. ﷺ à l'écran, jamais dans `narration`, `tts` ou `subtitle`, jamais collé à une ponctuation.
- « qu'Allah l'agrée » à la première mention orale de chaque Compagnon : 'Umar (hook de chaque épisode), Abou Bakr (ép. 4), Anas (ép. 4), Ibn 'Awf et Ibn 'Affan (ép. 4, « les agrée »), Abou 'Ubayda (ép. 5), 'Abd ar-Rahman et 'A'isha (ép. 6), les six (ép. 6, « les agrée »), Abou Bakr (ép. 6). Hunayy est un affranchi de 'Umar, de rang de Compagnon discuté : sans formule, ce qui est acceptable.
- Ibrahim : « paix sur lui » (ép. 3). « Allah, exalté soit-Il » : absent.
- Récit de la mort : sobre, sans nom de l'agresseur, sans violence détaillée, sans polémique.
- Arabe affiché : vocalisé partout, conforme aux textes vérifiés.
- Pas de répétition avec l'épisode 2 : la conversion, Ibn Mas'ud et al-Faruq ne sont pas repris. Le Shaytan n'y était qu'annoncé.

## Points laissés à la décision humaine (Karim)
1. **Ép. 3 : deux des « trois choses » ne sont pas dites.** La narration annonce trois choses et n'en raconte qu'une (le Maqam). C'est fidèle, mais le spectateur peut rester sur sa faim. Le budget est à 190 mots. Option : remplacer la leçon « Un honneur d'Allah, pas une infaillibilité » par « Les deux autres : le voile des épouses du Prophète, paix et salut sur lui, et un avertissement à ses épouses. » Non appliqué.
2. **Ép. 5 : la scène des « récits célèbres sans chaîne sûre »** (le chameau, l'église). Elle est honnête, mais elle ne raconte rien de sûr. Option : la supprimer (−18 mots, la narration reste au-dessus de 150) ou la garder pour l'effet « mythe ou réalité ». Je la garde, sans objection religieuse.
3. **Ép. 5 : « chaussures »** : le texte dit « خُفَّيْهِ », des chaussons de cuir (khuff). « Chaussures » est une simplification acceptable. L'outro de l'ép. 4 et le hook de l'ép. 5 l'emploient aussi.
4. **Ép. 1 : « d'abord un adversaire »** (correction 1) : on peut revenir à « l'un des adversaires les plus durs » si l'on veut garder une formule classique des livres de sira. Elle est défendable, mais ne vient pas d'un hadith. Je recommande la nouvelle formule.
5. **Ép. 6 : les six Compagnons.** Le texte précise « ceux dont le Prophète ﷺ était satisfait à sa mort ». C'est une belle précision, mais elle n'a pas été ajoutée faute de mots (189).
6. **Azure** : les mots arabes de la narration n'ont pas changé. Seuls « capitule », « dirige » et des mots français ont été ajoutés. Pas de nouvelle balise à prévoir. Le fichier `tools/azure/textes/` n'a pas été régénéré par moi.
7. **Non relu par moi** : Muslim 2396 (vérifié le 22/11 par la relecture précédente), Muslim 1656 et 2393 (indiqués « non relus » par l'auteur, et non affichés à l'écran), l'article Dar al-Ifta 7640 et la page ar.wikisource d'Ibn Kathir.
8. **Pages bloquées pendant cette relecture** : https://sunnah.com/bukhari:3059 (permission non accordée à temps). Le même hadith a été lu sur hadithunlocked.com. Le conteneur a redémarré en cours de relecture, sans perte : aucune correction n'avait encore été écrite.
