from sheetlib import *
import poses as PZ
which = sys.argv[1:] or ['1','2','3']
AGES = ['C','T','A','G']
AGE_LAB = {'C':'AGE 8 (S01-S09)','T':'AGE 16 (S10-S28)','A':'AGE 25-27 (S29-S41)','G':'AGE 72 (S46-S60)'}
E = lib(skew=0.03)
GRIN = dict(E['grin']); GRIN['mouth'] = dict(curve=0.022, skew=0.035, open=0.07, teeth=0.045, w=24)
chs = {k: CAST[k]() for k in AGES}
for k in AGES: chs[k]['gap'] = (k=='C')
W = 2800

def hdr(title, sub, code):
    return rect(0,0,W,3000,PAPER,PAPER,0,0) + title_bar(W, title, sub, code)

# ------------------------------------------------------------------ SHEET 1: bodies
if '1' in which:
    Hh = 1840
    out = rect(0,0,W,Hh,PAPER,PAPER,0,0) + title_bar(W, 'PROTAGONIST: FOUR-AGE COMPARISON (FULL BODY + SILHOUETTES)', 'Same person at 8 / 16 / 25-27 / 72. Common scale: adult = 100 units. Same lopsided grin in every cell.', 'PRO-C / PRO-T / PRO-A / PRO-G | REV2 DRAFT')
    S = 6.6
    groups = [(0,'FRONT'),(40,'THREE-QUARTER (RIGHT-FACING)'),(90,'SIDE (RIGHT-FACING)')]
    def row(gy, sil, ytitle):
        o = rect(24, ytitle, W-48, 800)
        for gi,(th,gl) in enumerate(groups):
            gx = 120 + gi*(4*215+40)
            o += label(gx-80, ytitle+34, gl + ('  [BLACK SILHOUETTE]' if sil else ''), 20, INK, weight='bold')
            for ai,k in enumerate(AGES):
                hu,hd = UNITS[k]; Hpx = hu/hd*S
                ch = chs[k]
                pose = PZ.make(ch['body'],'neutral')
                o += figure(ch, th, gx+ai*215, gy, Hpx, pose=pose, ex=GRIN, gap=ch['gap'], sil=sil)
                o += label(gx+ai*215, gy+30, {'C':'8','T':'16','A':'25-27','G':'72'}[k], 18, MUTE,'middle','bold')
        for hu,nm in [(72,'72 child'),(88.8,'88.8 teen'),(92.9,'92.9 grandfather'),(100,'100 adult')]:
            o += hline(gy-hu*S, 30, W-30, '#B9B3A0')
            o += label(W-34, gy-hu*S-4, nm, 12, '#8A8570','end')
        o += hline(gy, 30, W-30, INK, '', 1.5)
        return o
    out += row(870, False, 100)
    out += row(1700, True, 920) if False else ''
    out += row(1700, True, 930) if False else ''
    out += row(1730, True, 930) if False else ''
    out += row(1760, True, 930) if False else ''
    out += row(1740, True, 930) if False else ''
    out += row(1730, True, 930)
    out += label(44, Hh-22, 'Neutral poses keep each age\'s natural posture (child upright, teen slouched with hands in the hoodie pocket, adult upright, grandfather stooped). Posture is an age change, not an identity change.', 14, INK)
    svg = svg_doc(W, Hh, out, PAPER)
    render_png(svg, 'out/prot1_bodies.png', W, Hh, 1)

