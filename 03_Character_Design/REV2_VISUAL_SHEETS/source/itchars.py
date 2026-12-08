"""Character definitions: head specs, hair, bodies, decos. All values provisional draft art."""
import sys
from itcore import *
from ithead import Head
from itdraw import *
from itfig import figure

def wrap(l):
    l = (l + 180) % 360 - 180
    return abs(l)

def mk_hl(front, temple, side, behind, nape, wide=None):
    xs = [0, 40, 70, 92, 115, 180]; ys = [front, front + 0.02, temple, side, behind, nape]
    return lambda lam: float(np.interp(wrap(lam), xs, ys))

def head_rows(a=0.43, df=0.39, db=0.43, jaw=0.40/0.43, chin=1.0):
    R = [(0, 0, 0, 0), (0.015, .46, .46, .42), (0.05, .77, .75, .72), (0.12, .93, .9, .91), (0.25, 1, 1, 1),
         (0.45, 1.02, 1.04, .96), (0.6, 1.0, 1.04, .88), (0.75, jaw, 1.0, .72),
         (0.87, jaw * .82 * chin, .9, .56), (0.94, jaw * .6 * chin, .72, .4), (0.985, jaw * .33 * chin, .46, .21), (1.0, .03, .12, .05)]
    return [(y, a * ra, df * rf, db * rb) for (y, ra, rf, rb) in R]

def body_std(heads, sx, skin, torso_col, arm_col, leg_col, shoe, **kw):
    neck_y = heads - 1.1
    sy = heads - 1.36
    hip_y = heads * 0.457
    legtot = hip_y - 0.12 - 0.14
    B = dict(heads=heads, hip_y=hip_y, neck_y=neck_y, neck=dict(r=0.2, len=0.1), sy=sy, sx=sx, skin=skin,
             torso_col=torso_col, hand=dict(size=0.3),
             arm=dict(up=heads * 0.186, lo=heads * 0.178, r0=.24, r1=.2, r2=.17, col=arm_col, rest_out=0.08, rest_z=0.12),
             leg=dict(up=legtot * 0.48, lo=legtot * 0.52, r0=.3, r1=.25, r2=.21, col=leg_col, hipx=.36),
             shoe=shoe)
    B.update(kw)
    return B

def torso_rows(heads, sw, hem_w, waist_w=None, d=0.34, hem_y=None, chest=0.0):
    ny = heads - 1.07; sy = heads - 1.34
    hy = hem_y if hem_y is not None else heads * 0.457
    ww = waist_w or sw * 0.84
    y1 = sy - (sy - hy) * 0.25; y2 = sy - (sy - hy) * 0.55; y3 = sy - (sy - hy) * 0.8
    return [(ny, .23, .18, .16), (heads - 1.18, sw * .6, d * .8, d * .7), (sy, sw, d + .02, d - .03),
            (y1, sw * .97, d + .04, d - .02), (y2, ww + chest, d + .02, d - .04),
            (y3, ww * .97, d, d - .05), (hy, hem_w, d + .01, d - .04)]

# ----------------------------------------------------------------- helpers for decos
def P3(s, X, Y, Z, upper=True):
    if upper:
        X, Y, Z = s.up(X, Y, Z)
    return s.scr(X, Y, Z)

def poly3(s, pts, col, sw=None, sh=None, k=0.6, smooth=True, upper=True):
    q = [P3(s, *p, upper=upper)[:2] for p in pts]
    d = spline_d(q, closed=True, k=k) if smooth else poly_d(q)
    return shape(d, col, sw=sw or s.lw * 0.9, sh=sh if sh is not None else s.H * 0.03)

def line3(s, pts, w=0.5, col=INK, upper=True):
    q = [P3(s, *p, upper=upper)[:2] for p in pts]
    return line(q, s.lw * w, col)

def front_vis(s, lim=0.15):
    return s.cT > lim

# ----------------------------------------------------------------- PROTAGONIST: CHILD (8)
def hair_child(h, ex):
    col = C['HAIRDK']
    s = hair_shell(h, col, 0.02, mk_hl(0.17, 0.30, 0.42, 0.47, 0.56), extra_top=0.03)
    s += strands(h, '#55392c', [-35, -12, 12, 35], 0.12, 0.01, sway=0.4)
    s += tuft(h, col, (-0.12, 0.03, 0.02), [(0, 0, 0), (0, -0.035, 0), (-0.008, -0.07, 0), (-0.03, -0.098, 0), (-0.066, -0.108, 0), (-0.098, -0.09, 0)], 0, 0,
              wprof=[0.075, 0.1, 0.105, 0.09, 0.06, 0.012])
    return s

