
import sys, json, glob, os
R='/workspace/Veilforge-Attacks/'
cats=sys.argv[1].split(',')
order=['slashes','magic','beams','projectiles','auras','abilities','impacts']
rows=[]
for c in order:
    if c not in cats: continue
    for f in sorted(glob.glob(R+c+'/*/meta.json')):
        m=json.load(open(f)); p=c+'/'+m['id']
        loop='loop' if m['loop'] else 'one-shot'
        rows.append(f"| [{p}]({p}/) | {m['skill_name']} | {m['element']} | {m['frames']} | {m['fps']} | {loop} | {m['cell']['w']}x{m['cell']['h']} | {m['anchor']['type']} | ![]({p}/preview.gif) |")
block="<!-- FX-INDEX:START -->\n## Effect index\n\nAll sheets: one row, left to right, transparent, \`pixel_scale\` 2 (one FX pixel = one chibi art pixel). Timing, anchor and sound-sync fields are explained in [study/meta-schema.md](study/meta-schema.md).\n\n| Path | Skill name | Element | Frames | FPS | Type | Cell (px) | Anchor | Preview |\n|---|---|---|---|---|---|---|---|---|\n"+"\n".join(rows)+"\n<!-- FX-INDEX:END -->"
t=open(R+'README.md').read()
if '<!-- FX-INDEX:START -->' in t:
    a=t.split('<!-- FX-INDEX:START -->')[0]; b=t.split('<!-- FX-INDEX:END -->')[1]
    t=a+block+b
else:
    t=t.rstrip()+"\n\n"+block+"\n"
if 'study/meta-schema.md' not in t.split('<!-- FX-INDEX:START -->')[0]:
    t=t.replace("## Notes for other agents","## meta.json schema\nEvery effect's meta.json (frames, fps, anchor, and a \`sync\` object with key frames for sound timing) is documented in [study/meta-schema.md](study/meta-schema.md). Folder and effect names are stable because Echo SFX mirrors them in Evol3/Veilforge-SFX.\n\n## Notes for other agents",1)
open(R+'README.md','w').write(t)
print(len(rows),'rows')
