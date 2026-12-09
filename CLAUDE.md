# Consignes pour travailler sur ce dépôt

Le dépôt est celui de Jérémy (guitariste, bassiste, professeur). Il ne lit pas le code : il juge à l'oreille et à l'œil, sur son téléphone Android (Honor, Chrome, texte agrandi). Il parle français ; le code reste en anglais, les textes de l'app en français.

## Avant toute chose

1. `git pull origin Guitar`
2. `python3 outils/verifier.py` → doit afficher « TOUT EST COHÉRENT ». Sinon, on règle ça d'abord.
3. Lire `docs/ETAT.md` (l'état du jour, la routine, ce qui est en cours).

## Règles

- **On ne modifie que `essai/complet.html`.** `essai/index.html`, `essai/sons/`, `complet.html`, `index.html` et `sons/` sont fabriqués par `outils/publier.py`. On ne les touche jamais à la main.
- **La stable ne bouge que quand Jérémy dit « passe en stable »** (`python3 outils/publier.py stable`).
- **Poser des questions avant de coder** : un ou deux choix concrets, à toucher, pas un long tableau (il ne peut pas copier-coller dans l'app Claude). Diagnostic avant solution ; mesurer dans le code avant d'affirmer.
- **Un pas à la fois** : un sujet par version, badge `vNNNN · jj/mm` à chaque livraison.
- **Tests** : chaque version a son `outils/xxxNNNN-test.js`, rouge sur la version d'avant, vert sur la nouvelle, avec un sabotage qui le fait rougir. Les tests navigateur se lancent en servant la racine sur http://127.0.0.1:8766/ (Chrome : `/usr/bin/google-chrome`, Playwright : `/opt/npm-tools/node_modules/playwright`). Les tests jsdom demandent `npm i jsdom@24` dans `/tmp/jsd`.
- **Quand Jérémy signale UN accord, ne corriger que celui-là.**
- **Musique** : jamais de solveur automatique de doigtés ; de vrais accords où la main bouge (pas trois cordes à vide identiques sous tous les accords) ; pas de reggae ; noms de notes en français avec majuscule (La, Ré, Fa#).
- **Sons enregistrés** : FluidR3 GM (Frank Wen), licence CC BY 3.0, crédités en bas de l'accueil (`#homeCredits`). Toute nouvelle source de sons doit y être ajoutée.
- **Après chaque livraison** : une ligne dans le Journal de `docs/ETAT.md`.
