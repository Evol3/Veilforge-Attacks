# Forge FX: write weapons/<id>/ (sheet, frames, previews, meta.json). python3 build_weapons.py [id,id]
import sys
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline/weapons')
from weapons import *
EX={'fire':['#3b0f1a','#8e2a1c','#e0461c','#ffd23f','#fff8e0'],'water':['#0a1f4a','#1a4fa0','#2f8fe0','#7fd8ff','#e0faff'],
    'lightning':['#1a1240','#3b2f9a','#7a6cf0','#ffe14a','#fffbe0'],'void':['#0e0618','#5a1f8a','#9a4fe0','#d0a0ff','#f4e8ff'],
    'nature':['#0f2a14','#1f6a2a','#4fb83f','#b0e860','#f0ffc8'],'gold':['#5a3410','#b8741c','#f0b030','#ffe070','#fffbe0'],'ice':['#10234a','#1f5fa8','#3fa8e8','#9fe6ff','#e8fcff']}
TINT={'method':'palette_swap','base_ramp':BASE_HEX,
      'how':'Every pixel is exactly one of the 5 base_ramp colours (dark -> white). Replace base_ramp[i] with your 5-step ramp[i] (dark -> lightest). Keep index 4 near-white for the core.',
      'example_ramps':EX}
TITLE=lambda s: ' '.join(x.capitalize() for x in s.split('-')).replace('And','and')
def run(names=None):
    B=build(names); res=[]
    for name,(F,anc,d,fps) in B.items():
        n=len(F); cells=[c.render(BASE) for c in F]
        sync={'anticipation':0,'peak':d['peak'],'end':n-1,'hits':d['hits']}
        for k in ('release','catch'):
            if k in d: sync[k]=d[k]
        meta=dict(id=name,skill_name=TITLE(name),chant=None,category='weapons',layer='front',element='neutral',palette=['whitesteel'],
                  tint_hint=TINT,fps=fps,anchor_type=d['anchor_type'],attach=d['attach'],sync=sync,frame_map=frame_map(n,fps,d['peak']),
                  sfx_hint=d['sfx'],fits=d['fits'],
                  source='Procedural (study/pipeline/weapons/weapons.py, indexed 5-colour whitesteel ramp, pixel_scale 2). Forge FX 2026-12-17.',
                  notes=d['notes'])
        m=save_effect(f'{REPO}/weapons/{name}',cells,anc,meta)
        res.append((name,n,fps,m['cell'],d['peak']))
    return res
if __name__=='__main__':
    for r in run(sys.argv[1].split(',') if len(sys.argv)>1 else None): print(r)
