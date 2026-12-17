# Forge FX: write signature/<slug>/<slug>-basic-attack and the named skill/ultimate for the 18 other revamped characters
import sys, json, os
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline/weapons')
from cast import *
from onsprite import *
import skills as SK
LIVE={'aoi-ren':'aoi','kairi':'brine','kaien':'dren','seiran':'ivyne','tsubame':'pell','tetsu':'puck','toma-arata':'toma','akari':'wynn','fuyuka':'ylva',
      'gin-nekomata':'gin-nekomata','himari-rosa':'himari','hinata-ori':'hinata','kotone-kin':'kotone','shizuku-rei':'shizuku','sora-ao':'sora',
      'sumire-hai':'sumire-hai','suzume-kogane':'suzume','yoru-shiro':'yoru'}
NOT_LIVE={'gin-nekomata','sumire-hai'}
LIVE_EL={'aoi':'fire','brine':'water','dren':'water','ivyne':'void','pell':'storm','puck':'fire','toma':'storm','wynn':'grass','ylva':'water',
         'himari':'grass','hinata':'grass','kotone':'storm','shizuku':'water','sora':'storm','suzume':'fire','yoru':'void'}
FX_EL={'fire':'fire','water':'water','void':'void','storm':'lightning','grass':'nature'}
VG='Evol3/Veilforgev2 @13fd501'
def rarity_src(c):
    lid=LIVE[c['slug']]
    if c['slug'] in NOT_LIVE: return f"{TRACK}; not in the live game (veilforge-game)"
    return f"{TRACK} and live game veilforge-game/src/core/data.js ({VG}) agree"
def common(c):
    lid=LIVE[c['slug']]; el=LIVE_EL.get(lid)
    return dict(character=c['name']+('' if c['name'].lower().startswith(c['cid'].split('-')[0]) else f" (cast folder {c['cid']})"),
                character_id=lid,cast_folder=c['cid'],rarity=c['rarity'],rarity_source=rarity_src(c),
                element=FX_EL[el] if el else c['el'],
                element_source=(f"live game data.js: {el}" if el else f"casting tracker: {c['gel']} (not in the live game)")+f"; casting tracker says {c['gel']}",
                roster_group='other-cast',layer='front')
def write_basic(c,chant):
    cells,anc,d,fps=build_basic(c); n=len(cells); s=c['slug']
    fm=frame_map(n,fps,d['peak']); cx,cy=CONTACT[s]
    meta=dict(id=f'{s}-basic-attack',skill_name=f"{c['name']}: basic attack ({c['weapon']})",chant=chant,category='signature',kind='basic-attack',
              palette=[f"{s} ramp: "+' '.join(c['ramp'])]+([f"accent: "+' '.join(c['acc'])] if c['acc'] else []),
              fps=fps,anchor_type=d['anchor_type'],attach=d['attach'],
              sync={'anticipation':0,'peak':d['peak'],'end':n-1,'hits':d['hits'],**{k:d[k] for k in ('release','catch') if k in d}},
              frame_map=fm,
              sync_to_sheet={'sheet':f'{VG}: {CAST_DIR}/{c["cid"]}/sheet.png','row':3,'row_index0':2,'frames':[f'{CAST_DIR}/{c["cid"]}/frames/attack-{i}.png' for i in (1,2,3,4)],
                             'sheet_frame_ms':SHEET_MS,'frame_map':fm['fx_frames_per_sheet_frame'],'peak_on_sheet_frame':fm['peak_on_sheet_frame'],
                             'contact_point':{'x':cx,'y':cy,'space':'one 298x201 sheet cell, game px (feet line y=196)'},
                             'placement':'Put meta.anchor on contact_point (mirror x for left-facing). preview-on-sprite.gif shows it over the real attack row.',
                             'live_game_note':'The live game draws its own 7-frame attack rows (veilforge-game, HANDOFF.md). There, start the FX on the wind-up and line the peak FX frame up with the strike frame.'},
              sfx_hint=d['sfx'],fits=[f"{c['name']} basic attack / strike ({c['weapon']})"]+d['fits'][:2],built_from=f"weapons/{c['base']}",
              source='Procedural: weapons/'+c['base']+' palette-swapped to the character ramp plus character accents (study/pipeline/weapons/cast.py). Forge FX 2026-12-17.',
              notes=d['notes']+' Chant duplicated from the character\'s named effect so veilforge-game tools/effects/effects.py picks a line whichever folder sorts first.',
              **common(c))
    out=f'{REPO}/signature/{s}/{s}-basic-attack'
    m=save_effect(out,cells,anc,meta)
    fr=composite(c['cid'],cells,(m['anchor']['x'],m['anchor']['y']),(cx,cy),fps)
    save_gif(fr,out+'/preview-on-sprite.gif',fps)
    return m,fr
def write_skill(c,key,kind):
    layers,anc,d=getattr(SK,key)(); A,B,C=layers; n=len(A); s=c['slug']
    rA=to_ramp(d.get('A',c['ramp'])); rB=to_ramp(d.get('B',c['acc'] or c['ramp'])); rC=to_ramp(d.get('C',c['acc'] or c['ramp']))
    cells=[]
    for i in range(n):
        for cv in (A[i],B[i],C[i]): despeckle(cv); cv.clear_edges(1)
        im=A[i].render(rA)
        for cv,r_ in ((B[i],rB),(C[i],rC)):
            o=cv.render(r_); msk=o[...,3]>0; im[msk]=o[msk]
        cells.append(im)
    sid=d['name'].lower().replace(' ','-').replace("'",'')
    sync={'anticipation':0,'peak':d['peak'],'end':n-1,'hits':d['hits']}
    for k in ('heal','shield'):
        if k in d: sync[k]=d[k]
    pal=[' '.join(d.get('A',c['ramp']))]+[' '.join(d.get('B',c['acc'] or c['ramp']))]+([' '.join(d['C'])] if 'C' in d else [])
    meta=dict(id=sid,skill_name=d['name'],chant=d['chant'],category='signature',kind=kind,name_source=d['src'],palette=pal,fps=d['fps'],anchor_type=d['at'],attach=d['attach'],
              sync=sync,sfx_hint=d['sfx'],
              fits=[f"{c['name']} {('ultimate' if kind=='ultimate' else 'named skill')} \"{d['name']}\""+(f" (live game: veilforge-game data.js ult name / kits.js, {VG})" if d['src']=='game' else ' (invented; not in the live game)')],
              source='Procedural, layered character ramps (study/pipeline/weapons/skills.py). Forge FX 2026-12-17.',notes=d['notes'],**common(c))
    out=f'{REPO}/signature/{s}/{sid}'
    m=save_effect(out,cells,anc,meta)
    return m,cells
KEYS={c['slug']:c['slug'].replace('-','_') for c in CH}
def run(slugs):
    res=[]
    for s in slugs:
        c=BY[s]
        sk=write_skill(c,KEYS[s],'ultimate' if s!='kaien' else 'skill')
        mb,fr=write_basic(c,sk[0]['chant'])
        res.append((s,mb['id'],sk[0]['id']))
        if s=='kaien':
            u=write_skill(c,'kaien_ult','ultimate'); res.append((s,u[0]['id']))
    return res
if __name__=='__main__':
    for r in run(sys.argv[1].split(',')): print(r)
