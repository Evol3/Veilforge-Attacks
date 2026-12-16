
RC='Raf confirmed 2026-12-16'
def S(**k):
    d=dict(rarity='SSR',rarity_source=RC,name_source='game',category='signature',rows=2,cols=4,period=4.0,anchor='center')
    d.update(k); return d
SPECS=[
 S(gen='mira-third-tide',char='mizuki',id='third-tide',character='Mizuki (id mira)',character_id='mira',
   skill_name='Third Tide',chant='First tide, second tide... the third one drowns you.',element='water',element_source='game (src/game/data.ts: tide)',
   pals=['water','teal'],fps=16,attach='centred on the target',sync=dict(anticipation=0,peak=4,end=7,hits=[1,2,3]),
   fits=['Mizuki ult "Third Tide" (src/game/kits.ts l.162): three cuts then the tide breaks','pieces also fit her skill "Coral Waltz" (data.ts l.120)'],
   notes='Game ult name, invented chant. Frames 1-3 are the three cuts (one hit each), frame 4 is the tide burst.'),
 S(gen='rook-ash-line',char='shiden',id='ash-line',character='Shiden (id rook)',character_id='rook',rows=4,cols=2,
   skill_name='Ash Line',chant='One line. One breath. Ash.',element='lightning',element_source='game (src/game/data.ts: storm)',
   pals=['lightning','smoke'],fps=16,anchor='left',attach='left end (muzzle) at the rifle barrel tip; the shot line runs right to the target. Stretch or crop in code if the target is nearer.',
   sync=dict(anticipation=0,peak=2,end=7,hits=[2]),fits=['Shiden skill "Ash Line" (src/game/data.ts l.138), a piercing rifle shot'],
   notes='Game skill name, invented chant. Fixed-length line, beam-style left anchor. Frame 3 adds the burst on the target end.'),
 S(gen='lunette-ribbon-theft',char='kohaku',id='ribbon-theft',character='Kohaku (id lunette)',character_id='lunette',
   skill_name='Ribbon Theft',chant='Nine ribbons, one little theft. I will take that, thank you!',element='nature',element_source='game (src/game/data.ts: bloom)',
   pals=['petal','nature','crimson'],fps=12,attach='centred on the target',sync=dict(anticipation=0,peak=3,end=7,hits=[3]),
   fits=['Kohaku skill "Ribbon Theft" (src/game/data.ts l.156): damage plus a small heal'],
   notes='Game skill name, invented chant. Frame 3 is the cinch (hit); on frame 4 the ribbons carry red/green orbs away, so a heal on Kohaku can trigger there.'),
 S(gen='jin-rain-cut',char='jin-kurogane',id='rain-cut',character='Jin Kurogane',character_id='jin',
   skill_name='Rain Cut',chant='The rain has not stopped. Neither have I.',element='fire',element_source='game (src/game/data.ts: flame)',
   pals=['fire','rain','smoke'],fps=16,attach='centred on the target',sync=dict(anticipation=0,peak=3,end=7,hits=[1,2]),
   fits=['Jin Kurogane skill "Rain Cut" (src/game/data.ts l.174): two draws'],
   notes='Game skill name, invented chant. Two draws = hits on frames 1 and 2, flare on 3. Rain streaks are present in every frame on purpose (his rain never stops); frame 7 is rain only.'),
 S(gen='halden-planet-bead',char='garan',id='planet-bead',character='Garan (id halden)',character_id='halden',
   skill_name='Planet Bead',chant='Small worlds, turn for them. Heal what the rift tore.',element='nature',element_source='game (src/game/data.ts: bloom)',
   pals=['earth','nature','gold'],fps=12,attach='ally (or Garan) body centre; frame 4 column rises from the feet',sync=dict(anticipation=0,peak=3,end=7,hits=[3,4]),
   fits=['Garan skill "Planet Bead" (src/game/data.ts l.192): heal and steady the line'],
   notes='Game skill name, invented chant. Heal pulse on frame 3 (mandala) and 4 (light column). Garan has no ult in kits.ts.'),
]
