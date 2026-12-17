# Forge FX: composite an FX over a cast sheet's attack row (preview-on-sprite.gif)
import sys, os, numpy as np
from PIL import Image
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline/weapons')
from wlib import frame_map
GREF='/workspace/Veilforgev2-ref2/art/character-designs/cast-revamp'
CONTACT={'aoi-ren':(262,108),'kairi':(300,196),'kaien':(262,118),'seiran':(276,83),'tsubame':(243,96),'tetsu':(262,196),
 'toma-arata':(290,120),'akari':(244,118),'fuyuka':(236,70),'gin-nekomata':(270,125),'himari-rosa':(285,120),'hinata-ori':(262,105),
 'kotone-kin':(262,120),'shizuku-rei':(230,118),'sora-ao':(285,140),'sumire-hai':(262,120),'suzume-kogane':(258,110),'yoru-shiro':(280,110)}
def sprite_frames(cid):
    S=Image.open(f'{GREF}/{cid}/sheet.png').convert('RGBA')
    return [S.crop((i*298,2*201,(i+1)*298,3*201)) for i in range(4)]
def composite(cid,cells,anchor_game,contact,fps,k=2,bg=(20,18,28),hold_sprite=None):
    """cells: 1x RGBA arrays (FX art px); FX shown at pixel_scale 2 (game px). Returns list of PIL frames."""
    spr=sprite_frames(cid); n=len(cells); fm=frame_map(n,fps,0)['fx_frames_per_sheet_frame']
    sf={i:s for s,g in enumerate(fm) for i in g}
    ch,cw=cells[0].shape[:2]; W,H=cw*2,ch*2
    ox=contact[0]-anchor_game[0]; oy=contact[1]-anchor_game[1]
    x0=min(0,ox); y0=min(0,oy); x1=max(298,ox+W); y1=max(201,oy+H)
    out=[]
    for i,c in enumerate(cells):
        im=Image.new('RGBA',(x1-x0,y1-y0),bg+(255,))
        im.alpha_composite(spr[sf[i]],(-x0,-y0))
        fx=Image.fromarray(c,'RGBA').resize((W,H),Image.NEAREST)
        im.alpha_composite(fx,(ox-x0,oy-y0))
        out.append(im.resize((im.width*k//2*1,im.height*k//2*1),Image.NEAREST) if k!=2 else im)
    return out
def save_gif(frames,path,fps,pause=400):
    fr=[f.convert('RGB').convert('P',palette=Image.ADAPTIVE,colors=255) for f in frames]
    d=[int(round(1000/fps))]*len(fr); d[-1]+=pause
    fr[0].save(path,save_all=True,append_images=fr[1:],duration=d,loop=0,disposal=1)
