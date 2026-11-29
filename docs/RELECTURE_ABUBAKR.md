# Relecture religieuse — « Les Compagnons » : Abou Bakr as-Siddiq (épisodes 1 à 6)

Relecteur indépendant (sunnite, toutes écoles), 28/11/2026. Je n'ai pas écrit ces scripts.
Fichiers relus : `episodes/comp_abubakr1.json` … `comp_abubakr6.json`, avec `docs/COMPAGNONS_ABUBAKR_RECHERCHE.md`.
Copies d'origine : `episodes/comp_abubakrN.orig.json` (N = 1 à 6). `comp_abubakr6.json` n'a pas été modifié.
Aucun autre fichier n'a été modifié. Aucun script du dépôt n'a été lancé (pas de gen.py, pas de make_textes.py). Il n'y a pas eu de commit.

## Verdict

| Ép. | Titre | Verdict | Corrections |
|---|---|---|---|
| 1 | Abou Bakr avant l'islam | **Publiable après correction** | 5 (chronologie, point 3) |
| 2 | « Il dit vrai » | **Publiable après correction** | 1 (titre et sous-titre, point 4) |
| 3 | As-Siddiq : d'où vient ce surnom ? | **Publiable** (récit d'al-Hakim gardé, point 1) | 1 (« unique » devient « célèbre ») |
| 4 | La grotte de Thawr | **Publiable après correction** | 1 (hook, d'après Muslim 2381) + 1 source |
| 5 | Le premier calife | **Publiable après correction** | 2 (formule dans la citation, rôle d'Abou Bakr) |
| 6 | Il a tout donné | **Publiable tel quel** | 0 |

Tous les hadiths cités à l'oral ont été retrouvés. Leur texte, leur numéro et leur narrateur concordent avec le script. Aucune citation inventée. Aucun récit à chaîne faible n'est présenté comme un fait. Le seul récit discuté, celui de l'Isra' chez al-Hakim (ép. 3), est attribué et nuancé à l'oral. Aucune erreur de fond n'a été trouvée : les corrections portent sur la chronologie (ép. 1), la prudence d'un titre (ép. 2), la précision (ép. 3, 4, 5) et la règle des formules (ép. 5).

Contrôles techniques après correction (script personnel `scratchpad/rel_abubakr/check.py`) :
- JSON valide ; `tts` = `narration` dans toutes les scènes.
- Mots de narration (séparés par des espaces, même méthode que l'auteur) : **190, 188, 189, 188, 189, 188**. Tous les épisodes sont dans la fourchette 150–190.
- Légendes : 90 caractères au plus (max : ép. 5, scène 6, 90 ; ép. 1, scène 7, 89).
- Aucun ﷺ dans `narration`, `tts` ou `subtitle`. Aucun ﷺ collé à une ponctuation : ﷺ est toujours séparé par une espace.
- Décors tous valides. Arabe affiché entièrement vocalisé. Le 9:40 est en graphie courante vocalisée : il est identique lettre pour lettre au texte de quran.com (alif wasla en alif simple, alif suscrit de « لِصَاحِبِهِ » écrit en alif plein) et il est exact.
- « Allah, exalté soit-Il » : une seule fois dans la série (ép. 4). L'outro de l'ép. 6 annonce bien « 'Umar ibn al-Khattab : avant l'islam », et ce titre est gardé.

## Vérification des sources

Légende : **Lu** = page ouverte pendant cette relecture ; **Lu (auteur)** = je n'ai pas pu rouvrir la page, et je m'appuie sur ce que l'auteur dit y avoir lu.

| Ép. | Point | Texte arabe contrôlé | Référence | Jugement | Statut / URL |
|---|---|---|---|---|---|
| 1 | Métier ; « Calife, il dira » | « لَمَّا اسْتُخْلِفَ أَبُو بَكْرٍ الصِّدِّيقُ » ; le sens (son métier suffisait à sa famille) est conforme | al-Bukhari 2070 ('A'isha) | Sahih | Lu : https://sunnah.com/bukhari:2070 (texte complet résumé par l'outil) |
| 1 | Lignées | « لاَ تَعْجَلْ فَإِنَّ أَبَا بَكْرٍ أَعْلَمُ قُرَيْشٍ بِأَنْسَابِهَا » (le Prophète ﷺ à Hassan) | Muslim 2490 ('A'isha) | Sahih | Lu : https://hadithunlocked.com/muslim:2490 |
| 1 | Ibn ad-Dughunna | « خَرَجَ أَبُو بَكْرٍ مُهَاجِرًا نَحْوَ أَرْضِ الْحَبَشَةِ » ; « إِنَّكَ تَكْسِبُ الْمَعْدُومَ، وَتَصِلُ الرَّحِمَ وَتَحْمِلُ الْكَلَّ » ; « وَهْوَ سَيِّدُ الْقَارَةِ » | al-Bukhari 3905 ('A'isha) | Sahih | Lu : https://sunnah.com/bukhari:3905. La scène se passe **après** son islam (départ vers l'Abyssinie). |
| 1 | Visites matin et soir | « طَرَفَىِ النَّهَارِ بُكْرَةً وَعَشِيَّةً » | al-Bukhari 3905 | Sahih | Lu (même page). Le hadith dit qu'elle n'a connu ses parents que musulmans : **après** leur islam. |
| 1 | Khadija | « إِنَّكَ لَتَصِلُ الرَّحِمَ، وَتَحْمِلُ الْكَلَّ » + la suite de la liste (résumée par l'outil : aide au démuni, hospitalité, soutien dans les malheurs) | al-Bukhari 3 | Sahih | Lu : https://sunnah.com/bukhari:3. Le rapprochement avec al-Halabi a été lu par l'auteur seulement. |
| 1 | Nom, Abu Quhafa, naissance ≈ 2 ans après | — | Biographies | Consensuel | Lu (auteur) ; non rouvert, mais connu et consensuel |
| 2 | 'Ammar | « رَأَيْتُ رَسُولَ اللَّهِ ﷺ وَمَا مَعَهُ إِلاَّ خَمْسَةُ أَعْبُدٍ وَامْرَأَتَانِ وَأَبُو بَكْرٍ » | al-Bukhari 3660 | Sahih | Lu : https://sunnah.com/bukhari:3660 |
| 2 | « Il dit vrai » | « إِنَّ اللَّهَ بَعَثَنِي إِلَيْكُمْ فَقُلْتُمْ كَذَبْتَ » / « وَقَالَ أَبُو بَكْرٍ صَدَقَ » / « وَوَاسَانِي بِنَفْسِهِ وَمَالِهِ » | al-Bukhari 3661 (Abu ad-Darda') | Sahih | Lu : https://sunnah.com/bukhari:3661. L'arabe affiché est conforme (deux-points et virgules ajoutés). |
| 2 | Bilal, « أَحَدٌ أَحَدٌ » | « قَدْ هَانَتْ عَلَيْهِ نَفْسُهُ » ; « أَحَدٌ أَحَدٌ » ; les sept premiers (le Prophète ﷺ, Abou Bakr, 'Ammar, Sumayya, Suhayb, Bilal, al-Miqdad) | Ibn Majah 150 (Ibn Mas'ud) | Hasan (Darussalam) ; aucun jugement d'al-Albani sur la page | Lu : https://sunnah.com/ibnmajah:150 |
| 2 | Bilal affranchi | « كَانَ عُمَرُ يَقُولُ أَبُو بَكْرٍ سَيِّدُنَا، وَأَعْتَقَ سَيِّدَنَا. يَعْنِي بِلاَلاً » | al-Bukhari 3754 (Jabir) | Sahih | Lu : https://sunnah.com/bukhari:3754 |
| 2 | Premier homme libre | — | Avis répandu | Divergence connue ('Ali, Zayd) | Réserve « selon l'avis le plus répandu » gardée (point 4) |
| 3 | Récit de l'Isra' | « لَئن كان قال ذلك لقد صَدَق » ; « فلذلك سُمّي أبو بكر الصِّدِّيق » | al-Hakim, al-Mustadrak 4455 (éd. en.tohed) | Al-Hakim : « صحيح الإسناد ولم يُخرجاه » ; adh-Dhahabi : « صحيح ». L'éditeur (takhrij) : la version reliée est faible à cause de Muhammad ibn Kathir as-San'ani (« ليِّن الحديث ») ; la version mursal est « المحفوظ ». | Lu : https://en.tohed.com/hadith/mustadrak-hakim/chapter/2756/sub/76110/ |
| 3 | Al-Albani | « أُصَدِّقُهُ بِخَبَرِ السَّمَاءِ » (dans le texte long) | as-Silsila as-Sahiha 306, via al-Bayhaqi, Dala'il 2/361 | Sahih selon al-Albani | Lu **seulement sur un site secondaire** : https://www.abuaminaelias.com/dailyhadithonline/2014/01/22/abu-bakr-becomes-al-siddiq/. dorar.net en erreur. Ce jugement n'est pas dit à l'oral. |
| 3 | Uhud | « اثْبُتْ أُحُدُ فَإِنَّمَا عَلَيْكَ نَبِيٌّ وَصِدِّيقٌ وَشَهِيدَانِ » | al-Bukhari 3675 (Anas) | Sahih | Lu : https://sunnah.com/bukhari:3675 |
| 3 | Quraych dément l'Isra' | — | al-Bukhari 3886 | Sahih (connu) | **Non relu** (sunnah.com et en.tohed refusés). La phrase « beaucoup à La Mecque n'y croient pas » est aussi dans le récit d'al-Hakim, et c'est un fait connu de la sira. |
| 4 | Compagnie, « نَعَمْ », trois nuits à Thawr | « الصَّحَابَةُ بِأَبِي أَنْتَ يَا رَسُولَ اللَّهِ » / « نَعَمْ » ; « بِغَارٍ فِي جَبَلِ ثَوْرٍ » ; « فَكَمَنَا فِيهِ ثَلاَثَ لَيَالٍ » | al-Bukhari 3905 | Sahih | Lu : https://sunnah.com/bukhari:3905 |
| 4 | « Deux dont Allah est le troisième » | « مَا ظَنُّكَ يَا أَبَا بَكْرٍ بِاثْنَيْنِ اللَّهُ ثَالِثُهُمَا » | al-Bukhari 3653 ; Muslim 2381 | Sahih, muttafaq 'alayh | Lu : https://sunnah.com/bukhari:3653 ; https://sunnah.com/muslim:2381 |
| 4 | Position des ennemis | « نَظَرْتُ إِلَى أَقْدَامِ الْمُشْرِكِينَ عَلَى رُءُوسِنَا » | Muslim 2381 | Sahih | Lu (même page) : ils sont **au-dessus** d'eux |
| 4 | Coran 9:40 | « ثَانِىَ ٱثْنَيْنِ إِذْ هُمَا فِى ٱلْغَارِ إِذْ يَقُولُ لِصَـٰحِبِهِۦ لَا تَحْزَنْ إِنَّ ٱللَّهَ مَعَنَا » | 9:40 | — | Lu : https://quran.com/9/40/tafsirs. Le verset est affiché, et seule sa traduction est lue. |
| 5 | Le baiser ; 'Umar ; « على رسلك » | « فَكَشَفَ عَنْ رَسُولِ اللَّهِ ﷺ فَقَبَّلَهُ » ; « طِبْتَ حَيًّا وَمَيِّتًا » ; « وَاللَّهِ مَا مَاتَ رَسُولُ اللَّهِ » ; « أَيُّهَا الْحَالِفُ عَلَى رِسْلِكَ » | al-Bukhari 3667 ('A'isha) | Sahih | Lu : https://en.tohed.com/hadith/bukhari/3667 (sunnah.com refusé) |
| 5 | Discours ; allégeance | « أَلَا مَنْ كَانَ يَعْبُدُ مُحَمَّدًا ﷺ فَإِنَّ مُحَمَّدًا قَدْ مَاتَ » ; « فَإِنَّ اللَّهَ حَيٌّ لَا يَمُوتُ » ; 39:30 et 3:144 ; « فَأَخَذَ عُمَرُ بِيَدِهِ فَبَايَعَهُ وَبَايَعَهُ النَّاسُ » (Saqifa des Banu Sa'ida) | al-Bukhari 3668 | Sahih | Lu : https://en.tohed.com/hadith/bukhari/3668 |
| 5 | Compilation du Coran | « أَرْسَلَ إِلَيَّ أَبُو بَكْرٍ » ; « أَنْ تَأْمُرَ بِجَمْعِ الْقُرْآنِ » ; « فَتَتَبَّعِ الْقُرْآنَ فَاجْمَعْهُ » ; « لَوْ كَلَّفُونِي نَقْلَ جَبَلٍ مِنَ الْجِبَالِ مَا كَانَ أَثْقَلَ عَلَيَّ » | al-Bukhari 4986 (Zayd ibn Thabit) | Sahih | Lu : https://sunnah.com/bukhari:4986 |
| 6 | Tout donner | « اليوم أسبق أبا بكر » ; « فجئت بنصف مالي » ; « أبقيت لهم الله ورسوله » ; « لا أسبقه إلى شيء أبدا » | at-Tirmidhi 3675 ('Umar) | At-Tirmidhi : « هَذَا حَسَنٌ صَحِيحٌ » ; al-Albani et Zubayr 'Ali Za'i : hasan ; al-Hakim : sahih selon les conditions de Muslim ; Ibn al-Mulaqqin : sahih ; Ibn Hazm l'a critiqué (Hisham ibn Sa'd) | Lu : https://en.tohed.com/hadith/tirmidhi/3675 (texte et jugement d'at-Tirmidhi) ; https://hadithunlocked.com/tirmidhi:3675 (liste des jugements) |
| 6 | 63 ans | « died when he was sixty-three… so was the case with Abu Bakr… Umar » | Muslim 2348 (Anas) | Sahih | Lu : https://sunnah.com/muslim:2348 (traduction seule ; la page n'affiche pas l'arabe, et l'arabe n'est pas affiché à l'écran) |
| 6 | Califat 11–13 H, désignation de 'Umar, inhumation à côté du Prophète ﷺ | — | Histoire | Consensuel | Lu (auteur) ; al-Bukhari 1392 non rouvert (il n'est cité que dans `sources`) |

## Corrections appliquées (avant → après, pourquoi)

### Épisode 1 (point 3 : éléments postérieurs à l'islam)
Les qualités viennent de textes postérieurs à son islam : Ibn ad-Dughunna parle au moment du départ vers l'Abyssinie, la parole du Prophète ﷺ est dite à Médine, et les visites ont lieu à La Mecque musulmane. Les présenter comme un portrait est acceptable, à condition de ne pas les dater d'avant l'islam.
1. **Scène 7, narration** : « raconte que le Prophète… venait chez eux chaque jour » devient « raconte **qu'après leur islam**, le Prophète… venait chez eux chaque jour ». Légende : « 'A'isha : après leur islam, le Prophète ﷺ venait chez eux matin et soir (al-Bukhari 3905) ». Pourquoi : 'A'isha dit n'avoir connu ses parents que musulmans. Dans un épisode titré « avant l'islam », la scène aurait été comprise comme antérieure.
2. **Scène 8, narration et légende** : « Avant de croire, il donnait déjà. Et toi, quelles qualités voit-on en toi ? » devient « **Même un non-musulman lui reconnaissait ces qualités.** Et toi, que voit-on en toi ? ». La légende « Avant d'être le premier à croire, il était déjà celui qui donne » devient « Même un non-musulman lui reconnaissait ces qualités. Et toi ? ». Pourquoi : l'ancienne phrase datait d'avant l'islam un témoignage postérieur, et « le premier à croire » ne gardait pas la réserve du point 4. La nouvelle phrase est exacte : Ibn ad-Dughunna n'était pas musulman.
3. **Scène 5, intro affichée** : « Ibn ad-Dughunna… lui dit : » devient « **Plus tard,** Ibn ad-Dughunna… lui dit : ». L'oral garde « lui dira », qui marque déjà le futur.
4. **Hook** : « La Mecque respectait déjà cet homme » devient « La Mecque le respectait déjà » ; **scène 2** : « Son nom : » devient « Il s'appelle ». Pourquoi : il fallait gagner des mots pour rester à 190. Le sens ne change pas. L'affirmation du hook (un notable respecté de Quraych) reste un fait consensuel, appuyé par son métier et par sa science des lignées (Muslim 2490).
5. **Outro** : « le premier homme à croire » devient « l'un des tout premiers croyants » (narration et `next_title`). Voir le point 4 ci-dessous.

### Épisode 2 (point 4)
6. **`title` et sous-titre du hook** : « Le premier homme à croire » devient « **L'un des tout premiers croyants** ». Pourquoi : un titre ne peut pas porter de réserve, et l'avis « premier homme » n'est pas unanime ('Ali, Zayd). La nouvelle formule est certaine (al-Bukhari 3660, Ibn Majah 150). La scène 2 garde « le premier homme libre à croire, selon l'avis le plus répandu », sans changement.

### Épisode 3
7. **Hook** : « un surnom **unique** » devient « un surnom **célèbre** ». Pourquoi : le Coran donne aussi le titre de « siddiq » à Ibrahim, Idris et Yusuf (paix sur eux), et celui de « siddiqa » à Maryam. « Unique » est donc inexact.

### Épisode 4
8. **Hook** : « Les ennemis sont **à l'entrée de** la grotte » devient « Les ennemis sont **juste au-dessus de** la grotte ». Pourquoi : Muslim 2381 dit « أَقْدَامِ الْمُشْرِكِينَ عَلَى رُءُوسِنَا », et al-Bukhari 3653 dit « نَظَرَ تَحْتَ قَدَمَيْهِ ». L'entrée n'est mentionnée dans aucun des deux textes. J'ai ajouté cette source dans `sources`.

### Épisode 5
9. **Citation d'Abou Bakr (point 2)** : « Celui qui adorait Muhammad, paix et salut sur lui, **Muhammad est mort** » devient « …paix et salut sur lui : **il est mort** ». La traduction affichée devient « « Celui qui adorait Muhammad ﷺ : il est mort… » ». Pourquoi : selon la règle de Karim, il faut la formule après **chaque** mention, même dans une citation. La seconde mention n'avait pas de formule. Le pronom est une traduction fidèle de « فَإِنَّ مُحَمَّدًا قَدْ مَاتَ » et il évite de répéter la formule deux fois dans la même phrase. À l'écran, ﷺ est ajouté (séparé du « : » par une espace).
10. **Scène 6** : « La tâche revient à Zayd ibn Thabit » devient « **Abou Bakr en charge** Zayd ibn Thabit ». La légende devient « Après al-Yamama, Abou Bakr fait rassembler le Coran sur conseil de 'Umar (al-Bukhari 4986) ». Pourquoi : selon 4986, c'est Abou Bakr qui convoque Zayd et lui ordonne « فَتَتَبَّعِ الْقُرْآنَ فَاجْمَعْهُ ». L'ancienne phrase effaçait le rôle du héros de la série. `sources` est complété.

### Épisode 6
Aucune correction. Le texte est fidèle à at-Tirmidhi 3675, et le jugement affiché (« hasan sahih » ; hasan selon al-Albani) a été vérifié. L'outro est conforme.

## Les points ouverts de l'auteur : décisions

1. **Ép. 3, récit d'al-Hakim** : **gardé**. Il est clairement attribué (« Selon un récit d'al-Hakim… D'où, dit le récit, son surnom »). Le jugement est nuancé et exact (al-Hakim et adh-Dhahabi : authentique ; d'autres le jugent fragile : l'éditeur de l'édition lue juge la version reliée faible et préfère la version mursal). La certitude repose sur al-Bukhari 3675 (« Mais le surnom, lui, est certain »). Il n'est donc pas nécessaire de recentrer l'épisode. Al-Albani (Silsila 306 : sahih) va dans le même sens, mais je ne l'ai lu que sur un site secondaire, et il n'est pas cité à l'oral.
2. **Formules dans les citations** : appliqué. Toutes les mentions orales du Prophète, dans le récit comme dans les citations (ép. 2 « le Messager d'Allah », ép. 6 « Son Messager », ép. 5 « Muhammad »), sont suivies de « paix et salut sur lui ». Seule exception : « un prophète » (ép. 3, citation d'Uhud). C'est le Prophète ﷺ qui parle de lui-même à la troisième personne indéfinie, et j'ai laissé la phrase sans formule (à confirmer par Karim). Aucune formule n'est insérée dans un verset (9:40).
3. **Ép. 1, éléments postérieurs à l'islam** : acceptés comme portrait, après correction de la chronologie (corrections 1 à 3).
4. **Ép. 2, « premier homme libre »** : réserve gardée en scène 2. Elle est étendue aux titres de l'ép. 2 et à l'outro de l'ép. 1 (corrections 5 et 6).

## Formules et ton
- « Qu'Allah l'agrée » à la première mention orale de chaque Compagnon : Abou Bakr (hook des 6 épisodes), Khadija et 'A'isha (ép. 1), Khadija, 'Ammar, Bilal et 'Umar (ép. 2), « 'Umar et 'Uthman, qu'Allah les agrée » (ép. 3), 'Umar et Zayd ibn Thabit (ép. 5), 'Umar (ép. 6). Ibn ad-Dughunna n'en reçoit pas, puisqu'il n'était pas musulman : c'est correct.
- Le Coran n'est jamais lu par la voix. Le 9:40 est affiché, et sa traduction est lue. Les versets 39:30 et 3:144 ne sont cités que dans la ligne de source.
- Aucune polémique. 'Umar, à la mort du Prophète ﷺ, est montré « bouleversé », sans blâme. Les récits faibles (araignée, colombes, pleurs de joie, pierre sur Bilal, prix du rachat) sont bien écartés.

## Points restants pour Karim
1. **Titres « l'un des tout premiers croyants »** (ép. 1 outro, ép. 2) : c'est plus prudent, mais moins percutant. Si tu préfères « Le premier homme libre à croire », c'est défendable, à condition que la scène 2 garde la réserve. Je déconseille « Le premier homme à croire » sans réserve.
2. **Ép. 5, « il est mort »** : si tu tiens à garder « Muhammad est mort » dans la citation, il faudrait dire « paix et salut sur lui » deux fois dans la même phrase.
3. **Ép. 3, « un prophète »** dans la citation d'Uhud : faut-il ajouter « paix et salut sur lui » ? C'est le Prophète ﷺ qui parle de lui-même, et je ne l'ai pas ajouté.
4. **Prononciation (non modifié)** : « Abu Quhafa » (ép. 1) s'écrit avec « u », alors que la série écrit « Abou Bakr ». C'est à baliser pour Azure, ou à écrire « Abou Qouhafa » si tu veux l'uniformité. « en charge » (ép. 5) est une tournure correcte, mais un peu soutenue.
5. **Budget de mots** : l'ép. 1 est à 190, la limite haute. Tout ajout demandera une coupe.
6. **Non vérifiés par moi** (rien de cela n'est cité à l'oral comme texte) : al-Bukhari 3886 et 1392, le jugement d'al-Albani sur Ibn Majah 150, la Silsila 306 (lue seulement sur un site secondaire), la note d'al-Halabi, les sources biographiques (aljazeera, islamonline).
7. **Pages inaccessibles pendant la relecture** : sunnah.com/bukhari:3667, sunnah.com/bukhari:3668, sunnah.com/bukhari:3886, en.tohed.com/hadith/bukhari/3886, quran.com/9/40 (autorisation non donnée à temps) ; dorar.net (erreur du site). Les mêmes contenus ont été lus sur en.tohed.com et quran.com/9/40/tafsirs, sauf 3886.
