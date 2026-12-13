#!/usr/bin/env python3
"""v1673 — chaque style a son kit de Drum vs Party (Jérémy : « la batterie rock, c'est pour le rock, le reste va dans chaque style approprié »).
Le kit se choisit groove par groove (tableau validé par Jérémy, Prog → Room) ; banque BATT_ECH_KITS (26 sons, 137 Ko) à la place de BATT_ECH_ROCK.
Si l'utilisateur force un kit, ou pour un groove absent du tableau, on prend l'équivalent du kit calculé (rock → Rock, metal → Metal, jazz → Jazz, sinon Standard)."""
import sys, re
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1672 · 13/12</div>', '>v1673 · 13/12</div>')
# 1. la banque
m = re.search(r'<script>/\* v1672 — Batterie enregistrée.*?</script>', s, re.S)
if not m: sys.exit('ERREUR banque')
s = s[:m.start()] + open('outils/batt-ech-kits-1673.txt', encoding='utf-8').read() + s[m.end():]
# 2. le moteur
rep('''// v1672 — BATTERIE ENREGISTRÉE (Drum vs Party, kit Rock). Tant que la banque n'est pas décodée, le son calculé joue.''',
'''// v1672 — BATTERIE ENREGISTRÉE (Drum vs Party). Tant que la banque n'est pas décodée, le son calculé joue.
// v1673 — un kit par style, choisi groove par groove (tableau validé par Jérémy).
const BATT_KITS={"std": {"kick": "f0_36", "snare": "f0_38", "rim": "f0_37", "clap": "f0_39", "hihat": "f0_42", "hihatO": "f0_46", "tomL": "f0_43", "tomH": "f0_50", "ride": "f0_51", "woodblock": "f0_76", "tamb": "f0_54", "doum": "dbd", "tek": "dbt", "palmas": "f0_39", "krakeb": "f0_85"}, "room": {"kick": "f8_36", "snare": "f0_38", "rim": "f0_37", "clap": "f0_39", "hihat": "f0_42", "hihatO": "f0_46", "tomL": "f0_43", "tomH": "f0_50", "ride": "f0_51", "woodblock": "f0_76", "tamb": "f0_54", "doum": "dbd", "tek": "dbt", "palmas": "f0_39", "krakeb": "f0_85"}, "power": {"kick": "f16_36", "snare": "f16_38", "rim": "f0_37", "clap": "f0_39", "hihat": "f0_42", "hihatO": "f0_46", "tomL": "f16_43", "tomH": "f16_50", "ride": "f0_51", "woodblock": "f0_76", "tamb": "f0_54", "doum": "dbd", "tek": "dbt", "palmas": "f0_39", "krakeb": "f0_85"}, "metal": {"kick": "f16_35", "snare": "f16_38", "rim": "f0_37", "clap": "f0_39", "hihat": "f0_42", "hihatO": "f0_46", "tomL": "f16_43", "tomH": "f16_50", "ride": "f0_51", "woodblock": "f0_76", "tamb": "f0_54", "doum": "dbd", "tek": "dbt", "palmas": "f0_39", "krakeb": "f0_85"}, "jazz": {"kick": "f32_36", "snare": "f32_38", "rim": "f0_37", "clap": "f0_39", "hihat": "f0_42", "hihatO": "f0_46", "tomL": "f0_43", "tomH": "f0_50", "ride": "f0_51", "woodblock": "f0_76", "tamb": "f0_54", "doum": "dbd", "tek": "dbt", "palmas": "f0_39", "krakeb": "f0_85"}, "brush": {"kick": "f32_36", "snare": "f40_38", "rim": "f0_37", "clap": "f40_39", "hihat": "f0_42", "hihatO": "f0_46", "tomL": "f0_43", "tomH": "f0_50", "ride": "f0_51", "woodblock": "f0_76", "tamb": "f0_54", "doum": "dbd", "tek": "dbt", "palmas": "f0_39", "krakeb": "f0_85"}, "cajon": {"kick": "cjb", "snare": "f0_38", "rim": "f0_37", "clap": "f0_39", "hihat": "f0_42", "hihatO": "f0_46", "tomL": "f0_43", "tomH": "f0_50", "ride": "f0_51", "woodblock": "f0_76", "tamb": "f0_54", "doum": "cjb", "tek": "cjs", "palmas": "f0_39", "krakeb": "f0_85"}, "darbouka": {"kick": "f0_36", "snare": "f0_38", "rim": "f0_37", "clap": "f0_39", "hihat": "f0_42", "hihatO": "f0_46", "tomL": "f0_43", "tomH": "f0_50", "ride": "f0_51", "woodblock": "f0_76", "tamb": "f0_54", "doum": "dbd", "tek": "dbt", "palmas": "f0_39", "krakeb": "f0_85"}};
const BATT_KIT_GROOVE={};
[["power","rock punk ballade80 funkrock ska psychobilly boogieShuffle shuffleHalf"],
 ["metal","metal gallop doom blast djent16 breakdown"],
 ["std","funk funkJB disco fusionDroit fusionEgrene progCycle3 progGhost progDemi ringo ringo7 shuffleBlues rockabilly funk7 reggaeOneDrop reggaeSteppers dub perso"],
 ["room","ballad cinema cinema68 cinema5 cinema7 cinemaOst atmos atmos3 prog7 prog5 prog9 prog9b prog6 prog3"],
 ["jazz","jazz swingLent"],
 ["brush","balladeBrosses bossa pompe pompeSeche pompeSwing pompeModerne valse"],
 ["cajon","solea alegria tientos zambra sevillanas"],
 ["darbouka","karsilama maqsum chaabi tarentelle nouba gnaoua caravane xian doira tombak venise"]].forEach(([k,l])=>l.split(" ").forEach(g=>{ BATT_KIT_GROOVE[g]=k; }));
const BATT_KIT_CALCULE={rock:"power", metal:"metal", jazz:"jazz"};
function _battKitPour(kitName, grooveName){ return (grooveName && BATT_KIT_GROOVE[grooveName]) || BATT_KIT_CALCULE[kitName] || "std"; }''')
rep('const D=_sonsBanque("BATT_ECH_ROCK", ()=>_battEchPrepare()); if(!D) return null;', 'const D=_sonsBanque("BATT_ECH_KITS", ()=>_battEchPrepare()); if(!D) return null;')
a = s[s.find('function _battEchNom(type, kitName){'):]
a = a[:a.find('return type; }')+len('return type; }')]
rep(a, '''function _battEchNom(type, kitName, grooveName){ const K=BATT_KITS[_battKitPour(kitName, grooveName)]||BATT_KITS.std; return K[type]||BATT_KITS.std[type]||null; }''')
rep('function _battEchBuf(type, kitName){', 'function _battEchBuf(type, kitName, grooveName){')
rep('const b=st.bufs[_battEchNom(type, kitName)]; if(!b) return null;\n  const key=(kitName||"")+"|"+type;',
    'const b=st.bufs[_battEchNom(type, kitName, grooveName)]; if(!b) return null;\n  const key=_battKitPour(kitName, grooveName)+"|"+(kitName||"")+"|"+type;')
