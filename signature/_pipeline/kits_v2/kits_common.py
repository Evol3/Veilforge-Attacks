import json, os, sys, numpy as np
sys.path.insert(0,'/workspace/fx-kits-v2-work'); sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline')
import fxpipe
from fxdraw import RAMPS
fxpipe.PAL.update(RAMPS)
REPO='/workspace/Veilforge-Attacks/'; SIG=REPO+'signature/'
GAMEREF='Evol3/Veilforgev2@16b78a9'
EL={'flame':'fire','bloom':'nature','storm':'lightning','tide':'water','void':'void'}
CH={ # slug: (character_id, name, rarity, legacy tier, game element, revamp folder)
 'nyxara-mikazuki':('nyxara','Nyxara Mikazuki','LR','LR','void','nyxara'),
 'homura-infernum':('kael','Homura Infernum','SSR+','UR','flame','kael'),
 'seraphine-shion':('seraphine','Seraphine Shion','SSR+','UR','bloom','seraphine'),
 'vorr':('vorr','Vorr','SSR+','UR','storm','vorr'),
 'shirase-kuren':('shirase-kuren','Shirase Kuren','SSR+','UR','void','shirase-kuren'),
 'renka-kuro':('renka-kuro','Renka Kuro','SSR+','UR','flame','renka-kuro'),
 'kuroha':('sable','Kuroha','SSR+','SSR (upgraded to SSR+ by Kasting)','void','sable'),
 'mizuki':('mira','Mizuki','SSR','SSR','tide','mira'),
 'shiden':('rook','Shiden','SSR','SSR','storm','rook'),
 'kohaku':('lunette','Kohaku','SSR','SSR','bloom','lunette'),
 'jin-kurogane':('jin','Jin Kurogane','SSR','SSR','flame','jin'),
 'garan':('halden','Garan','SSR','SSR','bloom','halden'),
 'emiri-hisui':('emiri-hisui','Emiri Hisui','SSR','SSR','bloom','emiri-hisui'),
 'mao-enka':('mao-enka','Mao Enka','SSR','SSR','void','mao-enka'),
 'hotaru-ame':('hotaru-ame','Hotaru Ame','SSR','SSR','flame','hotaru-ame'),
 'mio-aoba':('mio-aoba','Mio Aoba','SSR','SSR','bloom','mio-aoba'),
 'beniko-ran':('beniko-ran','Beniko Ran','SSR','SSR','flame','beniko-ran'),
}
def common(slug):
    cid,name,rar,leg,el,rv=CH[slug]
    note={'Jin Kurogane':' (Kasting proposes the rename Jin Amaya, pending Raf; folder/id unchanged)','Renka Kuro':' (Kasting proposes the rename Renka Sekiyo, pending Raf; folder/id unchanged)'}.get(name,'')
    return {'character':name+(' (id %s)'%cid if cid!=slug else '')+note,'character_id':cid,'rarity':rar,'rarity_legacy':leg,
      'rarity_source':'docs/casting/roster-tracker.md (Veilforgev2, 17 Dec 2026; Kasting uses LR / SSR+ / SSR, SSR+ = old UR tier)'+('; SSR confirmed by Raf 2026-12-16' if slug in('mizuki','shiden','kohaku','jin-kurogane','garan') else ''),
      'element_game':el,'element_source':'docs/casting/roster-tracker.md + cast-revamp design (%s)'%el,
      'design_ref':'art/character-designs/cast-revamp/%s/ (design.png, pixel.png, sheet.png) in Veilforgev2'%rv,'kit_version':2}
def finish_meta(out, extra, old=None):
    m=json.load(open(out+'/meta.json'))
    m['category']='signature'
    m.update(extra)
    if old:
        m['revision']=old.get('revision',1)+1
        oc=old.get('changelog',[]); oc=oc if isinstance(oc,list) else ([oc] if oc else [])
        ch=extra.get('_change','').replace('rev 2','rev %d'%m['revision'])
        m['changelog']=oc+[ch]
    m.pop('_change',None)
    json.dump(m,open(out+'/meta.json','w'),indent=2,ensure_ascii=False)
    return m
