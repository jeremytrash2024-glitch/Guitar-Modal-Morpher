# Passation — deux versions : complète et sons à part (06/12, après v1639)

Choix de Jérémy : deux sorties du même fichier.
- **complet.html** = version de travail, un seul fichier, sons dedans. C'est elle qu'on modifie, qu'on publie sur l'artefact BxQFAd… et qu'on télécharge pour jouer sans réseau. Lien de secours sur Pages : `/complet.html`.
- **index.html + sons/** = version GitHub Pages (le lien partagé). Elle est FABRIQUÉE : `python3 outils/build-sons-separes.py` (complet.html → index.html + sons/NOM.js?v=empreinte). Ne jamais l'éditer à la main.
- Les mêmes sons partout pour l'instant (Rhodes / Slap / Clavecin enregistrés non remis, choix de Jérémy).

Mécanique : les 10 banques `window.*_ECH_*={…}` sortent chacune dans `sons/NOM.js`, remplacées par `<script src>` à la même place (chargement synchrone, ordre inchangé). Le script vérifie l'aller-retour octet pour octet avant d'écrire. Banque retirée de l'app → son fichier est supprimé de sons/.
Poids : complet.html 12,4 Mo → index.html 3,1 Mo + sons/ 9,3 Mo.

Piège trouvé : un commentaire `/* … */` cherché avec `.*?` en mode DOTALL traversait `</script>` et avalait le bloc d'avant (SyntaxError, BASS_ECH_PICK absent). Test navigateur : outils/sons1640-test.js (Chrome sans tête, compare les 10 banques, décode un son, zéro erreur JS) — rouge sur ce bug, vert après correction.

À savoir : l'export PDF charge jsPDF depuis cdnjs → demande du réseau, même dans la version complète.
Routine de livraison : modifier complet.html → build → tests → commit des trois (complet.html, index.html, sons/) ; artefact = complet.html.

## v1640 (06/12) — légende du bas sans doublon de gamme
- En paysage, « 🎯 La Dorien » (bandeau gridScaleNow, joue la gamme au tap) et « La dorien » (légende #paysLabel) disaient la même chose. Choix de Jérémy : garder le haut ; le bas n'écrit plus de nom de gamme.
- _paysAfficher : sur une grille sans étapes (pays), la légende se vide → le nom de la grille reprend sa place (#paysageGrilleNom, vue Accords). Les annonces d'étapes (🇮🇪 Irlande…) restent.
- _paysMontrerGamme (v1639) : ne réécrit plus de gamme ; à l'arrêt, ‹ › ne remplace plus une annonce d'étape par un nom de gamme (bug de v1639, vu par le test).
- La ligne « Arpège de La m7 : … » est un autre élément, inchangée. La place de la ligne sous le manche restait réservée : rendue au manche en v1641.
- Test : outils/legende1640-test.js (7 OK ; 5 FAIL sur v1639). legende1639-test.js marqué obsolète. Repassés verts : marche1637, accent1638, lecon1635, lecon1636, boucle1634, carac1633, equi1630, emo1625, sons1640.
- Artefact BxQFAd… : v1640 = 1796578579-0e1d.

## v1641 (06/12) — la hauteur de la ligne du bas rendue au manche
- body.sans-etapes (tenu à jour toutes les 400 ms d'après _activeGrid, qui change en une dizaine d'endroits) : grille sans annonces d'étapes → plus de place réservée sous le manche. En paysage 1206×540 : manche 476 → 504 px (+6 %). Grilles à étapes : inchangées (476 px).
- Le nom de grille annoncé par ⏭ (_landChangerGrille) passe en bandeau sombre centré sur le bas du manche, et s'efface au bout de 2,6 s (avant, il restait posé).
- Test : outils/manche1641-test.js (Chrome sans tête ; à servir en http://127.0.0.1:8766/ ; 3 FAIL sur v1640). Repassés verts : legende1640 et les suites 1625→1638, sons1640.
- Artefact BxQFAd… : v1641 = 1796578888-3b9b.

## Partage et pistes ouvertes (état au 06/12, 19 h 50)
- Partage : le lien à donner est la version légère (lien Pages habituel). complet.html se mentionne en second, « pour jouer hors ligne » (fichier téléchargé). Le lien artefact Claude ne se partage pas.
- Honnêteté sur le gain : à la 1re visite, la légère télécharge à peu près autant (~12 Mo, les sons sont chargés dès l'ouverture) ; le gain vient aux visites suivantes et à chaque mise à jour (seule la page de 3 Mo est rechargée).
- Piste proposée, pas lancée : charger chaque banque de sons seulement quand une grille en a besoin (1re visite plus légère). Gros chantier → questions à Jérémy avant de coder.
- L'outil de publication signale que des personnes hors organisation n'ont pas pu ouvrir une version précédente de l'artefact (raison inconnue) ; sans conséquence, Jérémy ne partage que GitHub.
- Dernier état : v1641 partout (artefact 1796578888-3b9b, GitHub 3fcdb3f, branche Guitar). Clone de travail : /home/claude/guitar-modal-morpher ; jsdom pour les tests dans /tmp/jsd (à réinstaller dans une nouvelle session : npm i jsdom@24).

## v1642 (06/12) — « La tierce en dessous » : la 2e moitié ne répète plus le même dessin
- Jérémy : « les derniers accords ont le même schéma d'arpège ». 10 accords sur 12 suivaient le même moule : 4 croches qui montent, note longue au temps 3, redescente, note longue au temps 7.
- Ses choix : réécrire la 2e moitié entière (tierce au-dessus) avec les quatre façons mélangées : arpège qui descend, arpège brisé, approches d'un demi-ton, rythme et silences. La 1re moitié, le sax, la basse, les doigtés et les arpèges affichés ne bougent pas.
- Notes hors arpège seulement en croches à contretemps, résolues d'un demi-ton (Ré#→Mi, Do#→Ré, Si→Si♭, Sol#→La, Si♭→La). Rien au-dessus de Do5.
- Script outils/patch1642.py ; test outils/tierce1642-test.js (7 FAIL sur v1641, 4 sabotages rouges). Repassés verts : accent1638, marche1637, lecon1635, lecon1636, boucle1634, carac1633, equi1630, emo1625, legende1640.
- Artefact BxQFAd… : v1642 = 1796587249-67bc. GitHub : 74c7009 poussé sur la branche Guitar (07/12, après autorisation du dépôt dans la session).

## v1643 (07/12) — « La tierce en dessous » : guitare et sax se répondent
- Choix de Jérémy : dialogue, un accord chacun ; le sax joue les mêmes arpèges que la leçon (dessous en 1re moitié, dessus en 2e).
- Tour 1 : guitare sur les accords d'index pair (Ré m7, Do 6/9, Do 7…), sax (phrase) sur les autres. Tour 2 : rôles inversés (soloEcrit2 = l'ancienne phrase de guitare des accords impairs ; phrase2 = sax sur les pairs) → chaque arpège passe une fois à la guitare. soloTour2Muet retiré ; l'ancien sax du 2e tour (24 mesures seul) est remplacé.
- Relais : l'un finit souvent sur une note voisine d'un demi-ton, l'autre entre sur la note visée. Sax entre Do#4 et La5, temps forts dans l'arpège, voisines à contretemps.
- Niveaux (couches.py, bande tél., chaque voix ne joue qu'un accord sur deux) : Solo −27,6, sax −28,0 avec phraseDb 4 → 5.
- Script outils/patch1643.py ; test outils/tierce1643-test.js (12 FAIL sur v1642, sabotages rouges) ; tierce1642-test.js marqué obsolète. Suites 1625→1640 vertes.
- Artefact BxQFAd… : v1643 = 1796622715-915e. GitHub : f37dbe6 (branche Guitar).

## v1644 (07/12) — « La tierce en dessous » : 3e tour, le sax seul
- Choix de Jérémy : remettre l'ancien sax du 2e tour (v1591, 24 mesures, Do majeur puis Fa majeur) en 3e tour.
- Moteur : nouveau champ de grille `phrase3` = cycle de trois tours. _phraseDeBrut renvoie phrase / phrase2 / phrase3 selon tour%3 ; _scheduleSoloBar : `_tour3` → la guitare se tait, `_tour2` suit tour%3===1. Les grilles sans phrase3 gardent leur cycle de deux tours (vérifié sur jz-basse-marche).
- Test outils/tierce1644-test.js (rouge sur v1643, 3 sabotages rouges) ; tierce1643-test.js accepte désormais les badges ≥ v1643. Suites 1625→1643 vertes.
- Piège : un ', ' de trop avant phrase3 → SyntaxError (le test l'a vu : STYLE_FAMILIES absent). Toujours passer chaque <script> par vm.Script.
- Artefact BxQFAd… : v1644 = 1796625752-9415. GitHub : 872bf08 (branche Guitar).

## v1645 (07/12) — « La tierce en dessous » : contrebasse plus forte
- Jérémy aime la v1644 (3 tours) ; a demandé la contrebasse « un peu plus forte ». basseDb 0 → 3 (ne s'applique que parce que la grille a nappeAccord:true).
- Mesuré (couches.py, bande tél.) : basse −26,7 → −24,5 dB ; guitare −21,6 inchangée (la rythmique reste devant, repère v1630).
- Test outils/basse1645-test.js. Artefact v1645 = 1796631990-f4dd. GitHub 7ff0baa.