rep('function playDrum(type, when, vel, kitName){\n_drumBusInit();', 'function playDrum(type, when, vel, kitName, grooveName){\n_drumBusInit();')
rep("const ech=_battEchBuf(type,kitName);   // v1672 : l'échantillon de Drum vs Party s'il est prêt",
    "const ech=_battEchBuf(type,kitName,grooveName);   // v1672-1673 : l'échantillon de Drum vs Party (kit du style) s'il est prêt")
rep('playDrum(type, _safeTime(barStartTime+beat*beatSec+lag), vel, kit);',
    'playDrum(type, _safeTime(barStartTime+beat*beatSec+lag), vel, kit, kitOverride==="auto" ? _gName : null);   // v1673 : le groove choisit son kit enregistré')
rep('st.gains[key]=Math.max(0.05, Math.min(1.6, g)); }', 'st.gains[key]=Math.max(0.05, Math.min(BATT_GAIN_MAX, g)); }')
rep('function _battEchRms(b){ const d=b.getChannelData(0); let s=0; for(let i=0;i<d.length;i++) s+=d[i]*d[i]; return Math.sqrt(s/b.sampleRate); }',
    'let BATT_GAIN_MAX=6;\nfunction _battEchRms(b){ const d=b.getChannelData(0); let s=0; for(let i=0;i<d.length;i++) s+=d[i]*d[i]; return Math.sqrt(s/b.sampleRate); }   // énergie de toute la frappe')
open(F, 'w', encoding='utf-8').write(s); print('v1673 appliquée')
