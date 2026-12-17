# QA for kits v2: sheet/meta consistency, edge cut-offs, near-duplicates, sync range, required fields and files
import sys, glob, json, numpy as np
from PIL import Image
REQ=['id','skill_name','frames','fps','loop','anchor','sync','layer','fits','sfx_hint','character','character_id','rarity','name_source','kit_role','cell','cell_1x','sheet_1x']
FILES=['sheet.png','sheet@1x.png','meta.json','preview.gif','preview-dark.gif','preview-light.gif']
bad=0
for d in sys.argv[1:]:
    d=d.rstrip('/')+'/'; m=json.load(open(d+'meta.json')); fl=[]
    for k in REQ:
        if k not in m or m[k] in (None,'') and k!='chant': fl.append('missing '+k)
    for f in FILES+(['preview-on-sprite.gif'] if m.get('kit_role')=='basic-attack' else []):
        import os
        if not os.path.exists(d+f): fl.append('nofile '+f)
    S=np.asarray(Image.open(d+'sheet@1x.png').convert('RGBA')); cw,ch,n=m['cell_1x']['w'],m['cell_1x']['h'],m['frames']
    if S.shape[1]!=cw*n or S.shape[0]!=ch: fl.append('sheet size')
    S2=Image.open(d+'sheet.png'); 
    if S2.size!=(m['cell']['w']*n,m['cell']['h']): fl.append('sheet.png size')
    if len(glob.glob(d+'frames/*.png'))!=n: fl.append('frame files')
    prev=None
    for i in range(n):
        c=S[:,i*cw:(i+1)*cw]; a=c[...,3]>0
        if not a.any(): fl.append(f'f{i} empty')
        e=a[0].sum()+a[-1].sum()+a[:,0].sum()+a[:,-1].sum()
        if e: fl.append(f'f{i} edge{e}')
        if prev is not None:
            u=(a|prev[0]).sum(); same=((c[...,:3]==prev[1][...,:3]).all(-1)&a&prev[0]).sum()/max(u,1)
            if same>0.8: fl.append(f'f{i} near-dup {same:.2f}')
        prev=(a,c)
    s=m['sync']
    for k in ('anticipation','peak','end'):
        if not (0<=s.get(k,0)<n): fl.append('sync '+k)
    for h in s.get('hits',[]):
        if not 0<=h<n: fl.append('hit range')
    if m.get('kit_role')=='basic-attack':
        st=m.get('sync_to_sheet',{}); fm=st.get('frame_map',{})
        if len(fm)!=n or fm.get(str(s['peak'])) not in (1,2): fl.append('frame_map/peak not on strike/impact')
    ok=not [f for f in fl if 'near-dup' not in f]
    bad+=0 if ok else 1
    print(('OK  ' if ok else 'FAIL'),m['id'],n,'@',m['fps'],m['cell_1x'],' '.join(fl))
print('failures',bad)
