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
- La ligne « Arpège de La m7 : … » est un autre élément, inchangée. La place de la ligne sous le manche reste réservée (piste : la rendre au manche sur les grilles sans étapes).
- Test : outils/legende1640-test.js (7 OK ; 5 FAIL sur v1639). legende1639-test.js marqué obsolète. Repassés verts : marche1637, accent1638, lecon1635, lecon1636, boucle1634, carac1633, equi1630, emo1625, sons1640.
- Artefact BxQFAd… : v1640 = 1796578579-0e1d.
