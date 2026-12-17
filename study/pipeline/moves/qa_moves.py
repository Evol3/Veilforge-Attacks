import json,sys,glob,os,numpy as np
from PIL import Image
REPO='/workspace/Veilforge-Attacks'; bad=0
for p in json.load(open('/workspace/fx-moves/done.json')):
    m=json.load(open(f'{REPO}/{p}/meta.json')); fl=[]
    S1=np.asarray(Image.open(f'{REPO}/{p}/sheet@1x.png')); S=Image.open(f'{REPO}/{p}/sheet.png')
    cw,ch,n=m['cell_1x']['w'],m['cell_1x']['h'],m['frames']
    if S1.shape[1]!=cw*n or S1.shape[0]!=ch: fl.append('size1x')
    if S.size!=(cw*n*2,ch*2) or m['pixel_scale']!=2: fl.append('size')
    if len(glob.glob(f'{REPO}/{p}/frames/*.png'))!=n: fl.append('frames')
    if m['duration_ms']!=round(n*1000/m['fps']): fl.append('dur')
    for k,v in m['sync'].items():
        for i in (v if isinstance(v,list) else [v]):
            if isinstance(i,int) and not 0<=i<n: fl.append('sync '+k)
    for k in ('anticipation','peak','end','hits'):
        if k not in m['sync']: fl.append('nosync '+k)
    if m['loop'] and ('loop_start' not in m['sync'] or 'pulse' not in m['sync']): fl.append('loopsync')
    a=S1[...,3]
    if ((S1[...,0]==255)&(S1[...,1]==0)&(S1[...,2]==255)&(a>0)).any(): fl.append('MAGENTA')
    if set(np.unique(a))-{0,255}: fl.append('soft-alpha')
    for i in range(n):
        c=a[:,i*cw:(i+1)*cw]>0
        if not c.any(): fl.append(f'empty{i}')
        if c[0].any() or c[-1].any() or c[:,0].any() or c[:,-1].any(): fl.append(f'edge{i}')
        if i and (S1[:,i*cw:(i+1)*cw]==S1[:,(i-1)*cw:i*cw]).all(): fl.append(f'dup{i}')
    for f in ('preview.gif','preview-dark.gif','preview-light.gif','preview-dark.png','preview-light.png'):
        if not os.path.exists(f'{REPO}/{p}/{f}'): fl.append('no '+f)
    bad+=bool(fl); print('FAIL' if fl else 'OK  ',p,n,'f',m['fps'],'fps',m['sync'],' '.join(fl))
print('problems',bad)