HS_CHILD = dict(rows=head_rows(0.52, 0.46, 0.5, 0.92, 1.12), n=2.4,
    eye=dict(le=30, y=0.53, w=0.088, h=0.098, pupil=0.065, lid=0.0),
    brow=dict(y=0.395, inner=9, outer=42, th=0.085, len_y=0.03, rest_dy=-0.03, arch=0.02),
    nose=dict(yb=0.54, y=0.66, len=0.06, w=0.05), mouth=dict(y=0.78, w=24),
    ear=dict(y=0.53, h=0.24, out=0.09, w=0.1))

def child_tee(s):
    if not front_vis(s, 0.25):
        return ''
    return poly3(s, [(-0.16, 2.9, .30), (0.16, 2.9, .30), (0.2, 2.2, .31), (0.2, 1.65, .31), (-0.2, 1.65, .31), (-0.2, 2.2, .31)], C['ORANGE'], smooth=True, k=0.4)

def build_child():
    B = body_std(4.0, 0.62, C['SKIN2'], C['CREAM'], C['CREAM'], C['NAVY'],
                 dict(len=.62, w=.3, h=.22, col=C['INKC'], sole='#FFFFFF'))
    B['torso'] = torso_rows(4.0, 0.64, 0.75, 0.62, d=0.32)
    B['arm'].update(up=0.55, lo=0.5, r0=.2, r1=.17, r2=.15, rest_out=0.04)
    B['hand'] = dict(size=0.22)
    B['sh_drop'] = 0.08
    B['leg'].update(r0=.26, r1=.22, r2=.2, hipx=.27, up=0.78, lo=0.76)
    B['neck'] = dict(r=0.22, len=0.06)
    B['torso_extra'] = child_tee
    return dict(body=B, head=dict(skin=C['SKIN2'], brow_col=C['HAIRDK'][0], hair_fn=hair_child, **HS_CHILD), code='PRO-C')

# ----------------------------------------------------------------- PROTAGONIST: TEEN (16)
def hair_teen(h, ex):
    col = C['HAIRDK']
    s = hair_shell(h, col, 0.022, mk_hl(0.14, 0.26, 0.40, 0.5, 0.55), extra_top=0.05)
    s += strands(h, '#55392c', [-38, -18, 2, 22, 42], 0.1, 0.0, sway=0.5)
    s += tuft(h, col, (-0.12, 0.035, 0.0), [(0, 0, 0), (0.0, -0.06, 0), (-0.012, -0.12, 0), (-0.04, -0.17, 0), (-0.09, -0.19, 0), (-0.14, -0.165, 0), (-0.168, -0.12, 0)], 0, 0,
              wprof=[0.075, 0.1, 0.11, 0.095, 0.07, 0.04, 0.01])
    s += tuft(h, col, (-0.04, 0.03, 0.0), [(0, 0, 0), (0.0, -0.05, 0), (-0.012, -0.1, 0), (-0.03, -0.13, 0)], 0, 0, wprof=[0.05, 0.065, 0.05, 0.01])
    return s

HS_TEEN = dict(rows=head_rows(0.45, 0.41, 0.44, 0.78, 0.88), n=2.7,
    eye=dict(le=29, y=0.49, w=0.07, h=0.062, pupil=0.043, lid=0.28),
    brow=dict(y=0.37, inner=8, outer=50, th=0.092, len_y=0.04, rest_dy=-0.03, arch=0.025),
    nose=dict(yb=0.47, y=0.63, len=0.08, w=0.05), mouth=dict(y=0.77, w=24),
    ear=dict(y=0.5, h=0.23, out=0.075, w=0.09))

def teen_back(s):
    out = []
    pts = []
    for x in (-0.5, 0.5):
        for (y, z) in ((3.0, -0.34), (5.2, -0.36), (5.4, -0.7), (3.3, -0.74)):
            pts.append(P3(s, x, y, z)[:2])
    d = spline_d(hull(pts), closed=True, k=0.5)
    out.append((-0.6, shape(d, C['CHARCOAL'], sw=s.lw * 1.1, sh=s.H * 0.05)))
    return out

def teen_front(s):
    out = ''
    # hood bunch around the neck
    rows = [(4.94, .38, .3, .34), (4.8, .46, .36, .4), (4.64, .44, .34, .38)]
    out += shape(s.torso_d(rows, 2.2), C['ORANGE'], sw=s.lw * 1.05, sh=s.H * 0.04)
    if front_vis(s, 0.3):
        out += poly3(s, [(-.52, 3.2, .38), (.52, 3.2, .38), (.4, 2.55, .39), (-.4, 2.55, .39)], C['ORANGE'], k=0.3)   # kangaroo pocket
        out += line3(s, [(-.15, 4.7, .4), (-.17, 4.2, .42)], 1.3, INK) + line3(s, [(.15, 4.7, .4), (.17, 4.25, .42)], 1.3, INK)
    return [(0.001, out)]

