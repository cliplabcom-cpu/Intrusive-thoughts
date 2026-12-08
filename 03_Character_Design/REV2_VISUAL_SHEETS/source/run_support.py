from model_sheet import *
def M(**k): return dict(k)
which = sys.argv[1:] or ['WIFE','TCH','BOS','SON','DAU']
for key in which:
    ch0 = CAST[key](); B0 = ch0['body']
    E = lib(skew=0.0)
    if key=='WIFE':
        exprs=[('W-E03 Amused, dry warm smile',E['smile'],0,False),('W-E04 Laughing',E['laugh'],0,False),
         ('W-E02 Eyebrow up, appraising',M(browR=(-0.07,-0.3,.5),browL=(0.0,0.1,0),mouth=dict(curve=0.014,skew=0.02,w=17,shift=3),look=(0.4,0)),0,False),
         ('W-E15 Photo wink',M(eyeL=0.0,closed_curve=0.4,browL=(0.01,0,0),browR=(-0.03,0,.3),mouth=dict(curve=0.022,skew=0.03,open=0.04,teeth=0.025,w=21)),0,False),
         ('W-E08 Warm teasing',E['smug'],40,False),('W-E11 Tired, rubbing eyes',E['sleepy'],0,False),
         ('W-E13 Head tilt, noticing',E['shock'],0,False),('W-E09 Snort-laugh',M(eye=0.0,closed_curve=-0.4,browL=(-0.04,-0.4,.3),browR=(-0.05,-0.4,.3),mouth=dict(curve=0.03,skew=0,open=0.1,teeth=0.035,w=21)),-40,False)]
        poses=[('W-P01 Passing walk','walk',0,None),('W-P02 Arms folded, seated-ready','crossed',0,None),('W-P09 Lean in at laptop','lean_in',40,None),('W-P03 Hands on hips','hands_hips',0,None),('W-P13 Reach: hand on the jar','point',40,None)]
        pal=[('SKIN-2',C['SKIN2']),('WIFE-HAIR',C['WIFEHAIR']),('Plum top',C['PLUM']),('Gold earrings',C['GOLD']),('Charcoal trousers',C['CHARCOAL']),('Dawn robe (S41)',C['ROSE']),('Silver streak (photo only)',C['SILVER']),('INK',C['INKC'])]
        notes=['Silhouette: chin-length bell bob + round gold earrings + slim shoulders; no tuft (not a tuft carrier).','Side parting on the viewer\'s left in every view (a rotated head, not a mirrored one).','Arched medium brows and lash flick so she is clearly NOT drawn like the protagonist.','Silver streak appears only from the family photo (S45) onward; drawn on the head only in the photo bust.','Plum top covers office, home, date and bike scenes (one-asset economy).']
        sheet=('WIFE: MODEL SHEET','WIFE | S29-S33, S39-S41, photos | REV2 DRAFT')
    if key=='TCH':
        exprs=[('TC-E02 Calm, mild stern',E['deadpan'],0,False),('TC-E03 Stern, chalk snapping',M(eye=0.9,lid=0.15,browL=(0.01,0.9,0),browR=(0.0,0.9,0),mouth=dict(curve=-0.01,skew=0,w=14)),0,False),
         ('TC-E04 Icy flat "Corner."',M(eye=0.8,lid=0.4,browL=(0.015,0.5,0),browR=(0.015,0.5,0),mouth=dict(curve=0,skew=0,w=12)),0,False),
         ('TC-E05 Furious scold',M(eye=0.9,browL=(0.03,1.6,0),browR=(0.025,1.6,0),mouth=dict(curve=-0.02,skew=0,open=0.16,teeth=0.04,teeth_lo=0.03,w=22,pow=0.5)),0,False),
         ('TC-E06 Mouth-flap (shout)',M(eye=0.9,browL=(-0.02,0.5,.3),browR=(-0.02,0.5,.3),mouth=dict(curve=0.0,skew=0,open=0.2,teeth=0.045,w=19,pow=0.5)),40,False),
         ('TC-E01 Laughing',E['laugh'],0,False),('TC-E08 Stunned',E['shock'],0,False),('Smug flick',E['smug'],-40,False)]
        poses=[('TC-P01 Standing, hands clasped','clasp',0,None),('TC-P03 Slow turn and point','point',40,None),('TC-P05 Finger-jab scolding','stomp',0,None),('TC-P07 Hands at sides, turning','neutral',90,None),('TC-P04 Stomp-in','walk',40,None)]
        pal=[('SKIN-3',C['SKIN3']),('TEACHER-HAIR',C['TEACHHAIR']),('Moss cardigan',C['MOSS']),('Cream shirt',C['CREAM']),('Charcoal trousers',C['CHARCOAL']),('INK',C['INKC']),('White glints',C['WHITE'])]
        notes=['Silhouette: the tallest, thinnest figure: vertical line, small head, high hair crest, knee-length cardigan, round glasses.','Opposite of the round boss on purpose (same voice actor).','Thin, angular, very mobile brows; large mouth shape for the flap set.','Gender left open by V2; deliberately neutral (decision D10). Same design at age 8 and 16 (D9).','Glasses are a detachable prop: glint S11, fly off S13, land on the ledge S14.']
        sheet=('TEACHER: MODEL SHEET','TCH | S01-S14 | REV2 DRAFT')
    if key=='BOS':
        exprs=[('BO-E01 Stormy anger',E['angry'],0,False),('BO-E02 Shouting mouth wide',M(eye=0.9,browL=(0.02,1.2,0),browR=(0.02,1.2,0),mouth=dict(curve=-0.01,skew=0,open=0.2,teeth=0.045,teeth_lo=0.03,w=22,pow=0.5)),0,False),
         ('BO-E03 Eyes pop, shock',E['shock'],0,False),('BO-E04 Red-faced fury',M(eye=0.8,lid=0.3,browL=(0.025,1.4,0),browR=(0.02,1.4,0),flush=('#E5484D',0.55),mouth=dict(curve=-0.02,skew=0,open=0.1,teeth=0.04,teeth_lo=0.03,w=21)),0,False),
         ('BO-E05 Blanched, stunned',M(eye=1.25,pupil=0.6,flush=('#F4EEDF',0.6),browL=(-0.04,-0.5,.3),browR=(-0.04,-0.5,.3),mouth=dict(curve=0,skew=0,open=0.07,w=12)),0,False),
         ('BO-E06 Quiet "You\'re fired."',E['deadpan'],0,False),('Smug sip',E['smug'],40,False),('Scream',E['scream'],-40,False)]
        poses=[('BO-P01 Storm-in','walk',0,E['angry']),('BO-P02 Report slam','stomp',40,E['angry']),('BO-P03 Finger-jab','point',0,E['angry']),('BO-P04 Shock, hands up','arms_up',0,E['shock']),('BO-P05 Point at the door','point',90,E['deadpan'])]
        pal=[('SKIN-2',C['SKIN2']),('BOSS-HAIR',C['BOSSHAIR']),('Jacket',C['BURG']),('Shirt',C['CREAM']),('Tie yellow',C['TIEY']),('Tie magenta',C['MAGENTA']),('Trousers',C['CHARCOAL']),('Flush-red overlay',('#E5484D','#E5484D'))]
        notes=['Silhouette: the roundest shape in the film: an egg torso on short legs with a flapping tie flag.','Tie is YELLOW with a MAGENTA zigzag; never orange, so it cannot be confused with the protagonist\'s orange tie in S36.','Red / white face states are colour overlays on one head drawing (FLUSH-RED, BLANCH).','Bushy moustache and big furrowing brows carry the anger; beady small eyes.','Mug (S34-S37) is a detachable prop, not yet drawn on this sheet.']
        sheet=('BOSS: MODEL SHEET','BOS | S34-S37 | REV2 DRAFT')
    if key=='SON':
        exprs=[('SO-E01 Proud half-grin',E['smile'],0,False),('Warm laugh',E['laugh'],0,False),('SO-E02 Flourish',E['grin'],40,False),('Surprised',E['shock'],0,False),('Concerned',E['worried'],0,False),('Deadpan',E['deadpan'],0,False),('Smug',E['smug'],-40,False),('Side profile grin',E['grin'],90,False)]
        poses=[('SO-P01 Neutral stance','neutral',0,None),('SO-P02 Walk (cutout cycle)','walk',90,None),('SO-P03 Hand to the door','point',40,None),('Wave hello','wave',0,None),('Arms crossed, proud','crossed',0,None)]
        pal=[('SKIN-2',C['SKIN2']),('HAIR-DK',C['HAIRDK']),('Beard (trimmed)',('#4a362c','#33241d')),('Jacket orange',C['ORANGE']),('Sleeves charcoal',C['CHARCOAL']),('Cream tee',C['CREAM']),('Jeans',C['JEANS']),('INK',C['INKC'])]
        notes=['Shares ONLY the family tuft with the protagonist (compact, viewer\'s left of centre).','Separation from the protagonist: trimmed beard, two-tone orange/charcoal jacket, broader build, faded cut, SYMMETRICAL grin.','Risk: S42 says AGE 72 then a cowlick + orange jacket man appears. Test in the animatic (decision D7).','Open-face helmet is the detachable prop (lift S43, hang S44); not drawn on this sheet.','Beard is a single flat shape, so no per-frame redraw.']
        sheet=('SON (ADULT): MODEL SHEET','SON | S43, S44, photos | REV2 DRAFT')
    if key=='DAU':
        exprs=[('DA-E01 Admiring "wow"',E['shock'],0,False),('DA-E02 Fond glance',E['smile'],40,False),('Warm laugh',E['laugh'],0,False),('Teasing smirk',E['smug'],0,False),('Warm closed smile',E['smile'],0,False),('Concerned',E['worried'],-40,False),('Sleepy',E['sleepy'],0,False),('Profile smile',E['smile'],90,False)]
        poses=[('Neutral','neutral',0,None),('DA-P02 Walk (cutout cycle)','walk',90,None),('DA-P01 Tank tap','point',40,None),('Wave','wave',0,None),('Hands on hips','hands_hips',0,None)]
        pal=[('SKIN-2',C['SKIN2']),('HAIR-DK',C['HAIRDK']),('Sweater plum',C['PLUM']),('Scarf orange',C['ORANGE']),('Jeans',C['JEANS']),('Trainers white',C['WHITE']),('INK',C['INKC'])]
        notes=['Family tuft sits at the hairline (viewer\'s left) and curls forward like a comma.','High ponytail with orange tie + orange scarf tail = a unique silhouette; slim.','Rounder, wider eyes and arched brows like her mother\'s; she does NOT copy the protagonist\'s grin or thick brows.','Scarf is her orange accent (family accent: son, daughter, toddler, baby).','Plum sweater echoes the mother\'s plum without matching exactly.']
        sheet=('DAUGHTER (ADULT): MODEL SHEET','DAU | S43, S44 | REV2 DRAFT')
    model_sheet(key, sheet[0], sheet[1], exprs, poses, pal, notes, f'out/{key.lower()}_main.png', skew=0.0)
    print('done', key)
