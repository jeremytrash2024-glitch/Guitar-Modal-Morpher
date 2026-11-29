"""v1527 — après « c'est pour quelqu'un qui a trois mains ? » : on part des formes d'origine (de vraies formes de guitariste)
et on n'ajoute la note du mode en haut que si la main suit : au plus 3 cases d'écart et 4 doigts (un barré compte pour un doigt).
Sinon la note du mode va à la folk (folkPlus). L'accord de passage garde la forme et ne change que la basse, sur la même corde, si la main suit."""
OPEN = [40, 45, 50, 55, 59, 64]
def parse(v): return [None if x == "x" else int(x) for x in v.split("-")]
def txt(fr): return "-".join("x" if f is None else str(f) for f in fr)
def jouable(fr):
    f = [x for x in fr if x]                       # cases appuyées (0 = corde à vide)
    if not f: return True
    if max(f) - min(f) > 3: return False
    doigts = len(f); mn = min(f); k = f.count(mn)
    if k >= 2: doigts -= k - 1                     # barré de l'index
    return doigts <= 4
def avec_note_du_mode(v, mode_pc):
    fr = parse(v); haut = max(i for i, x in enumerate(fr) if x is not None)
    if (OPEN[haut] + fr[haut]) % 12 == mode_pc: return v, True
    cands = []
    if haut < 5:                                    # sur la corde suivante, au-dessus
        for f in range(0, 15):
            if (OPEN[haut+1] + f) % 12 == mode_pc and f > 0 and f >= min(x for x in fr if x) - 1:
                g = fr[:]; g[haut+1] = f
                if jouable(g): cands.append(g)
    for f in range(1, 15):                          # ou à la place de la note du haut
        if (OPEN[haut] + f) % 12 == mode_pc:
            g = fr[:]; g[haut] = f
            autres = [x for i, x in enumerate(fr) if x and i != haut]
            if jouable(g) and f >= min(autres) and OPEN[haut] + f > max(OPEN[i] + fr[i] for i in range(haut) if fr[i] is not None): cands.append(g)   # pas de note du haut plus basse que le reste de la main
    if cands:
        cands.sort(key=lambda g: max(x for x in g if x) - min(x for x in g if x))
        return txt(cands[0]), True
    return v, False
def passage(v, pc_basse):
    fr = parse(v); b = min(i for i, x in enumerate(fr) if x is not None)
    for f in range(0, 15):
        if (OPEN[b] + f) % 12 == pc_basse:
            g = fr[:]; g[b] = f
            if jouable(g) and (f == 0 or True): return txt(g)
    return None