def teen_straps(s):
    if not front_vis(s, 0.2):
        return []
    out = ''
    for sd in (-1, 1):
        out += poly3(s, [(sd * .48, 4.9, .3), (sd * .62, 4.9, .3), (sd * .8, 3.9, .26), (sd * .68, 3.9, .26)], C['CHARCOAL'], sw=s.lw * .8, k=0.3)
    return [(0.002, out)]

def build_teen():
    B = body_std(6.0, 0.82, C['SKIN2'], C['ORANGE'], C['ORANGE'], C['JEANS'],
                 dict(len=.8, w=.36, h=.26, col=C['WHITE'], sole=INK))
    B['torso'] = torso_rows(6.0, 0.8, 0.82, 0.74, d=0.33)
    B['leg'].update(r0=.28, r1=.23, r2=.2, hipx=.34)
    B['deco_back'] = teen_back
    B['deco_front'] = lambda s: teen_front(s) + teen_straps(s)
    B['head_dz'] = 0.16
    B['neutral_pose'] = dict(lean=9, handL=(-0.35, -1.55, 0.4), handR=(-0.35, -1.55, 0.4), hip_dz=0.0)
    return dict(body=B, head=dict(skin=C['SKIN2'], brow_col=C['HAIRDK'][0], hair_fn=hair_teen, **HS_TEEN), code='PRO-T')

# ----------------------------------------------------------------- PROTAGONIST: ADULT
def hair_adult(h, ex):
    col = C['HAIRDK']
    s = hair_shell(h, col, 0.022, mk_hl(0.16, 0.27, 0.40, 0.5, 0.52), extra_top=0.04)
    s += strands(h, '#55392c', [-30, -10, 10, 30, 50], 0.12, 0.01, sway=0.4)
    s += tuft(h, col, (-0.13, 0.025, 0.02), [(0, 0, 0), (0, -0.045, 0), (-0.01, -0.09, 0), (-0.04, -0.125, 0), (-0.09, -0.138, 0), (-0.14, -0.115, 0), (-0.165, -0.07, 0)], 0, 0,
              wprof=[0.075, 0.105, 0.115, 0.1, 0.075, 0.04, 0.01])
    return s

def face_adult(h, ex):
    return stubble(h, 0.62, 0.95, 55, '#7a4a30', 7) + stubble(h, 0.68, 0.72, 10, '#7a4a30', 3)

HS_ADULT = dict(rows=head_rows(0.43, 0.39, 0.43, 0.93, 1.0), n=2.7,
    eye=dict(le=29, y=0.48, w=0.066, h=0.06, pupil=0.04, lid=0.12),
    brow=dict(y=0.375, inner=9, outer=46, th=0.07, len_y=0.03, rest_dy=-0.024, arch=0.02),
    nose=dict(yb=0.46, y=0.62, len=0.09, w=0.06), mouth=dict(y=0.76, w=24),
    ear=dict(y=0.5, h=0.22, out=0.07, w=0.09))

def adult_extra(s):
    out = ''
    if s.cT > 0.05:
        out += poly3(s, [(-0.07, 5.84, 0.31), (0.07, 5.84, 0.31), (0.17, 5.55, 0.34), (0.13, 3.5, 0.34), (0, 3.3, 0.34), (-0.13, 3.5, 0.34), (-0.17, 5.55, 0.34)], C['ORANGE'], k=0.5)
        out += poly3(s, [(-0.36, 5.9, 0.27), (-0.02, 5.72, 0.35), (-0.1, 5.5, 0.35)], C['WHITE'], sw=s.lw * .7, sh=0, k=0.2)
        out += poly3(s, [(0.36, 5.9, 0.27), (0.02, 5.72, 0.35), (0.1, 5.5, 0.35)], C['WHITE'], sw=s.lw * .7, sh=0, k=0.2)
    return out

def build_adult():
    B = body_std(7.0, 0.92, C['SKIN2'], C['WHITE'], C['WHITE'], C['CHARCOAL'],
                 dict(len=.85, w=.4, h=.28, col=C['INKC'], sole='#FFFFFF'))
    B['torso'] = [(5.93, .23, .18, .16), (5.82, .55, .28, .24), (5.66, .93, .35, .31), (5.3, .9, .37, .32), (4.6, .78, .35, .3), (3.9, .74, .34, .29), (3.2, .8, .35, .3)]
    B['torso_extra'] = adult_extra
    return dict(body=B, head=dict(skin=C['SKIN2'], brow_col=C['HAIRDK'][0], hair_fn=hair_adult, face_fn=None, face2_fn=face_adult, **HS_ADULT), code='PRO-A')