# ------------------------------------------------------------------ SHEET 2: heads / identity
if '2' in which:
    import textwrap
    Hh = 1780
    out = rect(0,0,W,Hh,PAPER,PAPER,0,0) + title_bar(W, 'PROTAGONIST: FACE IDENTITY ACROSS FOUR AGES', 'Heads scaled to the SAME head height and aligned on the eye line. Numbered markers = the seven identity features.', 'PRO-C / PRO-T / PRO-A / PRO-G | REV2 DRAFT')
    hs = 148
    eye_y = 300
    views = [(0,'FRONT'),(40,'3/4 RIGHT-FACING'),(90,'SIDE RIGHT-FACING'),(-40,'3/4 LEFT-FACING')]
    out += rect(24,100,W-48,400)
    for vi,(th,vl) in enumerate(views):
        gx0 = 50 + vi*680
        out += label(gx0, 134, vl, 19, INK, weight='bold')
        for ai,k in enumerate(AGES):
            ch = chs[k]; spec = ch['head']
            cx = gx0 + 80 + ai*165
            top = eye_y - spec['eye']['y']*hs
            h = Head(hs, spec, th, cx, top, lw=max(1.6, hs*0.03))
            out += draw_head(h, spec, GRIN, gap=ch['gap'])
            out += label(cx, 490, {'C':'8','T':'16','A':'25-27','G':'72'}[k], 15, MUTE, 'middle', 'bold')
    out += hline(eye_y, 30, W-30, '#E0803A', '5 4', 1.5)
    out += label(34, eye_y-6, 'eye line', 13, '#C0601A', weight='bold')
    out += rect(24, 520, W-48, 600)
    out += label(44, 552, 'IDENTITY FEATURE CHECK (front view). 1 cowlick left of centre | 2 right brow higher | 3 grin right side higher | 4 small upturned nose | 5 large ear handles | T tooth gap (age 8). 6 orange + 7 silhouette: see body sheet.', 15, INK, weight='bold')
    HB = 330
    for ai,k in enumerate(AGES):
        ch = chs[k]; spec = ch['head']
        cx = 360 + ai*690; top = 640
        h = Head(HB, spec, 0, cx, top, lw=max(1.6,HB*0.03))
        out += draw_head(h, spec, GRIN, gap=ch['gap'])
        def mk(n, mx, my, px, py):
            return (f'<line x1="{f(mx)}" y1="{f(my)}" x2="{f(px)}" y2="{f(py)}" stroke="#E0803A" stroke-width="2.5"/>'
                    f'<circle cx="{f(px)}" cy="{f(py)}" r="4.5" fill="#E0803A"/>'
                    f'<circle cx="{f(mx)}" cy="{f(my)}" r="15" fill="#FFF3E0" stroke="{INK}" stroke-width="2"/>' + label(mx, my+6, n, 17, INK, 'middle', 'bold'))
        tx,ty,_ = h.pt(-0.13, -0.09, 0.02)
        out += mk('1', cx-0.55*HB, top-0.02*HB, tx, ty)
        bx,by,_,_ = h.P(30, spec['brow']['y']+spec['brow'].get('rest_dy',0))
        out += mk('2', cx+0.62*HB, top+0.2*HB, bx, by)
        mx,my,_,_ = h.P(22, spec['mouth']['y']-0.035)
        out += mk('3', cx+0.62*HB, top+0.78*HB, mx, my)
        nx,ny,_ = h.pt(0, spec['nose']['y'], 0.4)
        out += mk('4', cx-0.62*HB, top+0.62*HB, nx, ny)
        ex_,ey_,_ = h.pt(h.ab(spec['ear']['y'])[0]+spec['ear']['out']*0.8, spec['ear']['y'], 0)
        out += mk('5', cx+0.62*HB, top+0.44*HB, ex_, ey_)
        if ch['gap']:
            gx,gy,_,_ = h.P(0.5*24, spec['mouth']['y']+0.02)
            out += mk('T', cx-0.62*HB, top+0.86*HB, gx, gy)
        out += label(cx, 1090, {'C':'AGE 8','T':'AGE 16','A':'AGE 25-27','G':'AGE 72'}[k], 19, INK, 'middle','bold')
    out += rect(24, 1140, 1400, 610)
    out += label(44, 1172, 'IDENTITY PASS: eyes + brows only (everything else covered)', 17, INK, weight='bold')
    HB2 = 300
    for ai,k in enumerate(AGES):
        ch = chs[k]; spec = ch['head']
        cx = 200 + ai*330
        eyc = 1290
        top = eyc - spec['eye']['y']*HB2
        h = Head(HB2, spec, 0, cx, top, lw=max(1.6,HB2*0.03))
        sv = draw_head(h, spec, E['neutral'], gap=False)
        bx0, by0 = cx-150, eyc-95
        out += clipped(poly_d([(bx0,by0),(bx0+300,by0),(bx0+300,by0+130),(bx0,by0+130)]), sv)
        out += f'<rect x="{bx0}" y="{by0}" width="300" height="130" fill="none" stroke="{INK}" stroke-width="2"/>'
        out += label(cx, by0+158, {'C':'8','T':'16','A':'25-27','G':'72'}[k], 16, MUTE,'middle','bold')
    for i,t in enumerate(['Check: the viewer\'s-right brow sits higher in all four. Brows get thicker at 16, then grey (SILVER shade) and bushy at 72;',
                          'the pair still does the acting. NOT run on real viewers: this is my own read of the draft art and needs a human identity pass.']):
        out += label(44, 1480+i*24, t, 14, '#B03A10' if i else INK, weight='bold' if i else 'normal')
    out += rect(1444, 1140, W-1444-24, 610, '#FFFDF5', GRID, 1.5)
    out += label(1464, 1172, 'WHAT CHANGES WITH AGE vs WHAT MUST NOT (explained)', 17, INK, weight='bold')
    rows = ['Cowlick: same position (viewer\'s left of centre). Longer + spikier at 16 with a second spike, gelled then breaking free at 25, silver wisp at 72.',
            'Brows: same asymmetry (viewer\'s right higher). Thickest at 16; grey SILVER-shade and bushy at 72 so they read against silver hair.',
            'Grin: right side higher at every age. The child\'s upper-front gap sits on the HIGH (right) side of the mouth.',
            'Nose: small, upturned; slightly longer from 25 (face growth); same tip angle.',
            'Ears: large handles in every view; the head grows into them.',
            'Orange accent: tee (8), hoodie (16), tie (25-27), cardigan (72).  Silhouette: tuft + ears + posture.',
            'Age-only changes (not identity): head shape and jaw, stubble (25), laugh lines + crow\'s feet + silver hair (72).',
            'NO identity feature was changed. Skin tone and hair colour are still provisional placeholders (Bible 4.2).']
    yy = 1206
    for t in rows:
        for ln in textwrap.wrap(t, 82):
            out += label(1464, yy, ln, 13.5, '#2A2A33'); yy += 20
        yy += 12
    svg = svg_doc(W, Hh, out, PAPER)
    render_png(svg, 'out/prot2_faces.png', W, Hh, 1)

