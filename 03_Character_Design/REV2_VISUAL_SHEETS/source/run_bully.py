from model_sheet import *
E = lib(skew=-0.04)
def M(**k):
    d=dict(); d.update(k); return d
smirk=M(mouth=dict(curve=0.016,skew=-0.04,w=22,shift=-3), lid=0.4, browL=(0.0,0.2,0), browR=(0.006,-0.2,0), look=(0.4,0))
exprs=[
 ('B-E01 Default smirk',smirk,0,False),
 ('B-E02 Lazy laugh',M(eye=0,closed_curve=-0.4,browL=(-0.03,-0.2,.3),browR=(-0.03,-0.2,.3),mouth=dict(curve=0.03,skew=-0.04,open=0.1,teeth=0.04,w=23)),0,False),
 ('B-E04 Head back, unaware',M(eye=0,closed_curve=-0.5,browL=(-0.05,-0.3,.3),browR=(-0.05,-0.3,.3),mouth=dict(curve=0.03,skew=-0.03,open=0.16,teeth=0.04,w=24)),0,False),
 ('B-E05 Surprise: eyes bulge',E['shock'],0,False),
 ('B-E06 Stare down, slow blink',M(eye=0.55,lid=0.5,look=(0,1),browL=(0.01,0.4,0),browR=(0.01,0.4,0),mouth=dict(curve=0.0,skew=0,w=16)),0,False),
 ('B-E07 Disbelief, hurt',M(eye=1.15,look=(0,0),browL=(-0.03,-1.0,.2),browR=(-0.03,-1.0,.2),mouth=dict(curve=-0.016,skew=0,open=0.03,w=15)),0,False),
 ('B-E08 Furious brow drop',M(eye=0.8,lid=0.35,browL=(0.025,1.4,0),browR=(0.02,1.4,0),mouth=dict(curve=-0.02,skew=0,open=0.05,teeth=0.035,teeth_lo=0.03,w=20)),0,False),
 ('B-E14 Smug swagger-off',M(eye=0.7,lid=0.45,look=(0.7,0),browL=(0.0,0.2,0),browR=(-0.02,-0.3,.2),mouth=dict(curve=0.02,skew=-0.05,w=21,shift=-3)),40,False),
]
poses=[('B-P01 Smirk stand, hands in pocket','neutral',0,M(**smirk)),
       ('B-P05 Cry-baby mime, hip cocked',dict(handL=PZ.hand(CAST['BUL']()['body'],(0.1,0.8,0.6),0.42),handR=PZ.hand(CAST['BUL']()['body'],(0.1,0.8,0.6),0.42),poleL=(-1,-0.5,-0.3),poleR=(1,-0.5,-0.3),hip_dx=0.1,lean=-4),0,M(eye=1.0,browL=(-0.02,-1.2,.2),browR=(-0.02,-1.2,.2),mouth=dict(curve=-0.03,skew=0,open=0.07,w=18,teeth=0.0))),
       ('B-P08 Haymaker wind-up','haymaker',40,E['angry']),
       ('B-P15 Cocked-finger smirk','point',0,smirk),
       ('B-P18 Swagger exit (walk)','swagger',90,smirk)]
palette=[('SKIN-1',C['SKIN1']),('BULLY-HAIR',C['BULLYHAIR']),('Hoodie violet-grey',C['HOODIEV']),('Cap off-white',C['CAP']),('Brim INK-dark',C['BRIM']),('Trousers',C['BTROU']),('INK',C['INKC']),('Sole white',C['WHITE'])]
notes=['Kept: broad build, oversized violet-grey hoodie, crooked snapback, wide jaw, permanent smirk, baggy trousers, chunky sneakers.',
 'Smirk curls on the viewer\'s LEFT (opposite the protagonist\'s grin).','Heavy lids + flat brow = lazy and cocky, not villainous. Small eyes, wide jaw, no fangs, no scowl by default.',
 'Cap brim is a flat plane tilted 8 deg to viewer\'s left; hood is bulky, low and bunched.','Shoulders about 1.4-1.5x the teen\'s width (hoodie included): widest silhouette in the film.']
ch=model_sheet('BUL','BULLY: MODEL SHEET','BUL | S16-S25 | REV2 DRAFT',exprs,poses,palette,notes,'out/bully_main.png')
