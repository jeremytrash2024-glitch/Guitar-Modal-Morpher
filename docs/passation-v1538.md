# Guitar Modal Morpher — passation v1538

Fait suite à `passation-v1481.md`, qui garde tout l'historique v1481 → v1538 en détail. Ce document résume ce qu'il faut savoir pour repartir.

## Où en est-on

| Élément | Valeur |
|---|---|
| Artifact | slug `58b79e64-97a5-41f5-b199-4a0f02dc73f8`, public, titre « Guitar Modal Morpher ». En ligne : **v1538** `1796029939-fdb6`, SHA `95ddb73d…` |
| GitHub | branche `Guitar`, **à jour en v1538** (commit `f37aab2`) |
| Copie locale | `/home/claude/w/art1538.html` (identique à l'artifact) |

## Règles de Jérémy (toujours valables)
- Agir en professeur de musique ; **poser les questions avant de coder** ; ne pas discuter pour rien.
- Il ne peut pas copier-coller depuis l'appli : proposer les choix par boutons (AskUserQuestion), peu à la fois. Le texte écrit entre deux appels d'outils ne lui est pas visible.
- Notes avec majuscule (La, Ré, Fa#). Pas de reggae.
- Expliquer par l'oreille et le geste de la main.
- **Doigtés** :
  - pas de barré en case 1 ;
  - au plus 3 cases ;
  - au plus 4 doigts ;
  - la corde étouffée ne le dérange pas ;
  - un accord de passage n'est jamais plus dur que l'accord principal ;
  - pas de grilles où les mêmes cordes à vide aiguës sonnent sous tous les accords ;
  - « ça dépend des fois » : ne pas en tirer de règle plus large.
- **Écoute** : téléphone, haut-parleur, toujours avec nappe et chœur. S'il écrit « (écouteurs) », c'est aux écouteurs. Il aime une basse **devant la guitare**.
- **Le « bzz bzz en rythme »** = étouffé saturé (riff `"c"`). Il n'en veut plus nulle part : ne plus jamais l'utiliser.
- Chaque grille refaite ou corrigée → une ligne en tête de `const NOUVEAUTES=[`.

## Repères de niveau (bande tél., `outils/couches-actif.py`)
| Couche | Niveau |
|---|---|
| Rythmique | ≈ −23,5 |
| Solo | ≈ −21,5 à −22,5 |
| Basse | ≈ 1 à 2 dB au-dessus de la guitare |

**Pièges** :
- avec `son:"crunch"`, la saturée sort 6 à 12 dB plus fort, Solo compris ;
- sans elle, un Solo saturé tombe d'≈ 13 dB.

Remesurer après chaque changement de son.

## Pièges appris dans cette session
1. **Le champ `scale` : le premier champ est la tonique du mode.**
   - `E:harmonicMinor:4` = Mi phrygien dominant (sur E7) ;
   - `A:1` = La dorien ;
   - `E:2` = Mi phrygien ;
   - `E:6` = Mi locrien.

   Avec `A:harmonicMinor:4` sur E7, le clavier jouait Do# et Sib, et Jérémy entendait faux.
2. **Le clavier, la nappe et le chœur ajoutent des tensions** (9e, 13e) à partir du nom de l'accord et de `scale`. Pour une nappe qui joue exactement le doigté : `nappeAccord:true`.
3. **`js()` des scripts de patch** : `json.dumps(l, ensure_ascii=False, separators=(",", ":"))`. Sinon les gestes « tiré vib » se collent en « tirévib » et sont muets ; c'était le cas dans les Solos Metal de v1523 à v1533. `_gesteDe` découpe aux espaces.
4. **Regex sur le fichier** : limiter un remplacement au texte de la grille. Le dernier segment « jusqu'à la grille suivante » court jusqu'à la fin du fichier, donc dans le JS. Un `replace("[,","[")` y a cassé l'appli : erreur `_currentFamily is not defined`, rattrapée avant de publier.
5. **`verif-justesse`** : beaucoup de pics « hors accord » sont des harmoniques (5e, 6e, 7e de la basse ou du clavier, avec des écarts de −14 c ou −31 c typiques). À vérifier par calcul avant de corriger.
6. **Rang de la folk (`f`)** : rangs 0-3 pour un accord de 4 notes ; au rang 4, c'est `folkPlus`.

## Ce qui a été fait (v1534 → v1538)
- **v1535** :
  - les gestes des Solos Metal sont réparés (66 gestes) ;
  - 4 grilles nouvelles en Metal, après Haendel :
    - `metal-malmsteen-sensible` : le diminué 0-x-3-4-3-4 monte de 3 cases en 3 cases sur le Mi à vide ;
    - `metal-malmsteen-bach` : la basse descend La, Sol, Fa#, Fa, Mi sous le La tenu ;
    - `metal-megadeth-mi` : Mi m, Fa, Sol, Sib sur le Mi, au galop ;
    - `metal-megadeth-kiko` : le Fa# tenu sur Mi m9, Do maj7#11, La m13, Si7.
- **v1536**, retours de Jérémy :
  - Ré/Fa# → **2-x-0-2-3-2** ;
  - gammes corrigées (piège 1) ;
  - les quatre en **folk arpégée** (`son:"crunch"` retiré) ;
  - `nappeAccord:true` ;
  - `soloDb` remontés (3 à 5).
- **v1537** : étouffés `c` retirés de 12 grilles (Polymétrie, 7 Échelles Metal, `cla-echhong-hongrois`, les 4 nouvelles) ; folk remontée à ≈ −23,2.
- **v1538** : La m6 de `metal-echhong-ultraphrygien` en **x-0-7-5-7-5** (son choix).

## Méthode de livraison
1. Patch Python dans `outils/patchNNNN.py`, de `/home/claude/w/artN.html` vers `artN+1.html`.
2. Mesurer :
   - `couches-actif.py <art> <id> guitare,solo,basse "gr.intro=0"` ;
   - `verif-justesse.py <art> <id>` ;
   - si besoin, `tout-ensemble.py`.
3. Publier : `publish_files` avec `files:[{as:"index.html", path}]`, `base_version`, `shared_live:"public"`, `artifact_title:"Guitar Modal Morpher"`. Puis comparer le SHA avec `list_files`.
4. Dépôt :
   - `python3 outils/repo-depuis-artefact.py artN.html /home/claude/gmm/index.html repoN.html`, puis copier le résultat dans `index.html` ;
   - commit avec les lignes `Co-Authored-By` / `Claude-Session` ;
   - `git -c push.negotiate=true push -q origin Guitar`.
5. Passation (`docs/`), puis copie dans le projet (`claude/…`).

## Reste à faire
- **Avis de Jérémy** :
  - sur les 4 grilles Malmsteen / Megadeth en folk : il n'a encore commenté que Malmsteen 2 ;
  - sur les Solos Metal maintenant que les bends et le vibrato marchent.
- **Barrés en case 1** (48 occurrences, « on y reviendra »). La proposition détaillée est dans `passation-v1481.md`, section « Reste à faire ». À présenter par boutons, peu de lignes à la fois.
- **À surveiller** :
  - F#7/E x-7-8-6-7-x de l'Échelle hongroise Metal pourrait aussi être tendu ;
  - Blast utilise les trois cordes aiguës à vide sous chaque accord, contre sa règle.

  Ne pas changer sans lui demander.
- Retours en attente : le trémolo v1513, les craquements après v1511, le nylon et la contrebasse en Jazz.
