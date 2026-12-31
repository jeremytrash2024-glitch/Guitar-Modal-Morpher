# Chantier à part : le chug (cordes étouffées)

Ouvert le 31/12/2026, à traiter dans une conversation dédiée (demande de Jérémy).

## Ce qu'il a dit

- 31/12, sur la maquette « Megadeth en duel » : « Le chug en rythme : il faudra lui dédier une conversation. Quand on se balade en cordes étouffées, les notes n'ont pas le même son. »
- 30/11 : n'aime pas les étouffés saturés courts qui font « bzz bzz » en rythme ; les a fait retirer partout.
- 30/12 : n'aime pas la rythmique saturée en accords tenus (La dorien b2).

Donc : rien à remettre dans une grille avant qu'il ait validé un son, à l'oreille.

## Ce que l'app fait aujourd'hui (constat dans le code, v1997)

- `playChug` → `_chugRender(midi, variante, chugTone)` : un son **calculé**, une seule recette pour toutes les hauteurs.
- Coup étouffé d'un riff (`_guitEchJouer("saturee", _asc[0], …, 0.11 s)`) : la note saturée **ouverte**, coupée au bout de 0,11 s. Ce n'est pas une corde étouffée, c'est une corde ouverte raccourcie, d'où le « bzz ».
- Geste « m » d'un riff : les deux cordes graves, 0,11 s, même principe.
- `_gridMetalTight` : un coupe-bas à 150 Hz sur certains grooves.

Aucun des trois ne change de timbre selon la corde, la case ou la pression de la paume.

## Ce qu'une vraie main fait (à vérifier avec lui, guitare en main)

- La même note étouffée sonne plus mate sur une grosse corde haut placée que sur une corde fine en bas du manche.
- La corde à vide étouffée claque et gronde ; la note frettée est plus sèche.
- Plus la paume s'éloigne du chevalet, plus c'est mat ; la pression change la durée (30 à 250 ms).
- Aller et retour n'ont pas la même attaque ; le premier coup d'un galop est plus fort.

## Pistes

1. Banque enregistrée « Electric Guitar (muted) » de FluidR3 GM (même source et même licence CC BY 3.0 que les autres), une note tous les trois demi-tons au plus, passée ensuite dans une saturation douce (la chaîne `_g2Chaine` de v1997 : compresseur, saturation, coupe-haut).
2. Un geste de riff nouveau avec corde et case : le timbre (coupe-haut, durée) dépend de la corde, pas seulement de la hauteur.
3. Maquette d'écoute d'abord : le même riff en Mi, trois sons (aujourd'hui, banque étouffée claire, banque étouffée saturée), au haut-parleur et aux écouteurs. Il choisit, puis une seule grille.

## À lui demander au début

- Un modèle à l'oreille : quel morceau, quel son de chug lui plaît ?
- Peut-il enregistrer 20 secondes avec son téléphone : Mi à vide étouffé, puis une montée étouffée sur la corde de Mi, puis la même sur la corde de La ?
