
import sys, json, numpy as np
sys.path.insert(0,'/workspace/fx-signature-work')
from sig_build import *
import fxpipe
out=R+'vorr/star-chain'
old=json.load(open(out+'/meta.json'))
S=np.asarray(Image.open(out+'/sheet@1x.png')).copy()
cw=old['cell_1x']['w']; ch=old['cell_1x']['h']; n=old['frames']
cells=[S[:,i*cw:(i+1)*cw].copy() for i in range(n)]
bayer=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0
ramp=[np.array(hex2rgb(h)) for h in fxpipe.PAL['iron']+fxpipe.PAL['lightning']]
def darker(rgb):
    # move colour one step toward the darkest iron/indigo tone
    lum=rgb@np.array([.3,.59,.11])
    cands=[c for c in ramp if c@np.array([.3,.59,.11])<lum-8]
    if not cands: return rgb
    return min(cands,key=lambda c:((c-rgb)**2).sum()+ (lum-c@np.array([.3,.59,.11]))*0)
for i,L,head in ((0,12,0),(1,22,4),(2,22,4)):
    c=cells[i]; a=c[...,3]>0
    ys=np.where(a.any(1))[0]; t=ys.min()
    # push everything down? no: leave positions, just taper the top band and clear 'head' rows so it ends inside the cell
    for r in range(t,min(ch,t+L)):
        f=(r-t+1)/L  # 0..1 keep fraction
        for x in np.where(a[r])[0]:
            if r < t+head or bayer[r%4,x%4] > f:
                c[r,x]=0
            elif f<0.6:
                c[r,x,:3]=darker(c[r,x,:3].astype(float)).astype(np.uint8)
    cells[i]=c
spec=[x for x in __import__('specs1').SPECS if x['id']=='star-chain'][0]
spec=dict(spec); spec['anchor']='ground'
anc=(old['anchor']['x']//2, old['anchor']['y']//2)
m=write_effect(spec,cells,anc,out,k=2)
for k,v in old.items():
    if k not in m or k in ('category','sfx_hint','source','character','character_id','rarity','rarity_source','name_source','element_source'): m[k]=v
m['notes']=old['notes']+' v2 (2026-12-16): the chain on frames 00-02 now tapers and fades out (ordered dither + darker ramp step) inside the cell instead of being cut flat at the cell top.'
m['version']=2
json.dump(m,open(out+'/meta.json','w'),indent=2)
a=np.asarray(Image.open(out+'/sheet@1x.png'))
for i in range(3):
    al=a[:,i*cw:(i+1)*cw,3]>0; print(i,'top',np.where(al.any(1))[0].min(), al[:14].sum(1).tolist())
c=Image.open(out+'/sheet@1x.png').crop((0,0,3*cw,ch)); bg=Image.new('RGBA',c.size,(20,18,28,255)); bg.alpha_composite(c); bg.resize((c.width*4,c.height*4),Image.NEAREST).save('/workspace/fx-signature-work/vorr_after.png')
print(m['frames'],m['cell'],m['anchor'])
