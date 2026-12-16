
import sys, json, numpy as np
sys.path.insert(0,'/workspace/fx-signature-work')
from sig_build import *
from specs1 import SPECS
PER=float(sys.argv[1]) if len(sys.argv)>1 else 3.4
base=[x for x in SPECS if x['id']=='moonfall'][0]
halves=[]
for g in ('nyxara-moonfall-a','nyxara-moonfall-b'):
    s=dict(base); s['src']=G+g+'.jpg'; s['rows']=2; s['cols']=3; s['period']=PER; s['anchor']='center'
    cells,(ox,oy),p,Rr=build(s)
    halves.append((cells,ox,oy))
# merge onto a common canvas centred on each slot's expected centre
hw=max(c[0][0].shape[1]//2 for c in halves); hh=max(c[0][0].shape[0]//2 for c in halves)
cells=[]
for cs,ox,oy in halves:
    for c in cs:
        H,W=c.shape[:2]; can=np.zeros((2*hh,2*hw,4),np.uint8)
        y0=hh-oy; x0=hw-ox; can[y0:y0+H,x0:x0+W]=c; cells.append(can)
# align the ground line of half B to half A: use the lowest opaque row of frames 4 (A) and 6 (B)
def low(c):
    ys=np.where((c[...,3]>0).any(1))[0]; return ys.max()
d=low(cells[5])-low(cells[6])
if d:
    for i in range(6,12): cells[i]=np.roll(cells[i],d,0)
# crop to the union bbox + pad
a=np.any([c[...,3]>0 for c in cells],axis=0); ys,xs=np.where(a)
pad=2; y0,y1=ys.min()-pad,ys.max()+1+pad; cx=(2*hw)//2; half=max(cx-xs.min(),xs.max()+1-cx)+pad
y0=max(0,y0); cells=[c[y0:y1, max(0,cx-half):cx+half] for c in cells]
ch,cw=cells[0].shape[:2]
pk=4; b=bbox(cells[pk][...,3]>0)
anc=(int(cw//2), int(low(cells[5])))
s=dict(base); s['pals']=['moon','void']; s['fps']=12
s['sync']=dict(anticipation=0,peak=4,end=11,hits=[3,4,5])
s['attach']='ground under the target (feet). The moon appears high above, falls and crashes onto them; the crater/crack line sits on the anchor.'
s['notes']=('v2 (2026-12-16): rebuilt as the LR showpiece. 12 frames @ 12 fps (1 s): 0 star glint, 1 giant moon appears high, 2 moon dives with speed streaks, '
 '3 moon lands (first contact, hit), 4 white-core flash peak (main hit + screen shake), 5 violet explosion (aftershock hit), 6 eclipse ring on the ground, '
 '7 crescent shards burst up, 8 shards fall, 9-11 long falloff (embers, cracks, motes). Two key-art images (frames 0-5 and 6-11) merged on a shared ground line. '
 'Game skill name, invented chant.')
out=R+'nyxara-mikazuki/moonfall'
m=write_effect(s,cells,anc,out,k=2)
m['category']='signature'
for k in ('character','character_id','rarity','rarity_source','name_source','element_source'):
    m[k]=base[k]
m['version']=2
m['sfx_hint']='Rising choir hum as the moon appears (f1), descending roar/whistle on the dive (f2), first ground contact crunch (f3), huge white-out boom (f4, main hit), violet explosion rumble (f5), ringing eclipse tone (f6), crystal shard scatter and tinkling fall (f7-f8), long low rumble and sparkle tail (f9-f11).'
m['source']='GenerateImage key art (2 images, second made with the first as reference) -> grid-snap, palette-snap, cleanup (fx-work/fxpipe.py via signature/_pipeline/moonfall_v2.py)'
json.dump(m,open(out+'/meta.json','w'),indent=2)
S_=np.asarray(Image.open(out+'/sheet@1x.png'))
print('period',PER,'cell1x',cw,ch,'cell',m['cell'],'anchor',m['anchor']['x'],m['anchor']['y'],'shiftB',d)
print([int((S_[:,i*cw:(i+1)*cw,3]>0).sum()) for i in range(12)])
