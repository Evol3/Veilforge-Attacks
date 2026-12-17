
import glob, json, sys, os, numpy as np
from PIL import Image
R='/workspace/Veilforge-Attacks/'
bad=0
for d in sys.argv[1:]:
    m=json.load(open(R+d+'/meta.json')); base=R+d+'/'; fl=[]
    S1=np.asarray(Image.open(base+'sheet@1x.png')); S=Image.open(base+'sheet.png')
    cw,ch,n=m['cell_1x']['w'],m['cell_1x']['h'],m['frames']; k=m['pixel_scale']
    if S1.shape[1]!=cw*n or S1.shape[0]!=ch: fl.append('SHEET1x-SIZE')
    if S.size!=(m['cell']['w']*n,m['cell']['h']) or m['cell']['w']!=cw*k: fl.append('SHEET-SIZE')
    if len(glob.glob(base+'frames/*.png'))!=n: fl.append('FRAMEFILES')
    if m['duration_ms']!=round(n*1000/m['fps']): fl.append('DURATION')
    for kk,v in m['sync'].items():
        for i in (v if isinstance(v,list) else [v]):
            if not (0<=i<n): fl.append(f'SYNC-{kk}')
    if not (0<=m['anchor']['x']<=m['cell']['w'] and 0<=m['anchor']['y']<=m['cell']['h']): fl.append('ANCHOR')
    edges=[i for i in range(n) if (lambda a: a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any())(S1[:,i*cw:(i+1)*cw,3]>0)]
    if edges and not m.get('edge_ok'): fl.append(f'EDGE{edges}')
    empty=[i for i in range(n) if not (S1[:,i*cw:(i+1)*cw,3]>0).any()]
    if empty: fl.append(f'EMPTY{empty}')
    mag=((S1[...,0]==255)&(S1[...,1]==0)&(S1[...,2]==255)&(S1[...,3]>0)).sum()
    if mag: fl.append('MAGENTA')
    for f in ('preview.gif','preview-dark.gif','preview-light.gif','preview-dark.png','preview-light.png','sheet.png','sheet@1x.png'):
        if not os.path.exists(base+f): fl.append('missing-'+f)
    if 'revision' not in m: fl.append('no-revision')
    bad+=bool(fl)
    print('FAIL' if fl else 'OK  ',d,f"{n}f {m['fps']}fps cell {m['cell']['w']}x{m['cell']['h']} anchor ({m['anchor']['x']},{m['anchor']['y']}) sync {m['sync']} rev {m.get('revision')}",' '.join(fl))
print('problems:',bad)
