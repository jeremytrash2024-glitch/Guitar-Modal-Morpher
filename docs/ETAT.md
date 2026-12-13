# État du Guitar Modal Morpher — fiche unique

Cette fiche dit où en est l'app **aujourd'hui**. On la met à jour à chaque livraison (une ou deux lignes), au lieu d'ouvrir une nouvelle passation. Les anciennes passations (`docs/passation-*.md`, et celles du projet Claude) restent comme historique : on ne s'en sert que pour retrouver un détail.

## Versions en ligne (au 09/12/2026)

| | Version | Où |
|---|---|---|
| **Stable** (le lien partagé) | v1652 · 09/12 | https://jeremytrash2024-glitch.github.io/Guitar-Modal-Morpher/ |
| **Essai** (icône « Morpher essai » de Jérémy) | v1671 · 13/12 · ESSAI | https://jeremytrash2024-glitch.github.io/Guitar-Modal-Morpher/essai/ |
| Hors ligne (fichier complet, stable) | v1652 | …/Guitar-Modal-Morpher/complet.html |
| Fenêtre Claude (artefact, = essai) | v1653 (pas mise à jour depuis) | https://claude.ai/artifact/BxQFAdNEXNLyPzQoihGfhR — ne se partage pas |

Dépôt : `jeremytrash2024-glitch/Guitar-Modal-Morpher`, branche **Guitar** (la seule ; c'est elle que sert GitHub Pages).

## Les fichiers

- `essai/complet.html` — **la version de travail**. On ne modifie que celle-là.
- `essai/index.html` + `essai/sons/` — fabriqués par `python3 outils/publier.py essai`.
- `complet.html`, `index.html`, `sons/` — la stable. Fabriqués par `python3 outils/publier.py stable`, **seulement quand Jérémy dit « passe en stable »**.
- `outils/` — scripts de modification (`patchNNNN.py`) et tests (`*-test.js`).

## Routine d'une séance

1. `git pull origin Guitar`, puis `python3 outils/verifier.py` : il doit dire « TOUT EST COHÉRENT ». Sinon, on règle ça avant tout.
2. Questions à Jérémy avant de coder (voir CLAUDE.md).
3. Un script `outils/patchNNNN.py` modifie `essai/complet.html` (badge vNNNN · jj/mm inclus) ; chaque `<script>` passe par `vm.Script`.
4. `python3 outils/publier.py essai`, un test `outils/xxxNNNN-test.js` rouge sur l'ancienne version et vert sur la nouvelle, plus les tests voisins.
5. Commit + push sur Guitar ; artefact BxQFAd… = `essai/complet.html` (publish_files, shared_live public).
6. Une ligne dans « Journal » ci-dessous.

## Ce qui est en cours

- Premortem du 08/12 : fait 1 (sons à la demande, v1646), 3 (essai / stable), 5 (crédits CC BY, v1648), 4 (cette fiche, CLAUDE.md, `outils/verifier.py`). Reste 2 : tester sur iPhone — une collègue de Jérémy doit l'essayer (lien stable envoyé le 09/12) ; README corrigé en « pas encore testé ».
- Idée en attente : bouton « Signaler un souci » (copie version + appareil).

## Journal (le plus récent en haut)

- 13/12 — v1671 (essai) : « Deux notes changent de pays », démêlage (Jérémy : koto/shamisen et koto/guitare se mélangent, trop de monde ; choix : registres séparés). Koto une octave plus haut (Mi5–Mi6, kotoDb 6 : en haut il sonnait −4 dB), guitare dessous (aigu La4) ; flûte seulement sur les 3 accords byzantins (Sol#, Ré#) ; shamisen en Solo écrit sur les 5 accords japonais, silence sur les byzantins. Test etages1671-test.js (rouge v1670, vert, sabotage rouge) ; niveaux1668, rythme1669, claire1670 assouplis sur kotoDb (≥ 4).
- 13/12 — v1670 (essai) : « Deux notes changent de pays », rythmique en électrique claire (voix guitar + guitare:"electric") au lieu de la nylon, choisie par Jérémy : la nylon se confondait avec le koto. Seule −20,8 dB RMS (nylon −21,3), rythmeDb +5 gardé. Test claire1670-test.js (rouge v1669, vert, sabotage rouge).
- 13/12 — v1669 (essai) : « Deux notes changent de pays », rythmeDb +5 (Jérémy ne distinguait pas la rythmique nylon) : seule −26,3 → −21,3 dB RMS ; le mélange complet passe de −18,7 sans elle à −16,9 avec. Test rythme1669-test.js (rouge v1668, vert, sabotage rouge).
- 13/12 — v1668 (essai) : « Deux notes changent de pays », niveaux (Jérémy : la basse prend toute la place, flûte et cordes trop faibles). Mesuré chaque partie seule (RMS) : basse −11,3 → −26,3 dB (basseDb −21), shakuhachi −27,9 → −23,9 (phraseDb +4), koto −29,9 → −26,3 (kotoDb +4, nouveau réglage de grille), shamisen −31,4 → −28,1 (soloDb +3,5) ; rythmique −26,3, batterie −24,5, taiko −30,1. Test niveaux1668-test.js (rouge v1667, vert, sabotage rouge).
- 13/12 — v1667 (essai) : nouvelle grille Progressif « Deux notes changent de pays — Mi byzantine sous le koto » (prog-byzantin-koto, 5/4, ♩ 84, en tête des Nouveautés), demandée par Jérémy : le koto reste en Mi miyako-bushi (japanese:5), les accords ajoutent Sol# (Mi(b9), La m(maj7)) et Ré# (Mi maj7) — la gamme passe en Mi double harmonique (hungarianMinor:4). Doigtés choisis par Jérémy (x-x-2-2-0-1 → x-x-2-1-0-1, etc.). Deux outils de grille : kotoMotif/kotoMotif2 (ligne de koto au son du koto virtuel, interrupteur « Koto » sur ces grilles seulement ; niveau mesuré −30 dB RMS contre −26/−27 pour rythmique et Phrase) et taiko:true (taiko d'office même sous 100). Shamisen au Solo sur les accords japonais, guitare sur les byzantins (Auto). Test byzantin1667-test.js (rouge v1666, vert, deux sabotages rouges).
- 13/12 — v1666 (essai) : « Deux noms, un seul accord » (Jazz), les deux Sol m9 x-10-x-10-10-10 (Sol Fa La Ré, sans tierce) deviennent x-10-8-10-10-x (Sol Sib Fa La), choisi par Jérémy ; la grille remplace « Trois triades » en leçon 4.3 de la Méthode, et « Un arpège, six accords » remplace « Devant, sur, derrière le temps » en 4.6. Test solm91666-test.js (rouge v1665, vert, sabotage rouge).
- 13/12 — v1665 (essai) : suite de v1664, les noms de notes de la gamme altérée suivent ses degrés de dominante (_spellPc) : Sol altéré = Sol Lab La# Si Do# Mib Fa, au lieu de … Dob Réb … (le 3 s'écrivait Dob). Autres gammes inchangées. Test altere1665-test.js (rouge v1664, vert, sabotage rouge).
- 13/12 — v1664 (essai) : la gamme altérée écrit ses degrés en dominante, R b9 #9 3 #11 b13 b7 (avant : b2 b3 b4 b5 b6), demandé par Jérémy : la carte d'accord disait 3 et b13, le manche b4 et b6. Noms seulement, formule inchangée ; ultralocrien et phrygien b4 non touchés. Test altere1664-test.js (rouge v1663, vert, sabotage rouge). Dans la Méthode, les pastilles pleines de l'altérée sont 1-3-b7 (choix de Jérémy).
- 13/12 — v1663 (essai) : palier 4 de la Méthode Morpher, choix de Jérémy. « La substitution tritonique » : Mi m7 x-7-9-7-8-x (même écart que celui refusé en leçon 1.1) devient x-7-5-7-8-x, la forme du Ré m7 deux cases plus haut. « La note qui frotte » : Mi m7 0-2-0-0-0-0 (cinq cordes à vide) devient 0-2-2-0-3-0. « Devant, sur, derrière le temps » garde son Mi m ouvert (la leçon porte sur le placement). Test methode1663-test.js (rouge v1662, vert, sabotage rouge).
- 13/12 — v1662 (essai) : « Mi phrygien dominant, détour hongrois », le Mi(b13) d'ouverture x-x-2-4-1-4 (casse-doigts) devient x-7-6-5-5-x, choisi par Jérémy pour la leçon 3.6 de la Méthode. Test hongrois1662-test.js (rouge v1661, vert, sabotage rouge).
- 13/12 — v1661 (essai) : « Échelle des modes 4/7 · La dorien » (Funk), Mi m7 en 0-2-2-0-3-0 au lieu de x-7-9-7-8-x, demandé par Jérémy pour que la Méthode Morpher (leçon 1.1) et l'app montrent le même doigté ; la main descend avec la basse jusqu'au sillet. Description mise à jour. Test echelle1661-test.js (rouge v1660, vert, sabotage rouge). montee1655 et fiches1653 restent rouges sur leur seul badge, comme en v1660.
- 13/12 — v1660 (essai) : Montée jazz, Solo et Phrase réécrits « plus originaux » ; Jérémy a pris les quatre idées : rythme décalé, grands intervalles, une cellule qui mute (voisine d'un demi-ton à contretemps → note de l'accord → saut d'une 6te ou plus), approches chromatiques. Règles tenues et testées (montee1660-test.js) : temps forts sur l'accord, chromatiques à contretemps résolues d'un demi-ton, rien à un demi-ton de la basse, ♭13 de Sol 7 jamais tenue sur le temps, sax sous La#5, quatre parties différentes, fin sur Do. grille1656 et montee1658 assouplis (ils figeaient les anciennes notes).
- 13/12 — v1659 (essai) : Montée jazz, justesse avec basse, nappe et chœurs (demande de Jérémy). Mesuré : (1) sous Sol 7 la basse jouait Ré–La–La♭ (sans fondamentale:"nom", elle part de la note grave du doigté 10-x-9-10-8-x) → fondamentale:"nom" ; (2) la nappe ajoutait un La sur Do m(maj7) et Ré+Mi♭ collés sur Do m6 → nappeAccord:true ; (3) basseHarmoniques −4 faisait sonner un Mi contre le Mi♭ → −24 ; (4) rythmique −34,4 dB sous une basse à −22,9 → rythmeDb 16, basseDb 13, phraseDb 2, soloDb 9,5 : rythmique −24,1, Solo et sax −25,4, basse −28,2. Chœurs : notes de l'accord, rien à corriger. Vu aussi, non corrigé : les échantillons du sax La#5 et Do6 descendent d'environ 10 cents en tenue (Do#5 ~8). Test justesse1659-test.js.
- 13/12 — v1658 (essai) : Montée jazz, 2e tour différent (relu à sa demande : chaque tour répétait le même, la description parlait à tort de « 1er tour / 2e tour » pour les deux moitiés). Tour 1 inchangé (sax mesures 1-4, guitare 5-8) ; tour 2 : guitare 1-4 (soloEcrit2), sax 5-8 (phrase2), autres notes, Si → La gardé, fin sur Do. Description corrigée. Test montee1658-test.js (rouge v1657, sabotage rouge).
- 13/12 — v1657 (essai) : Montée jazz, Do m(maj7) 8-x-9-8-8-x (forme de fiche R x 7 b3 5) au lieu du barré 8-10-9-8-8-8 : mêmes cordes que Do m6, seule la corde de Ré bouge. Test montee1657-test.js ; grille1656-test.js mis à jour ; montee1654-test.js rougit exprès (il figeait l'ancien Do m(maj7)).
- 13/12 — v1656 (essai) : nouvelle grille Jazz « Montée jazz — le Si descend sur le La » (jz-montee-jazz, fin de famille, en tête des Nouveautés), tirée de la Couleur modale : choix de Jérémy ballade jazz en Do à 72, 8 mesures qui se répondent (Phrase au 1er tour, Solo au 2e qui s'attarde sur Do m6), contrebasse écrite qui mène à l'accord suivant, doigtés validés (fiches). Test outils/grille1656-test.js (rouge v1655, vert, sabotage rouge).
- 13/12 — v1655 (essai) : Montée jazz, Sol7 3-x-3-4-3-x → 10-x-9-10-8-x (forme Django « 5 x 3 b7 R x » ; Mi7 7-x-6-7-5-x en La), choisi par Jérémy : la main ne redescend plus en case 3 (en La, plus de Mi7 à vide). Quinte en basse. Test outils/montee1655-test.js.
- 13/12 — v1654 (essai) : Montée jazz, le m7 du début devient x-R-5-b7-b3-x (Rém7 x-5-7-5-6-x ; Sim7 x-2-4-2-3-x en La), demandé par Jérémy (il proposait aussi x-x-4-4-3-5 ; gardé celui qui a la fondamentale en basse). Un seul accord. Test outils/montee1654-test.js (rouge v1653, vert, sabotage rouge).
- 11/12 — v1653 (essai) : Couleurs modales aux doigtés des fiches d'accords de Jérémy (Djangolizer « Jazz Manouche Chords » + jazz-guitar-licks « 4 Minor 7 » et « add9, maj9, 9 »). 101/119 doigtés y étaient déjà ; 18 changés + ce qu'il faut pour garder le geste (Montée jazz : Dom(maj7)→Dom6 en case 8, le Si descend sur le La corde de Ré ; Tension altérée tout en case 7-8, La tenu corde de Ré case 7, Si7b9/7#9 avec la quinte Fa# → « emprunté » ; Fa maj7#11 → Fa maj9 ; Modale montante : Ré7 → Ré9 pour garder la fondamentale sur la corde de La). Test outils/fiches1653-test.js (rouge en v1652, vert, sabotage rouge). Les tests couleurs1615/1616/1617/1618/1619 figeaient les anciens doigtés et la règle « fondamentale en basse » : ils rougissent exprès (les 7b9 des fiches ont la quinte ou la b9 en basse). couleurs1612 rougissait déjà en v1652.
- 09/12 — v1652 en stable (demandé par Jérémy). ▶ Gamme, Étude modale, quiz et note tenue jouent la guitare du Solo : playPluck → playSoloTouche, PLUCK_GUITARE_K 1,33 mesuré (outils/niveau1652.js, ▶ Gamme −16,2 dB contre −16,3 avant ; une note de quiz sort ~4 dB plus bas qu'avant, au niveau d'une note touchée). Note tenue : la guitare s'éteint comme une corde.
- 09/12 — v1651 (essai) : le GRAND manche aussi (renderFretboard appelait playPluck, synthé triangle — c'est ce que Jérémy entendait encore en v1650). Toucher = playSoloTouche ; le mode « tenu » et les ▶ Gamme / quiz gardent playPluck.
- 09/12 — v1650 (essai) : les notes touchées sur un manche sonnent comme le Solo de la grille (guitare enregistrée ; sans grille, la guitare de la rythmique) au lieu du petit piano calculé. Voix "solo" (playSoloTouche), test solo1650-test.js.
- 09/12 — v1649 en stable. Accueil qui défile avec la page (bug « figé au démarrage » dans la fenêtre Claude). v1648 crédits en bas de l'accueil. v1647 Arpèges ‹ Position ›.
- 08/12 — essai / stable (`outils/publier.py`). v1646 sons à la demande (version GitHub).
- Avant : voir `docs/passation-*.md` et les passations du projet Claude « Morphing ».
