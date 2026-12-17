
import sys, json, numpy as np
from PIL import Image, ImageDraw
REPO='/workspace/Veilforge-Attacks'
def frames_of(d, sheet1x=None):
    m=json.load(open(f'{REPO}/{d}/meta.json'))
    S=Image.open(sheet1x or f'{REPO}/{d}/sheet@1x.png').convert('RGBA')
    cw,ch=m['cell_1x']['w'],m['cell_1x']['h']
    n=S.size[0]//cw
    return [S.crop((i*cw,0,(i+1)*cw,ch)) for i in range(n)], m
def grid_img(fr, k=2, per=8, bg=(20,18,28), label=None):
    cw,ch=fr[0].size; n=len(fr); cols=min(per,n); rows=(n+cols-1)//cols
    top=14 if label else 0
    W=cols*(cw*k+4)+4; H=rows*(ch*k+4)+4+top
    out=Image.new('RGB',(W,H),bg); dr=ImageDraw.Draw(out)
    if label: dr.text((4,2),label,fill=(230,230,230))
    for i,f in enumerate(fr):
        x=4+(i%cols)*(cw*k+4); y=top+4+(i//cols)*(ch*k+4)
        b=Image.new('RGBA',(cw,ch),bg+(255,)); b.alpha_composite(f)
        out.paste(b.resize((cw*k,ch*k),Image.NEAREST),(x,y))
        dr.rectangle([x-1,y-1,x+cw*k,y+ch*k],outline=(60,60,70))
        dr.text((x+2,y+2),str(i),fill=(120,120,130))
    return out
if __name__=='__main__':
    d=sys.argv[1]; k=int(sys.argv[2]) if len(sys.argv)>2 else 1; per=int(sys.argv[3]) if len(sys.argv)>3 else 8
    src=sys.argv[4] if len(sys.argv)>4 else None
    fr,m=frames_of(d,src)
    grid_img(fr,k,per,label=d+f" {m['frames']}f {m['fps']}fps").save('/workspace/fx-work/polish/review/'+d.replace('/','_')+('_new' if src else '')+'.png')
