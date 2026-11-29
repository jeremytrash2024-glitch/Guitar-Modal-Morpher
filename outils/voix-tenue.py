"""Doigtés jouables avec la NOTE DU MODE en haut : basse sur la Mi grave ou la La, trois cordes aiguës (Ré, Sol, Si, Mi aiguë).
Utilisé par patch1526 (Échelles Metal). La basse de l'accord de passage (la basse suivante, jouée en avance) doit tenir dans la même main."""
import itertools
OPEN = {1:40, 2:45, 3:50, 4:55, 5:59, 6:64}
def basses(pc):
    return [(1, (pc-4) % 12), (2, (pc-9) % 12)]          # Mi grave ou La
def cherche(pc_basse, pc_suiv, tons, mode_pc):
    best = None
    for top in (5, 6):
        cordes = [c for c in (3, 4, 5, 6) if c <= top][-3:]
        for frets in itertools.product(range(1, 13), repeat=3):
            if max(frets) - min(frets) > 3: continue
            notes = [OPEN[c] + f for c, f in zip(cordes, frets)]
            if notes != sorted(notes) or notes[-1] % 12 != mode_pc: continue
            pcs = [n % 12 for n in notes]
            if any(p not in tons and p != mode_pc for p in pcs[:-1]): continue
            for (sb, fb) in basses(pc_basse):
                if sb == 2 and cordes[0] <= 2: continue
                if not (fb == 0 or max(frets+(fb,)) - min(frets+(fb,)) <= 5): continue
                opts = [(s2, f2) for (s2, f2) in basses(pc_suiv) if not (s2 == 2 and cordes[0] <= 2) and (f2 == 0 or max(frets+(f2,)) - min(frets+(f2,)) <= 5)]
                if not opts: continue
                sc = len(set(pcs))*10 - abs(sum(frets)/3 - 5) - (2 if sb == 2 else 0)
                if best is None or sc > best[0]: best = (sc, cordes, frets, (sb, fb), opts[0])
    if not best: return None
    _, cordes, frets, b1, b2 = best
    def v(b):
        w = ["x"]*6
        for c, f in zip(cordes, frets): w[c-1] = str(f)
        w[b[0]-1] = str(b[1]); return "-".join(w)
    return v(b1), v(b2)
