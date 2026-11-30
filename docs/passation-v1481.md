# Guitar Modal Morpher : passation v1481 → v1538

Fait suite à la passation v1478 (qui couvre jusqu'à la v1480).

> Validées par Jérémy : « Lumière en La » (v1485), « Un seul doigt bouge » (`rock-un-doigt-re`), « Cinq boîtes, un La » (`rock-cinq-boites-la`, modèle choisi pour les hongroises), Échelle hongroise 1/7 (`cin-echhong-lydien-2-6`, v1504 : « sonne juste, je l'aime bien »). Hongroises 2 à 5 en v1514 : « Mieux. On peut passer à autre chose. »

| Élément | Valeur |
|---|---|
| Artifact | slug `58b79e64-97a5-41f5-b199-4a0f02dc73f8`, public. Version en ligne **v1538** `1796029939-fdb6` (SHA `95ddb73d…`), v1537 `1796028590-f4a2`, v1536 `1796027400-6618`, v1535 `1796026037-352b`, v1533 `1796025196-e5d5` |
| GitHub | branche `Guitar`, **à jour en v1538**. v1526 = `057ca97` |
| Copie locale | `/home/claude/w/art1538.html` (identique à l'artifact) |

## Comment Jérémy écoute
**Sur son téléphone, toujours avec la nappe et le chœur.** Tester ainsi :
- `outils/verif-justesse.py` : pics hors accord, accord par accord, avec le bus responsable ;
- `outils/couches-actif.py` : niveaux en bande téléphone, **une couche à la fois** (~45 s par couche, timeout ≥ 200 s). Il ne montre donc pas l'effacement ;
- **`outils/tout-ensemble.py <art> <id> [s]`** : toutes les couches allumées comme Jérémy ; compte les appels nappe, chœur et Phrase, et la part du temps où l'effacement est bas. À lancer avant d'affirmer qu'une couche s'entend.

**Il aime une basse présente** : « devant la guitare » (≈ +2 à +3 dB au-dessus de la guitare en bande tél.).

**Attention, la mesure ne suffit pas pour la basse** : la Höfner de famille Jazz mesurait −21,7 dB en bande tél. sur Cycle par tierces, et Jérémy « n'entendait pas la basse ». Un son sans aigus (Höfner, synthé grave) peut mesurer fort et rester inaudible sur un haut-parleur de téléphone. Pour une basse grave, préférer un son enregistré avec `basseHarmoniques` (copie saturée 220-1800 Hz, v1286).

**Repères de niveau** (en bande tél.) : rythmique ≈ **−23,5 dB** depuis v1522 (Jérémy, HP et écouteurs : « vraiment trop faible » à −25 / −30 / −35), sax au niveau du Solo, basse ≈ −23 dB. Jérémy écoute aussi aux écouteurs ; il précisera « (HP) » ou « (écouteurs) », sans mention = haut-parleur.

**Vérifier une ligne de basse écrite** : journaliser `_playGridBass` en notes absolues. `rel` est compté depuis la basse grave de **chaque** accord : une approche chromatique écrite en `rel` peut tomber à une octave du but. Les sons de basse enregistrés jouent en plus une octave sous l'écrit (v1241), sauf avec `basseHauteurReelle`.

## À chaque grille refaite : mettre à jour les Nouveautés
Ajouter (ou remplacer) en tête de `const NOUVEAUTES=[` une ligne par grille refaite ou corrigée.

## Synchroniser GitHub avec l'artifact
Copie exacte, mêmes éditions en local, SHA-256 contre `list_files`, `outils/repo-depuis-artefact.py`, commit, `git -c push.negotiate=true push origin Guitar`.

**Calculer les éditions : `outils/editions.py ancien.html nouveau.html sortie.json`**. Le diff se fait par lignes ; le contexte s'élargit jusqu'à ce que chaque `old_text` soit unique, puis le script vérifie que ancien + éditions = nouveau. S'il renvoie `False`, c'est en général une ligne supprimée (il reste alors une ligne vide). Corriger cette édition à la main en y incluant la ligne voisine, puis revérifier. Ne jamais faire de difflib caractère par caractère sur le fichier de 14 Mo.

Copie de cette passation dans le dépôt : `docs/passation-v1481.md`.

## Shuffle : tri terminé (v1522)
- Jérémy a tout écouté : « on les garde toutes ». Les 36 entrées restantes de `SHUFFLE_ESSAI` sont figées dans leurs grilles (`feel:"shuffle"`, ou `groove:"shuffleBlues"` / `"shuffleHalf"` en remplaçant la valeur existante, plus `guitare:"electric"` sur Henderson). La liste est vide, le groupe a disparu, et l'ordre est revenu à `[nv, sh]`.
- Rythmique de ces 41 grilles mise à ≈ −23,5 dB : `rythmeDb` = valeur actuelle + (−23,5 − mesure), arrondi au demi-dB. `rock-tierce-hesite-la` (−20,6) n'a pas bougé. Manouche, Carlton, Deux Ré, Sixte et Cartoon étaient vers −34 / −35 (+10 à +12 dB). Mesures de contrôle : Minor swing −23,7, m7b5 −23,4, Deux Ré −24,1 → 11, Cartoon −25,3 → 12.
- **Publier une modification sur des dizaines de grilles** : `publish_files` avec le fichier local (`files:[{as:"index.html", path:…}]`, `base_version`, `shared_live:"public"`, `artifact_title`), au lieu de 40 éditions de 44 ko. Vérifier ensuite le SHA avec `list_files`.

**Cycle de tierces (v1519-v1520)**. Retours de Jérémy : « trop sages », basse « trop statique », puis « on n'entend pas la basse ».
- **Basse qui marche** : fondamentale, puis approche chromatique de l'accord suivant.
- **Tour 1, question-réponse** :
  - la guitare joue une cellule en triolet sur le temps 1 ;
  - le sax répond sur le temps 2 avec une tension qui glisse d'un demi-ton vers la tierce suivante.
- **Tour 2** :
  - le sax tient les notes-guides (7e → 3ce) ;
  - la guitare court en triolets et altérations, et finit sur la #11.
- Niveaux : `phraseDb:1.5` (sax −25,4 dB), `rythmeDb:10` (−25,1 dB), basse −23,0 dB en contrebasse (v1520).
- **v1521** (Jérémy, sur écouteurs) : `basseDb` −3 → 0, `soloDb` 5 → 2, `intro:1` (un tour de rythmique seule avant le Solo et le sax). Il écoute donc aussi parfois aux écouteurs.

## Échelles Metal : doigtés refaits (v1527)
Jérémy, sur v1526 : « Direct ça va pas. C'est quoi ces accords ? C'est pour quelqu'un qui a trois mains ? » Le solveur de v1526 donnait des cordes muettes au milieu (5-x-x-5-5-6, x-8-x-7-6-6) et une basse loin du reste. Jérémy a choisi : « formes simples, note tenue si possible ».

`outils/patch1527.py art1525.html art1526.html art1527.html`. `voix-tenue.py` est réécrit :
- **on repart des formes d'origine** de la grille, de vraies formes de guitariste en drop 3, comme 5-x-5-5-5-x ;
- **la note du mode n'est ajoutée en haut que si la main suit.** Deux façons : sur la corde suivante, ou à la place de la note du haut. Conditions :
  - au plus 3 cases d'écart ;
  - au plus 4 doigts, un barré à la plus petite case comptant pour un ;
  - la note ajoutée pas plus basse que le reste de la main ;
- **sinon `folkPlus`** (le midi de la note du mode, au-dessus de l'accord). La folk la joue aux rangs 4 de son arpège, aux temps 1,5 et 3. Moteur : `idx>=4 && gridChord.folkPlus` ;
- **accord de passage** : même forme, seule la basse change sur la même corde, à vide si possible. Si la main ne suit pas, pas de passage, et l'accord dure 8 temps (Solo : les deux bouts de phrase mis à la suite).

**Règle pour la suite : ne jamais publier un doigté sans vérifier** :
- pas de corde muette entre deux cordes jouées, sauf la forme drop 3 classique (A muette sous une basse sur la Mi) ;
- au plus 3 cases ;
- au plus 4 doigts.

**v1533** — Jérémy, sur v1532 : « c'est bien mieux ». Il demande la basse aux doigts enregistrée par défaut en Metal : `FAMILLE_BASSE_DEFAUT.metal = "fingerReel"` (c'était `"metal"`, toujours au menu). `metal-friedman-nuage` garde son `basseSon`. Niveaux en bande tél., ancienne → nouvelle :

| Grille | Avant | Après |
|---|---|---|
| Haendel | −18,6 | −19,9 |
| Polymétrie | −19,2 | −20,0 |
| Échelle phrygienne | −20,5 | −22,6 |
| Blast | — | −21,4 |

La basse reste devant la guitare (≈ −24/−25).

**v1532** — Jérémy : « j'aime bien toutes sauf le hongrois, qui sonne faux » (`metal-echhong-ultraphrygien`).
- **Cause 1** : la note du mode (Fa#) en haut de Fa maj7, et en haut de Solb maj7 au-dessus de son Fa, fait une neuvième mineure. Corrigé :
  - Solb maj7 revient à 2-x-3-3-2-x ;
  - Fa maj7 devient x-x-3-5-5-5, Fa maj7/Mi 0-x-3-5-5-5.
- **Cause 2** : la « même phrase » joue Réb contre le Do de Fa maj7, et Fa ou Do contre Fa#7. Les Solos sont réécrits pour cette grille sur Fa maj7/Mi, Fa#7/Mi et Fa#7/La, en notes de l'accord.
- **Règle à retenir** : le solveur de note tenue (`voix-tenue.py`) ne vérifie pas les neuvièmes mineures. Avant de publier, toujours lancer `verif-justesse` et refuser une note du mode à un demi-ton au-dessus d'une note de l'accord.

**v1531** — « A7/G trop acrobatique, garde vraiment si tu n'as pas le choix » : il préfère la forme facile **3-x-2-2-2-x** à la suppression du passage (phrygien dominant). Règle : un accord de passage ne doit jamais demander plus d'effort que l'accord principal.

**v1530** — « Ebaug ça va pas non plus » : x-6-9-8-8-x → **x-6-5-4-4-x** (son choix, parmi trois), dans le locrien #2 (passage x-0-5-4-4-x) et dans `jz-echhmaj-dorien-b5`.

**v1529** — Jérémy : « le F7 aussi il faut le changer ». Il a refusé x-x-1-2-1-1, puis choisi **x-x-3-5-4-5** (Fa, Do, Mib, La, sans barré) parmi quatre propositions, et voulu le changement **partout**. Les 17 F7 en 1-x-1-2-1-x de l'appli, plus le F7 1-x-1-2-4-x du locrien, sont passés en x-x-3-5-4-5. F7sus4 (1-x-1-3-1-x) et F7b5 n'ont pas été touchés.

**Préférence de doigtés (Jérémy l'a précisé ensuite)** : « ça dépend des fois. Les positions barrées case 1, j'aime pas. La corde étouffée ne me dérange pas. » Donc :
- éviter les barrés en case 1 ;
- les formes drop 3 avec la corde de La étouffée sont acceptées ;
- le Gm7 en case 3 était jouable « avec du mal ».

Ne pas en tirer de règle plus large.

**v1528** — Jérémy : « le Gm7, je peux y arriver mais avec du mal ». En cause, les formes en case 3 avec la corde de La muette sous un barré (3-x-3-3-3-x). Tous les accords de Sol des Échelles passent sur les 4 cordes aiguës, sans corde muette au milieu :

| Échelle | Accord | Passage |
|---|---|---|
| phrygien | Gm7 x-x-5-7-6-6 (Sib en haut) | — |
| locrien | Gm7 x-x-5-3-4-x | x-x-3-3-4-x |
| phrygien dominant | Gm7 x-x-5-7-6-6 | x-x-3-3-3-x |
| phrygien b4 | Gm7b5 x-x-5-6-6-6 | x-x-3-3-2-x |
| locrien #2 | G7 x-x-5-7-6-7 (Si en haut, plus de folkPlus) | x-x-3-4-3-x |
| dorien b2 | Gm(maj7) x-x-5-7-7-6 (Fa# dans l'accord) | x-x-4-7-7-6 |

Les autres formes drop 3 (5-x-5-5-5-x…) restent tant que Jérémy ne s'en plaint pas.

## Échelles Metal (v1526)
Choix de Jérémy :
- garder la descente commune La–Sol–Fa–Mi pour pouvoir comparer, mais l'animer ;
- folk + saturée ;
- la même phrase pour toutes, seul le mode change ;
- la note du mode tenue en haut des accords.

`outils/patch1526.py art1525.html art1526.html <chugGain> <rythmeDb> <soloDb>` (lancé avec `0.12 9 8.5`). Les doigtés viennent de `outils/voix-tenue.py`, qui cherche :
- la basse sur la Mi grave ou sur la La ;
- trois cordes aiguës, avec un écart d'au plus 3 cases entre elles et d'au plus 5 cases avec la basse ;
- la note la plus haute = la note du mode ;
- les autres notes prises parmi celles de l'accord ;
- la basse suivante jouable sous les mêmes doigts.

Chaque accord dure 6 temps, puis vient un accord de passage de 2 temps : la même main, avec la basse suivante en avance (« X/basse »).

Le Solo (`PH`) est une même phrase écrite en degrés, réalisée dans chaque mode. Chaque bloc tient un degré différent : la 2de, la 3ce, la 5te, puis la 7e. Le tour 2 est à la tierce.

Mêmes riffs que Polymétrie : folk en croches et étouffés aux temps 0, 0,75, 2 et 2,75. Mesuré : guitare −24,5, folk seule −25,3, Solo −21,4. `metal-echhong-ultraphrygien` perd son `rythmeDb:9.5` mais garde ses champs hongrois.

`verif-justesse` montre des pics de basse décalés (−33 à +50 cents) sur toutes les grilles Metal, y compris Haendel que Jérémy a validée : c'est le timbre de la basse, pas une fausse note.

## Metal, questions grille par grille (v1525)
Jérémy, après v1524 : « super travail, elles ont pris vie, je pensais à les supprimer et c'est plus le cas ». Il a demandé des questions grille par grille. Ses réponses :
- **Doom, Blast, Croche volée** : ne pas toucher.
- **Plus d'accords, toujours avec une note tenue en haut** : Phrygienne, Locrien, Grieg.
- **Polymétrie** : 5 accords, guitare folk en arpèges, étouffés saturés sur les syncopes, sur la basse de chaque accord.

`outils/patch1525.py` (à relancer sur art1524) :
- **Moteur, riff à deux guitares.** Une frappe s'écrit `[temps, type, durée, rang]`, avec deux types nouveaux :
  - `f` : la folk (`_guitEchJouer("acier")`) joue une note de l'accord, comptée depuis la plus grave ;
  - `c` : l'étouffé saturé (`"saturee"`, 110 ms) sur la note la plus grave.
  Le niveau est `_rythmeVol*_arpGainRythme(g)` : c'est là qu'est `rythmeDb`, piège corrigé. L'étouffé est en plus multiplié par `gr.chugGain`. Les échantillons sont préchargés dans `_gb` si le riff contient `f` ou `c`.
- **Polymétrie** : la folk arpège en croches, les étouffés tombent toutes les 3 doubles croches. Plus de `son:"crunch"`. Niveaux : `rythmeDb:15.5`, `chugGain:0.12`, `soloDb:5`, ce qui donne folk −25,5, étouffés −28,8, Solo −21,7. Accords Em9 / Cmaj7#11 x-3-4-4-3-x / Gmaj7 / D6/A x-0-4-4-3-x / Bm/F#, tous avec la forme 4-4-3 en haut. Solos réécrits.
- **Phrygienne** : Em(4) Dsus2(2) Cmaj7(2) Fmaj7(4) Em(4), le Mi tenu sur la corde de Si case 5 ; tour 2 harmonisé.
- **Locrien** : Em7b5(4) Bb(2) Gm7(2) C9(2) Dm/F(2) Em7b5(4), le Ré tenu sur la corde de Si case 3.
- **Grieg** : Bm(12) D(4) Gmaj7(4) Em9(4) F#7b9(8), deux fois (la 2e en `tempoX:1.5`, harmonisée), le Fa# tenu sur la Mi aiguë case 2.
- Les descriptions (`desc`) des 7 grilles Metal parlent maintenant des vrais accords.

## Metal refait sur le modèle de Haendel (v1524)
Jérémy, après v1523 : « la plupart des grilles sont moyennes : chug limite, accords de puissance merci au revoir… Haendel c'est la mieux ». Ses choix :
- refaire les 7 autres grilles de style, Haendel restant intacte ;
- guitare saturée enregistrée à la place du chug ;
- toutes les couleurs d'accords : add9/sus, accords pleins, notes communes, b5 ;
- garder les Solos.

`outils/patch1524.py` (à relancer sur art1523) :
- **moteur `riff`** (grille ou accord) dans `_scheduleGuitarBar`, avant `g.mode==="djent"`. Chaque frappe est `[temps, type, durée]` :
  - `p` : l'accord qui sonne ;
  - `a` : l'accord frappé court (0,35 temps) ;
  - `m` : étouffé, les 2 notes graves sur 110 ms.
  Le riff passe par le `playGuitarMidi` local, donc `rythmeDb` s'applique. Avec `son:"crunch"`, c'est la guitare saturée enregistrée qui joue.
- **chug retiré** de ces 7 grilles, ainsi que le drapeau `rythmeChug`.
- **Accords** (une note commune tenue à chaque fois) :
  - Heavy : Em x-7-9-9-8-x / Fmaj7 x-8-10-9-10-x ;
  - Doom : Am x-0-7-5-5-x / G6 3-x-5-4-5-x / Fmaj7 x-x-3-5-5-5 / E7 0-x-2-1-3-x ;
  - Djent poly : Em9 0-x-4-4-3-x / Gmaj7 3-x-4-4-3-x / Bm/F# 2-x-4-4-3-x (seul le pouce bouge) ;
  - Djent locrien : Em7b5 0-x-2-3-3-x / Bb x-1-3-3-3-x / Dm/F 1-x-3-2-3-x ;
  - Blast : Em 0-x-5-4-5-x / Cmaj7 x-3-5-4-5-x / Am x-0-2-5-5-x / B x-2-4-4-4-x ;
  - Croche volée : Em / Fmaj7 / G 3-5-5-4-x-x / Cadd9 x-3-5-5-3-x / Dsus2 x-5-7-7-5-x ;
  - Grieg : Bm / D / F#7b9 2-x-2-3-2-3.
- **Riffs** : galop (Heavy, Croche, Grieg), doom (`p` 2,5 + 1,5), djent syncopé, blast (`p` en croches).
- **Solos v1523 gardés**. Sur Polymétrie, l'accord de Fa# devient Bm/F# : le Solo y joue Si–Ré–Fa# au lieu de Do#–La, et la gamme passe en `E:5`. Doom E7 passe en `A:harmonicMinor:0`.
- **Niveaux** : avec la saturée, tout sort 6 à 12 dB plus fort, Solo compris (−11 à −14 à 0 dB). Réglés à rythmique ≈ −23 et Solo ≈ −21,5 (`rythmeDb` de −5 à −8, `soloDb` de −7 à −10).
- `verif-justesse` sur Polymétrie : petits pics hors accord dus à la saturation sur les accords à neuvième (intermodulation, −3 à −6 dB). À surveiller à l'écoute.

## Solos Metal, lot 1 (v1523)
Choix de Jérémy :
- les 8 grilles de style d'abord, puis les 7 « Échelles » ;
- quatre caractères : néoclassique, bends et vibrato lents, legato/tapping, trémolo picking ;
- harmonie à deux guitares ;
- un tour d'intro.

Généré par `outils/patch1523.py` (à relancer sur art1522 pour reconstruire). Dans toutes ces grilles :
- `soloAuto:true, intro:1, soloSon:"saturee"` ;
- le tour 1 (`soloEcrit`) est à une guitare, le tour 2 (`soloEcrit2`) à deux guitares. La deuxième guitare joue une tierce diatonique au-dessus, calculée par `harmonise()`. Si elle passerait au-delà de Mi6 (midi 88, case 24), elle joue la tierce en dessous.

| Grille | Caractère |
|---|---|
| Descente phrygienne | jumelles façon Maiden au galop |
| Doom | bends lents ; au tour 2, les deux guitares tirent ensemble, Sol# sensible à la fin |
| Djent poly | legato en groupes de 3 (3 contre 4) ; tour 2 en tapping (sextolets), atterrissages à deux voix |
| Djent locrien | legato autour du triton Mi–Sib |
| Blast | trémolo sur mélodie lente, deuxième guitare une tierce dessous |
| Croche volée | lead au galop, 7/8 compris |
| Haendel | 1re moitié chantée avec bends, 2e moitié en arpèges sextolets et mineur harmonique sur Mi |
| Grieg | mineur harmonique (La#), la reprise accélérée à deux guitares |

**Niveaux** (bande tél.) : rythmique ≈ −25, Solo ≈ −23 (`rythmeDb`/`soloDb` par grille). **Piège** : sur les grilles `chug`, `rythmeDb` ne touchait pas le chug. Désormais `playChug` applique `rythmeDb` si la grille porte **`rythmeChug:true`** (les 8 seulement). Le drapeau est explicite pour ne pas changer `metal-echhong-ultraphrygien`, qui a `rythmeDb:9.5` réglé pour la guitare (vérifié : −25,3 avant, −25,1 après).

**Trémolo** : `p=Math.max(bs/8,0.075)`, soit au plus ≈ 13 coups/s ; à 172 BPM, 8 coups par temps faisaient 23/s.

**Remarque à faire à Jérémy un jour** : Blast utilise Em/C/Am avec les trois cordes aiguës à vide sous chaque accord, ce qui va contre sa règle « pas de cordes à vide partagées ».

## Moteur (v1481 → v1520)
Geste « glissé » (`glissé`, `glissé½`, `glissé↓`), Phrase avec geste, `phraseSon:"rudess"|"sax"|"shakuhachi"`, `echo:true`, `intro:N`, `soloSon:"saturee"|"claire"|"legere"`, `effacer:true`, `nappeAccord:true` (7 hongroises), `accordsSecs:true` (6 hongroises, pas la 1/7), `basseLigne` (rel = demi-tons au-dessus de la basse grave, 12 = fondamentale). `rythmeDb`/`basseDb` d'une grille remplacent la valeur de la famille. Pas de `nappeDb` par grille.
- `phrase` joue sur les tours pairs, `phrase2` sur les tours impairs. Même chose pour `soloEcrit` et `soloEcrit2`.
- En `feel:"shuffle"`, les croches à 0,5 sont décalées à 0,67. Les positions en triolet (0,33 et 0,67) ne bougent pas.

**Famille Jazz : nylon et contrebasse** (v1517, v1520 ; choix de Jérémy, « toute la famille » les deux fois).
- **Rythmique** : `FAMILY_RHYTHM_VOICE.jazz = "nylon"`. Les 4 grilles qui ont `voix:"guitar"` gardent l'acier. `_nylonCorr()` ramène la nylon de famille à −6,5 dB, car elle sort 6,7 dB plus fort que l'acier.
- **Basse** : `FAMILLE_BASSE_DEFAUT.jazz = "uprightReel"` (contrebasse enregistrée ; c'était la Höfner).
  - `_basseFamJazz()` est vraie quand la contrebasse vient de la famille : pas de `basseSon` dans la grille, pas de choix au menu (`_bassTimbreManuel`).
  - Dans ce cas, `_playBassEch` ajoute des harmoniques à 0 dB et ×2 (+6 dB).
  - Mesures en bande tél. : contrebasse brute −38 dB ; harmoniques 0 dB −29,2 ; avec +6 dB, −23,0 / −23,1 / −24,1 (Cycle, Bird, Blues mineur), contre une guitare à −25,1 / −25,4 / −25,3.
  - Les `basseDb` des grilles Jazz ont été réglés avec la Höfner. Si une grille Jazz a une basse trop forte ou trop faible, corriger son `basseDb`.
- `_famReelleId(gr)` donne la vraie famille d'une grille, même jouée depuis un groupe.

**`compHits`** (v1516) : comping écrit par grille, qui remplace les frappes du groove en mode `comp`. Pour mesurer la rythmique, envelopper `_guitEchJouer`.

**`effacer:true`** (v1495) : nappe, chœur et taiko descendent à −10 dB pendant le Solo ou la Phrase. **Piège** : sur une grille où le Solo ou une voix tenue jouent en continu, ils restent baissés en permanence. v1514 : retiré des Hongroises 2 à 5.

**Geste `trémolo`** (v1508 → v1513) : coups pile sur la grille, niveau ±2 %, aller ×1 / retour ×0,78, `lvl*1.35`.

**Craquements en navigation** : v1511, `latencyHint:0.15` et suréchantillonnage 2x partout. Outil `outils/noeuds.py`. Si ça craque encore, pistes suivantes :
- réserve à 0,25 s ;
- réverb du shō ;
- gestionnaire de scroll ;
- MutationObservers sur `body`.

## Échelle hongroise
Emplacements : 🎬 Cinéma 1/7 et 7/7 ; 🌀 Progressif 2/7 ; 🎻 Classique 3/7 ; 🎸 Rock 4/7 ; 🌌 Fusion / Néo-Soul 5/7 ; 🤘 Metal & Punk 6/7.
- **Basse « devant la guitare »** (v1507) : `basseDb` 1/7 `1.5`, 2/7 `-5`, 3/7 `7.5`, 4/7 `-5.5`, 5/7 `-10.5`, 6/7 `-2.5`, 7/7 `0`.
- **2 à 5**, sans effacement depuis v1514 :

| Grille | Réglages | Solo | Voix tenue | Nappe |
|---|---|---|---|---|
| 2/7 Prog | `soloDb:-10`, `phraseDb:3` | −26,4 | −29,2 | −31,5 |
| 3/7 Classique | `soloDb:2`, `phraseDb:-4.5` | −25,3 | ≈ −28,2 | −29,8 |
| 4/7 Rock (trémolo) | `soloDb:-6`, `phraseDb:4` | ≈ −25 | ≈ −27,9 | −30,2 |
| 5/7 Fusion | `soloDb:-4`, `phraseDb:-4.5` | ≈ −25 | ≈ −29,9 | −26,4 |

## Grilles Rock (terminées)
Lots 1-4 ; `rock-un-doigt-re` et `rock-cinq-boites-la` validées ; `rock-fadiese-hindou` supprimée.

## Reste à faire
- Avis de Jérémy sur les 4 grilles Malmsteen / Megadeth (v1535) et sur les bends/vibrato réparés.
- **En attente : barrés en case 1** (48 occurrences, Jérémy « on y reviendra »). Proposition faite :
  - Fa 1-3-3-2-1-1 → x-x-3-5-6-5
  - Fam7 1-x-1-1-1-x → x-x-3-5-4-4
  - Fam9 1-x-1-1-1-3 et x-x-1-1-1-3 → x-8-6-8-8-x
  - Fam → x-x-3-5-6-4
  - Fam(maj7) → x-x-3-5-5-4
  - Fam(maj9) → x-8-6-9-8-x
  - Fam6 → x-8-x-7-9-8
  - Fa7sus4 → x-x-3-5-4-6
  - Sib7 x-1-3-1-3-1 → x-x-3-3-3-4
  - Sib9 → x-x-8-7-9-8
  - Lab7 → 4-x-4-5-4-x
  - Rébmaj7 → x-4-6-5-6-x
  - Mi7(b9,b13) → 0-x-6-7-6-8
  - Fa#6/9 → x-9-8-8-9-9
  - Rém7/Fa → x-8-7-7-6-x

  Jérémy ne peut pas copier-coller depuis l'appli : lui proposer un choix par boutons (AskUserQuestion), peu de lignes à la fois.
- Avis en attente : rythmique à −23,5 dB sur les 41 grilles shuffle, Jazz en nylon et en contrebasse.
- Retours de Jérémy en attente :
  - le trémolo v1513 ;
  - les craquements après v1511.
- Retour de Jérémy sur v1525 et v1526 (Échelles Metal). Poser les questions avant de coder.

## v1535 (30 nov. 2026) — Malmsteen et Megadeth, gestes réparés
- Bug : le `js()` des patchs 1523→1527 collait les gestes (« tirévib », « tiré½vib ») → bends et vibrato muets dans les Solos Metal v1523→v1533. 66 gestes réparés, `js()` corrigé (`separators=(",",":")`).
- 4 grilles Metal neuves (après Haendel, en tête des Nouveautés) : `metal-malmsteen-sensible` (diminué 0-x-3-4-3-4 qui monte de 3 cases sur le Mi à vide), `metal-malmsteen-bach` (basse La-Sol-Fa#-Fa-Mi sous le La tenu, Solo en sextolets), `metal-megadeth-mi` (galop étouffé sur Mi, Em/F/G/Bb), `metal-megadeth-kiko` (Fa# tenu sur Em9, Cmaj7#11, Am13, B7).
- Niveaux bande tél. : guitare ≈ −24, Solo ≈ −21,7, basse −21 à −22,8. Justesse : seuls des harmoniques signalés.

## v1536 — retours de Jérémy sur Malmsteen 2, folk pour les quatre
- « Ré/Fa# injouable » (2-x-x-2-3-5) → **2-x-0-2-3-2** (son choix). Le La tenu lâche sur cet accord.
- « À partir d'E7sus4 ça sonne faux » : **piège du champ `scale`** — le 1er champ est la TONIQUE DU MODE (ex. `E:harmonicMinor:4` = Mi phrygien dominant sur E7 ; `A:1` = La dorien). J'avais écrit `A:harmonicMinor:4` (= La phrygien dominant : Sib, Do#…) sur E7 et les diminués ; le clavier en tirait Do#/Sib. Corrigé : `E:harmonicMinor:4` (Malmsteen 1 et 2), `B:harmonicMinor:4` sur B7 (Kiko), `A:1` sur Ré/Fa# et La m13, `E:6` (locrien, Sib) sur Bb/E.
- « Jouer les accords sur folk en arpèges (pour les quatre) » + « folk + étouffés » : `son:"crunch"` retiré, riff `f` en croches (rangs 0-3) + `c` saturés (galop gardé), `chugGain:0.12`, `nappeAccord:true`.
- Sans la saturée rythmique, le Solo saturé tombe de ≈ 13 dB : `soloDb` 3 à 5. Niveaux : guitare −23 à −24, Solo −21,7 à −22,6, basse −21,7 à −22,3 (`rythmeDb` 17 / 11 / 15 / 10,5).
- Pics « piano » Fa#5 restants sur Mi7 : 6e harmonique du Si2 du clavier, pas une fausse note.

## v1537 — le « bzz bzz en rythme »
Jérémy : « c'est quoi qui fait bzz bzz en rythme ? C'est déjà arrivé sur d'autres grilles et je voudrais l'enlever. » C'était l'étouffé saturé du riff (`"c"` : note grave saturée coupée à 110 ms). Son choix : **les enlever partout**. `outils/patch1537.py` retire les 59 frappes `c` de 12 grilles (Polymétrie, 7 Échelles Metal, `cla-echhong-hongrois`, les 4 Malmsteen/Megadeth) ; folk seule remontée à ≈ −23,2 dB (`rythmeDb` +1,5 à +2). **Ne plus utiliser le type `c`.**

## v1538 — La m6 hongrois
Jérémy : « sur l'échelle hongroise, Am6 est vraiment casse-doigts » (`metal-echhong-ultraphrygien`, 5-x-4-5-7-x). Son choix parmi trois : **x-0-7-5-7-5** (La à vide, barré 5, Fa# en haut sur la Si). Justesse : seul G5 = harmonique du Do.
