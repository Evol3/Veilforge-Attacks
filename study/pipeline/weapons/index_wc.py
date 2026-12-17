# Forge FX: rewrite the Weapons and Other-cast blocks in README.md (between markers; appended if missing)
import json, glob, os, re
REPO='/workspace/Veilforge-Attacks'
def block(tag,body):
    p=REPO+'/README.md'; s=open(p).read()
    a=f'<!-- {tag}:START -->'; b=f'<!-- {tag}:END -->'
    if a in s: s=s[:s.index(a)]+a+'\n'+body+'\n'+b+s[s.index(b)+len(b):]
    else: s=s.rstrip('\n')+'\n\n'+a+'\n'+body+'\n'+b+'\n'
    open(p,'w').write(s)
rows=[]
for d in sorted(glob.glob(REPO+'/weapons/*/meta.json')):
    m=json.load(open(d)); i=m['id']; fm=m['frame_map']
    rows.append(f"| [weapons/{i}](weapons/{i}/) | {m['skill_name']} | {m['frames']} | {m['fps']} | {m['sync']['peak']} | {fm['peak_on_sheet_frame']} ({fm['sheet_frames'][fm['peak_on_sheet_frame']]}) | {m['cell']['w']}x{m['cell']['h']} | {m['anchor']['type']} | {', '.join(m['fits'][:3])} | ![](weapons/{i}/preview.gif) |")
block('WEAPONS-INDEX','''## Weapons library (basic attacks by weapon type)

Reusable basic-attack FX for every weapon type in the revamped cast (Veilforgev2 art/character-designs/cast-revamp). They're neutral whitesteel, drawn with exactly 5 indexed colours, so a character tint is a palette swap (`tint_hint` in each meta.json). Each has a `frame_map` that lines the peak up with the 4-frame attack row of the cast sheets (row 3: wind-up, strike, impact, recover; 120 ms per frame). Details: [weapons/README.md](weapons/README.md).

| Path | Name | Frames | FPS | Peak fx | Peak on sheet frame | Cell (px) | Anchor | Fits | Preview |
|---|---|---|---|---|---|---|---|---|---|
'''+'\n'.join(rows))
rows=[]
for d in sorted(glob.glob(REPO+'/signature/*/*/meta.json')):
    m=json.load(open(d))
    if m.get('roster_group')!='other-cast': continue
    rel=os.path.relpath(os.path.dirname(d),REPO)
    pv=f"![]({rel}/preview-on-sprite.gif)" if os.path.exists(os.path.dirname(d)+'/preview-on-sprite.gif') else f"![]({rel}/preview.gif)"
    rows.append(f"| [{rel}]({rel}/) | {m['character']} | {m['rarity']} | {m['skill_name']} ({m.get('name_source','')}) | {m['kind']} | {m['element']} | {m['frames']} | {m['fps']} | {m['cell']['w']}x{m['cell']['h']} | {pv} |")
if rows:
    block('OTHERCAST-INDEX','''## Other cast (R / SR, plus Kaien SSR): basic attacks and skills

The 18 revamped characters outside the SSR+/UR/LR signature kits. Each has a `basic-attack` (their weapon base from `weapons/`, recoloured and reshaped, synced to their sheet's attack row with `sync_to_sheet` and a `preview-on-sprite.gif`) and one named `skill`. Kaien is SSR in the casting tracker, so he also has an `ultimate`. Roster and sources: [signature/ROSTER.md](signature/ROSTER.md).

| Path | Character | Rarity | Skill name | Kind | Element | Frames | FPS | Cell (px) | Preview |
|---|---|---|---|---|---|---|---|---|---|
'''+'\n'.join(rows))
print('ok')
