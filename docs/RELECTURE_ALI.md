# Relecture religieuse — « Les Compagnons », 'Ali ibn Abi Talib (épisodes 1 à 6)

Relecteur indépendant (sunnite, toutes écoles), 28/11/2026. Je n'ai pas écrit ces scripts.
Fichiers relus : `episodes/comp_ali1.json` à `comp_ali6.json`. Copies d'origine : `episodes/comp_ali1.orig.json` à `comp_ali6.orig.json`.
Recherche de l'auteur : `docs/COMPAGNONS_ALI_RECHERCHE.md`, non modifiée.
`tools/azure/make_textes.py` n'a pas été modifié, et aucun texte Azure n'a été régénéré. Aucun nouveau mot arabe n'est entré dans la narration : la liste des balises proposée par l'auteur reste valable.

## Verdict

| Ép. | Titre | Verdict | Mots (avant → après) |
|---|---|---|---|
| 1 | Le premier enfant à croire | **Publiable** après 2 corrections mineures (ambiguïté, légende) | 188 → 189 |
| 2 | La nuit de la Hijra | **Publiable** après le renforcement de l'attribution (voir « Choix pour l'ép. 2 ») | 188 → 190 |
| 3 | Khaybar : l'étendard | **Publiable** après **1 correction de fond** : l'ordre des mots du hadith affiché | 183 → 186 |
| 4 | Comme Harun pour Moussa | **Publiable** après 1 correction mineure | 190 → 190 |
| 5 | Mieux qu'un serviteur | **Publiable tel quel** (seule la liste des sources est précisée) | 175 → 175 |
| 6 | Le quatrième calife | **Publiable** après 2 corrections (arabe exact, accomplissement de la prophétie) et une nuance finale | 190 → 190 |

Aucune citation inventée. Aucun récit faible n'est présenté comme un fait. Aucun Compagnon n'est accusé. Il n'y a aucune référence polémique (ni Ghadir, ni kisa'). Siffin n'apparaît qu'à l'ép. 5, là où le hadith le cite (Muslim 2727). Les rapports d'Ibn Ishaq sont toujours attribués à l'historien à l'oral et en légende, jamais présentés comme des hadiths.

Contrôles techniques après correction (script `scratchpad/rel_ali/check.py`) :
- JSON valide, écrit avec `json.dump(indent=1, ensure_ascii=False)`.
- `tts` = `narration` dans les 54 scènes.
- Narration entre 175 et 190 mots (mots séparés par des espaces, ponctuation isolée comprise, comme l'auteur).
- Légendes : 89 caractères au plus.
- Décors valides.
- Aucun ﷺ dans `narration`, `tts` ou `subtitle`, ni collé à une ponctuation.
- « paix et salut sur lui » après chaque « Prophète » de la narration.
- Tout l'arabe affiché est vocalisé (contrôle automatique, puis relecture à l'œil).

## Vérification des sources (lu par le relecteur pendant cette session)

