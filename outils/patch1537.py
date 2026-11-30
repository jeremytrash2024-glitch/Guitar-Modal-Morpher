# v1537 : Jérémy — « c'est quoi qui fait bzz bzz en rythme ? je voudrais l'enlever » → étouffés saturés (riff "c") retirés partout
import sys, re
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
out, n, ids = [], 0, []
pos = 0
for m in re.finditer(r'\{id:"([a-z0-9-]+)"', s):
    pass
starts = [m.start() for m in re.finditer(r'\{id:"[a-z0-9-]+"', s)] + [len(s)]
res = s[:starts[0]]
for a, b in zip(starts, starts[1:]):
    g = s[a:b]; g2, k1 = re.subn(r',\[-?[0-9.]+,"c"(,[0-9.]+)?\]', "", g)
    g2, k2 = re.subn(r'(?<=\[)\[-?[0-9.]+,"c"(,[0-9.]+)?\],', "", g2); k = k1 + k2
    if k: n += k; ids.append(re.match(r'\{id:"([a-z0-9-]+)"', g).group(1))
    res += g2
assert '"c"]' not in "".join(res[res.find('{id:"'+i):res.find('{id:"'+i)+15000] for i in ids)
open(dst, "w", encoding="utf-8").write(res); print(n, ids)
