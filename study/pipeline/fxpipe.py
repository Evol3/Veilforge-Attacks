
import json, os, sys, math
import numpy as np
from PIL import Image

PAL = {
 'steel':    ['#1b2440','#3a5a8c','#7fb0e0','#cfeaff','#ffffff'],
 'fire':     ['#3b0f1a','#8e2a1c','#e0461c','#f7962a','#ffd23f','#fff8e0'],
 'smoke':    ['#2a2630','#5e5a64','#9a96a0','#c8c4cc'],
 'ice':      ['#10234a','#1f5fa8','#3fa8e8','#9fe6ff','#e8fcff'],
 'lightning':['#1a1240','#3b2f9a','#7a6cf0','#c9b8ff','#ffe14a','#fffbe0'],
 'wind':     ['#0f3a3a','#1f8a6a','#5fd8a0','#c8ffe0','#ffffff'],
 'earth':    ['#2a1a10','#6a3f1f','#a8743a','#e0b870','#fff0c8'],
 'water':    ['#0a1f4a','#1a4fa0','#2f8fe0','#7fd8ff','#e0faff'],
 'light':    ['#4a2a0c','#9a6418','#e0a020','#ffd84a','#fff2a0','#fffdf0'],
 'void':     ['#0e0618','#2e0f4a','#5a1f8a','#9a4fe0','#d0a0ff','#f4e8ff'],
 'nature':   ['#0f2a14','#1f6a2a','#4fb83f','#b0e860','#f0ffc8'],
 'petal':    ['#7a1f4a','#e05a9a','#ff9ac8','#ffe0f0'],
 'crimson':  ['#3a0a14','#8a1428','#d8283c','#ff6a5a','#ffd23f','#ffffff'],
 'gold':     ['#5a3410','#b8741c','#f0b030','#ffe070','#fffbe0'],
 'cyan':     ['#0a1a40','#164a9a','#1f8ae0','#4fd0ff','#b0f4ff','#ffffff'],
}
def hex2rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))

