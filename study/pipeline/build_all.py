
import sys, json; sys.path.insert(0,'/workspace/fx-work')
from fxpipe import *
R='/workspace/Veilforge-Attacks/'
G='/workspace/fx-work/gen/'
CH=['all sword users','Mao Enka','Shirase Kuren','Renka Kuro','Kael (claw variant tint)']
SPECS=[
 dict(id='sword-slash-arc',category='slashes',skill_name='Moonedge Cut',chant=None,element='neutral',pals=['steel'],fps=20,anchor='center',
      attach='weapon arc centre, ~0.45 char-height in front of the attacker at chest height',
      sync=dict(anticipation=0,peak=2,end=7,hits=[2]),fits=['basic attack for any sword/katana/greatsword wielder','Ash Footsoldier, Ash Sergeant'],
      notes='Frame 1->2 changes arc orientation slightly (a smear jump); reads fine at speed.'),
 dict(id='heavy-crescent-slash',category='slashes',skill_name='Crescent Rend',chant='Moon, bare your fang!',element='neutral',pals=['cyan'],fps=16,anchor='center',
      attach='in front of the attacker, centred on the target hit point',
      sync=dict(anticipation=0,peak=2,end=7,hits=[2]),fits=['greatsword skills','SSR/UR glowing-sword women (recolour per sword)','Ash Brute (heavy)']),
 dict(id='double-x-slash',category='slashes',skill_name='Twin Fang Cross',chant=None,element='neutral',pals=['steel'],fps=20,anchor='center',
      attach='centred on the target',
      sync=dict(anticipation=0,peak=3,end=7,hits=[1,2]),fits=['dual blades','Ash Skulker','Gin Nekomata','fast rogues'],
      notes='Frames 00 and 01 are close (first slash appears then holds at full width); acts as a hit-stop hold.'),
 dict(id='hit-spark',category='impacts',skill_name='Spark Kiss',chant=None,element='neutral',pals=['steel','gold'],fps=24,anchor='center',
      attach='target hit point',sync=dict(anticipation=0,peak=2,end=7,hits=[1]),fits=['any light/normal hit, combo filler']),
 dict(id='heavy-impact-burst',category='impacts',skill_name='Thunderous Ruin',chant=None,element='neutral',pals=['fire','smoke'],fps=16,anchor='center',
      attach='target hit point (or ground under hammer)',sync=dict(anticipation=0,peak=2,end=7,hits=[1]),fits=['hammers, maces, heavy punches','Ash Brute, Ash Bulwark']),
 dict(id='critical-hit-flash',category='impacts',skill_name='Fatal Bloom',chant=None,element='neutral',pals=['crimson','gold'],fps=18,anchor='center',
      attach='target hit point, draw above other hit effects',sync=dict(anticipation=0,peak=2,end=7,hits=[2]),fits=['any critical hit','pair with screen shake on peak']),
 dict(id='fire-burst',category='magic',skill_name='Crimson Nova',chant='Blaze of the crimson sun, burn all to ash!',element='fire',pals=['fire','smoke'],fps=14,anchor='center',
      attach='target centre',sync=dict(anticipation=0,peak=2,end=7,hits=[1]),fits=['fire casters','Mao Enka','Kael']),
 dict(id='ice-shard-burst',category='magic',skill_name='Glacial Spire',chant='Frozen fangs of the north, pierce!',element='ice',pals=['ice'],fps=12,anchor='ground',
      attach='ground under the target (feet)',sync=dict(anticipation=0,peak=3,end=7,hits=[2]),fits=['ice casters','Shizuku Rei','Ylva']),
 dict(id='lightning-strike',category='magic',skill_name='Heaven Splitter',chant='Thunder of the seventh sky, fall!',element='lightning',pals=['lightning'],fps=16,anchor='ground',
      attach='ground under the target; bolt comes from above',sync=dict(anticipation=0,peak=2,end=7,hits=[2,4]),fits=['lightning casters','Toma','Seraphine']),
 dict(id='holy-pillar',category='magic',skill_name='Seraph Judgement',chant='Light of the heavens, pass judgement!',element='light',pals=['light'],fps=12,anchor='ground',
      attach='ground under the target',sync=dict(anticipation=0,peak=3,end=7,hits=[2]),fits=['holy casters/healers','Wynn','Himari Rosa']),
 dict(id='void-rift',category='magic',skill_name='Abyssal Maw',chant='Open, gate of the endless night!',element='void',pals=['void'],fps=12,anchor='center',
      attach='target centre',sync=dict(anticipation=0,peak=3,end=7,hits=[2,3]),fits=['dark casters','Nyxara','Sable','Ash Acolyte (recolour red)']),
 dict(id='nature-thorn-bloom',category='magic',skill_name='Thornbloom Waltz',chant='Bloom, briar of the old forest!',element='nature',pals=['nature','petal'],fps=12,anchor='ground',
      attach='ground under the target',sync=dict(anticipation=0,peak=3,end=7,hits=[2]),fits=['nature casters','Ivyne','Emiri Hisui','Mio Aoba']),
 dict(id='radiant-beam',category='beams',skill_name='Solaris Ray',chant='Gather, light of a thousand suns!',element='light',pals=['light'],fps=14,anchor='left',rows=8,cols=1,
      attach='left end (origin) at the caster hand/weapon tip; beam fires to the right',sync=dict(anticipation=0,peak=2,end=7,hits=[2,3,4]),fits=['light casters, ultimates','Seraphine','Wynn'],
      notes='Fixed-length beam; frames 03-04 are the sustain pair (can be ping-ponged to hold the beam longer).'),
 dict(id='spirit-arrow',category='projectiles',skill_name='Azure Wing Arrow',chant=None,element='wind',pals=['cyan'],fps=12,anchor='center',loop=True,loop_start=0,stabilize=True,
      attach='projectile centre; move it from bow to target in code',sync=dict(loop_start=0,end=7),fits=['archers','Pell','Ash Crossbowman (recolour red)'],
      notes='Flight loop only; pair with hit-spark on arrival.'),
 dict(id='charge-up',category='abilities',skill_name='Limit Surge',chant='My soul, burn brighter!',element='light',pals=['gold','fire'],fps=14,anchor='center',
      attach='caster chest/core',sync=dict(anticipation=0,peak=5,end=7,hits=[6]),fits=['any skill wind-up, ultimates']),
 dict(id='buff-power-up',category='abilities',skill_name='Valor Ascend',chant=None,element='fire',pals=['fire'],fps=12,anchor='ground',
      attach='caster feet',sync=dict(anticipation=0,peak=3,end=7),fits=['ATK up / power buffs, any character']),
 dict(id='debuff-curse',category='abilities',skill_name='Hexbind Brand',chant='Be bound by the chains of ruin.',element='void',pals=['void'],fps=10,anchor='center',
      attach='target body centre (slightly above)',sync=dict(anticipation=0,peak=3,end=7),fits=['curse / DEF down / stat-down debuffs','Ash Acolyte']),
]
SFX={
 'sword-slash-arc':'quick airy blade swish, bright metallic ring on peak',
 'heavy-crescent-slash':'deep whoosh building to a heavy energy slice, crystalline shatter tail',
 'double-x-slash':'two sharp swishes (hits 1 and 2), sparkle tinkle tail',
 'hit-spark':'short crisp tick/snap',
 'heavy-impact-burst':'heavy thud + boom, rumble and dust tail',
 'critical-hit-flash':'sharp high slash-ring + glass shatter, dramatic',
 'fire-burst':'whoomp ignition into a roaring fireball, crackling embers',
 'ice-shard-burst':'crystal growth crunch, icy shatter on frames 4-5',
 'lightning-strike':'crack of thunder on peak, second crackle on hit 2, buzzing arcs',
 'holy-pillar':'choral swell into a bright bell-like blast, shimmering tail',
 'void-rift':'reverse-suck whoosh, low distorted drone, collapse thump',
 'nature-thorn-bloom':'creaking vines, leafy rustle, soft bloom chime',
 'radiant-beam':'charge whine, sustained bright beam hum (hits 2-4), fizzle out',
 'spirit-arrow':'loop: light airy whistle while flying',
 'charge-up':'rising pitch power-up hum, burst on hit frame',
 'buff-power-up':'rising whoosh with a heroic sparkle sting',
 'debuff-curse':'low ominous chime, chain rattle, sinking drone',
}
NOTES={
 'lightning-strike':'Bolt top is flat-cut at the top of the cell (generator touched its slot top); place the cell so the top sits off-screen or under a cloud. Frames 02 and 03 are similar (intentional sustain flicker).',
 'holy-pillar':'Pillar top is flat-cut at the cell top on frames 02-03 (reads as light from the sky); weak if the cell top is visible on screen.',
 'debuff-curse':'Frame 00 (dark skull rune) is low-contrast on dark backgrounds; fine on light. Candidate for a brighter regen.',
 'ice-shard-burst':'Frames 04-05 are similar (crack/hold before shatter).',
}
def compute_anchor(s,cells):
    pk=s['sync'].get('peak',0)
    b=bbox(cells[pk][...,3]>0)
    mode=s.get('anchor','center')
    cx=(b[0]+b[2])//2; cy=(b[1]+b[3])//2
    cx,cy,b=int(cx),int(cy),[int(t) for t in b]
    if mode=="ground": return (cx,b[3]-1)
    if mode=='left': return (b[0],cy)
    return (cx,cy)
def run(ids=None):
    res=[]
    for s in SPECS:
        if ids and s['id'] not in ids: continue
        s=dict(s); s['sfx_hint']=SFX.get(s['id'],''); s['notes']=(s.get('notes','')+' '+NOTES.get(s['id'],'')).strip(); s['src']=G+s['id']+'.jpg'; s.setdefault('rows',2); s.setdefault('cols',4); s.setdefault('period',4.0)
        cells,anc,p,Rr=build(s)
        anc=compute_anchor(s,cells)
        m=write_effect(s,cells,anc,R+s['category']+'/'+s['id'],k=2)
        res.append((s['id'],m['frames'],m['cell'],m['anchor']['x'],m['anchor']['y']))
    return res
if __name__=='__main__':
    for r in run(sys.argv[1:] or None): print(r)
