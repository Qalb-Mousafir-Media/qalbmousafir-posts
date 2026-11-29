# Les Compagnons — Abou Bakr as-Siddiq (رضي الله عنه) : recherche des 6 épisodes

Rédigé le 28/11/2026. Pour le relecteur religieux et pour Karim.
Épisodes : `episodes/comp_abubakr1.json` … `comp_abubakr6.json` (publication du 11 au 16 décembre).
Base de départ : brouillon « Qalb Mousafir — Scripts voix off » (Claude Docs, relu le 24/11), repris et corrigé selon `docs/CONSIGNES_COMPAGNONS.md`. Le doc n'a pas été modifié.

## Légende
- **Lu** : texte (extrait arabe), numéro et, s'il y a lieu, jugement contrôlés sur la page citée pendant cette session.
- **Non relu** : connu, mais page non ouverte pendant cette session. Rien de « non relu » n'est dit à l'oral comme une citation.
- Limite de l'outil : extraits de 125 caractères au plus par citation. Les longs hadiths (3667, 3668, 3905, 4986) ont été lus par extraits ciblés.
- Numérotation : al-Bukhari et Muslim selon Fu'ad 'Abd al-Baqi / sunnah.com ; at-Tirmidhi et Ibn Majah selon sunnah.com.

## Contrôles techniques (script Python)
JSON valide ; `tts` = `narration` partout ; aucun ﷺ dans `narration`/`tts`/`subtitle` ; aucun ﷺ collé à une ponctuation ; légendes ≤ 90 caractères (max 88) ; aucun champ `text` ; décors tous dans la liste ; 1 hook, 6 story, 1 quote, 1 outro par épisode.
Mots de narration (séparés par des espaces, ponctuation isolée comprise) : 190, 188, 189, 188, 188, 188.

## Tableau des sources

