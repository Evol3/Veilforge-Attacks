
import sys, json, os, numpy as np
sys.path.insert(0,'/workspace/fx-work')
import fxpipe
from fxpipe import *
# character accent palettes (added locally; fxpipe.py is not modified)
fxpipe.PAL.update({
 'moon':    ['#0e0820','#2a1850','#5a3aa0','#9a7ae0','#cfc0ff','#f0ecff','#ffffff'],
 'ink':     ['#100c28','#2a2058','#4a3a8c','#8a78c8','#d0c8f0'],
 'mint':    ['#1f5a4a','#4fb88a','#a8f0c8'],
 'iron':    ['#34343e','#6a6a78','#a8a8b8'],
 'hush':    ['#0a0610','#24142e','#4a2a5e','#7a5a96','#b8a8c8','#f4f0ff'],
 'ruby':    ['#2e0610','#7a0e22','#c81830','#ff4050','#ff9a9a','#fff0f0'],
 'magenta': ['#2e0828','#7a1460','#c8289a','#ff5ac8','#ffb0ec','#fff0fc'],
 'jade':    ['#0a2a1e','#14664a','#22a870','#5ae8a0','#c0ffe0','#f4fff8'],
 'amber':   ['#3a1a06','#8a4a0c','#d8861a','#ffc040','#ffe890','#fffbe8'],
 'teal':    ['#06242a','#0c5a66','#14a0a8','#4ae0d8','#b0fff4','#f0fffe'],
 'rain':    ['#1a2a4a','#3a5a8a','#8ab0d8'],
})
R='/workspace/Veilforge-Attacks/signature/'
G='/workspace/fx-signature-work/gen/'
def compute_anchor(mode,cells,pk):
    b=bbox(cells[pk][...,3]>0)
    cx=int((b[0]+b[2])//2); cy=int((b[1]+b[3])//2)
    if mode=='ground': return (cx,int(b[3])-1)
    if mode=='left': return (int(b[0]),cy)
    return (cx,cy)
def run(spec):
    s=dict(spec); s['src']=G+s['gen']+'.jpg'
    s.setdefault('rows',2); s.setdefault('cols',4)
    cells,anc,p,Rr=build(s)
    if 'drop' in s: cells=[c for i,c in enumerate(cells) if i not in s['drop']]
    if s.get('anchor')=='fixed': anc=tuple(s['anchor_px'])
    else: anc=compute_anchor(s.get('anchor','center'),cells,s['sync'].get('peak',0))
    out=R+s['char']+'/'+s['id']
    if s.get('anchor')=='fixed': s['anchor']='center'
    m=write_effect(s,cells,anc,out,k=2)
    m['category']='signature'
    for k in ('character','character_id','rarity','rarity_source','name_source','element_source','fits_notes'):
        if k in s: m[k]=s[k]
    m['source']='GenerateImage key art -> grid-snap, palette-snap, cleanup (fx-work/fxpipe.py via fx-signature-work/sig_build.py)'
    json.dump(m,open(out+'/meta.json','w'),indent=2)
    return s['id'],p,len(cells),m['cell_1x'],m['anchor']