# ------------------------------------------------------------------ SHEET 3: expressions + tooth gap
if '3' in which:
    Hh = 2000
    out = rect(0,0,W,Hh,PAPER,PAPER,0,0) + title_bar(W, 'PROTAGONIST: EXPRESSION COMPARISON + TOOTH-GAP TIMELINE', 'Same expression set at four ages (front view). Gap is shown ONLY at age 8 (S01-S09) and again at 72 (S59-S60).', 'PRO-C / PRO-T / PRO-A / PRO-G | REV2 DRAFT')
    names = [('neutral','Neutral'),('grin','Lopsided grin'),('laugh','Laugh'),('angry','Angry'),('shock','Shock'),('worried','Nervous'),('smug','Smug'),('scream','Scream')]
    HE = 170
    out += rect(24,100,W-48,1330)
    cw = (W-300)/8
    for ci,(n,lab) in enumerate(names):
        out += label(250+cw*(ci+0.5), 134, lab, 18, INK, 'middle', 'bold')
    for ai,k in enumerate(AGES):
        ch = chs[k]
        y0 = 160 + ai*318
        out += label(44, y0+120, AGE_LAB[k], 17, INK, weight='bold')
        for ci,(n,lab) in enumerate(names):
            cx = 250+cw*(ci+0.5)
            ex = E[n] if n!='grin' else GRIN
            gp = ch['gap'] and n in ('grin','laugh','scream','smug','shock','worried')
            out += bust(ch, 0, cx, y0+30, 190 if False else HE*1.25*(1 if k!='C' else 1)*0.8*1.0/0.8*0.8, ex=ex, gap=gp, clipbox=(cx-cw/2+4, y0-8, cw-8, 300))
    # tooth gap strip
    out += rect(24, 1450, W-48, 520)
    out += label(44, 1482, 'TOOTH-GAP CONTINUITY (upper-front tooth, on the viewer\'s-right of the mouth centre, on the HIGH side of the grin). Same lopsided grin, same crop, same scale.', 17, INK, weight='bold')
    items = [('C',True,'AGE 8 (S01-S09)\nGAP: clearest in S04'),('T',False,'AGE 16 (S10-S28)\nfull teeth'),('A',False,'AGE 25-27 (S29-S41)\nfull teeth'),('G',False,'AGE 72 (S46-S58)\nfull teeth'),('G',True,'AGE 72 after S59 (S59-S60)\nGAP RETURNS')]
    HM = 720
    GRINB = dict(GRIN); GRINB['mouth'] = dict(curve=0.022, skew=0.035, open=0.1, teeth=0.075, w=24)
    for i,(k,gp,lab) in enumerate(items):
        ch = chs[k]; spec = ch['head']
        cx = 280 + i*560
        top = 1508 + 120 - spec['mouth']['y']*HM
        h = Head(HM, spec, 0, cx, top, lw=max(1.6,HM*0.03))
        sv = draw_head(h, spec, GRINB, gap=gp)
        bx0,by0 = cx-230, 1508
        out += clipped(poly_d([(bx0,by0),(bx0+460,by0),(bx0+460,by0+290),(bx0,by0+290)]), sv)
        out += f'<rect x="{bx0}" y="{by0}" width="460" height="290" fill="none" stroke="{INK}" stroke-width="2"/>'
        for j,ln in enumerate(lab.split('\n')):
            out += label(cx, by0+322+j*24, ln, 17, '#B03A10' if (gp and j==1) else INK, 'middle', 'bold')
    out += label(44, 1950, 'Rule carried from the V2 guide: gap S01-S09, absent S10-S58, present S59-S60. Teen swollen lip in S27-S28 must NOT read as the gap (full upper row of teeth is shown on the teen sheet).', 14, '#2A2A33')
    svg = svg_doc(W, Hh, out, PAPER)
    render_png(svg, 'out/prot3_expressions.png', W, Hh, 1)
print('ok')
