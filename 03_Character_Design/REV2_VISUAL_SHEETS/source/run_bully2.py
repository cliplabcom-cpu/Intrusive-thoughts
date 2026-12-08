from model_sheet import *
import itchars2 as c2
W, Hh = 2800, 1560
E = lib(skew=-0.04)
smirk = dict(mouth=dict(curve=0.016,skew=-0.04,w=22,shift=-3), lid=0.4, browL=(0.0,0.2,0), browR=(0.006,-0.2,0), look=(0.4,0))
ch = CAST['BUL']()
tch = CAST['T']()
out = rect(0,0,W,Hh,PAPER,PAPER,0,0) + title_bar(W,'BULLY: CAP-LESS VERSION, CAP PROP, AND STAGING AGAINST THE TEEN','Cap-less head (S19 onward) / detachable cap / S16-S25 side-on staging with the teen at true relative height','BUL + PRO-T | REV2 DRAFT')
# --- A cap-less heads
out += rect(24,108,1700,640)
out += label(44,140,'CAP-LESS HEAD (S19 onward): messy thatch, flattened by the cap, then sticking up after the spin-off (S20)',19,INK,weight='bold')
views=[(0,'FRONT'),(40,'3/4 RIGHT'),(90,'SIDE RIGHT'),(180,'BACK')]
for r,(var,lab) in enumerate([(dict(nocap=True),'FLATTENED (S19)'),(dict(nocap=True,spiky=True),'STICKING UP (S20 MCU)')]):
    for i,(th,vl) in enumerate(views):
        cx = 150+i*210+ (0 if True else 0)
        top = 235+r*265
        ex = dict(smirk); ex.update(var)
        if r==1: ex.update(E['shock']); ex.update(var)
        out += bust(ch,th,cx,top,160,ex=ex,clipbox=(cx-100,top-40,200,240))
        if r==0: out += label(cx,186,vl,14,MUTE,'middle','bold')
    out += label(1010,top+130,lab,16,INK,weight='bold')
    # expressions without cap
exprs=[('B-E05 surprise',E['shock']),('B-E06 stare down',dict(eye=0.55,lid=0.5,look=(0,1),browL=(0.01,0.4,0),browR=(0.01,0.4,0),mouth=dict(curve=0.0,skew=0,w=16))),('B-E08 furious',dict(eye=0.8,lid=0.35,browL=(0.025,1.4,0),browR=(0.02,1.4,0),mouth=dict(curve=-0.02,skew=0,open=0.05,teeth=0.035,teeth_lo=0.03,w=20)))]
for i,(lab,ex) in enumerate(exprs):
    cx=1290+i*140*0+ i*0
for i,(lab,ex) in enumerate(exprs):
    ex=dict(ex); ex.update(nocap=True,spiky=True)
    cx = 1290 + (i%2)*215
    top = 190 + (i//2)*270
    out += bust(ch,0,cx,top,150,ex=ex,clipbox=(cx-100,top-40,200,230))
    out += label(cx,top+215,lab,14,INK,'middle','bold')
out += label(1180,160,'Cap-less expressions',15,INK,weight='bold')
# --- B cap prop
out += rect(1744,108,W-1744-24,640)
out += label(1764,140,'DETACHABLE CAP PROP (spins off S19, on the floor S21-S24, picked up S25)',19,INK,weight='bold')
for i,(th,lab) in enumerate([(0,'FRONT'),(40,'3/4'),(90,'SIDE'),(180,'BACK')]):
    cx=1840+i*235; cy=330
    h = Head(260, c2.HS_BULLY, th, cx, cy, lw=7)
    crown, brim = c2.cap_parts(h, {})
    grp = (crown+brim) if h.cT>=-0.3 else (brim+crown)
    out += f'<g transform="rotate(-8 {cx} {cy+60})">{grp}</g>'
    out += label(cx,cy+190,lab,14,MUTE,'middle','bold')
# floor lying cap + tumbling frames
for i,rot in enumerate([-25,40,110,200]):
    cx=1840+i*235; cy=640
    h = Head(115, c2.HS_BULLY, 40, cx, cy-30, lw=4)
    crown, brim = c2.cap_parts(h, {})
    out += f'<g transform="rotate({rot} {cx} {cy})">{crown+brim}</g>'
out += label(1764,560,'Spin frames (S19-S20):',15,INK,weight='bold')
out += label(1764,735,'Brim = flat INK-dark plane; crown panels + button = off-white. Strap/hole detail for the back view is NOT drawn yet.',13,MUTE)
# --- C staging
out += rect(24,770,W-48,740)
out += label(44,802,'S16-S25 STAGING: teen screen-LEFT facing right, bully screen-RIGHT facing left. True relative height (teen 88.8 / bully 103.6). Coloured and black-silhouette passes.',19,INK,weight='bold')
S=5.6
for blk,(x0,sil) in enumerate([(300,False),(1300,True)]):
    GY=1440
    tp=PZ.make(tch['body'],'neutral'); bp=PZ.make(ch['body'],'neutral')
    hu,hd=UNITS['T']; Ht=hu/hd*S
    hu,hd=UNITS['BUL']; Hb=hu/hd*S
    out += figure(tch,90,x0,GY,Ht,pose=tp,ex=E['smile'],sil=sil)
    out += figure(ch,-90,x0+380,GY,Hb,pose=bp,ex=smirk,sil=sil)
    out += label(x0,GY+32,'TEEN',17,MUTE,'middle','bold'); out += label(x0+380,GY+32,'BULLY',17,MUTE,'middle','bold')
out += hline(1440-103.6*S,40,W-40,'#B9B3A0'); out += label(2760,1440-103.6*S-5,'bully 103.6',12,'#8A8570','end')
out += hline(1440-88.8*S,40,W-40,'#B9B3A0'); out += label(2760,1440-88.8*S-5,'teen 88.8',12,'#8A8570','end')
out += hline(1440,40,W-40,INK,'',1.5)
notes=['Bully shoulders/hoodie are visibly wider than the teen; hood shape differs (bully: bulky, low, bunched / teen: small, tidy).',
 'Colour separates them (violet-grey vs orange); the cap brim is a flat plane, the teen\'s tuft is a spike.',
 'Both wear hoodies in the same frame for ~10 shots: the pass above is a black-shape test. Phone-size version is on the QC sheet.',
 'Cap-less: the thatch is the same BULLY-HAIR; no new colours.']
import textwrap
yy=900
for t in notes:
    for j,ln in enumerate(textwrap.wrap(t,92)):
        out += label(1850 if j==0 else 1862,yy,('- ' if j==0 else '')+ln,13.5,'#2A2A33'); yy+=20
    yy+=14
svg=svg_doc(W,Hh,out,PAPER)
render_png(svg,'out/bully_capless_staging.png',W,Hh,1)
