from model_sheet import *
W = 2800
KEYS = ['C','T','A','G','BUL','WIFE','TCH','BOS','SON','DAU']
NAMES = dict(C='PROTAGONIST 8',T='PROTAGONIST 16',A='PROTAGONIST 40',G='PROTAGONIST 72',BUL='BULLY',WIFE='WIFE',TCH='TEACHER',BOS='BOSS',SON='SON',DAU='DAUGHTER')
def fig_at(key, th, cx, gy, k, sil=False, ex=None, gap=False, pose=None):
    ch = CAST[key](); hh, heads = UNITS[key]
    pz = pose if pose is not None else dict(ch['body'].get('neutral_pose', {}))
    return figure(ch, th, cx, gy, k*hh/heads, pose=pz, ex=ex, sil=sil, gap=gap)
E0 = lib(skew=0.03); EB = lib(skew=-0.04)
# ---------------- 1. CAST LINEUP
Hh = 1380
out = rect(0,0,W,Hh,PAPER,PAPER,0,0)+title_bar(W,'FULL CAST LINEUP: TRUE RELATIVE HEIGHTS','All ten designs at one scale (adult protagonist = 100), colour then black silhouette, plus palette use','CAST | REV2 DRAFT')
out += rect(24,108,W-48,620)
out += label(44,138,'COLOUR LINEUP (front view, neutral). Height units: C 72 / T 88.8 / A 100 / G 92.9 / BUL 103.6 / WIFE 93.8 / TCH 105 / BOS 90 / SON 101.5 / DAU 93.8',17,INK,weight='bold')
gy=690; k=4.7
for i,key in enumerate(KEYS):
    cx=150+i*272
    ex = (EB if key=='BUL' else E0)['smile']
    out += fig_at(key,0,cx,gy,k,ex=ex,gap=(key in('C','T')))
    out += label(cx,gy+24,NAMES[key],14,MUTE,'middle','bold')
for hh,t in ((100,'100'),(105,'105')): out += hline(gy-k*hh,30,W-40); out += label(36,gy-k*hh-5,t,12,'#8A8570')
out += rect(24,744,W-48,430)
out += label(44,774,'SILHOUETTE LINEUP: can each character be named from the black shape alone?',17,INK,weight='bold')
gy2=1140; k2=3.1
for i,key in enumerate(KEYS):
    cx=150+i*272
    out += fig_at(key,0,cx,gy2,k2,sil=True)
    out += label(cx,gy2+22,NAMES[key],13,MUTE,'middle','bold')
