
import sys, glob
from PIL import Image, ImageDraw
paths=sys.argv[2:]; z=int(sys.argv[1]); rows=[]
for p in paths:
    s=Image.open(p+'/sheet@1x.png'); s=s.resize((s.width*z,s.height*z),Image.NEAREST)
    b=Image.new('RGBA',(s.width,s.height+12),(20,18,28,255)); b.alpha_composite(s,(0,12))
    d=ImageDraw.Draw(b); d.text((2,0),p.split('Attacks/')[-1],fill=(230,220,200,255))
    # cell grid lines
    import json; m=json.load(open(p+'/meta.json')); cw=m['cell_1x']['w']*z
    for i in range(1,m['frames']): d.line([(i*cw,12),(i*cw,b.height)],fill=(60,60,80,255))
    rows.append(b)
W=max(r.width for r in rows); H=sum(r.height+4 for r in rows)
out=Image.new('RGB',(W,H),(10,10,14)); y=0
for r in rows: out.paste(r.convert('RGB'),(0,y)); y+=r.height+4
if out.width>1800: out=out.resize((1800,int(out.height*1800/out.width)),Image.NEAREST)
out.save('/workspace/fx-work/batch3/rev.png'); print(out.size)
