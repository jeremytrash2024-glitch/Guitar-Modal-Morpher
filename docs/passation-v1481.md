# Guitar Modal Morpher : passation v1481 → v1521

Fait suite à la passation v1478 (qui couvre jusqu'à la v1480).

> Validées par Jérémy : « Lumière en La » (v1485), « Un seul doigt bouge » (`rock-un-doigt-re`), « Cinq boîtes, un La » (`rock-cinq-boites-la`, modèle choisi pour les hongroises), Échelle hongroise 1/7 (`cin-echhong-lydien-2-6`, v1504 : « sonne juste, je l'aime bien »). Hongroises 2 à 5 en v1514 : « Mieux. On peut passer à autre chose. »

| Élément | Valeur |
|---|---|
| Artifact | slug `58b79e64-97a5-41f5-b199-4a0f02dc73f8`, public. Version en ligne **v1520** = `1795961137-020f`, SHA-256 `7549424d…` (v1519 `1795960315-a367`, v1518 `1795955866-0db8`, v1517 `1795955071-95a1`, v1516 `1795953612-9247`) |
| GitHub | branche `Guitar`, **à jour en v1520** (commit `5c21315`). v1519 = `3bee7f5`, v1518 = `2d839e4`, v1517 = `e64d8ed` |
| Copie locale | `/home/claude/w/art1520.html` (identique à l'artifact) |

## Comment Jérémy écoute
**Sur son téléphone, toujours avec la nappe et le chœur.** Tester ainsi :
- `outils/verif-justesse.py` : pics hors accord, accord par accord, avec le bus responsable ;
- `outils/couches-actif.py` : niveaux en bande téléphone, **une couche à la fois** (~45 s par couche, timeout ≥ 200 s). Il ne montre donc pas l'effacement ;
- **`outils/tout-ensemble.py <art> <id> [s]`** : toutes les couches allumées comme Jérémy ; compte les appels nappe, chœur et Phrase, et la part du temps où l'effacement est bas. À lancer avant d'affirmer qu'une couche s'entend.

**Il aime une basse présente** : « devant la guitare » (≈ +2 à +3 dB au-dessus de la guitare en bande tél.).

**Attention, la mesure ne suffit pas pour la basse** : la Höfner de famille Jazz mesurait −21,7 dB en bande tél. sur Cycle par tierces, et Jérémy « n'entendait pas la basse ». Un son sans aigus (Höfner, synthé grave) peut mesurer fort et rester inaudible sur un haut-parleur de téléphone. Pour une basse grave, préférer un son enregistré avec `basseHarmoniques` (copie saturée 220-1800 Hz, v1286).

**Repères de niveau pour les grilles Jazz** (en bande tél.) : rythmique ≈ −25 dB, sax au niveau du Solo, basse ≈ −23 dB.

**Vérifier une ligne de basse écrite** : journaliser `_playGridBass` en notes absolues. `rel` est compté depuis la basse grave de **chaque** accord : une approche chromatique écrite en `rel` peut tomber à une octave du but. Les sons de basse enregistrés jouent en plus une octave sous l'écrit (v1241), sauf avec `basseHauteurReelle`.

## À chaque grille refaite : mettre à jour les Nouveautés
Ajouter (ou remplacer) en tête de `const NOUVEAUTES=[` une ligne par grille refaite ou corrigée.

## Synchroniser GitHub avec l'artifact
Copie exacte, mêmes éditions en local, SHA-256 contre `list_files`, `outils/repo-depuis-artefact.py`, commit, `git -c push.negotiate=true push origin Guitar`.

**Calculer les éditions : `outils/editions.py ancien.html nouveau.html sortie.json`**. Le diff se fait par lignes ; le contexte s'élargit jusqu'à ce que chaque `old_text` soit unique, puis le script vérifie que ancien + éditions = nouveau. S'il renvoie `False`, c'est en général une ligne supprimée (il reste alors une ligne vide). Corriger cette édition à la main en y incluant la ligne voisine, puis revérifier. Ne jamais faire de difflib caractère par caractère sur le fichier de 14 Mo.

Copie de cette passation dans le dépôt : `docs/passation-v1481.md`.

## Shuffle : tri en cours
- `SHUFFLE_ESSAI` (v1388) pose `feel:"shuffle"` ou un groove shuffle sur les grilles de la liste, au chargement. Groupe `_groupeShuffle()`, **placé AVANT les Nouveautés depuis v1515** (« 🎷 Passées en shuffle — à trier »).
- Jérémy écoute dans l'ordre de la liste.
  - **Gardées et figées** (`feel:"shuffle"` écrit dans la grille, ligne retirée de l'essai) :
    - v1516 : `jz-tritone-chain`, `jz-ii-v-altere`, `jz-wes-solmineur` ;
    - v1518 : `jz-blues-mineur-do`, avec `rythmeDb` 5 → 9.5 ;
    - v1519 : `jz-cycle-tierces`, voir ci-dessous.
  - **`jz-bird-blues`** : comping Charleston (v1516), puis sax à `phraseDb:2` (v1517). Toujours dans l'essai, en attente de son avis.
  - Le reste n'a pas encore été écouté. Suivante : `jz-m7b5-tiroirs-la`.
- À la fin du tri :
  - figer les gardées ;
  - retirer les grilles à remettre droit ;
  - vider `SHUFFLE_ESSAI` (le groupe disparaît) ;
  - remettre l'ordre `[nv, sh]`.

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
- Suite du tri du shuffle, à partir de `jz-m7b5-tiroirs-la`.
- Avis en attente : Bird blues, Cycle de tierces v1520, Jazz en nylon et en contrebasse.
- Retours de Jérémy en attente :
  - le trémolo v1513 ;
  - les craquements après v1511.
- Ensuite : Solos pour les grilles Metal. Poser les questions avant de coder.
