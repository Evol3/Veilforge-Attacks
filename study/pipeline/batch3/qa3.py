
import glob, json, sys, os, numpy as np
from PIL import Image
cats=sys.argv[1].split(','); bad=0
for c in cats:
  for d in sorted(glob.glob('/workspace/Veilforge-Attacks/'+c+'/*/meta.json')):
    m=json.load(open(d)); base=d[:-9]; flags=[]; hard=False
    S1=np.asarray(Image.open(base+'sheet@1x.png')); S=Image.open(base+'sheet.png')
    cw=m['cell_1x']['w']; ch=m['cell_1x']['h']; n=m['frames']
    def F(x,h=True):
        global hard
        flags.append(x)
        if h: hard=True
    if S1.shape[1]!=cw*n or S1.shape[0]!=ch: F('SHEET1x-SIZE')
    if S.size!=(m['cell']['w']*n,m['cell']['h']): F('SHEET-SIZE')
    nf=len(glob.glob(base+'frames/*.png'))
    if nf!=n: F(f'FRAMES {nf}!={n}')
    if m['duration_ms']!=round(n*1000/m['fps']): F('DURATION')
    for k,v in m['sync'].items():
        for i in (v if isinstance(v,list) else [v]):
            if not (0<=i<n): F(f'SYNC-{k}={i}-OUT')
    edges=[]; dup=[]; prev=None
    for i in range(n):
        c_=S1[:,i*cw:(i+1)*cw]; a=c_[...,3]>0
        if int(a[0].sum()+a[-1].sum()+a[:,0].sum()+a[:,-1].sum()): edges.append(i)
        if not a.any(): F(f'f{i}-EMPTY')
        if prev is not None and (c_==prev).all(): dup.append(i)
        prev=c_
    if edges and not m.get('edge_ok'): F(f'EDGE-frames-{edges}')
    if dup: F(f'identical-frames-{dup}',False)
    for k in ('layer','fits','sfx_hint','anchor'):
        if k not in m: F('missing-'+k)
    for f in ('preview.gif','preview-dark.gif','preview-light.gif','preview-dark.png','preview-light.png'):
        if not os.path.exists(base+f): F('missing-'+f)
    bad+=hard
    print(('FAIL' if hard else 'OK  ')+' '+c+'/'+m['id'],n,'f',m['fps'],'fps',str(m['cell']['w'])+'x'+str(m['cell']['h']),m.get('layer'),'edge_ok' if m.get('edge_ok') else '',' '.join(flags))
print('problems:',bad)
