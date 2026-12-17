# Forge FX QA for weapons/ and the other-cast signature folders (qa3 rules + nested folders + on-sprite preview + unique ids)
import glob, json, os, sys, numpy as np, collections
from PIL import Image
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline/weapons')
from cast import CH
REPO='/workspace/Veilforge-Attacks'
dirs=sorted(glob.glob(REPO+'/weapons/*/'))+[d for c in CH for d in sorted(glob.glob(f"{REPO}/signature/{c['slug']}/*/"))]
bad=0
for base in dirs:
    m=json.load(open(base+'meta.json')); fl=[]; hard=False
    S1=np.asarray(Image.open(base+'sheet@1x.png')); S=Image.open(base+'sheet.png'); cw=m['cell_1x']['w']; ch=m['cell_1x']['h']; n=m['frames']
    if S1.shape[1]!=cw*n or S1.shape[0]!=ch: fl.append('SHEET1x-SIZE'); hard=True
    if S.size!=(m['cell']['w']*n,m['cell']['h']): fl.append('SHEET-SIZE'); hard=True
    if len(glob.glob(base+'frames/*.png'))!=n: fl.append('FRAMES'); hard=True
    if m['duration_ms']!=round(n*1000/m['fps']): fl.append('DURATION'); hard=True
    for k,v in m['sync'].items():
        for i in (v if isinstance(v,list) else [v]):
            if not (0<=i<n): fl.append(f'SYNC-{k}'); hard=True
    for i in range(n):
        a=S1[:,i*cw:(i+1)*cw,3]>0
        if not a.any(): fl.append(f'f{i}-EMPTY'); hard=True
        if a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any(): fl.append(f'f{i}-EDGE'); hard=True
    req=['layer','fits','sfx_hint','anchor','frame_map'] if '/weapons/' in base else ['layer','fits','sfx_hint','anchor','character_id','rarity','kind','element_source']
    if m.get('kind')=='basic-attack': req+=['sync_to_sheet','built_from']
    if m.get('kind') in ('skill','ultimate'): req+=['name_source','chant']
    for k in req:
        if k not in m or m[k] in (None,''): fl.append('missing-'+k); hard=True
    files=['preview.gif','preview-dark.gif','preview-light.gif','preview-dark.png','preview-light.png']+(['preview-on-sprite.gif'] if m.get('kind')=='basic-attack' else [])
    for f in files:
        if not os.path.exists(base+f): fl.append('missing-'+f); hard=True
    if os.path.basename(base.rstrip('/'))!=m['id']: fl.append('ID!=FOLDER'); hard=True
    bad+=hard
    if hard or '-v' in sys.argv: print(('FAIL ' if hard else 'OK   ')+os.path.relpath(base,REPO),n,'f',m['fps'],' '.join(fl))
ids=collections.Counter(json.load(open(p))['id'] for p in glob.glob(REPO+'/*/*/meta.json')+glob.glob(REPO+'/signature/*/*/meta.json'))
dup=[k for k,v in ids.items() if v>1]
print('checked',len(dirs),'problems',bad,'duplicate ids',dup)
