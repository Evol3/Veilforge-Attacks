
import json, glob
R='/workspace/Veilforge-Attacks/'; B=chr(96)
rows=[]
for c in ['particles','stage','gacha','status']:
    for f in sorted(glob.glob(R+c+'/*/meta.json')):
        m=json.load(open(f)); p=c+'/'+m['id']
        rows.append(f"| [{p}]({p}/) | {m['skill_name']} | {m.get('layer','')} | {m['element']} | {m['frames']} | {m['fps']} | {'loop' if m['loop'] else 'one-shot'} | {m['cell']['w']}x{m['cell']['h']} | {m['anchor']['type']} | ![]({p}/preview.gif) |")
block=("<!-- WORLD-INDEX:START -->\n## Particles, stage, gacha and status FX (batch 3)\n\n"
"Non-attack FX researched against the live game ([study/game-context.md](study/game-context.md)). Stage FX are named by biome or mood because the story and stage content is a placeholder. Same files and meta.json schema as above, plus §layer§ (background / behind / front / ui), and for some effects §tile§, §edge_ok§ or §emitter§ (see [study/meta-schema.md](study/meta-schema.md)). Stage ambients also have §preview-stage.gif§ over the battle backdrop; particles have §emitter-preview.gif§.\n\n"
"| Path | Name | Layer | Element | Frames | FPS | Type | Cell (px) | Anchor | Preview |\n|---|---|---|---|---|---|---|---|---|---|\n"+"\n".join(rows)+"\n<!-- WORLD-INDEX:END -->").replace('§',B)
t=open(R+'README.md').read()
if '<!-- WORLD-INDEX:START -->' in t:
    t=t.split('<!-- WORLD-INDEX:START -->')[0]+block+t.split('<!-- WORLD-INDEX:END -->')[1]
else:
    t=t.replace('<!-- SIGNATURE-INDEX:START -->',block+'\n\n<!-- SIGNATURE-INDEX:START -->',1)
folders=("- §particles/§ small particle sprites with emitter notes (embers, snow, motes, petals, pickups)\n- §stage/§ biome ambient loops, boss aura, battle-entry tear, enemy dissolve\n- §gacha/§ summon circle, rarity reveal bursts, card shine\n- §status/§ battle status overlays, heal, level-up, star-up\n").replace('§',B)
if B+'particles/'+B not in t:
    i=t.index('- '+B+'signature/'+B); t=t[:i]+folders+t[i:]
t=t.replace('This repo is only for attack visuals:','This repo holds attack visuals and, since batch 3, world/UI FX (particles, stage ambients, gacha and status). Attack visuals:',1)
open(R+'README.md','w').write(t); print(len(rows),'rows')
