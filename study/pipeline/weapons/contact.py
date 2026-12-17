# Forge FX: labelled contact sheet of weapons/ + other-cast FX (peak frames), dark background
import sys, json, glob, os
from PIL import Image, ImageDraw, ImageSequence
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline/weapons')
from cast import CH
REPO='/workspace/Veilforge-Attacks'; BG=(18,16,26); TW,TH=200,150
def peak_tile(d,label,sprite=False):
    m=json.load(open(d+'/meta.json')); p=m['sync']['peak']
    if sprite:
        g=Image.open(d+'/preview-on-sprite.gif'); fr=[f.convert('RGB') for f in ImageSequence.Iterator(g)]; im=fr[min(p,len(fr)-1)]
    else:
        S=Image.open(d+'/sheet.png').convert('RGBA'); cw=m['cell']['w']; im=S.crop((p*cw,0,(p+1)*cw,m['cell']['h']))
    sc=min((TW-8)/im.width,(TH-22)/im.height,1.0)
    im=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.NEAREST)
    t=Image.new('RGB',(TW,TH),BG); 
    if im.mode=='RGBA': t.paste(im,((TW-im.width)//2,18+(TH-22-im.height)//2),im)
    else: t.paste(im,((TW-im.width)//2,18+(TH-22-im.height)//2))
    dr=ImageDraw.Draw(t); dr.text((4,3),label[:34],fill=(255,214,120)); dr.rectangle([0,0,TW-1,TH-1],outline=(46,42,60))
    return t
sections=[]
sections.append(('weapons/ (27, neutral whitesteel, peak frame)',[peak_tile(d,os.path.basename(d.rstrip('/'))) for d in sorted(glob.glob(REPO+'/weapons/*/'))]))
tiles=[]
for c in CH:
    for d in sorted(glob.glob(f"{REPO}/signature/{c['slug']}/*/")):
        m=json.load(open(d+'meta.json'))
        if m['kind']=='basic-attack': tiles.insert(len(tiles),peak_tile(d,f"{c['name']} {c['rarity']} basic",sprite=True))
    for d in sorted(glob.glob(f"{REPO}/signature/{c['slug']}/*/")):
        m=json.load(open(d+'meta.json'))
        if m['kind']!='basic-attack': tiles.append(peak_tile(d,f"{c['name']}: {m['skill_name']}"))
sections.append(('Other cast (R/SR + Kaien SSR): basic attack on the real sprite, then named skill/ultimate',tiles))
sections.append(('ART-REQUESTS section 5 shared FX',[peak_tile(REPO+'/impacts/armour-break','armour-break'),peak_tile(REPO+'/impacts/screen-cut','screen-cut')]))
cols=8; H=40; parts=[]
for title,ts in sections:
    rows=(len(ts)+cols-1)//cols; im=Image.new('RGB',(cols*TW,30+rows*TH),BG); dr=ImageDraw.Draw(im); dr.text((8,8),title,fill=(255,255,255))
    for i,t in enumerate(ts): im.paste(t,((i%cols)*TW,30+(i//cols)*TH))
    parts.append(im)
head=Image.new('RGB',(cols*TW,34),BG); ImageDraw.Draw(head).text((8,10),'Veilforge-Attacks - Forge FX - weapons library + cast attack FX (17 Dec 2026)',fill=(255,214,120))
parts.insert(0,head)
out=Image.new('RGB',(cols*TW,sum(p.height for p in parts)),BG); y=0
for p in parts: out.paste(p,(0,y)); y+=p.height
out.save('/workspace/fx-weapons-cast-contact.png'); print(out.size)
