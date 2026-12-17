# Forge FX: "Other cast (R/SR)" block in signature/ROSTER.md (between markers)
import json, glob, os, sys
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline/weapons')
from cast import CH
REPO='/workspace/Veilforge-Attacks'
rows=[]
for c in CH:
    ms=[json.load(open(p)) for p in sorted(glob.glob(f"{REPO}/signature/{c['slug']}/*/meta.json"))]
    if not ms: continue
    m0=ms[0]
    eff='<br>'.join(f"[{m['id']}]({c['slug']}/{m['id']}/) ({m['kind']}: {m['skill_name'] if m['kind']!='basic-attack' else 'from weapons/'+m['built_from'].split('/')[-1]}{', '+m['name_source'] if m.get('name_source') else ''})" for m in sorted(ms,key=lambda m:['basic-attack','skill','ultimate'].index(m['kind'])))
    rows.append(f"| **{c['name']}** (cast `{c['cid']}`, live id `{m0['character_id']}`) | **{c['rarity']}** | {m0['element']} ({m0['element_source']}) | {c['weapon']} | {eff} | rarity: {m0['rarity_source']}; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `{c['cid']}/` (design.png, sheet.png row 3) |")
body='''## Other cast (R/SR)

Added by Forge FX on 2026-12-17. These are the 18 revamped characters outside the SSR+/UR/LR kits above (Gamer's cast revamp, Veilforgev2 `art/character-designs/cast-revamp/`). Each has a `<slug>-basic-attack` (built from its `weapons/` base, recoloured and reshaped, with `sync_to_sheet` for the sheet's attack row and a `preview-on-sprite.gif`) and one named effect. For the 16 characters in the live game, that named effect uses the **ultimate name from the live game** (veilforge-game `src/core/data.js` at 13fd501), so it can replace the shared per-element ultimate (HANDOFF task 4d). Gin and Sumire aren't in the live game, so their names are invented.

**Rarity check (17 Dec):** Kaien (`dren`) is **SSR** in both the casting tracker and the live game (a raid reward), so he also gets an ultimate. Everyone else is R or SR. Effect ids are unique across the repo because veilforge-game's `tools/effects/effects.py` keys effects by `id`.

| Character | Rarity | Element (source) | Weapon | Effects | Sources |
|---|---|---|---|---|---|
'''+'\n'.join(rows)
p=REPO+'/signature/ROSTER.md'; s=open(p).read(); a='<!-- OTHERCAST:START -->'; b='<!-- OTHERCAST:END -->'
if a in s: s=s[:s.index(a)]+a+'\n'+body+'\n'+b+s[s.index(b)+len(b):]
else: s=s.rstrip('\n')+'\n\n'+a+'\n'+body+'\n'+b+'\n'
open(p,'w').write(s); print(len(rows),'rows')