| Ép. | Point | Texte vérifié | Référence | Jugement | Fidélité | URL |
|---|---|---|---|---|---|---|
| 1 | Zayd ibn Arqam | « أَوَّلُ مَنْ أَسْلَمَ عَلِيٌّ » ; an-Nakha'i : « أَوَّلُ مَنْ أَسْلَمَ أَبُو بَكْرٍ الصِّدِّيقُ » | at-Tirmidhi 3735 | At-Tirmidhi : « حَسَنٌ صَحِيحٌ ». Al-Albani : « صحيح الإسناد عن زيد، متصل عن النخعى ». Zubair 'Ali Za'i : isnad sahih. | Fidèle. C'est la parole d'un Compagnon, présentée comme telle (« Zayd… disait »). | https://en.tohed.com/hadith/tirmidhi/3735 |
| 1 | Disette, âge, prière | Rapports d'Ibn Ishaq | Sira d'Ibn Hisham | Mursal ou rapport d'historien (non relu par moi : je m'appuie sur la recherche de l'auteur) | Attribués à « l'historien Ibn Ishaq » (scène 3, légende 5) | — |
| 2 | Al-Mustadrak 4309 | « شَرَى عليٌّ نفسَه ولبس ثوبَ النبي ﷺ، ثم نام مكانَه » ; chaîne : Abu 'Awana → Abu Balj → 'Amr ibn Maymun → Ibn 'Abbas | al-Hakim 4309 | Al-Hakim : « هذا حديث صحيح الإسناد، ولم يخرجاه ». Adh-Dhahabi : « صحيح ». Éditeurs : « إسناده فيه مقال من أجل أبي بَلْج ». | La narration dit que l'une des chaînes a été jugée authentique par eux, et les autres faibles. C'est exact. | https://en.tohed.com/hadith/mustadrak-hakim/chapter/2754/sub/76040/ |
| 2 | Avis contraire | « معلولة لا تثبت » (L. 'Abd as-Salam). Ibn Taymiyya : « كذب باتفاق أهل العلم بالحديث », cité **pour la version avec Jibril, Mika'il et le verset 2:207**, qui n'est pas racontée. | islamonline 132756 | — | Pris en compte (« d'autres savants les jugent faibles ») | https://islamonline.net/wp-content/uploads/pdf/islamonline-net-132756.pdf |
| 2 | Plan B Abu Turab | « قُمْ أَبَا تُرَابٍ » (Sahl ibn Sa'd) | al-Bukhari 441 | Sahih | Non utilisé (voir « Choix pour l'ép. 2 ») | https://sunnah.com/bukhari:441 |
| 3 | L'annonce | « لَأُعْطِيَنَّ هَذِهِ الرَّايَةَ غَدًا رَجُلًا يَفْتَحُ اللَّهُ عَلَى يَدَيْهِ » **puis** « يحب الله ورسوله ويحبه الله ورسوله » (Sahl) | al-Bukhari 4210 | Sahih | **Ordre erroné dans le script** : corrigé (correction 3.1) | https://en.tohed.com/hadith/bukhari/4210/ |
| 3 | L'annonce, la nuit d'attente, les yeux, les chameaux roux | « لأُعْطِيَنَّ هَذِهِ الرَّايَةَ رَجُلاً يَفْتَحُ اللَّهُ عَلَى يَدَيْهِ » (même ordre) ; « فَبَاتَ النَّاسُ يَدُوكُونَ لَيْلَتَهُمْ » ; « يَشْتَكِي عَيْنَيْهِ » ; « حُمْرُ النَّعَمِ » ; inviter d'abord à l'islam | Muslim 2406 | Sahih | Fidèle (scènes 4 à 7) | https://sunnah.com/muslim:2406 |
| 3 | Guérison | « فَبَصَقَ… فِي عَيْنَيْهِ، وَدَعَا لَهُ فَبَرَأَ » ; « comme s'il n'avait jamais eu mal » | al-Bukhari 4210 | Sahih | Fidèle | tohed 4210 |
| 4 | Tabouk | « أَتُخَلِّفُنِي فِي الصِّبْيَانِ وَالنِّسَاءِ » ; « أَلَا تَرْضَى أَنْ تَكُونَ مِنِّي بِمَنْزِلَةِ هَارُونَ مِنْ مُوسَى » ; fin : « إلَّا أنَّه ليسَ نَبِيٌّ بَعْدِي » ; chaîne : Mus'ab ibn Sa'd → Sa'd | al-Bukhari 4416 | Sahih (Muslim 2404 : sens identique) | Texte affiché exact | https://en.tohed.com/hadith/bukhari/4416/ ; https://surahquran.com/Hadith-17651.html |
| 4 | Maîtres des jeunes du Paradis | « الحَسَن والحُسَيْن سَيِّدا شَباب أهْل الجنة » (Abu Sa'id al-Khudri) | at-Tirmidhi 3768 ; Ahmad 10999 | Sahih (hadeethenc) | Fidèle | https://hadeethenc.com/ar/browse/hadith/11169 |
| 5 | Dhikr du coucher | « فَسَبِّحَا ثَلاَثًا وَثَلاَثِينَ، وَاحْمَدَا ثَلاَثًا وَثَلاَثِينَ، وَكَبِّرَا أَرْبَعًا وَثَلاَثِينَ » ; « فَهُوَ خَيْرٌ لَكُمَا مِنْ خَادِمٍ » ; « بَرْدَ قَدَمَيْهِ عَلَى بَطْنِي » | al-Bukhari 5361 (muttafaq 'alayh selon hadeethenc) | Sahih | Texte affiché exact | https://hadeethenc.com/fa/browse/hadith/6076 |
| 5 | Version takbir d'abord ; « عَلَى صَدْرِي » | Takbir 34, puis tasbih 33, puis tahmid 33 | Version d'al-Bukhari 3705 (page qui cite Hilyat al-Awliya') | Sahih | « poitrine » : justifié par cette version | https://surahquran.com/Hadith-85244.html |
| 5 | Siffin | « ما تركته منذ سمعته من النبي ﷺ » ; « وَلاَ لَيْلَةَ صِفِّينَ » | Muslim 2727c | Sahih | Fidèle. Siffin n'est cité que parce que le hadith le cite. | https://hadithunlocked.com/muslim:2727c |
| 6 | Réconciliation | « إِنَّ ابْنِي هَذَا سَيِّدٌ، وَلَعَلَّ اللَّهَ أَنْ يُصْلِحَ بِهِ بَيْنَ فِئَتَيْنِ عَظِيمَتَيْنِ مِنَ الْمُسْلِمِينَ » (Abu Bakra, via al-Hasan al-Basri) | al-Bukhari 2704 | Sahih | Sens fidèle. L'arabe affiché a été corrigé à la forme exacte (correction 6.1). | https://sunnah.com/bukhari:2704 |
| 6 | Hira | « اسكن حراء فما عليك إلا نبيٌّ أو صدِّيقٌ أو شهيدٌ » ; Abou Bakr, 'Umar, 'Uthman, 'Ali, Talha, az-Zubayr, Sa'd | Muslim (2417) | Sahih | Fidèle. Le script affiche la variante « اهْدَأْ » (lue par l'auteur sur surahquran 15988, mais **pas par moi**). Les deux formes figurent dans Muslim 2417. | https://hadeethenc.com/ar/browse/hadith/65699 |

Points de la recherche que je n'ai pas pu relire moi-même (pages bloquées ou non demandées) : sunnah.com/bukhari:4210 et 3705, hadeethenc 3409, en.tohed.com/hadith/muslim/2417, alyaum.com (al-Ghamidi), dorar.net (erreur sur toutes les pages), la Sira d'Ibn Hisham (OpenITI), le tafsir d'Ibn Kathir sur 8:30, et le jugement d'as-Suwayani (« hasan par ses témoins »). Ils restent sous la responsabilité de l'auteur. Aucun d'eux ne contredit ce que j'ai lu.

## Choix pour l'épisode 2 : épisode **gardé**, avec une attribution renforcée (le plan B n'est pas appliqué)

Raisons :
1. **Ce n'est pas un récit isolé ni rejeté par tous.** Il a trois voies indépendantes jusqu'à Ibn 'Abbas : Ibn Ishaq (un rapporteur non nommé), Ahmad via 'Uthman al-Jazari et Miqsam, et Ahmad/al-Hakim via Abu Balj et 'Amr ibn Maymun. Al-Hakim et adh-Dhahabi jugent la dernière authentique (lu). Des chercheurs contemporains la jugent hasan par ses témoins. D'autres la jugent faible. Le « mensonge » dont parle Ibn Taymiyya vise la version avec Jibril, Mika'il et le verset 2:207, que le script **ne raconte pas**.
2. **Le script ne le présente jamais comme un fait.** « selon la sira » (hook), « L'historien Ibn Ishaq rapporte » (scène 4), « selon ce récit » (scène 5, ajouté), « l'imam Ahmad le rapporte aussi », puis une phrase sur les chaînes et « On le rapporte avec prudence ». Cela respecte la consigne : un récit discuté est soit omis, soit signalé en une phrase.
3. **Les éléments certains sont séparés des éléments discutés.** Le complot (affiché d'après le Coran 8:30, jamais lu) et le départ avec Abou Bakr vers la grotte sont établis (récit de 'A'isha). Les dépôts (Ibn Ishaq, sans chaîne) sont attribués à l'historien. La leçon sur la amana est vraie en elle-même : elle ne dépend pas de ce seul rapport.
4. Le plan B (Abu Turab, al-Bukhari 441, relu) reste disponible, mais il casse l'outro de l'ép. 1 (« la nuit de la Hijra, et la mission confiée à 'Ali »). Le remplacer obligerait aussi à modifier l'ép. 1.

Si Karim veut un épisode sans aucune réserve, le plan B est sûr. Il faudra alors réécrire l'ép. 2 **et** l'outro de l'ép. 1. Voir le point K-1.

## Corrections appliquées (avant → après, pourquoi)

### Épisode 1
1.1 **Scène 2, narration**
- Avant : « Son père, Abou Talib, l'avait élevé orphelin, puis protégé. »
- Après : « Son père, Abou Talib, avait élevé puis protégé son neveu orphelin. »
- Pourquoi : « l' » pouvait s'entendre comme « 'Ali orphelin ». C'est le Prophète ﷺ qui était orphelin. Pour garder le budget de mots, « donc » est retiré à la scène 4.

1.2 **Scène 5, légende**
- Avant : « … 'Ali, environ dix ans, croit aussitôt (Ibn Ishaq) »
- Après : « … 'Ali, encore enfant, croit et prie avec le Prophète ﷺ (Ibn Ishaq) »
- Pourquoi : « aussitôt » n'est pas dans le rapport cité. C'était un ajout dramatique.

1.3 **Scène 7, légende**
- Avant : « Premier homme »
- Après : « Premier homme libre »
- Pourquoi : c'est la formule exacte d'Ibn as-Salah. Zayd ibn Haritha était affranchi.

1.4 **Sources** : précisé qu'an-Nakha'i, dans at-Tirmidhi 3735, est un Successeur (relu).

### Épisode 2
2.1 **Scène 2**
- Avant : « Quraych se réunit »
- Après : « Quraych complote »
- Pourquoi : la réunion à Dar an-Nadwa est un détail d'Ibn Ishaq. Le complot est le contenu même du verset affiché (8:30).

2.2 **Scène 5, narration et légende**
- Avant : « Au matin, les guetteurs découvrent 'Ali à sa place. »
- Après : « Au matin, selon ce récit, les guetteurs trouvent 'Ali à sa place. L'imam Ahmad le rapporte aussi… »
- Pourquoi : la phrase était dite comme un fait. Elle est maintenant attribuée.

2.3 **Scène 6, narration et légende**
- Avant : « Sa chaîne est discutée : al-Hakim et adh-Dhahabi l'ont jugée authentique… »
- Après : « Ses chaînes sont discutées : al-Hakim et adh-Dhahabi en ont jugé une authentique, d'autres savants les jugent faibles. »
- Pourquoi : leur jugement porte sur la chaîne d'Abu Balj (al-Mustadrak 4309), pas sur celle d'Ahmad qui venait d'être citée.

2.4 **Scène 7**
- Avant : « tant il était digne de confiance »
- Après : « car ils le savaient digne de confiance »
- Pourquoi : « il » était ambigu ('Ali ou le Prophète ﷺ). Ibn Ishaq parle du Prophète ﷺ (« لِمَا يَعْلَمُ مِنْ صِدْقِهِ وَأَمَانَتِهِ »).

2.5 **Scène 8**
- Avant : « Rends toujours… »
- Après : « Rends… »
- Pourquoi : le budget de mots (190).

2.6 **Sources** : ajout des verdicts de 4309 relus mot à mot, et de la remarque sur la leçon de la amana.

### Épisode 3
3.1 **Scène 3 (citation), correction de fond**
- Avant, arabe : « لَأُعْطِيَنَّ الرَّايَةَ غَدًا رَجُلًا يُحِبُّ اللَّهَ وَرَسُولَهُ، وَيُحِبُّهُ اللَّهُ وَرَسُولُهُ، يَفْتَحُ اللَّهُ عَلَى يَدَيْهِ »
- Après, arabe : « لَأُعْطِيَنَّ هَذِهِ الرَّايَةَ غَدًا رَجُلًا يَفْتَحُ اللَّهُ عَلَى يَدَيْهِ، يُحِبُّ اللَّهَ وَرَسُولَهُ، وَيُحِبُّهُ اللَّهُ وَرَسُولُهُ »
- Après, traduction et narration : « Demain, je donnerai cet étendard à un homme par les mains de qui Allah donnera la victoire. Il aime Allah et Son Messager, et Allah et Son Messager l'aiment. »
- Pourquoi : dans al-Bukhari 4210 (relu sur tohed) et Muslim 2406 (relu sur sunnah.com), « يَفْتَحُ اللَّهُ عَلَى يَدَيْهِ » vient **avant** « يُحِبُّ اللَّهَ وَرَسُولَهُ », et « هَذِهِ » est présent. L'arabe affiché d'origine ne correspondait mot à mot à aucune des deux références citées. La référence reste « al-Bukhari 4210 et Muslim 2406 ». Muslim n'a pas « غَدًا », ce qui est indiqué dans les sources.

### Épisode 4
4.1 **Scène 5**
- Avant : « proximité et confiance, sans prophétie après lui »
- Après : « proximité et confiance, mais sans être prophète »
- Pourquoi : « après lui » pouvait renvoyer à Harun ou à Moussa, alors qu'il s'agit de 'Ali, qui n'est pas prophète. La nouvelle formule reste neutre : elle n'en fait ni une preuve du califat, ni un amoindrissement.

### Épisode 5
5.1 **Sources seulement** : la version de 3705 dit « sur ma poitrine », celle de 5361 « sur mon ventre ». Le récit ne change pas.

### Épisode 6
6.1 **Scène 5, arabe affiché**
- Avant : « يُصْلِحُ بِهِ… »
- Après : « لَعَلَّ اللَّهَ أَنْ يُصْلِحَ بِهِ بَيْنَ فِئَتَيْنِ عَظِيمَتَيْنِ مِنَ الْمُسْلِمِينَ »
- Pourquoi : c'est la forme exacte d'al-Bukhari 2704. L'indicatif « يُصْلِحُ » ne figure pas dans le texte.

6.2 **Scène 5, narration** : ajout de « Ce sera fait. » après « Rapporté par al-Bukhari. »
- Pourquoi : la légende affirmait la réconciliation, mais l'oral ne disait pas que la prophétie s'était accomplie. La paix d'al-Hasan, en 41 H, est un fait consensuel. Le futur respecte la chronologie, puisque le martyre vient à la scène suivante. Mu'awiya n'est pas nommé, conformément à la sobriété demandée.

6.3 **Scène 3**
- Avant : « Puis viennent »
- Après : « Viennent »
- Pourquoi : le budget de mots.

6.4 **Scène 8, narration et légende**
- Avant : « Quatre califes : aime-les tous. C'est par eux que l'islam est arrivé jusqu'à toi. »
- Après : « Aime-les tous, et tous les Compagnons : l'islam t'est parvenu par eux. »
- Pourquoi : attribuer la transmission de l'islam aux quatre seuls était réducteur. La position sunnite est d'aimer tous les Compagnons, et cela clôt mieux une série qui les honore tous. Le nombre de mots ne change pas.

6.5 **Sources** : ajout des relectures de 2704 et de hadeethenc 65699.

## Points demandés : décisions

- **Ép. 1 et 2, Ibn Ishaq** : chaque rapport est attribué à l'historien (« L'historien Ibn Ishaq rapporte », « Ibn Ishaq rapporte aussi », « (Ibn Ishaq) » en légende). Ils ne sont jamais introduits par « Rapporté par », réservé aux hadiths. C'est conforme.
- **Ép. 4, « paix sur eux » après Harun et Moussa** : la formule est placée hors de la parole du Prophète ﷺ, dans la scène suivante. C'est acceptable et c'est la bonne pratique : on n'insère rien dans une citation.
- **« Son Messager » dans la citation de l'ép. 3** : aucune formule n'est insérée. C'est le Prophète ﷺ qui parle de lui-même, et le texte arabe ne porte pas de ﷺ à cet endroit. La règle « paix et salut sur lui même dans les citations » vise les cas où un autre que lui le mentionne. Dans l'ép. 5, la mention « من النبي ﷺ » de 'Ali n'est pas lue à l'oral.
- **Ép. 5 et 6, Siffin** : nommé seulement dans l'ép. 5, là où Muslim 2727 le cite. L'ép. 6 consacre deux phrases sobres à l'épreuve et nomme l'ijtihad. Aucun Compagnon n'est accusé, aucune bataille n'est détaillée, le meurtrier n'est pas nommé. C'est conforme.
- **Formules** : « qu'Allah l'agrée » est dit à la première mention de chaque Compagnon (contrôlé dans chaque épisode). « Allah, exalté soit-Il » n'est jamais utilisé. Le Coran n'est jamais lu : seul 8:30 est affiché, dans l'ép. 2. Abou Talib ne reçoit aucune formule ; c'est l'usage sunnite et le sujet n'est pas abordé.
- **Clôture** : l'outro de l'ép. 6 remercie le public et annonce « Une nouvelle série arrive bientôt ». C'est conforme.

## Points laissés à la décision de Karim
1. **K-1, ép. 2** : je l'ai gardé, avec une attribution explicite à chaque étape. Si tu préfères un épisode sans aucune réserve, le plan B « Abu Turab » (al-Bukhari 441, relu) est prêt sur le fond. Il faudrait alors réécrire l'ép. 2 et l'outro de l'ép. 1.
2. **Âge de 'Ali (ép. 1, hook)** : « environ dix ans » reprend Ibn Ishaq. D'autres rapports donnent 8, 9 ou plus. La formule est prudente. On peut remplacer par « encore enfant » si tu veux zéro chiffre contestable.
3. **Ordre du dhikr (ép. 5)** : l'ordre affiché (tasbih, tahmid, takbir) est celui d'al-Bukhari 5361. La version de 3705 et Muslim 2727 commence par le takbir. Les deux sont valables. Tu peux ajouter en légende « l'ordre varie selon les versions », si la place le permet.
4. **Budget** : les ép. 2, 4 et 6 sont à 190 mots, l'ép. 1 à 189. Tout ajout demandera une coupe.
5. **Outro de 'Uthman 6** : il doit annoncer « 'Ali : le premier enfant à croire ». Je ne l'ai pas vérifié, car le fichier est hors de mon périmètre.
6. **Texte Azure** : à régénérer de ton côté pour les six épisodes. Les textes ont changé, mais aucun nouveau mot arabe n'a été ajouté. Il faut toujours ajouter les balises listées par l'auteur, par exemple « Abou Bakr » seul, « al-Hakim » et « adh-Dhahabi ».
7. **Pages non relues par moi** : voir la liste sous le tableau des sources (notamment sunnah.com/bukhari:4210 et 3705, et dorar.net).
