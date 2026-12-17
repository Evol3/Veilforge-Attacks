import sys,json,numpy as np
from PIL import Image,ImageDraw
REPO='/workspace/Veilforge-Attacks'
paths=sys.argv[2:]; out=sys.argv[1]; rows=[]
for p in paths:
    m=json.load(open(f'{REPO}/{p}/meta.json')); S=Image.open(f'{REPO}/{p}/sheet@1x.png').convert('RGBA')
    cw,ch,n=m['cell_1x']['w'],m['cell_1x']['h'],m['frames']
    k=2 if cw*n*2<=2400 else 1
    bg=Image.new('RGBA',(cw*n*k+n*2,ch*k+12),(20,18,28,255)); d=ImageDraw.Draw(bg)
    for i in range(n):
        f=S.crop((i*cw,0,(i+1)*cw,ch)).resize((cw*k,ch*k),Image.NEAREST)
        x=i*(cw*k+2); bg.alpha_composite(f,(x,12)); d.rectangle([x,12,x+cw*k-1,12+ch*k-1],outline=(60,56,70)); d.text((x+2,0),f'{p.split("/")[-1]} {i}',fill=(230,230,230))
    rows.append(bg)
W=max(r.width for r in rows); H=sum(r.height+4 for r in rows)
o=Image.new('RGB',(W,H),(0,0,0)); y=0
for r in rows: o.paste(r,(0,y)); y+=r.height+4
o.save(out); print(out,o.size)
