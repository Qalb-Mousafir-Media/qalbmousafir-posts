# Relecture religieuse — « Les Compagnons », série 'Uthman ibn 'Affan (épisodes 1 à 6)

Relecteur indépendant (sunnite, toutes écoles), 28/11/2026. Je n'ai pas écrit ces scripts.
Fichiers relus : `episodes/comp_uthman1.json` … `comp_uthman6.json`, avec la recherche de l'auteur (`docs/COMPAGNONS_UTHMAN_RECHERCHE.md`).
Copies d'origine : `episodes/comp_uthmanN.orig.json` (N = 1 à 6). `comp_uthman4.json` n'a pas été modifié.
Aucun autre fichier n'a été modifié, et rien n'a été commité. `make_textes.py` n'a pas été touché. Aucun mot arabe nouveau n'apparaît dans la narration : la liste de balisage de la recherche reste valable (« Quraych » y figure déjà).

## Synthèse

**Série publiable après les corrections ci-dessous** (déjà appliquées). Tous les hadiths utilisés sont authentiques (al-Bukhari, Muslim) ou hasan/sahih avec jugement indiqué (at-Tirmidhi 3701, 3703, 3711). Les textes arabes affichés que j'ai pu lire sont exacts. Aucune citation inventée. Aucune parole faible n'est attribuée au Prophète ﷺ.

Les corrections portent sur quatre choses :
- **Attribution honnête** : Ibn Ishaq (ép. 1), Ruqayya (ép. 2), al-Bukhari 2778 mu'allaq (ép. 3), six membres de la choura (ép. 5).
- **Une exagération** : « a tout mis » (ép. 1).
- **Un détail au jugement non confirmé** : le Mushaf sur les genoux (ép. 6). Je l'ai retiré.
- **L'outro** de l'ép. 6, alignée sur le titre de `comp_ali1`.

| Ép. | Titre | Verdict | Mots (espaces) | Légende max |
|---|---|---|---|---|
| 1 | 'Uthman ibn 'Affan : le riche qui a répondu à l'appel | Publiable après 2 corrections | 190 | 87 |
| 2 | Dhu an-Nurayn : l'homme aux deux lumières | Publiable après 2 corrections | 189 | 82 |
| 3 | Le puits de Ruma et l'armée de la difficulté | Publiable après 4 corrections | 190 | 87 |
| 4 | Al-Haya' : la pudeur que les anges respectent | **Publiable tel quel** | 182 | 83 |
| 5 | Le calife et le Mushaf | Publiable après 4 corrections | 190 | 86 |
| 6 | Le Paradis, avec une épreuve | Publiable après 3 corrections | 190 | 86 |

Contrôles techniques après correction (script) :
- Les 6 JSON sont valides et `tts` = `narration` partout.
- Aucun ﷺ dans `narration`, `tts` ni `subtitle`, et aucun collé à une ponctuation. Un ﷺ suivi d'une virgule, introduit par ma première version de la légende ép. 2 scène 4, a été retiré.
- Toutes les légendes font 90 caractères au plus. Tous les décors sont autorisés. Aucun champ `text`.
- Narration entre 182 et 190 mots (mots séparés par des espaces).
- Deux scènes consécutives `lanterne` dans l'ép. 4 (scènes 3-4) : c'est permis, elles s'enchaînent sans coupure. C'est voulu, puisque la scène se passe dans la même pièce.
- Vocalisation : tout l'arabe affiché est vocalisé. Seule exception : « اللهُ » dans رَضِيَ اللهُ عَنْهُ (ép. 1), graphie usuelle déjà acceptée dans comp1.

