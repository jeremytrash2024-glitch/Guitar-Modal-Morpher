# Guitar Modal Morpher — passation v1541

Fait suite à `passation-v1538.md` (règles de Jérémy, pièges, méthode : toujours valables).

## Où en est-on
| Élément | Valeur |
|---|---|
| Artifact | slug `58b79e64-…`, public. En ligne : **v1541** `1796043332-2ade` |
| GitHub | branche `Guitar`, à jour en v1541. Le dépôt a changé d'adresse : `https://github.com/jeremytrash2024-glitch/Guitar-Modal-Morpher.git` |
| Livraison | désormais par `edit_version` (modifications ciblées) : plus besoin de reconstruire la copie de l'artifact |

## Fait dans cette session (30/11, d'après le reel « 5 níveis de arpejos »)
- **v1539** — notes du Solo invisibles : le manche s'arrête case 12 et `_soloFretPosition` rejetait toute note au-dessus du Mi aigu case 12 (2 512 notes écrites sur 9 119). Elles s'allument maintenant une octave plus bas, sans marque (choix de Jérémy).
- **v1540** — 3e mode du Solo, **« Solo : arpèges »**, sur toutes les grilles (le bouton de mode est maintenant toujours visible ; « écrit » seulement si la grille a un thème).
  - « Arpèges solo » : auto (un niveau de plus par tour) ou 1 à 5 — 1 fondamentale, 2 note proche, 3 triades + motifs (notes de l'accord seules), 4 approche chromatique (un demi-ton avant le temps fort tous les deux temps et avant l'accord suivant), 5 motifs mélodiques (1-2-3-5, encerclement, gamme).
  - « Rythme solo » : auto (croches, noires au-dessus de 130), noires, croches, triolets. Réglages gardés (`gmmArpNiv`, `gmmArpRythme`).
  - Moteur : `outils/arp1540.js` (tétrade lue dans le NOM de l'accord, `_arpIntervalles`), patch `outils/patch1540.py`. Mesuré sur 339 grilles : aucune note répétée dans un accord, aucun saut > sixte dans les niveaux 2 à 5.
- **v1541** — grille Jazz **`jz-arpeges-cinq-niveaux`** « Les arpèges en cinq niveaux », Mi mineur, 80 : Em7 x-7-9-7-8-x, Cmaj7 8-x-9-9-8-x, Am7 5-x-5-5-5-x, B7 7-x-7-8-7-x. Un passage de rythmique seule, puis 5 passages écrits à la main (un niveau chacun). Pas de doublon : `jz-pivot-do-sol` (la grille Do/Sol du reel) n'a pas été refaite. Niveaux mesurés : rythmique −23,2, Solo −21,9, basse −21,9.

## Reste à faire
- **v1542** : bouton du manche renommé « Manche : gamme / gamme + arpège / arpège », et il agit aussi à l'arrêt (accord en cours de la grille choisie, sinon arpège du mode : `_fbArpCourant`). La grille v1541 n'a plus de passage sans Solo (5 passages). Non reproduit : en paysage, lecture, Jérémy a vu la gamme complète alors que « Arpège » était choisi.
- Avis de Jérémy sur le mode Arpèges (niveaux 3 à 5 surtout) et sur la grille v1541.
- Tout ce qui restait en v1538 (barrés en case 1, Malmsteen/Megadeth, Solos Metal…).
- `outils/verif-justesse.py` dépend de `/tmp/rec.py`, absent d'une session neuve.

## v1543 (30/11, 14 h 17) — retrait
Jérémy n'a pas compris l'usage des niveaux, puis a dit : « enlève les niveaux, on choisit juste quel arpège on veut » → **retirés** : le mode « Solo : arpèges » (v1540) et la grille `jz-arpeges-cinq-niveaux` (v1541, v1542). Restent : v1539 (notes du Solo au-dessus de la case 12) et v1542 côté manche (« Manche : gamme / gamme + arpège / arpège », qui marche aussi à l'arrêt).
Artifact en ligne : `1796044752-d8f8`.

### Prochaine étape, validée dans le principe
Section « Arpèges » dans l'onglet Manche, comme les outils en ligne (MusGo, GuitarToolHub, Fretmap) : note + type d'accord (maj, m, 7, maj7, m7, m7b5, dim7, aug, sus2, sus4, 6, m6, m(maj7)) ; manche entier ou une position à la fois (5 formes, ‹ ›) — il a choisi « les deux » ; ▶ joue l'arpège qui monte et descend, chaque note s'allume en jaune. Pas de niveaux.
Option proposée, PAS encore acceptée : les notes de liaison vers un 2e accord (notes communes, demi-ton, ton). Il avait dit plus tôt qu'il fallait « montrer comment on choisit des notes de liaison ». Lui redemander avant de coder.

## v1544 (30/11) — section « Arpèges » (onglet Manche), sans niveaux
- Code : `outils/section1544.html` (un `<details id="accArpeges">` + son `<script>` autonome), inséré juste après la section Accords. Artifact `1796044999-ee02`.
- Note (Do…Si) + type (majeur, m, 7, maj7, m7, m7b5, dim7, aug, sus2, sus4, 6, m6, m(maj7)) ; degrés dans les pastilles, fondamentale cerclée d'or, cordes à vide à gauche du sillet.
- « Tout le manche » (0-12, la position en cours en pointillés) ↔ « Position k / N » (fenêtres de 5 cases ancrées sur les fondamentales des cordes 6 à 2 ; Do maj7 : cases 0, 2, 4, 7, 9) ; ‹ › changent de position.
- ▶ joue la position en cours, montée puis descente, en croches au tempo du curseur « Tempo » ; la note qui sonne passe en jaune. Choix gardés (`gmmArpOutil`).
- Plus tard (Jérémy) : les notes de liaison vers un 2e accord.

## v1545 (30/11)
- Carte d'accord touchée (grille) avec « Manche : gamme + arpège » ou « Manche : arpège » : le manche affiche l'arpège de CET accord ; en paysage, bascule directe de la vue Accords vers le manche. Artifact `1796045296-11cf`.

## v1546 (30/11)
- Portrait, cartes d'accords de grille : toucher = l'accord + sa gamme (le bouton repasse à « Manche : gamme ») ; appui long (0,5 s, petite vibration) = l'arpège de l'accord (« Manche : arpège »). Paysage inchangé (v1545). Artifact `1796045965-9cb6`.

## v1547 (30/11)
- Appui long « reste sur la gamme, ne vibre pas » (Jérémy, en paysage) : (1) v1546 ne traitait l'appui long qu'en portrait ; (2) sur Android l'appui long envoie `pointercancel` puis `contextmenu` vers 0,5 s, ce qui annulait la minuterie de 0,5 s. Corrigé : minuterie à 0,4 s, `pointercancel` ignoré, `contextmenu` = appui long, glissé (`touchmove`) = annulation, pas de sélection de texte. Portrait et paysage : toucher = gamme, appui long = arpège (en paysage, ouvre le manche). Vibration bloquée dans l'iframe de l'appli Claude → cadre doré bref à la place. Vérifié avec un vrai toucher tactile (CDP, mobile émulé). Artifact `1796046373-7b39`.

## v1548 (30/11)
- En mode « Manche : gamme + arpège » ou « arpège », le nom de l'arpège s'affiche en jaune sous le manche (ex. « Arpège de Fmaj7 : Fa · La · Do · Mi » ; bémols si l'accord est écrit en bémol ; « Arpège du mode » sans grille). Le viewBox du manche grandit de 44. Artifact `1796047142-f354`.

## v1549 (30/11) — leçon 1 : `jz-arpege-cache-suivant` « Chaque arpège cache le suivant » (Jazz, 76)
- Do maj7 x-3-5-4-5-x → La m7 x-3-5-2-5-x → Fa maj7 x-3-3-2-5-x → Ré m7 x-3-3-2-3-x → Si m7b5 x-2-3-2-3-x → Sol 7 x-2-3-0-3-x → Mi m7 x-2-2-0-3-x (renversements ; `fondamentale:"nom"` pour que la basse joue les fondamentales). Une seule voix descend d'un ton ou d'un demi-ton à chaque accord (vérifié note par note) ; à la boucle, la main remonte.
- Solo écrit : chaque accord commence sur la note qui vient d'arriver (tenue, vibrato) et finit sur celle qui va bouger.
- Niveaux : rythmique −23,3, Solo −22,2, basse −21,7.
- Leçon 2 à faire ensuite (Jérémy : « les deux dans l'ordre », Jazz) : « Une position, quatre arpèges » — main immobile cases 5 à 8, La m7 / Ré m7 / Sol 7 / Do maj7, le Solo joue chaque arpège dans la même boîte.

## v1550 (30/11)
- `jz-arpege-cache-suivant` : Jérémy a trouvé les positions injouables ; doigtés choisis par lui (boutons) : Cmaj7 8-x-9-9-8-x, Am7 5-x-5-5-5-x, Fmaj7 x-8-10-9-10-x, Dm7 x-5-7-5-6-x, Bm7b5 7-x-7-7-6-x, G7 3-x-3-4-3-x, Em7 x-7-9-7-8-x. Il a écarté la chaîne sur les 4 cordes aiguës (x-x-5-5-5-7 → … ) que je recommandais : la « seule voix qui bouge » n'est plus dans la rythmique, elle reste dans le Solo et dans l'arpège affiché (appui long). Desc ajustée. Niveaux : rythmique −23,6, Solo −22,2, basse −22,0. Artifact `1796048732-2f32`.

## v1551 et v1552 (30/11) — leçons 2 et 3 sur les arpèges (Jazz, 76)
- Mêmes accords et doigtés (choisis par Jérémy) : Am7 5-x-5-5-5-x, Dm7 x-5-7-5-6-x, G7 x-x-5-7-6-7, Cmaj7 x-3-5-4-5-x ; position cases 3 à 8 ; `fondamentale:"nom"`.
- `jz-une-position` (v1551) : le Solo joue l'arpège de chaque accord dans la position (Am7 en montée sur deux octaves, Dm7 descente-montée, Sol 7 et Do maj7 montée-descente).
- `jz-arpege-tierce` (v1552, demande de Jérémy : « une leçon qui me fait utiliser 3, 5, 7 et 9 ») : le Solo joue l'arpège qui part de la tierce (Do maj7 sur La m7, Fa maj7 sur Ré m7, Si m7b5 sur Sol 7, Mi m7 sur Do maj7) ; finit sur la 9 de Do maj7 (Ré) tenue.
- Toutes les notes vérifiées : dans la position cases 4 à 8, dans l'arpège voulu. Niveaux : rythmique −23,8/−23,5, Solo −22,3, basse −21,8. Artifact `1796050071-00c4`.

## v1553 (30/11) — « l'arpège ne joue pas toujours comme c'est affiché »
- Cause 1 : leçon 3, le Solo joue Fa maj7 sur Ré m7 mais le manche montrait Ré m7. Nouveau champ d'accord `arpJoue:"Fmaj7"` lu par `_fbArpDepuisAccord` : le manche montre l'arpège joué, degrés comptés depuis la fondamentale de l'accord (la 2 s'affiche « 9 »), nom « Arpège de Fmaj7 sur Dm7 : Fa · La · Do · Mi » (ordre depuis la fondamentale de l'arpège).
- Cause 2 (toutes les grilles) : la note jouée s'allumait sur une case choisie à part. `_soloPosAffichee` la pose d'abord sur une pastille dessinée (la plus proche de la précédente), sinon l'ancien choix ; allumage décalé de 40 ms pour que le manche ait changé d'accord. Mesuré en lecture : 32/32 notes sur une pastille (leçons 2 et 3, gamme et arpège). Artifact `1796051323-00f9`.

## v1554 (30/11) — `jz-tierce-trois-positions` « Le 3-5-7-9 qui monte le manche » (Jazz, 76, 12 mesures)
- Idée 1 sur 3 (Jérémy a pris les trois : ensuite « Le saut à la quarte » puis « La couleur mineure »).
- Doigtés choisis par lui. III : Am7 x-0-2-2-1-3, Dm7 x-x-3-5-3-5, G7 3-x-3-4-3-x, Cmaj7 x-3-2-0-0-0. V : ceux des leçons 2-3. VIII : Am7 x-x-7-9-8-8, Dm7 x-x-10-10-10-10, G7 x-x-9-10-8-10, Cmaj7 x-x-10-9-8-7.
- Solo écrit à la main : arpège de la tierce dans la boîte de la position (III = cases 2-6, V = 4-8, VIII = 7-11), vérifié note par note ; chaque position finit sur la 9 (Ré) tenue, la dernière en Ré5.
- Nouveau champ d'accord `position` : `_soloPosAffichee` allume la note dans cette position (95/95 en lecture, gamme et arpège). Niveaux : rythmique −23,5, Solo −22,4, basse −21,6. Artifact `1796058525-218c`.

## v1555 (30/11) — `jz-saut-quarte` « Le saut à la quarte » (Jazz, 76, 8 mesures)
- Ré m7 x-5-7-5-6-x, Sol 7 x-x-5-7-6-7, Do maj7 x-3-5-4-5-x (×2), puis Sol m7 x-10-12-10-11-x, Do 7 8-x-8-9-8-x, Fa maj7 x-8-10-9-10-x (×2) — doigtés choisis par Jérémy.
- Solo : arpège de la tierce, cases 4 à 7 ; la seconde moitié = la première + une quarte (même dessin, mêmes cordes, cases 9 à 12). Vérifié note par note ; `arpJoue` et `position` (5 puis 10) sur chaque accord : 57/57 notes allumées dans la bonne zone.
- Niveaux : rythmique −23,6, Solo −22,4, basse −21,9. Artifact `1796061395-d819`.
- Reste l'idée 3 : « La couleur mineure » (Si m7b5, Mi 7, La m7 en La mineur, deux positions ; sur Mi 7 l'arpège de la tierce = Sol# Si Ré Fa, la 9 mineure). Demander les doigtés avant.

## v1556 (30/11) — `jz-couleur-mineure` « La couleur mineure » (Jazz, 76, 8 mesures, La mineur)
- V : Si m7b5 7-x-7-7-6-x, Mi 7 0-x-6-7-5-x, La m7 5-x-5-5-5-x (×2). VIII : Si m7b5 x-x-9-10-10-10, Mi 7 x-x-9-9-9-10, La m7 x-x-7-9-8-8 (×2). Doigtés choisis par Jérémy.
- Solo (arpège de la tierce) : Ré m7 sur Si m7b5, Sol# dim7 sur Mi 7 (3, 5, b7, b9), Do maj7 sur La m7 ; chaque moitié finit sur Si (9 de La) tenu. `arpJoue` accepte maintenant `dim7`, et la b9 s'affiche « b9 ». 57/57 notes allumées dans la bonne position. Niveaux : rythmique −23,2, Solo −22,3, basse −22,3. Artifact `1796062503-8c33`.
- Les trois idées de 17 h 28 sont faites (v1554, v1555, v1556).

## v1557 (30/11) — le sax dans les 6 grilles d'arpèges, « un tour chacun » (choix de Jérémy)
- Nouveau drapeau de grille `soloTour2Muet:true` : aux tours impairs la guitare (Solo écrit) se tait (moteur : `_tour2` vrai aussi sans `soloEcrit2`). `phrase:[]` aux tours pairs, `phrase2` aux tours impairs, `phraseAuto:true`, `phraseSon:"sax"`, `phraseDb:5`.
- `phrase2` générée par `outils/patch1557.py` : sur chaque accord, le sax part de la même note que la guitare (dans son registre, La3-Sol5) et parcourt le même arpège (`arpJoue` ou l'accord) avec trois rythmes qui tournent (1,5+0,5+1+1 / trois croches + note longue / 1+1+2) ; dernier accord : note longue. Toutes les notes vérifiées dans l'arpège.
- Niveaux : sax −22,6 et −21,4 (Solo guitare ≈ −22,3). Vérifié en lecture : guitare au 1er tour, silence au 2e. Artifact `1796063840-ad02`.

## v1558 (30/11)
- Bouton « Manche : … » plus visible : cadre doré, texte doré en gamme, fond doré (texte sombre) en gamme + arpège / arpège (`_syncArpBtn`).
- Le sax (la Phrase) s'allume en rose (#ff6fb1) sur le manche pendant la lecture, comme le Solo en jaune : `_phraseShowFret`, appelé depuis `_phraseNote` (+40 ms), position choisie par `_soloPosAffichee(midi, dern)` avec la mémoire propre au sax (`_phraseDernPos`). Vérifié : tour 1 jaune, tour 2 rose. Artifact `1796066564-e069`.

## v1559 (30/11) — `metal-becker-sweep` « Becker — le sweep qui garde la main » (Metal, 76, ballad, La mineur harmonique)
- Demande de Jérémy : la flûte en vert, une progression à la Jason Becker pour apprendre le sweeping. Ses choix (boutons) : un tour chacun ; sweeps sur 3 cordes, 5 seulement quand c'est nécessaire ; les deux harmonies tour à tour ; shakuhachi.
- Accords : La m, Ré m7, Sol# dim7, Mi (mineur harmonique) puis La m, Sol, Fa, Mi (descente). Rythmique choisie par moi faute de réponse (à faire valider) : Am 5-7-7-5-x-x, Dm7 x-5-7-5-6-x, G#dim7 4-x-3-4-3-x, E 0-2-2-1-x-x, G 3-5-5-4-x-x, F 1-3-3-2-x-x.
- Solo (tour 1) : sweeps 3 cordes Sol-Si-Mi aiguë en triolets (montée, redescente, montée, note tenue), cases 4 à 10 ; sur La m et Ré m7 la Mi aiguë garde 5-8, sur Sol# dim7 et Mi elle garde 4-7. Sweeps 5 cordes (depuis la La case 7) sur le La m et le Mi de la descente, en doubles croches ; le Mi finit sur Sol#. `position` sur chaque accord. Vérifié en lecture : toutes les notes jaunes sur les cases écrites.
- Tour 2 : guitare muette (`soloTour2Muet`), shakuhachi (`phrase2`, notes d'accord, respirations) allumé en VERT (#3ed67a) : `_phraseShowFret` prend le vert quand `_phraseSonGrille==="shakuhachi"`, le rose reste pour le sax.
- Niveaux (bande téléphone) : rythmique −25,8 (comme Malmsteen Bach), Solo −24,2, flûte −24,0. Artifact `1796068277-714e`. Outil : `outils/patch1559.py`.

## v1560 (30/11) — `metal-becker-si-reste` « Becker — le Si qui reste » (Metal, 76, ballad, Mi majeur)
- 2e grille sweep demandée par Jérémy (« c'est bien écrit, tu m'en fais une autre ? »). Ses choix : côté lumineux (majeur) ; synthé à la Rudess au 2e tour ; rythmique cases 4 à 7 : Mi x-7-6-4-x-x, Si/Ré# x-6-4-4-x-x, Do#m7 x-4-6-6-5-x, La add9 x-x-7-6-5-x, Mi/Sol# x-x-6-4-5-x, Si x-2-4-4-x-x.
- Grille : Mi, Si/Ré#, Do#m7, La add9, Mi/Sol#, La add9, Si, Mi (basse Mi Ré# Do# La / Sol# La Si Mi). Chaque sweep (3 cordes, triolets) finit sur le même Si tenu, Mi aiguë case 7 ; sur Si, le sweep monte au Do# (case 9) et retombe sur Si. Sweep 5 cordes seulement sur le dernier Mi (La case 7).
- Synthé (`phrase2`, `phraseSon:"rudess"`) en VIOLET (#b07cff) sur le manche : `_phraseShowFret` → vert shakuhachi, violet synthé, rose sax.
- Niveaux : rythmique −24,7, Solo −23,2, synthé −23,6, basse −24,5. Vérifié en lecture : 114 notes sur les cases écrites, couleurs justes. Artifact `1796070166-cde1`. Outil : `outils/patch1560.py` (arguments phraseDb rythmeDb soloDb).
