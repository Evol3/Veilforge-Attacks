import json,sys,os
REPO='/workspace/Veilforge-Attacks'
done=json.load(open('/workspace/fx-moves/done.json'))   # list of paths
reuse={'shield-bash-flash':('weapons/tower-shield-bash','hinata','tint the whitesteel ramp to sun-gold (light ramp #4a2a0c #9a6418 #e0a020 #ffd84a #fffdf0); the kit worker\'s signature/hinata-ori/hinata-ori-basic-attack is that tinted version'),
       'water-whip-trail':('weapons/whip-sword-lash','shizuku','tint the whitesteel ramp to water (#0a1f4a #1a4fa0 #2f8fe0 #7fd8ff #e0faff); the kit worker\'s signature/shizuku-rei/shizuku-rei-basic-attack is that tinted version')}
rows=[]
for p in done:
    m=json.load(open(f'{REPO}/{p}/meta.json')); s=m['sync']
    sy='hits '+','.join(map(str,s.get('hits',[])))+(f" loop {s['loop_start']} pulse {','.join(map(str,s.get('pulse',[])))}" if m['loop'] else '')
    rows.append(f"| [{p}]({p}/) | {m['skill_name']} | {m.get('character_id','')} | {m['element']} | {m['frames']} | {m['fps']} | {'loop' if m['loop'] else 'one-shot'} | {m['cell']['w']}x{m['cell']['h']} | {m['anchor']['type']} | {sy} | ![]({p}/preview.gif) |")
txt='''<!-- MOVES-INDEX:START -->
## MOVES.md gap effects (Motion's move bible)

Effects for the 22 "(gap)" spots in Evol3/Veilforgev2 `art/character-designs/movesets/MOVES.md` (26 ids, because four gaps name two effects each). Tracked in issue #5. `character_id` is the game id in `veilforge-game/src/core/data.js`. The ids follow MOVES.md's wording, and Echo SFX mirrors them.

| Path | Skill name | character_id | Element | Frames | FPS | Type | Cell (px) | Anchor | Sync | Preview |
|---|---|---|---|---|---|---|---|---|---|---|
'''+'\n'.join(rows)+'''

Covered by the weapons library (palette tint, so these aren't duplicated):
'''+'\n'.join(f"- `{k}` ({v[1]}): use [{v[0]}]({v[0]}/), {v[2]}." for k,v in reuse.items())+'''
<!-- MOVES-INDEX:END -->
'''
r=open(f'{REPO}/README.md').read()
if '<!-- MOVES-INDEX:START -->' in r:
    a=r.index('<!-- MOVES-INDEX:START -->'); b=r.index('<!-- MOVES-INDEX:END -->')+len('<!-- MOVES-INDEX:END -->\n')
    r=r[:a]+txt+r[b:]
else: r=r.rstrip('\n')+'\n\n'+txt
open(f'{REPO}/README.md','w').write(r); print('readme rows',len(rows))