## Formules (toute la série)
- **« paix et salut sur lui »** suit chaque mention orale du Prophète (« le Prophète », « Son Messager », « le Messager d'Allah »). Quand il est désigné ensuite par « il » (ép. 4 scène 6, ép. 6 scène 5), la formule n'est pas répétée. C'est conforme.
- **« qu'Allah l'agrée / les agrée »** est dit à la première mention de chaque Compagnon : 'Uthman dans chaque hook, Abou Bakr, Ruqayya, Umm Kulthum, 'A'isha, 'Umar, 'Abd ar-Rahman ibn 'Awf, Hudhayfa, Hafsa, Zayd et les trois copistes, Abou Musa, et 'Ali dans l'outro. C'est conforme.
- **« Allah, exalté soit-Il »** n'apparaît dans aucun épisode, donc jamais plus d'une fois.
- **Coran** : aucun verset n'est lu ni affiché. Le verset 2:137 de l'ép. 6 n'a jamais été cité, et il est maintenant retiré des sources utilisées.
- **Ton** : aucun Compagnon n'est accusé, aucune polémique, aucun personnage n'est décrit visuellement.

## Vérification des sources

| Ép. | Point | Texte vérifié | Référence | Jugement | URL lue par moi |
|---|---|---|---|---|---|
| 1, 2 | Paroles de 'Uthman | « كنت ممن استجاب لله ولرسوله » ; « ثم هاجرت هجرتين » ; « ونلت صهر رسول الله » ; « وبايعته، فوالله ما عصيته ولا غششته » | al-Bukhari 3927 (Manaqib al-Ansar), d'après 'Ubaydullah ibn 'Adi ibn al-Khiyar | Sahih | https://hadithprophet.com/hadith-34587.html (sunnah.com/bukhari:3927 : permission non accordée) |
| 1 | Islam par l'appel d'Abou Bakr | « فيما بلغني » (Ibn Ishaq, chez Ibn Kathir) | al-Bidaya 3/29 | Rapport d'historien sans isnad. **Non relu par moi** : je reprends la lecture de l'auteur (shamela.ws/book/23708/722) | — |
| 2 | Badr, la fille malade | « إِنَّ لَكَ أَجْرَ رَجُلٍ مِمَّنْ شَهِدَ بَدْرًا وَسَهْمَهُ » ; la fille n'est **pas nommée** | al-Bukhari 3698 (Ibn 'Umar) | Sahih | https://sunnah.com/bukhari:3698 |
| 2 | Bay'at ar-Ridwan (en réserve) | « هَذِهِ يَدُ عُثْمَانَ » | al-Bukhari 3698 | Sahih | https://sunnah.com/bukhari:3698 |
| 3 | Eau douce, achat de Ruma, armée équipée | « ليس بها ماء يستعذب غير بئر رومة » ; « من يشتري بئر رومة… » ; « فاشتريتها من صلب مالي » ; « جهزت جيش العسرة من مالي ». **Pas de promesse du Paradis pour l'armée** dans ce texte | at-Tirmidhi 3703 | « hasan » selon at-Tirmidhi et Darussalam | https://sunnah.com/tirmidhi:3703 |
| 3 | « Qui creuse Ruma aura le Paradis » ; « qui équipe l'armée de la difficulté aura le Paradis » ; « فصدقوه » | Arabe : « وَقَالَ عَبْدَانُ أَخْبَرَنِي أَبِي، عَنْ شُعْبَةَ… » ; le verbe est **creuser** (حفر) ; la traduction ajoute « (buy and) » | al-Bukhari 2778 (Wasaya) | Dans le Sahih, mais **mu'allaq** (« qala 'Abdan », sans « haddathana ») | https://sunnah.com/bukhari:2778 ; https://quranx.com/Hadith/Bukhari/DarusSalam/Hadith-2778 |
| 3 | Mille dinars | « جاء عثمان… بألف دينار… فنثرها في حجره » ; « ما ضر عثمان ما عمل بعد اليوم » (deux fois) | at-Tirmidhi 3701 ('Abd ar-Rahman ibn Samura) | At-Tirmidhi : « حسن غريب من هذا الوجه » ; al-Albani : hasan (Sahih at-Tirmidhi 3701) | https://surahquran.com/Hadith-29393.html ; https://hadithprophet.com/hadith-61912.html (sunnah.com/tirmidhi:3701 : permission non accordée) |
| 4 | La pudeur des anges | « كاشفًا عن فخذيه أو ساقيه » ; il s'assoit et arrange ses vêtements pour 'Uthman, pas pour Abou Bakr ni 'Umar ; « ألا أستحي من رجل تستحي منه الملائكة » ; le narrateur précise : « ولا أقول ذلك في يوم واحد » | Muslim 2401 ('A'isha) | Sahih | https://sunnah.com/muslim:2401 |
| 4 | « إِنَّ عُثْمَانَ رَجُلٌ حَيِيٌّ » | **Non relu par moi** (lu par l'auteur sur tohed et surahquran) | Muslim 2402 | Sahih | — |
| 5 | Choura | « فَلَمْ أَرَهُمْ يَعْدِلُونَ بِعُثْمَانَ » ; « فَبَايَعَهُ عَبْدُ الرَّحْمَنِ، وَبَايَعَهُ النَّاسُ الْمُهَاجِرُونَ وَالأَنْصَارُ… » ; « تلك الليالي ». Le nombre six n'est donné que dans une parenthèse de la traduction anglaise | al-Bukhari 7207 (al-Miswar) | Sahih | https://sunnah.com/bukhari:7207 |
| 5 | Les six nommés par 'Umar | Déjà vérifié dans RELECTURE_COMP1 (tohed) | al-Bukhari 3700 | Sahih | https://en.tohed.com/hadith/bukhari/3700/ (lecture de la relecture comp1) |
| 5 | Collecte du Mushaf | « الرهط القرشيين الثلاثة » : 'Abdallah ibn az-Zubayr, Sa'id ibn al-'As, 'Abd ar-Rahman ibn al-Harith ibn Hisham, avec Zayd ibn Thabit | al-Bukhari 4987 (Anas) | Sahih | https://en.tohed.com/hadith/bukhari/4987 |
| 6 | Annonce du Paradis avec une épreuve | « ائْذَنْ لَهُ » ; « عَلَى بَلْوَى سَتُصِيبُهُ » : texte affiché exact | al-Bukhari 3695 (Abou Musa) | Sahih | https://en.tohed.com/hadith/bukhari/3695/ ; https://sunnah.com/bukhari:3695 (anglais) |
| 6 | Réponse de 'Uthman | « افْتَحْ لَهُ وَبَشِّرْهُ بِالْجَنَّةِ عَلَى بَلْوَى تُصِيبُهُ » ; « فَحَمِدَ اللَّهَ، ثُمَّ قَالَ: اللَّهُ الْمُسْتَعَانُ » | al-Bukhari 3693 | Sahih | https://en.tohed.com/hadith/bukhari/3693/ |
| 6 | Uhud tremble | Le Prophète ﷺ y monte avec Abou Bakr, 'Umar et 'Uthman ; « اثْبُتْ أُحُدُ فَإِنَّمَا عَلَيْكَ نَبِيٌّ وَصِدِّيقٌ وَشَهِيدَانِ » | al-Bukhari 3675 (Anas) | Sahih | https://sunnah.com/bukhari:3675 |
| 6 | Le jour du siège | « إِنَّ رَسُولَ اللَّهِ ﷺ قَدْ عَهِدَ إِلَىَّ عَهْدًا فَأَنَا صَابِرٌ عَلَيْهِ » (Abou Sahla, « يوم الدار ») | at-Tirmidhi 3711 | « hasan sahih » selon at-Tirmidhi ; sahih selon Darussalam | https://sunnah.com/tirmidhi:3711 |
| 6 | Siège et martyre | Vendredi 12 dhu al-hijja 35 H ; siège de 40 jours ; Ibn Kathir : « لا يصح عن أحد من الصحابة أنه رضي بقتل عثمان » ; les rapports qui nomment des Compagnons ne sont pas authentiques | islamqa 239015 | Fait historique | https://islamqa.info/ar/answers/239015 |
| 6 | Le Mushaf sur les genoux | « ورأينا المصحف الذي قتل وهو في حَجره » ; « روى الإمام أحمد في فضائل الصحابة (1/501) بإسناد صحيح » | 'Amra bint Arta'a, Ahmad, Fada'il as-Sahaba | Islamqa dit « بإسناد صحيح » **sans nommer le savant** qui l'a jugé. Je n'ai trouvé aucune confirmation indépendante : dorar.net est en erreur et la recherche n'a rien donné de fiable | https://islamqa.info/ar/answers/239015 |

Généalogie et sira (ép. 1 et 2) : la mère, Arwa bint Kurayz, est fille d'al-Bayda' bint 'Abd al-Muttalib, donc cousine du Prophète ﷺ. Les deux hijras, le mariage avec Ruqayya puis avec Umm Kulthum, et la mort de Ruqayya au moment de Badr sont des faits historiques admis. **Non relu par moi** : je reprends la lecture de l'auteur (islamonline). Ils sont de toute façon consensuels.

## Points ouverts par l'auteur : décisions

1. **Ép. 1, l'islam par l'appel d'Abou Bakr (Ibn Ishaq).** Gardé, mais l'attribution est déplacée en **tête** de phrase, à l'oral comme dans la légende : « Selon l'historien Ibn Ishaq, … ». Avant, elle venait à la fin (« …, rapporte l'historien Ibn Ishaq ») et l'auditeur avait déjà reçu l'information comme un fait.
2. **Ép. 3, al-Bukhari 2778 est mu'allaq.** À l'oral : « Rapporté par al-Bukhari, sans chaîne complète, et at-Tirmidhi ». La promesse du Paradis pour l'armée ne vient que de 2778. Le fait que 'Uthman a équipé l'armée vient aussi de Tirmidhi 3703 (hasan). Al-Bukhari 2778 est retiré de la légende sur **l'achat** du puits, car il dit « creuser », pas « acheter ».
3. **Ép. 2, Ruqayya.** Le hadith ne la nomme pas. La scène de Badr dit maintenant « son épouse », et sa légende cite al-Bukhari 3698 sans nom. Le nom et la mort de Ruqayya sont dits « selon les historiens » (scène 6). Le mariage avec Ruqayya à La Mecque (scène 2) reste raconté sans réserve : c'est un fait historique admis, et il n'est attribué à aucun hadith.
4. **Ép. 6, « le Mushaf sur les genoux ».** **Retiré.** Le seul jugement lu (islamqa) ne nomme pas son auteur, et je n'ai pu le vérifier nulle part ailleurs. La consigne était de ne garder le détail que si la chaîne était réellement jugée authentique. Le script dit maintenant « Il est tué chez lui, martyr : l'épreuve annoncée ». C'est certain, et cela s'appuie sur le hadith d'Uhud (« deux martyrs »).

## Corrections appliquées (avant → après, pourquoi)

### Épisode 1
1. **Hook, narration**
   - Avant : « …a tout mis au service de l'islam. »
   - Après : « …a mis sa fortune au service de l'islam. »
   - Pourquoi : « tout » est une exagération. Celui qui a donné tout son bien, c'est Abou Bakr.
2. **Scène 4, narration et légende**
   - Avant : « Quand Abou Bakr… 'Uthman est parmi les premiers à répondre, rapporte l'historien Ibn Ishaq. » (légende : « Parmi les premiers à répondre à l'appel d'Abou Bakr (Ibn Ishaq, historien) »)
   - Après : « Selon l'historien Ibn Ishaq, quand Abou Bakr, qu'Allah l'agrée, appelle ses proches de confiance à l'islam, 'Uthman est parmi les premiers à répondre. » (légende : « Selon l'historien Ibn Ishaq, il est parmi les premiers à répondre à l'appel d'Abou Bakr »)
   - Pourquoi : point ouvert 1.

### Épisode 2
3. **Scène 4, narration et légende**
   - Avant : « Mais Ruqayya est malade… » (légende : « …mais Ruqayya est malade (al-Bukhari 3698) »)
   - Après : « Mais son épouse est malade… » (légende : « …mais son épouse est malade (al-Bukhari 3698) »)
   - Pourquoi : le hadith ne la nomme pas (point ouvert 3).
4. **Scène 6, narration et légende**
   - Avant : « Ruqayya meurt à ce moment-là. »
   - Après : « Ruqayya meurt à ce moment-là, selon les historiens. » (légende : « Ruqayya meurt (selon les historiens) ; … »)
   - Pourquoi : même raison.
   - Les `sources` le précisent aussi.

### Épisode 3
5. **Scène 4, légende**
   - Avant : « (at-Tirmidhi 3703 ; al-Bukhari 2778) »
   - Après : « (at-Tirmidhi 3703, hasan) »
   - Pourquoi : 2778 dit « creuser », pas « acheter ».
6. **Scène 6, narration et légende**
   - Avant : « Rapporté par al-Bukhari. » (légende : « (al-Bukhari 2778) »)
   - Après : « Rapporté par al-Bukhari, sans chaîne complète, et at-Tirmidhi. » (légende : « (al-Bukhari 2778 ; at-Tirmidhi 3703) »)
   - Pourquoi : point ouvert 2.
7. **Scène 5, narration**
   - Avant : « …loin, en pleine chaleur, avec peu de moyens : … »
   - Après : « …loin, en pleine chaleur : … »
   - Pourquoi : il fallait des mots pour la correction 6 (limite de 190). Le sens reste.
8. **Scène 7, narration**
   - Avant : « dit alors : »
   - Après : « dit : »
   - Pourquoi : même raison.
   - Les `sources` sont complétées : seul 2778 contient la promesse, et il est mu'allaq.

### Épisode 4
Aucune correction. Le récit suit fidèlement Muslim 2401. « Une partie de sa jambe » est une formule pudique et exacte pour « فخذيه أو ساقيه ». « 'A'isha lui demande pourquoi » rend fidèlement sa remarque après le départ de 'Uthman.

### Épisode 5
9. **Hook, sous-titre**
   - Avant : « Une seule copie pour toute la communauté »
   - Après : « Un même Mushaf pour toute la communauté »
   - Pourquoi : plusieurs copies ont été envoyées (« إلى كل أفق بمصحف »). « Une seule copie » est inexact et contredit la scène 8.
10. **Scène 2, légende**
    - Avant : « (al-Bukhari 7207) »
    - Après : « (al-Bukhari 3700) »
    - Pourquoi : 7207 ne donne pas le nombre six dans l'arabe. 3700 nomme les six.
11. **Scène 7, narration et légende**
    - Avant : « Zayd ibn Thabit et trois autres Compagnons » (légende : « …Zayd ibn Thabit et trois autres »)
    - Après : « Zayd ibn Thabit et trois hommes de Quraych » (légende : « …Zayd et trois Qurayshites »)
    - Pourquoi : c'est la formule du hadith (« الرهط القرشيين الثلاثة »). Le statut de Compagnon de 'Abd ar-Rahman ibn al-Harith ibn Hisham, enfant à la mort du Prophète ﷺ, est discuté. « qu'Allah les agrée » reste correct.
12. **Scène 5, narration**
    - Avant : « s'étend loin, jusqu'en… »
    - Après : « s'étend jusqu'en… »
    - Pourquoi : il fallait des mots pour la correction 11.

### Épisode 6
13. **Scène 5 (Uhud), narration et légende**
    - Avant : « Sur le mont Uhud qui tremble, le Prophète… dit : … »
    - Après : « Uhud tremble sous le Prophète, paix et salut sur lui, Abou Bakr, 'Umar et 'Uthman. Il dit : … » (légende : « Le mont Uhud tremble : … »)
    - Pourquoi : sans les noms, l'auditeur ne comprend pas que 'Uthman est l'un des « deux martyrs » (point 5 de l'auteur). C'est le texte même d'al-Bukhari 3675.
14. **Scène 7, narration et légende**
    - Avant : « Il est tué chez lui, le Mushaf sur les genoux, selon un récit authentique : l'épreuve annoncée. » (légende : « …le Mushaf sur les genoux (Ahmad, Fada'il as-Sahaba) »)
    - Après : « Il est tué chez lui, martyr : l'épreuve annoncée. » (légende : « Il est tué chez lui, à Médine, et meurt martyr : l'épreuve annoncée »)
    - Pourquoi : point ouvert 4. La fitna tient en deux phrases sobres (le siège par des rebelles en l'an 35, puis le martyre). Aucun assaillant n'est nommé et aucun Compagnon n'est mis en cause.
    - Les `sources` indiquent maintenant que ce récit n'est pas utilisé.
15. **Outro**
    - Avant : `next_title` « 'Ali ibn Abi Talib » ; narration « Prochain épisode : 'Ali ibn Abi Talib, qu'Allah l'agrée. … »
    - Après : `next_title` « 'Ali : le premier enfant à croire » ; narration « Prochain épisode : 'Ali ibn Abi Talib, qu'Allah l'agrée, le premier enfant à croire. Abonne-toi pour ne pas le rater ! »
    - Pourquoi : demande du coordinateur, alignée sur le titre réel de `comp_ali1` (« 'Ali : le premier enfant à croire »). `next_arabic` est inchangé.

## Points pour Karim
1. **Ép. 6, Mushaf** : je l'ai retiré par prudence. Pour le rétablir, il faudrait d'abord trouver le jugement nommé d'un muhaddith : celui du muhaqqiq de Fada'il as-Sahaba, ou un autre savant. Formule possible ensuite : « le Mushaf près de lui, selon un récit que des savants jugent authentique ».
2. **Ép. 3, « sans chaîne complète »** : la formule est honnête mais un peu technique pour des débutants. Une alternative tout aussi exacte : retirer al-Bukhari de l'oral et dire seulement la promesse « selon un récit d'al-Bukhari », ou s'appuyer sur at-Tirmidhi 3699 (hasan sahih gharib, à ma connaissance, avec la promesse sur l'armée de la difficulté). **Je n'ai pas pu le lire** : sunnah.com/tirmidhi:3699, permission non accordée.
3. **Ép. 5 → 6** : l'outro de l'ép. 5 affiche « عَلَى بَلْوَى تُصِيبُهُ » (version d'al-Bukhari 3693), et le quote de l'ép. 6 affiche « سَتُصِيبُهُ » (3695). Les deux sont exacts. Vous pouvez les harmoniser si vous voulez. Non modifié.
4. **Budget de mots** : les épisodes 1, 3, 5 et 6 sont à 190 mots, et l'ép. 2 à 189. Toute phrase ajoutée devra en remplacer une autre.
5. **Leçons finales** : aucune ne pose problème. Elles sont formulées comme des conseils et ne sont pas présentées comme des textes.
6. **Ép. 6, scène 5** : « Il dit » désigne le Prophète ﷺ, nommé juste avant dans l'énumération. À l'écoute, c'est clair. Si vous préférez « Le Prophète dit », il faudra répéter la formule et couper deux mots ailleurs.
7. **Non relus par moi** (repris de l'auteur, sans objet de doute) : Ibn Ishaq chez Ibn Kathir (shamela), Muslim 2402, la notice islamonline (généalogie et mariages), al-Bukhari 3700 (repris de RELECTURE_COMP1).
8. **Pages bloquées ou en erreur pendant la relecture** :
   - Permission non accordée à temps : sunnah.com/bukhari:3927, sunnah.com/tirmidhi:3701, sunnah.com/tirmidhi:3699.
   - En erreur (client_error) : dorar.net, toutes les pages.
   - Les contenus de 3927 et 3701 ont été lus sur hadithprophet.com et surahquran.com.