# ----------------------------------------------------------------- PROTAGONIST: GRANDFATHER (72)
def hair_grand(h, ex):
    col = C['SILVER']
    hl = mk_hl(0.22, 0.32, 0.42, 0.47, 0.5)
    s = hair_shell(h, col, 0.012, hl, extra_top=0.008)
    s += strands(h, '#9AA1AD', [-35, -15, 5, 25, 45], 0.2, 0.0, sway=0.3)
    s += tuft(h, col, (-0.12, 0.03, 0.0), [(0, 0, 0), (0, -0.04, 0), (-0.008, -0.075, 0), (-0.03, -0.1, 0), (-0.07, -0.11, 0), (-0.105, -0.09, 0)], 0, 0,
              wprof=[0.06, 0.08, 0.085, 0.07, 0.045, 0.01])
    return s

def face_grand(h, ex):
    out = ''
    # three laugh lines per side + crow's feet
    for sd in (-1, 1):
        for i in range(3):
            lam0 = sd * (22 + i * 3.0)
            pts = []
            for t in range(5):
                u = t / 4
                lam = lam0 + sd * (3 + 5 * u)
                y = 0.58 + i * 0.012 + 0.12 * u
                x, yy, z, k = h.P(lam, y, 0.002)
                if z > 0.05:
                    pts.append((x, yy))
            if len(pts) > 2:
                out += line(pts, h.lw * 0.4)
        x, yy, z, k = h.P(sd * 52, 0.49, 0.002)
        if z > 0.1:
            for a in (-0.03, 0.0, 0.03):
                out += line([(x, yy + a * h.H), (x + sd * h.H * 0.05 * k, yy + a * h.H * 1.4)], h.lw * 0.4)
    return out

HS_GRAND = dict(rows=head_rows(0.44, 0.40, 0.44, 0.97, 1.08), n=2.3,
    eye=dict(le=29, y=0.49, w=0.062, h=0.056, pupil=0.04, lid=0.08),
    brow=dict(y=0.35, inner=8, outer=50, th=0.11, len_y=0.04, rest_dy=-0.026, arch=0.03, droop=0.012),
    nose=dict(yb=0.47, y=0.63, len=0.09, w=0.065), mouth=dict(y=0.77, w=24),
    ear=dict(y=0.5, h=0.25, out=0.08, w=0.1))

def grand_extra(s):
    out = ''
    if s.cT > 0.05:
        out += poly3(s, [(-0.2, 5.1, 0.33), (0.2, 5.1, 0.33), (0.0, 3.2, 0.37)], C['CREAM'], sh=0, k=0.3)  # shirt V
        out += poly3(s, [(-0.26, 5.12, 0.32), (0.26, 5.12, 0.32), (0.18, 4.95, 0.33), (-0.18, 4.95, 0.33)], C['CREAM'], sh=0, sw=s.lw * .7, k=0.3)
        for yy in ((4.4, 3.85, 3.3) if not STATE['sil'] else ()):
            out += f'<circle cx="{f(P3(s,0.05,yy,0.38)[0])}" cy="{f(P3(s,0.05,yy,0.38)[1])}" r="{f(s.H*0.045)}" fill="{C["ORANGE"][1]}" stroke="{INK}" stroke-width="{f(s.lw*0.5)}"/>'
    return out

def build_grand():
    B = body_std(6.5, 0.86, C['SKIN2'], C['ORANGE'], C['ORANGE'], C['SLATE'],
                 dict(len=.8, w=.38, h=.26, col=C['INKC'], sole='#FFFFFF'))
    B['torso'] = [(5.43, .23, .2, .17), (5.3, .6, .32, .26), (5.16, .86, .38, .3), (4.8, .9, .42, .32), (4.1, .9, .44, .33), (3.4, .92, .4, .32), (2.95, 1.0, .38, .31)]
    B['hand'] = dict(size=0.3)
    B['torso_extra'] = grand_extra
    B['head_dz'] = 0.2
    B['neutral_pose'] = dict(lean=11)
    return dict(body=B, head=dict(skin=C['SKIN2'], brow_col=C['SILVER'][1], hair_fn=hair_grand, face2_fn=face_grand, **HS_GRAND), code='PRO-G')

PROTAG = {'C': build_child, 'T': build_teen, 'A': build_adult, 'G': build_grand}
