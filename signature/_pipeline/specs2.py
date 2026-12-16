
WR='art/spritesheets/women/ROSTER.md (Veilforgev2); also art/character-designs/README.md table'
VIS='visual only (no element assigned in the game yet); '
def W(**k):
    d=dict(rarity='SSR',rarity_source=WR,name_source='invented',category='signature',rows=2,cols=4,period=4.0,anchor='center')
    d.update(k); return d
SPECS=[
 W(gen='emiri-jade-tempest',char='emiri-hisui',id='jade-tempest-cleave',character='Emiri Hisui',character_id='emiri-hisui',
   skill_name='Jade Tempest Cleave',chant='Wind of the jade grove, carry my blade!',element='nature',element_source=VIS+'jade glowing greatsword, emerald top',
   pals=['jade','gold'],fps=14,attach='centred on the target',sync=dict(anticipation=0,peak=3,end=7,hits=[1,3]),
   fits=['Emiri Hisui signature/ult (jade greatsword)'],notes='Invented skill and chant: she has no kit in the game yet.'),
 W(gen='mao-enka-ranbu',char='mao-enka',id='enka-ranbu',character='Mao Enka',character_id='mao-enka',
   skill_name='Enka Ranbu: Flame-Flower Wild Dance',chant='Dance, flame flower! Scatter them all!',element='magenta',element_source=VIS+'magenta energy greatsword',
   pals=['magenta'],fps=16,attach='centred on the target',sync=dict(anticipation=0,peak=3,end=7,hits=[1,2,3]),
   fits=['Mao Enka signature/ult (magenta greatsword)'],notes='Invented skill and chant (plays on her name, Enka = flame flower).'),
 W(gen='hotaru-firefly-rain',char='hotaru-ame',id='firefly-rain',character='Hotaru Ame',character_id='hotaru-ame',
   skill_name='Hotaru Ame: Firefly Rain',chant='Glow in the rain, little lights. Show me the way to their heart.',element='light',element_source=VIS+'amber glowing sword',
   pals=['amber','rain'],fps=12,attach='centred on the target',sync=dict(anticipation=0,peak=3,end=7,hits=[3]),
   fits=['Hotaru Ame signature/ult (amber sword)'],notes='Invented skill and chant (her name means firefly rain). Frames 6-7 are sparse on purpose (fireflies blinking out).'),
 W(gen='mio-verdant-tide',char='mio-aoba',id='verdant-tide',character='Mio Aoba',character_id='mio-aoba',
   skill_name='Verdant Tide Breaker',chant='Green leaves upon the waves, break upon my foe!',element='water',element_source=VIS+'teal glowing greatsword, mint hair',
   pals=['teal','mint'],fps=14,anchor='ground',attach='ground under the target (feet); the wave curls up from the ground',sync=dict(anticipation=0,peak=3,end=7,hits=[2,3]),
   fits=['Mio Aoba signature/ult (teal greatsword)'],notes='Invented skill and chant.'),
 W(gen='beniko-phoenix',char='beniko-ran',id='crimson-phoenix-ascension',character='Beniko Ran',character_id='beniko-ran',
   skill_name='Crimson Phoenix Ascension',chant='Rise from the ashes, crimson phoenix!',element='fire',element_source=VIS+'gold-crimson glowing sword, gold and red armour',
   pals=['fire','crimson','gold'],fps=12,attach='centred on the target (or on Beniko as a self-buff ult)',sync=dict(anticipation=0,peak=3,end=7,hits=[2,4]),
   fits=['Beniko Ran signature/ult (gold-crimson sword)'],notes='Invented skill and chant.'),
]
