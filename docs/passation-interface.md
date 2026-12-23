# Passation — refaire l'interface de toute l'application (écrite le 23/12, v1826)

Jérémy ouvre une conversation dédiée à ce chantier. Cette fiche en est le point de départ. À lire avec `ETAT.md` (versions, routine, règles).

## Ce qu'il a demandé

- 23/12 : « Le bouton est sous 2/3 écrans de scroll mais il fonctionne. Tu m'amènes à quelque chose que je voudrais retravailler dans une fenêtre dédiée. » Quoi ? « **L'interface de l'application entière.** »
- Rien d'autre n'est décidé. Aucune maquette, aucun choix de sa part : ce qui suit est un constat et des pistes, à lui soumettre.

## Constat, mesuré sur la v1826 (téléphone debout, 393 × 760, grille « La lumière qui baisse »)

| Écran | Hauteur | Commandes visibles | dont moins de 40 px |
|---|---|---|---|
| Accueil | 5,4 écrans | 15 cartes | 0 |
| Une grille (onglet Manche) | 5,5 écrans | 98 | 67 |
| Théorie | 1,7 | 28 | 8 |
| Rythme | 1,1 | 142 | 127 |
| Entraîn. | 15,5 | 100 | 51 |
| Chercher | 1,0 | 12 | 4 |

Sur l'écran d'une grille :

- ▶ Jouer la grille est à **2,9 écrans** du haut, 🎷 Exercice à 3,1, les interrupteurs Basse / Solo à 3,2-3,4. Le manche, lui, est en haut (0,3) : on ne voit pas le manche quand on règle ou qu'on lance.
- Les diagrammes d'accords et la ligne de basse prennent presque tout l'espace entre le manche et ▶.
- Tout est au même niveau : ce qu'on touche en jouant (lecture, À toi, Solo, Sax, Basse), ce qu'on règle une fois (sons, niveaux, articulation, chœur), et ce qui sert rarement (Diagnostic son, étoiles, Exporter).
- Un même instrument est éparpillé : Basse oui/non, Son basse, Basse HP tél., Basse : Alternée sont à quatre endroits ; pareil pour nappe, chœur, solo et sax.
- 13 couleurs de bordure et 10 tailles de texte sur ce seul écran.
- Libellés qui débordent sous la flèche des listes : « Son basse : Doigts en… », « Rythmique : Normale », « Batterie : En retrait ».
- Sur un accord, la petite flèche ← flottante recouvre du contenu.
- En dessous de la grille, l'outil Arpèges rallonge encore la page.

Accueil : 15 cartes très hautes, il faut 5 écrans pour voir la dernière ; elles sont déjà rangées par usage (Jouer, Comprendre, S'entraîner, Outils), choix de Jérémy.

## Ce qui est acquis, à ne pas casser

- Couché dans une grille : manche plein écran, bandeau en haut, boutons sur les côtés, réglages dans le panneau 🎚. C'est la vue la plus aboutie ; il l'utilise beaucoup, elle peut servir de modèle pour le portrait.
- Écrans déjà refaits et validés par lui, tous sur le même principe (des étapes, une chose à la fois, « Pour aller plus loin ») : Étude modale, Triades & quartes, Couleurs modales, Chord Melody, Koto.
- Style qu'il aime : épuré façon Material, fond noir, pastilles bleues avec degrés, tonique cerclée d'or, rond violet plein pour la note du mode, orange pour la note d'arrivée de l'exercice.
- La flèche ← ronde : toujours visible, sans texte. Ne jamais ajouter de texte aux boutons flottants.
- Accueil rangé par usage ; crédits et nom en bas de l'accueil.
- Numéros et points du manche agrandis (v1826).
- ▶ / ⏸ toujours accessible en lecture ; Pause garde la mesure.
- Aucune fonction ne disparaît sans qu'il le dise. On range, on ne supprime pas.

## Ses goûts, à respecter

- Maquette d'abord, puis code. Il valide sur capture.
- Questions avant de coder, à toucher (il ne peut pas copier-coller depuis l'app), peu à la fois.
- Il rejette les ajouts et superpositions qui chargent l'écran ; il aime qu'on enlève.
- « Remets comme avant » arrive : garder chaque étape facile à annuler.
- Il partage l'app : elle doit être claire pour quelqu'un qui ne sait pas où est quoi.
- Phrases courtes, pas de mots d'initié.

## Contraintes techniques

- Honor 90 Smart, Chrome, **texte agrandi** dans la fenêtre Claude : tester aussi avec `html{font-size:20px}`, debout 412 × 690 et couché 925 × 300.
- Un seul fichier de travail, `essai/complet.html` ; un script `outils/patchNNNN.py` par étape ; rien en stable sans « passe en stable ». Stable = v1826, essai = v1826 (23/12).
- Beaucoup de tests cherchent des boutons par leur texte ou leur id (`gridPlayBtn`, `aToiB`, `boardScaleNow`, `boardScroll`…) : **déplacer** les éléments existants plutôt que les recréer.
- Tous les interrupteurs passent par `_gridToggleSync` (portrait et paysage restent d'accord) ; construction dans `_rgcInterrupteurs(gr,card)`. Le panneau 🎚 du paysage a ses propres boutons (`cp-ch`).
- `renderGridChords` reconstruit la carte de la grille : tout ce qui y est ajouté à la main disparaît au changement de grille.
- Les captures et mesures se refont avec Playwright (voir les tests de `outils/`).

## Pistes à lui proposer (aucune n'est validée)

1. **Commencer par l'écran d'une grille**, debout : c'est là qu'il passe son temps et là que le défilement gêne.
2. Le manche reste en haut, et une barre fixe sous le manche, à portée de pouce : ▶ / ⏸, ■, À toi, Solo, Sax, 🎚.
3. Le reste dans un panneau 🎚 qui s'ouvre par-dessus, une ligne par instrument (allumé, son, niveau), comme en paysage.
4. Les accords en bande qui défile de côté sous le manche, l'accord en cours en grand, au lieu d'une pile de cartes.
5. Ensuite l'accueil (cartes plus basses, tout visible en un ou deux écrans), puis Rythme et Entraîn., puis le reste.

## Premières questions à lui poser

1. Par quel écran on commence ? (une grille debout / l'accueil / tout le style d'abord)
2. Quand tu joues, quels boutons veux-tu toujours sous la main ? (plusieurs réponses)
3. Tu joues plutôt téléphone debout ou couché ?
4. Une app dont tu aimes l'allure, en capture ? (facultatif)

Puis une maquette de l'écran choisi, en deux versions au plus.

## Fait à côté, dans la conversation d'origine

Les grilles, l'exercice 🎷 / 🎤 À toi et les sons continuent là-bas. Pour éviter d'écraser le travail de l'autre : `git pull origin Guitar` avant chaque étape, et vérifier le badge de version.
