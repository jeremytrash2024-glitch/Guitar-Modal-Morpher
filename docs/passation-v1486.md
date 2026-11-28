# Guitar Modal Morpher : passation v1478 → v1486 (28/11/2026)

Le dépôt est désormais **identique à l'artifact v1486** (`1795872309-a4b7`), à l'enveloppe près : l'artifact n'a pas le manifeste PWA ni l'invite d'installation.

## Comment le dépôt a été resynchronisé
L'artifact a été relu en entier par `read_file` en gros morceaux (les gros résultats sont enregistrés sur disque par l'outil), sauf les lignes d'échantillons de plus de 960 Ko, reprises du dépôt (inchangées). Le fichier reconstitué a la même empreinte SHA-256 que l'artifact (`e23350d8…`). Script : `outils/assemble-artefact.py`.

## Contenu
- **v1478 → v1480** (session du matin, voir la passation v1478 du projet) : onglet « Les dés » dans le Solfège greffé (patch texte `#gmmSolfegePatch`), gammes des « Douze visages » écrites en bémol (`_racineAffichee`, `gammeParAccord`), carte d'accord touchée à l'arrêt qui montre sa gamme (`_gridMontrerGamme`, `_racineGrille`).
- **v1481 → v1485** : geste « glissé », 4e champ (geste) dans la Phrase, synthé lead `phraseSon:"rudess"` (attaque franche, legato), `echo:true`, `intro:N`. Grille modèle « Lumière en La » validée par Jérémy : « cette progression est le modèle ».
- **v1486** : lot 1 Rock sur le modèle (Le Mi qui ne bouge pas, La triade qui glisse, Le soulèvement).

## Outils ajoutés
`outils/lot.py` (notation compacte « Mi5:.5:g+v » → soloEcrit/phrase, rôles A/B), `outils/lot1486.py` (exemple), `outils/frot.py` (frottements et chevauchements Solo/synthé), `outils/intro.py` (vérifie l'intro muette puis l'entrée du Solo).

La passation détaillée (recette, retours de Jérémy, reste à faire) est dans le projet claude.ai : `claude/passation-v1481.md`.