def detect_period(v):
    # edge positions along x and y, Rayleigh concentration over candidate periods
    best=None
    dx=np.abs(np.diff(v.astype(int),axis=1))>30
    dy=np.abs(np.diff(v.astype(int),axis=0))>30
    xs=np.where(dx)[1].astype(float); ys=np.where(dy)[0].astype(float)
    if len(xs)>200000: xs=xs[::len(xs)//200000]
    if len(ys)>200000: ys=ys[::len(ys)//200000]
    res=[]
    for p in np.arange(2.5,8.01,0.05):
        R=abs(np.mean(np.exp(2j*np.pi*xs/p)))+abs(np.mean(np.exp(2j*np.pi*ys/p)))
        res.append((R,p))
    res.sort(reverse=True)
    p=res[0][1]
    phx=(np.angle(np.mean(np.exp(2j*np.pi*xs/p)))/(2*np.pi)*p)%p
    phy=(np.angle(np.mean(np.exp(2j*np.pi*ys/p)))/(2*np.pi)*p)%p
    return p,phx+0.5,phy+0.5,res[0][0]

def phase_for(v,p):
    dx=np.abs(np.diff(v.astype(int),axis=1))>30
    dy=np.abs(np.diff(v.astype(int),axis=0))>30
    xs=np.where(dx)[1].astype(float); ys=np.where(dy)[0].astype(float)
    phx=(np.angle(np.mean(np.exp(2j*np.pi*xs/p)))/(2*np.pi)*p)%p
    phy=(np.angle(np.mean(np.exp(2j*np.pi*ys/p)))/(2*np.pi)*p)%p
    return phx+0.5,phy+0.5

def to_art(img, p, phx, phy):
    a=np.asarray(img.convert('RGB')).astype(float)
    H,W,_=a.shape
    # sample block centres (mean of central 2x2)
    cx=np.arange(phx+p/2, W-1, p); cy=np.arange(phy+p/2, H-1, p)
    cx0=np.clip(cx.astype(int),0,W-2); cy0=np.clip(cy.astype(int),0,H-2)
    out=(a[cy0][:,cx0]+a[cy0+1][:,cx0]+a[cy0][:,cx0+1]+a[cy0+1][:,cx0+1])/4
    return out

def snap(art, pals, thr=44, extra=None):
    cols=[]
    for n in pals: cols+= [hex2rgb(h) for h in PAL[n]]
    cols=np.array(cols,float)
    v=art.max(axis=2)
    mask=v>thr
    # weighted distance (luma heavier)
    def lab(c):
        return np.stack([c[...,0]*0.30,c[...,1]*0.59,c[...,2]*0.11],-1), c
    d=((art[:,:,None,:]-cols[None,None,:,:])**2*np.array([0.35,0.45,0.2])).sum(-1)
    # luminance term to keep value structure
    la=(art*np.array([.3,.59,.11])).sum(-1); lc=(cols*np.array([.3,.59,.11])).sum(-1)
    d=d+1.5*(la[:,:,None]-lc[None,None,:])**2
    idx=d.argmin(-1)
    rgba=np.zeros(art.shape[:2]+(4,),np.uint8)
    rgba[...,:3]=cols[idx].astype(np.uint8); rgba[...,3]=mask*255
    return rgba

def clean(rgba, min_comp=1):
    a=rgba[...,3]>0
    # remove isolated single pixels that are dim (dark ramp) - JPEG noise
    n=np.zeros(a.shape,int)
    pad=np.pad(a,1)
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            if dy==0 and dx==0: continue
            n+=pad[1+dy:1+dy+a.shape[0],1+dx:1+dx+a.shape[1]]
    lum=(rgba[...,:3].astype(float)*np.array([.3,.59,.11])).sum(-1)
    kill=a&(n==0)&(lum<110)
    rgba[kill]=0
    return rgba

def find_cuts(occ, n, frac=0.18):
    L=len(occ); cuts=[0]
    for k in range(1,n):
        e=k*L/n; w=int(L/n*frac)
        lo,hi=int(e-w),int(e+w)
        seg=occ[lo:hi]
        m=seg.min()
        idxs=np.where(seg==m)[0]
        # choose run of minima closest to expected centre
        best=idxs[np.argmin(abs(idxs+lo-e))]
        cuts.append(lo+best)
    cuts.append(L); return cuts

def segment(rgba, rows, cols):
    a=rgba[...,3]>0
    H,W=a.shape
    rc=find_cuts(a.sum(1),rows)
    frames=[]
    for r in range(rows):
        band=a[rc[r]:rc[r+1]]
        cc=find_cuts(band.sum(0),cols)
        for c in range(cols):
            sub=rgba[rc[r]:rc[r+1],cc[c]:cc[c+1]].copy()
            # expected centre in sub coords
            ex=(c+0.5)*W/cols-cc[c]; ey=(r+0.5)*H/rows-rc[r]
            frames.append((sub,ex,ey))
    return frames

def keep_main(sub, ex, ey, maxdist):
    # drop pixels far outside the expected slot (fragment guard)
    return sub

def bbox(a):
    ys,xs=np.where(a)
    if len(xs)==0: return None
    return xs.min(),ys.min(),xs.max()+1,ys.max()+1

def build(spec):
    src=Image.open(spec['src'])
    v=np.asarray(src.convert('L'))
    vmax=np.asarray(src.convert('RGB')).max(2)
    p,phx,phy,R=detect_period(vmax)
    if 'period' in spec:
        p=spec['period']; phx,phy=phase_for(vmax,p)
    art=to_art(src,p,phx,phy)
    rgba=snap(art,spec['pals'],spec.get('thr',44))
    rgba=clean(rgba)
    frames=segment(rgba,spec['rows'],spec['cols'])
    order=spec.get('order',list(range(len(frames))))
    frames=[frames[i] for i in order]
    # common cell around expected centre
    hw=hh_up=hh_dn=0
    for sub,ex,ey in frames:
        b=bbox(sub[...,3]>0)
        if b is None: continue
        hw=max(hw,abs(b[0]-ex),abs(b[2]-ex))
        hh_up=max(hh_up,ey-b[1]); hh_dn=max(hh_dn,b[3]-ey)
    pad=2
    cw=int(math.ceil(hw))*2+pad*2
    anchor_mode=spec.get('anchor','center')
    if anchor_mode=='center':
        hh=int(math.ceil(max(hh_up,hh_dn)))
        ch=hh*2+pad*2; oy=ch//2
    else:
        ch=int(math.ceil(hh_up+hh_dn))+pad*2; oy=int(math.ceil(hh_up))+pad
    ox=cw//2
    if anchor_mode=='left':
        # left origin: compute min x across frames
        minx=min(bbox(s[...,3]>0)[0]-ex for s,ex,ey in frames if bbox(s[...,3]>0))
        maxx=max(bbox(s[...,3]>0)[2]-ex for s,ex,ey in frames if bbox(s[...,3]>0))
        cw=int(math.ceil(maxx-minx))+pad*2; ox=int(math.ceil(-minx))+pad
    cw+=cw%2; ch+=ch%2
    cells=[]
    for sub,ex,ey in frames:
        cell=np.zeros((ch,cw,4),np.uint8)
        dx=int(round(ox-ex)); dy=int(round(oy-ey))
        sh,sw=sub.shape[:2]
        x0,y0=max(0,dx),max(0,dy); x1,y1=min(cw,dx+sw),min(ch,dy+sh)
        cell[y0:y1,x0:x1]=sub[y0-dy:y1-dy,x0-dx:x1-dx]
        cells.append(cell)
    if spec.get('stabilize'):
        # align each frame's bbox centre-y and right edge to first (for projectiles)
        ref=bbox(cells[0][...,3]>0)
        out=[]
        for c in cells:
            b=bbox(c[...,3]>0)
            sx=ref[2]-b[2]; sy=((ref[1]+ref[3])-(b[1]+b[3]))//2
            out.append(np.roll(np.roll(c,sx,1),sy,0))
        cells=out
    return cells,(ox,oy),p,R

def write_effect(spec, cells, anchor1x, outdir, k=3):
    os.makedirs(outdir+'/frames',exist_ok=True)
    for f in os.listdir(outdir+'/frames'): os.remove(outdir+'/frames/'+f)
    ch,cw=cells[0].shape[:2]; n=len(cells)
    sheet1=np.zeros((ch,cw*n,4),np.uint8)
    for i,c in enumerate(cells): sheet1[:,i*cw:(i+1)*cw]=c
    S1=Image.fromarray(sheet1,'RGBA')
    S1.save(outdir+'/sheet@1x.png')
    S=S1.resize((cw*n*k,ch*k),Image.NEAREST); S.save(outdir+'/sheet.png')
    ims=[]
    for i,c in enumerate(cells):
        im=Image.fromarray(c,'RGBA').resize((cw*k,ch*k),Image.NEAREST)
        im.save(outdir+'/frames/%02d.png'%i); ims.append(im)
    fps=spec['fps']; dur=int(round(1000/fps))
    def gif(bg,name):
        fr=[]
        for im in ims:
            b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); fr.append(b.convert('RGB').convert('P',palette=Image.ADAPTIVE,colors=255))
        durs=[dur]*len(fr)
        if not spec.get('loop'): durs[-1]=dur+400  # pause before replay so one-shots read
        fr[0].save(outdir+'/'+name,save_all=True,append_images=fr[1:],duration=durs,loop=0,disposal=1)
    gif((20,18,28),'preview.gif'); gif((20,18,28),'preview-dark.gif'); gif((232,228,220),'preview-light.gif')
    for bg,name in (((20,18,28),'preview-dark.png'),((232,228,220),'preview-light.png')):
        b=Image.new('RGBA',S.size,bg+(255,)); b.alpha_composite(S); b.convert('RGB').save(outdir+'/'+name)
    meta={
      'id':spec['id'],'skill_name':spec['skill_name'],'chant':spec.get('chant'),
      'category':spec['category'],'element':spec['element'],'palette':spec['pals'],
      'sheet':'sheet.png','sheet_1x':'sheet@1x.png',
      'layout':{'columns':n,'rows':1,'order':'left-to-right'},
      'frames':n,'cell':{'w':cw*k,'h':ch*k},'cell_1x':{'w':cw,'h':ch},'pixel_scale':k,
      'fps':fps,'duration_ms':int(round(n*1000/fps)),'loop':bool(spec.get('loop',False)),
      'anchor':{'x':anchor1x[0]*k,'y':anchor1x[1]*k,'type':spec.get('anchor','center'),'attach':spec['attach']},
      'sync':spec['sync'],'sfx_hint':spec.get('sfx_hint',''),
      'facing':spec.get('facing','right'),'flip_x_for_left':True,'blend':'normal',
      'fits':spec['fits'],'source':spec.get('source','GenerateImage key art -> grid-snap, palette-snap, cleanup (fx-work/fxpipe.py)'),
      'notes':spec.get('notes','')}
    if spec.get('loop'): meta['loop_start']=spec.get('loop_start',0)
    json.dump(meta,open(outdir+'/meta.json','w'),indent=2)
    return meta