| Ép. | Point | Texte arabe vérifié | Référence | Jugement | Statut / URL |
|---|---|---|---|---|---|
| 1 | Nom, père, tribu, commerçant | « عبد الله بن عثمان بن عامر بن عمرو بن كعب » ; « والده يكنى بأبي قحافة » ; « فكان تاجرا » | Biographies classiques | Fait historique consensuel | Lu : https://www.aljazeera.net/encyclopedia/2023/1/2/أول-الخلفاء-الراشدين-وأول-رجل-حر-أسلم |
| 1 | Naissance ≈ 2 ans après le Prophète ﷺ | « بعد ميلاد النبي ﷺ بسنتين ونصف » | Biographies classiques | Consensuel (cohérent avec 63 ans à sa mort en 13 H) | Lu : https://fiqh.islamonline.net/أبو-بكر-الصديق-رضي-الله-عنه/ |
| 1 | Son métier | « لَقَدْ عَلِمَ قَوْمِي أَنَّ حِرْفَتِي لَمْ تَكُنْ تَعْجِزُ عَنْ مَئُونَةِ أَهْلِي » (après « لَمَّا اسْتُخْلِفَ أَبُو بَكْرٍ ») | al-Bukhari 2070 ('A'isha), livre 34 n° 23 | Sahih | Lu : https://sunnah.com/bukhari:2070 |
| 1 | Science des lignées | « فَإِنَّ أَبَا بَكْرٍ أَعْلَمُ قُرَيْشٍ بِأَنْسَابِهَا » (le Prophète ﷺ à Hassan) | Muslim 2490 ('A'isha), chapitre des mérites de Hassan | Sahih | Lu : https://hadithunlocked.com/muslim:2490 (sunnah.com/muslim:2490 : accès refusé) |
| 1 | Paroles d'Ibn ad-Dughunna, « سَيِّدُ الْقَارَةِ » | « إِنَّكَ تَكْسِبُ الْمَعْدُومَ، وَتَصِلُ الرَّحِمَ وَتَحْمِلُ الْكَلَّ، وَتَقْرِي الضَّيْفَ، وَتُعِينُ عَلَى نَوَائِبِ الْحَقِّ » ; « إِنَّ مِثْلَكَ يَا أَبَا بَكْرٍ لاَ يَخْرُجُ وَلاَ يُخْرَجُ » | al-Bukhari 3905 ('A'isha), livre 63 n° 130 (aussi 2297, non relu) | Sahih | Lu : https://sunnah.com/bukhari:3905 |
| 1 | Mêmes qualités chez Khadija | « إِنَّكَ لَتَصِلُ الرَّحِمَ، وَتَحْمِلُ الْكَلَّ، وَتَكْسِبُ الْمَعْدُومَ، وَتَقْرِي الضَّيْفَ، وَتُعِينُ عَلَى نَوَائِبِ الْحَقِّ » | al-Bukhari 3 | Sahih. Rapprochement fait par al-Halabi : « بتلك الأوصاف الجليلة المساوية لما وصفت به خديجة النبي ﷺ » (as-Sira al-Halabiyya 1/427) | Lu : https://sunnah.com/bukhari:3 ; https://shamela.ws/book/9873/425 |
| 1 | Visites quotidiennes | « طَرَفَيِ النَّهَارِ بُكْرَةً وَعَشِيَّةً » | al-Bukhari 3905 | Sahih | Lu (même page) |
| 2 | Premier homme libre | « وهو أول رجل حر أسلم وصدق النبي » | Avis répandu (harmonisation classique : Khadija, Abou Bakr, 'Ali, Zayd) | Présenté « selon l'avis le plus répandu » | Lu : aljazeera.net (ci-dessus) |
| 2 | 'Ammar | « رَأَيْتُ رَسُولَ اللَّهِ ﷺ وَمَا مَعَهُ إِلاَّ خَمْسَةُ أَعْبُدٍ وَامْرَأَتَانِ وَأَبُو بَكْرٍ » | al-Bukhari 3660, livre 62 n° 12 | Sahih | Lu : https://sunnah.com/bukhari:3660 |
| 2 | « Il dit vrai » | « إِنَّ اللَّهَ بَعَثَنِي إِلَيْكُمْ فَقُلْتُمْ كَذَبْتَ » + « وَقَالَ أَبُو بَكْرٍ صَدَقَ. وَوَاسَانِي بِنَفْسِهِ وَمَالِهِ، فَهَلْ أَنْتُمْ تَارِكُو لِي صَاحِبِي » | al-Bukhari 3661 (Abu ad-Darda'), livre 62 n° 13 | Sahih | Lu : https://sunnah.com/bukhari:3661 |
| 2 | Bilal, « أَحَدٌ أَحَدٌ » | « أَوَّلَ مَنْ أَظْهَرَ إِسْلاَمَهُ سَبْعَةٌ » ; « فَإِنَّهُ قَدْ هَانَتْ عَلَيْهِ نَفْسُهُ فِي اللَّهِ » ; il répète « أَحَدٌ أَحَدٌ » | Ibn Majah 150 (Ibn Mas'ud) | Hasan (Darussalam, affiché sur sunnah.com). Le jugement d'al-Albani n'a **pas** été lu | Lu : https://sunnah.com/ibnmajah:150 |
| 2 | Bilal affranchi | « أَبُو بَكْرٍ سَيِّدُنَا وَأَعْتَقَ سَيِّدَنَا » (يعني بلالا) | al-Bukhari 3754 (Jabir), livre 62 n° 99 | Sahih | Lu : https://sunnah.com/bukhari:3754 |
| 3 | Isra' | — | Coran 17:1 (non affiché) | Certain | Non relu (verset ni affiché ni lu) |
| 3 | Récit de l'Isra' et du surnom | « لَئِن كان قال ذلك لقد صَدَق » ; « فلذلك سُمّي أبو بكر الصِّدِّيق » ('A'isha, par Ma'mar, az-Zuhri, 'Urwa) | al-Hakim, al-Mustadrak n° 4455 (numérotation en.tohed ; 4407 dans d'autres éditions) ; al-Bayhaqi, Dala'il 2/361 | Al-Hakim : « هذا حديث صحيح الإسناد، ولم يُخرجاه » ; adh-Dhahabi : « صحيح ». L'édition en.tohed juge la version reliée faible (Muhammad ibn Kathir as-San'ani, « لين الحديث ») et retient une version mursal. Al-Albani : sahih (as-Silsila as-Sahiha 306), **lu seulement sur un site secondaire** | Lu : https://en.tohed.com/hadith/mustadrak-hakim/chapter/2756/sub/76110/ ; https://www.abuaminaelias.com/dailyhadithonline/2014/01/22/abu-bakr-becomes-al-siddiq/ ; dorar.net en erreur |
| 3 | Uhud | « صَعِدَ أُحُدًا وَأَبُو بَكْرٍ وَعُمَرُ وَعُثْمَانُ فَرَجَفَ بِهِمْ » ; « اثْبُتْ أُحُدُ فَإِنَّمَا عَلَيْكَ نَبِيٌّ وَصِدِّيقٌ وَشَهِيدَانِ » | al-Bukhari 3675 (Anas), livre 62 n° 25 | Sahih | Lu : https://sunnah.com/bukhari:3675 |
| 4 | « La compagnie ? — Oui » ; 3 nuits à Thawr | « الصَّحَابَةُ » / « نَعَمْ » ; « فَكَمَنَا فِيهِ ثَلاَثَ لَيَالٍ » | al-Bukhari 3905 | Sahih | Lu (même page) |
| 4 | « Deux dont Allah est le troisième » | « لَوْ أَنَّ أَحَدَهُمْ نَظَرَ تَحْتَ قَدَمَيْهِ لأَبْصَرَنَا. فَقَالَ: مَا ظَنُّكَ يَا أَبَا بَكْرٍ بِاثْنَيْنِ اللَّهُ ثَالِثُهُمَا » | al-Bukhari 3653 (livre 62 n° 5, « باب مناقب المهاجرين ») ; Muslim 2381 (Anas d'après Abou Bakr, livre 44 n° 1) | Sahih, muttafaq 'alayh | Lu : https://sunnah.com/bukhari:3653 ; https://sunnah.com/muslim:2381 |
| 4 | Coran 9:40 (affiché, traduction lue) | quran.com : « ثَانِىَ ٱثْنَيْنِ إِذْ هُمَا فِى ٱلْغَارِ إِذْ يَقُولُ لِصَـٰحِبِهِۦ لَا تَحْزَنْ إِنَّ ٱللَّهَ مَعَنَا » ; affiché en graphie courante « ثَانِيَ اثْنَيْنِ إِذْ هُمَا فِي الْغَارِ إِذْ يَقُولُ لِصَاحِبِهِ لَا تَحْزَنْ إِنَّ اللَّهَ مَعَنَا » | Coran 9:40 | — | Lu : https://quran.com/9/40/tafsirs |
| 5 | Le baiser, « طِبْتَ حَيًّا وَمَيِّتًا », « أَيُّهَا الْحَالِفُ عَلَى رِسْلِكَ » | « فَكَشَفَ عَنْ رَسُولِ اللَّهِ ﷺ فَقَبَّلَهُ » ; « لَا يُذِيقُكَ اللَّهُ الْمَوْتَتَيْنِ أَبَدًا » | al-Bukhari 3667 ('A'isha, par 'Urwa) | Sahih | Lu : https://en.tohed.com/hadith/bukhari/3667 |
| 5 | Le discours, versets, allégeance | « ألا من كان يعبد محمدا ﷺ فإن محمدا قد مات » ; récite 39:30 et 3:144 ; « فبايعه عمر وبايعه الناس » | al-Bukhari 3668 | Sahih | Lu : https://en.tohed.com/hadith/bukhari/3668 ; suite « وَمَنْ كَانَ يَعْبُدُ اللَّهَ فَإِنَّ اللَّهَ حَيٌّ لَا يَمُوتُ » lue aussi |
| 5 | Compilation du Coran | « إِنَّ الْقَتْلَ قَدِ اسْتَحَرَّ يَوْمَ الْيَمَامَةِ بِقُرَّاءِ الْقُرْآنِ » ; « وَإِنِّي أَرَى أَنْ تَأْمُرَ بِجَمْعِ الْقُرْآنِ » ; « إِنَّكَ رَجُلٌ شَابٌّ عَاقِلٌ لاَ نَتَّهِمُكَ » ; « لَوْ كَلَّفُونِي نَقْلَ جَبَلٍ مِنَ الْجِبَالِ » ; « فَكَانَتِ الصُّحُفُ عِنْدَ أَبِي بَكْرٍ حَتَّى تَوَفَّاهُ اللَّهُ » | al-Bukhari 4986 (Zayd ibn Thabit), livre 66 n° 8 | Sahih | Lu : https://sunnah.com/bukhari:4986 |
| 6 | Tout donner | « الْيَوْمَ أَسْبِقُ أَبَا بَكْرٍ » ; « فَجِئْتُ بِنِصْفِ مَالِي » ; « مَا أَبْقَيْتَ لِأَهْلِكَ » ; « أَبْقَيْتُ لَهُمُ اللَّهَ وَرَسُولَهُ » ; « لاَ أَسْبِقُهُ إِلَى شَيْءٍ أَبَدًا » | at-Tirmidhi 3675 ('Umar, par Zayd ibn Aslam, Aslam, Hisham ibn Sa'd) ; Abu Dawud 1678 | At-Tirmidhi : « هَذَا حَدِيثٌ حَسَنٌ صَحِيحٌ ». Al-Albani : hasan ; Zubayr 'Ali Za'i : hasan ; Ibn al-Mulaqqin : sahih ; al-Hakim : sahih selon les conditions de Muslim ; Ibn Hazm l'a critiqué (Hisham ibn Sa'd) | Lu : https://hadithunlocked.com/tirmidhi:3675 (sunnah.com/tirmidhi:3675 en erreur). Attention : « لا أسابقك » est la formule d'Abu Dawud ; at-Tirmidhi dit « لاَ أَسْبِقُهُ » (formule affichée) |
| 6 | Califat ≈ 2 ans, désignation de 'Umar, mort en 13 H | « ووصى أبو بكر … بالخلافة لعمر بن الخطاب » ; « توفى أبو بكر ليلة الثلاثاء الثاني والعشرين من جمادى الآخرة في السنة الثالثة عشرة من الهجرة » ; « ودفن إلى جوار الرسول ﷺ » | Histoire consensuelle | Consensuel | Lu : aljazeera.net ; fiqh.islamonline.net |
| 6 | 63 ans | « The Prophet died at 63 … so was the case with Abu Bakr … Umar » | Muslim 2348 (Anas), livre 43 n° 149 | Sahih | Lu (traduction seulement, la page n'affiche pas l'arabe) : https://sunnah.com/muslim:2348 |
| 6 | Enterré auprès du Prophète ﷺ | « أَنْ أُدْفَنَ مَعَ صَاحِبَىَّ » ; 'A'isha : « كُنْتُ أُرِيدُهُ لِنَفْسِي، فَلأُوثِرَنَّهُ الْيَوْمَ عَلَى نَفْسِي » | al-Bukhari 1392, livre 23 n° 146 | Sahih | Lu : https://www.sunnah.com/bukhari:1392 (cité seulement dans `sources`) |

## Récits écartés, et pourquoi

| Récit (brouillon ou populaire) | Décision | Motif |
|---|---|---|
| « Il ne s'est jamais prosterné devant une idole », « il s'était interdit l'alcool » (ép. 1 du brouillon) | Retiré | Récits d'Ibn 'Asakir et d'Abu Nu'aym, chaînes discutées (note du brouillon lui-même). Non vérifié en ligne. |
| Son nom d'avant l'islam « 'Abd al-Ka'ba », changé par le Prophète ﷺ | Non utilisé | Lu seulement dans un article (islamonline) sans chaîne ; non vérifié. |
| Bilal écrasé sous une pierre brûlante ; prix de son rachat | Retiré | Sira d'Ibn Ishaq, chaîne non vérifiée. Gardé : torture + « أحد أحد » (Ibn Majah 150, hasan) et l'affranchissement (al-Bukhari 3754). |
| Abou Bakr fait entrer 'Uthman, Talha, etc. dans l'islam (brouillon ép. 2) | Retiré | Rapport d'Ibn Ishaq, non vérifié ; et budget de mots. |
| « Il répond sans hésiter une seconde » | Retiré | Formule sans source. |
| Récit de l'Isra' présenté comme certain (brouillon ép. 3) | Gardé avec son jugement | Dit « selon un récit d'al-Hakim », jugement d'al-Hakim/adh-Dhahabi, puis « d'autres savants la jugent fragile ». La phrase longue (« je le crois pour les nouvelles du ciel ») n'a pas été relue en arabe : non utilisée. Fondement certain du surnom : al-Bukhari 3675 (« صِدِّيقٌ »). |
| « Abou Bakr pleura de joie » (brouillon ép. 4) | Retiré | Ibn Ishaq / Ibn Hicham, chaîne non sûre (consigne). |
| L'araignée et les colombes devant la grotte | Non utilisé | Chaînes faibles (connu ; non revérifié ici). |
| « Il chuchote » (brouillon ép. 4) | Retiré | Détail non présent dans le hadith. |
| Récitation de 3:144 à l'oral (brouillon ép. 5) | Retiré | Le Coran n'est jamais lu par la voix. Versets 39:30 et 3:144 seulement cités dans la `source` de la citation. |
| Guerres de la ridda (brouillon ép. 5) | Non utilisé | Budget de mots ; al-Bukhari 1399-1400 non relu. Sujet possible pour un autre épisode. |
| « Muhammad n'est qu'un messager » lu en traduction | Non utilisé | Pour éviter d'insérer « paix et salut sur lui » dans un verset. |

## Pages bloquées ou en erreur
- sunnah.com (accès direct sans recherche préalable) : refusé pour muslim:2490, bukhari:3754, bukhari:3661 au premier essai ; 3754 et 3661 lus ensuite via les liens de recherche.
- sunnah.com/tirmidhi:3675 et sunnah.com/bukhari/23/146 : erreur du site (lus sur hadithunlocked.com et www.sunnah.com).
- dorar.net (h/fwbmTpx8, history/event/168), audio.islamweb.net, alukah.net : erreur du site.
- CTAN (textes des hadiths en LaTeX) : refusé par le proxy.

## Non vérifiés dans cette session (aucun n'est dit à l'oral comme citation)
- Coran 17:1 (Isra') : seulement nommé (« l'Isra' »), sans verset.
- al-Bukhari 2297 (doublon d'Ibn ad-Dughunna), al-Bukhari 3886 (Quraych dément l'Isra'), Abu Dawud 1678 (texte), jugement d'al-Albani sur Ibn Majah 150, Silsila Sahiha 306 (lue via un site secondaire).
