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
