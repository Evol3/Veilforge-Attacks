
import glob, json, numpy as np
from PIL import Image
for d in sorted(glob.glob('/workspace/Veilforge-Attacks/*/*/meta.json')):
    m=json.load(open(d)); base=d[:-9]
    S=np.asarray(Image.open(base+'sheet@1x.png'))
    cw=m['cell_1x']['w']; ch=m['cell_1x']['h']; n=m['frames']
    assert S.shape[1]==cw*n and S.shape[0]==ch, 'sheet size mismatch'
    nf=len(glob.glob(base+'frames/*.png'))
    rows=[]; prev=None; flags=[]
    for i in range(n):
        c=S[:,i*cw:(i+1)*cw]; a=c[...,3]>0
        cnt=a.sum()
        edge=a[0].sum()+a[-1].sum()+a[:,0].sum()+a[:,-1].sum()
        if prev is not None:
            u=(a|prev).sum(); dup=(a&prev).sum()/max(u,1)
            same=((c[...,:3]==pc[...,:3]).all(-1)&a&prev).sum()/max(u,1)
        else: same=0
        if same>0.8: flags.append(f'f{i} near-dup({same:.2f})')
        if edge>0: flags.append(f'f{i} edge{edge}')
        rows.append(int(cnt)); prev=a; pc=c
    print(m['category']+'/'+m['id'], 'frames',n,'files',nf,'cell',cw,ch,'px',rows, ' '.join(flags))