out += rect(24,1190,W-48,170)
out += label(44,1220,'PALETTE USE (Bible section 4 pairs; skin and hair provisional). Orange belongs to the protagonist; violet-grey to the bully; cyan only in thought bursts.',17,INK,weight='bold')
pal = [('Protagonist',['ORANGE','SKIN2','HAIRDK','JEANS']),('Bully',['HOODIEV','CAP','BTROU','BULLYHAIR']),('Wife',['PLUM','GOLD','WIFEHAIR','CHARCOAL']),('Teacher',['MOSS','CREAM','TEACHHAIR','SKIN3']),('Boss',['BURG','TIEY','BOSSHAIR','WHITE']),('Son',['NAVY','SLATE','SKIN1','HAIRDK']),('Daughter',['ROSE','GOLD','HAIRDK','SKIN2'])]
for i,(n,ks) in enumerate(pal):
    x=50+i*388
    out += label(x,1252,n,15,INK,weight='bold')
    for j,kk in enumerate(ks):
        out += swatch(x+(j%2)*190, 1264+(j//2)*60, kk, (C[kk][0],C[kk][0]), size=34)
svg=svg_doc(W,Hh,out,PAPER); render_png(svg,'out/cast_lineup.png',W,Hh,1)
STATE['defs'].clear()
# ---------------- 2. QC COMPARISONS + PHONE-SIZE
Hh=1880
out = rect(0,0,W,Hh,PAPER,PAPER,0,0)+title_bar(W,'QC SHEET: SIDE-BY-SIDE CHECKS','Bully vs teen protagonist / son vs adult protagonist / phone-size expression test','QC | REV2 DRAFT')
# A bully vs teen
out += rect(24,108,W-48,560)
out += label(44,138,'A. BULLY vs PROTAGONIST (16), same scale. Same-frame readability: colour, mass, hat, posture.',18,INK,weight='bold')
gy=640;k=4.3
for i,(th,lab) in enumerate([(0,'FRONT'),(40,'3/4'),(90,'SIDE')]):
    bx=210+i*330; px=bx+150
    out += fig_at('BUL',th,bx,gy,k,ex=EB['smile'],pose=PZ.make(CAST['BUL']()['body'],'swagger'))
    out += fig_at('T',th,px,gy,k,ex=E0['worried'] if i==0 else E0['neutral'])
    out += label((bx+px)/2,gy+22,lab,14,MUTE,'middle','bold')
for i,th in enumerate([0,90]):
    bx=1330+i*330; px=bx+150
    out += fig_at('BUL',th,bx,gy,k,sil=True,pose=PZ.make(CAST['BUL']()['body'],'swagger'))
    out += fig_at('T',th,px,gy,k,sil=True)
    out += label((bx+px)/2,gy+22,'SILHOUETTE '+('FRONT' if th==0 else 'SIDE'),14,MUTE,'middle','bold')
# smaller: both at ~phone scale
out += label(2060,170,'Phone scale (figure ~150 px tall)',14,INK,weight='bold')
for i,(key,ex) in enumerate((('BUL',EB['smile']),('T',E0['worried']))):
    out += fig_at(key,0,2150+i*130,640,150/100*1.0,ex=ex)
out += label(2150,664,'BUL',12,MUTE,'middle','bold'); out += label(2280,664,'PRO-T',12,MUTE,'middle','bold')
# B son vs adult
out += rect(24,684,W-48,600)
out += label(44,714,'B. SON vs PROTAGONIST (40): shared family traits should read; the son has the beard, two-tone jacket and taller build (decision D7 pending).',18,INK,weight='bold')
gy=1230;k=4.4
for i,(th,lab) in enumerate([(0,'FRONT'),(40,'3/4'),(90,'SIDE')]):
    sx=210+i*330; ax=sx+150
    out += fig_at('SON',th,sx,gy,k,ex=E0['smile'])
    out += fig_at('A',th,ax,gy,k,ex=E0['smile'])
    out += label((sx+ax)/2,gy+22,lab,14,MUTE,'middle','bold')
# face closeups: son vs adult vs teen
for i,(key,ex,lab) in enumerate((('A',E0['grin'],'PRO-A'),('SON',E0['grin'],'SON'),('A',E0['deadpan'],'PRO-A deadpan'),('SON',E0['deadpan'],'SON deadpan'))):
    cx=1400+i*300
    out += bust(CAST[key](),0,cx,770,210,ex=ex,clipbox=(cx-130,730,260,360))
    out += label(cx,1110,lab,14,INK,'middle','bold')
out += label(1400,1150,'Check list: tuft viewer-left; brow right higher; grin right higher; ears; nose.  Son: beard hides the grin line.',13,MUTE)
out += label(1400,1172,'Honest read: son resembles the father mostly through the tuft, brows and ears; the beard changes the lower face a lot.',13,MUTE)
# C phone-size
out += rect(24,1300,W-48,550)
out += label(44,1330,'C. PHONE-SIZE EXPRESSION TEST. Actual pixels: heads ~64 px, ~44 px and ~30 px tall (a 1080p portrait frame shows a lead head near 120-200 px, an extra at 40-60 px).',18,INK,weight='bold')
exp_keys=['neutral','smile','grin','laugh','angry','shock','worried','smug','scream','sad','deadpan','blank','sleepy','strain']
for r,(key,E_,lab) in enumerate((('A',E0,'PROTAGONIST 40'),('BUL',EB,'BULLY'),('WIFE',E0,'WIFE'))):
    y0=1370+r*180
    out += label(44,y0+34,lab,14,INK,weight='bold')
    for i,ek in enumerate(exp_keys):
        cx=225+i*175
        ch=CAST[key]()
        for sz,dx in ((64,0),(44,70),(30,115)):
            Hp=sz/ch.get('hs',1.0)
            out += bust(ch,0,cx+dx,y0+ (64-sz)//2*0 + (0 if sz==64 else (64-sz)),Hp,ex=E_[ek],clipbox=(cx+dx-sz*0.8,y0-6+(0 if sz==64 else 64-sz),sz*1.6,sz*1.25+6))
        if r==0: out += label(cx+50,1366,ek,12,MUTE,'middle')
svg=svg_doc(W,Hh,out,PAPER); render_png(svg,'out/qc_compare.png',W,Hh,1)
print('ok')
