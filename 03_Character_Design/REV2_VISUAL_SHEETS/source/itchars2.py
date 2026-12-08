"""Supporting cast: bully, wife, teacher, boss, son, daughter."""
from itchars import *

def signed_hl(pairs):
    xs = [p[0] for p in pairs]; ys = [p[1] for p in pairs]
    def fn(lam):
        l = (lam + 180) % 360 - 180
        return float(np.interp(l, xs, ys))
    return fn

# ================================================================== BULLY
HS_BULLY = dict(rows=head_rows(0.50, 0.44, 0.47, 1.0, 1.08), n=2.9,
    eye=dict(le=21, y=0.49, w=0.055, h=0.05, pupil=0.034, lid=0.42),
    brow=dict(y=0.395, inner=5, outer=36, th=0.1, len_y=0.012, rest_dy=0.0, arch=0.008),
    nose=dict(yb=0.48, y=0.63, len=0.085, w=0.08), mouth=dict(y=0.75, w=21),
    ear=dict(y=0.5, h=0.22, out=0.07, w=0.09))

def cap_parts(h, ex):
    """returns (crown_svg, brim_svg, brim_front:boolean)"""
    cap = C['CAP']
    hl = lambda lam: 0.235 - 0.02 * math.cos(math.radians(lam))
    crown = hair_shell(h, cap, 0.045, hl, extra_top=0.07, ytop_fade=0.26)
    # panel seams
    seams = ''
    for lam in (-45, 0, 45):
        pts = []
        for t in range(6):
            y = 0.27 - t * 0.055
            x, yy, z, k = h.P(lam, y, 0.08 + 0.0)
            if z > 0.05:
                pts.append((x, yy))
        if len(pts) > 2:
            seams += line(pts, h.lw * 0.4, '#B8AF97')
    btn = h.pt(0, -0.075, 0.0)
    seams += f'<circle cx="{f(btn[0])}" cy="{f(btn[1])}" r="{f(h.H*0.03)}" fill="{C["CAP"][1]}" stroke="{INK}" stroke-width="{f(h.lw*0.5)}"/>'
    # brim: flat plane in front
    a, bf, bb = h.ab(0.30)
    pts = []
    for lam in np.linspace(-72, 72, 9):
        pts.append(h.pt((a + 0.045) * math.sin(math.radians(lam)) * 1.0, 0.235, (bf + 0.045) * math.cos(math.radians(lam))))
    for lam in np.linspace(72, -72, 11):
        c = math.cos(math.radians(lam)); sn = math.sin(math.radians(lam))
        pts.append(h.pt((a + 0.1) * sn * 1.18, 0.25 + 0.05 * c, (bf + 0.045) * c + 0.34 * c ** 0.8))
    brim = shape(spline_d([p[:2] for p in pts], closed=True, k=0.7), C['BRIM'], sw=h.lw * 1.05, sh=0)
    brim += line([p[:2] for p in pts[9:]], h.lw * 0.5, '#555566')
    strap = ''
    if h.cT < 0.0:
        pass
    return crown + seams, brim

def under_cap(h, ex):
    return ''

def bully_extra(h, ex):
    if ex.get('nocap'):
        col = C['BULLYHAIR']
        s = hair_shell(h, col, 0.03, mk_hl(0.2, 0.3, 0.42, 0.5, 0.56), extra_top=0.07)
        # cap-shaped dent band + sticking-up spikes
        s += strands(h, C['BULLYHAIR'][1], [-40, -20, 0, 20, 40], 0.13, 0.0, sway=0.2)
        if ex.get('spiky'):
            for lat, dx, ln_ in ((-0.26, -0.07, 0.15), (-0.08, -0.02, 0.19), (0.1, 0.05, 0.17), (0.27, 0.11, 0.13)):
                s += tuft(h, col, (lat, 0.06, 0.0), [(0, 0, 0), (dx * 0.4, -ln_ * 0.5, 0.0), (dx, -ln_, 0.0)], 0, 0, wprof=[0.17, 0.12, 0.01])
        return s
    crown, brim = cap_parts(h, ex)
    ang = ex.get('cap_roll', -8)
    cx, cy = h.cx, h.yt + h.H * 0.24
    if h.cT >= -0.3:
        grp = crown + brim
    else:
        grp = brim + crown
    return f'<g transform="rotate({ang} {f(cx)} {f(cy)})">{grp}</g>'

def hair_bully(h, ex):
    # hair visible under/around cap at the sides and back
    if ex.get('nocap'):
        return ''
    col = C['BULLYHAIR']
    return hair_shell(h, col, 0.03, mk_hl(0.3, 0.32, 0.42, 0.52, 0.56), extra_top=0.0)

def face_bully(h, ex):
    # cheek crease on the smirk side (viewer's left) + weight under the jaw
    out = ''
    x, y, z, k = h.P(-30, 0.73, 0.002)
    if z > 0.1:
        out += line([(x - h.H * 0.025, y - h.H * 0.04), (x - h.H * 0.045, y), (x - h.H * 0.025, y + h.H * 0.04)], h.lw * 0.5)
    return out

def hood_bunch(s):
    rows = [(5.95, .5, .44, .46), (5.78, .66, .62, .6), (5.55, .6, .58, .56)]
    return shape(s.torso_d(rows, 2.2), C['HOODIEV'], sw=s.lw * 1.05, sh=s.H * 0.05)

def bully_front(s):
    out = hood_bunch(s)
    if front_vis(s, 0.3):
        out += poly3(s, [(-.68, 3.5, .72), (.68, 3.5, .72), (.58, 2.85, .72), (-.58, 2.85, .72)], C['HOODIEV'], k=0.3)
        out += line3(s, [(-.17, 5.4, .66), (-.2, 4.7, .72)], 1.3, INK) + line3(s, [(.17, 5.4, .66), (.2, 4.75, .72)], 1.3, INK)
        out += line3(s, [(-.2, 4.7, .72), (-.22, 4.62, .72)], 2.0, '#EDE6D3') + line3(s, [(.2, 4.75, .72), (.22, 4.67, .72)], 2.0, '#EDE6D3')
    return [(0.001, out)]

def cuff_bully(s, E, W):
    return ''

def build_bully():
    B = body_std(7.0, 1.12, C['SKIN1'], C['HOODIEV'], C['HOODIEV'], C['BTROU'],
                 dict(len=1.05, w=.55, h=.42, col=C['INKC'], sole='#FFFFFF'))
    B['torso'] = [(5.95, .3, .26, .24), (5.8, .75, .46, .42), (5.64, 1.22, .62, .56), (5.2, 1.26, .72, .62), (4.5, 1.2, .78, .64), (3.7, 1.16, .76, .62), (3.0, 1.3, .72, .6)]
    B['arm'].update(up=1.35, lo=1.3, r0=.36, r1=.31, r2=.28)
    B['hand'] = dict(size=0.34)
    B['leg'].update(r0=.4, r1=.34, r2=.32, hipx=.5)
    B['neck'] = dict(r=0.32, len=0.1)
    B['deco_front'] = bully_front
    B['head_dz'] = 0.08
    B['sh_drop'] = 0.2
    B['neutral_pose'] = dict(handL=(-0.55, -1.7, 0.55), handR=(-0.55, -1.7, 0.55), hip_dx=0.12, lean=-3)
    return dict(body=B, head=dict(skin=C['SKIN1'], brow_col=C['BULLYHAIR'][0], hair_fn=hair_bully, extra_fn=bully_extra, face2_fn=face_bully, **HS_BULLY), code='BUL')

# ================================================================== WIFE
HS_WIFE = dict(rows=head_rows(0.40, 0.37, 0.41, 0.86, 0.9), n=2.5,
    eye=dict(le=28, y=0.5, w=0.075, h=0.085, pupil=0.05, lid=0.0, lash=True),
    brow=dict(y=0.385, inner=9, outer=44, th=0.04, len_y=0.04, rest_dy=0.0, arch=0.05),
    nose=dict(yb=0.48, y=0.63, len=0.06, w=0.04), mouth=dict(y=0.765, w=24),
    ear=dict(y=0.52, h=0.2, out=0.05, w=0.08))

def hair_wife(h, ex):
    col = C['WIFEHAIR']
    hl = signed_hl([(-180, 0.98), (-100, 0.98), (-80, 0.84), (-62, 0.55), (-45, 0.38), (-20, 0.26), (-14, 0.2), (0, 0.27), (30, 0.4), (55, 0.62), (80, 0.88), (100, 0.98), (180, 0.98)])
    s = hair_shell(h, col, 0.075, hl, extra_top=0.03, ytop_fade=0.3)
    # shine/strand lines and parting on viewer's left
    s += strands(h, '#3b3347', [-60, -42, 38, 60], 0.35, 0.02, grow=0.075, sway=0.1)
    pts = []
    for t in range(6):
        y = 0.17 - t * 0.035
        x, yy, z, k = h.P(-17, y, 0.06)
        if z > 0.0:
            pts.append((x, yy))
    if len(pts) > 2:
        s += line(pts, h.lw * 0.6, '#8d84a0')
    return s

def extra_wife(h, ex):
    out = ''
    for sd in (-1, 1):
        a = h.ab(0.66)[0]
        x, y, z = h.pt(sd * (a + 0.07), 0.69, 0.0)
        face = -sd * h.sT  # >0 faces viewer
        vis = h.cT * 0.0 + abs(h.cT) * 0.55 + max(face, 0) * 0.9
        rx = h.H * (0.04 + 0.05 * (abs(h.sT) * (1 if face > 0 else 0.25) + abs(h.cT) * 0.4))
        if face < -0.6:
            continue
        out += shape(ell(x, y, max(rx, h.H * 0.03), h.H * 0.065), C['GOLD'], sw=h.lw * 0.8, sh=h.H * 0.015)
    if ex.get('streak'):
        pts = []
        for t in range(7):
            y = 0.2 + t * 0.09
            x, yy, z, k = h.P(-24 - 4 * t, y, 0.075)
            if z > 0.05:
                pts.append((x, yy))
        if len(pts) > 2:
            out += f'<path d="{ribbon(pts,[h.H*0.03]*len(pts))}" fill="{C["SILVER"][0]}" stroke="{INK}" stroke-width="{f(h.lw*0.5)}"/>'
    return out

def wife_front(s):
    out = ''
    if front_vis(s, 0.25):
        out += poly3(s, [(-0.3, 5.5, 0.3), (-0.02, 5.2, 0.34), (0.02, 5.2, 0.34), (0.3, 5.5, 0.3), (0.06, 5.62, 0.3), (-0.06, 5.62, 0.3)], C['PLUM'], sh=0, sw=s.lw * .6, k=0.3)
    return [(0.001, out)]

def build_wife():
    B = body_std(6.8, 0.74, C['SKIN2'], C['PLUM'], C['PLUM'], C['CHARCOAL'],
                 dict(len=.75, w=.34, h=.22, col=C['INKC'], sole='#FFFFFF'))
    B['torso'] = [(5.73, .2, .16, .15), (5.62, .45, .26, .22), (5.46, .74, .3, .26), (5.0, .72, .31, .26), (4.3, .6, .28, .24), (3.7, .62, .3, .26), (3.1, .72, .32, .27)]
    B['arm'].update(r0=.2, r1=.16, r2=.14)
    B['hand'] = dict(size=0.26)
    B['leg'].update(r0=.26, r1=.2, r2=.17, hipx=.3)
    B['neck'] = dict(r=0.16, len=0.12)
    B['deco_front'] = wife_front
    return dict(body=B, head=dict(skin=C['SKIN2'], brow_col=C['WIFEHAIR'][0], hair_fn=hair_wife, extra_fn=extra_wife, **HS_WIFE), code='WIFE')

# ================================================================== TEACHER
HS_TCH = dict(rows=head_rows(0.36, 0.36, 0.40, 0.82, 0.85), n=2.4,
    eye=dict(le=24, y=0.5, w=0.06, h=0.065, pupil=0.04, lid=0.0),
    brow=dict(y=0.37, inner=7, outer=40, th=0.04, len_y=0.05, rest_dy=0.0, arch=0.05),
    nose=dict(yb=0.48, y=0.64, len=0.09, w=0.045), mouth=dict(y=0.78, w=20),
    ear=dict(y=0.5, h=0.22, out=0.05, w=0.08))

def hair_tch(h, ex):
    col = C['TEACHHAIR']
    s = hair_shell(h, col, 0.02, mk_hl(0.2, 0.3, 0.4, 0.46, 0.5), extra_top=0.03)
    s += strands(h, '#8f4a3b', [-25, -8, 10, 28], 0.14, 0.0, sway=0.3)
    s += tuft(h, col, (0.0, 0.03, 0.05), [(0, 0, 0), (0.0, -0.07, 0.02), (0.0, -0.14, 0.05), (0.0, -0.2, 0.08)], 0, 0, wprof=[0.15, 0.17, 0.13, 0.03]) if True else ''
    return s

def glasses(h, ex):
    out = ''
    if STATE['sil']:
        return ''
    sp = h.sp['eye']
    gl = '#2B2F3A'
    cents = []
    for sd in (-1, 1):
        x, y, z, k = h.P(sd * sp['le'], sp['y'], 0.012)
        if z < 0.0:
            continue
        r = h.H * 0.105
        rx = r * max(k, 0.3)
        d = ell(x, y, rx, r)
        out += f'<path d="{d}" fill="#FFFFFF" fill-opacity="0.18" stroke="{gl}" stroke-width="{f(h.lw*0.95)}"/>'
        out += f'<path d="M{f(x-rx*0.6)},{f(y-r*0.35)} l{f(rx*0.35)},{f(-r*0.25)}" stroke="#FFFFFF" stroke-width="{f(h.lw*0.9)}" stroke-linecap="round" fill="none"/>'
        cents.append((x, y, rx, sd))
    if len(cents) == 2:
        out += line([(cents[0][0] + cents[0][2], cents[0][1] - h.H * 0.01), (cents[1][0] - cents[1][2], cents[1][1] - h.H * 0.01)], h.lw * 0.8, gl)
    if abs(h.sT) > 0.5:
        # temple arm toward the ear
        for (x, y, rx, sd) in cents:
            ex_, ey_, ez = h.pt(sd * (h.ab(0.5)[0] * 0.95), 0.5, -0.02)
            out += line([(x - sd * rx * 0.0 - (rx if h.sT > 0 else -rx) * 0.9, y - h.H * 0.01), (ex_, ey_ - h.H * 0.01)], h.lw * 0.8, gl)
    return out

def tch_front(s):
    out = ''
    if front_vis(s, 0.25):
        out += poly3(s, [(-0.28, 5.95, 0.27), (-0.02, 5.8, 0.3), (-0.1, 5.5, 0.3)], C['CREAM'], sh=0, sw=s.lw * .7, k=0.2)
        out += poly3(s, [(0.28, 5.95, 0.27), (0.02, 5.8, 0.3), (0.1, 5.5, 0.3)], C['CREAM'], sh=0, sw=s.lw * .7, k=0.2)
        out += poly3(s, [(-0.09, 5.8, 0.32), (0.09, 5.8, 0.32), (0.07, 3.0, 0.36), (-0.07, 3.0, 0.36)], C['CREAM'], sh=0, sw=s.lw * .7, k=0.3)
    return [(0.001, out)]

def build_teacher():
    B = body_std(7.5, 0.66, C['SKIN3'], C['MOSS'], C['MOSS'], C['CHARCOAL'],
                 dict(len=.82, w=.34, h=.22, col=C['INKC'], sole='#FFFFFF'))
    B['torso'] = [(6.43, .2, .16, .15), (6.32, .45, .24, .2), (6.16, .68, .27, .23), (5.6, .66, .28, .23), (4.8, .62, .27, .22), (3.9, .7, .28, .23), (2.9, .92, .31, .25), (2.15, 0.98, .32, .26)]
    B['arm'].update(up=1.4, lo=1.35, r0=.17, r1=.14, r2=.12)
    B['hand'] = dict(size=0.3)
    B['leg'].update(r0=.2, r1=.17, r2=.15, hipx=.26, up=1.5, lo=1.55)
    B['hip_y'] = 3.4
    B['neck'] = dict(r=0.14, len=0.16)
    B['deco_front'] = tch_front
    return dict(body=B, head=dict(skin=C['SKIN3'], brow_col=C['TEACHHAIR'][0], hair_fn=hair_tch, extra_fn=glasses, **HS_TCH), code='TCH')

# ================================================================== BOSS
HS_BOSS = dict(rows=head_rows(0.50, 0.50, 0.50, 0.88, 0.95), n=2.2,
    eye=dict(le=24, y=0.5, w=0.05, h=0.045, pupil=0.034, lid=0.15),
    brow=dict(y=0.4, inner=4, outer=44, th=0.11, len_y=0.035, rest_dy=0.0, arch=0.02),
    nose=dict(yb=0.5, y=0.64, len=0.085, w=0.09), mouth=dict(y=0.78, w=24),
    ear=dict(y=0.52, h=0.22, out=0.07, w=0.09))

def hair_boss(h, ex):
    col = C['BOSSHAIR']
    hl = signed_hl([(-180, 0.55), (-100, 0.46), (-70, 0.34), (-30, 0.2), (0, 0.15), (40, 0.18), (70, 0.3), (100, 0.44), (180, 0.55)])
    s = hair_shell(h, col, 0.015, hl, extra_top=0.0, ytop_fade=0.2)
    # comb-over strands across a pale scalp
    sc = C['SKIN2'][0]
    s += strands(h, '#33333b', [-40, -25, -10, 5, 20, 35], 0.1, 0.0, sway=0.9, n=8)
    return s

def moustache(h, ex):
    if abs(h.th) > 2.0:
        return ''
    y = h.sp['mouth']['y'] - 0.045
    pts_top, pts_bot = [], []
    for i in range(9):
        t = -1 + 2 * i / 8
        lam = t * 24
        x, yy, z, k = h.P(lam, y + 0.02 * (1 - t * t) * -1 + 0.01 * abs(t) * 0.0, 0.012)
        pts_top.append((x, yy - h.H * 0.025 * (1 - 0.4 * abs(t))))
        pts_bot.append((x, yy + h.H * 0.035 * (1 - abs(t) ** 1.5) + h.H * 0.01))
    d = poly_d(pts_top + pts_bot[::-1])
    return shape(spline_d(pts_top + pts_bot[::-1], closed=True, k=0.7), C['BOSSHAIR'], sw=h.lw * 0.9, sh=0)

def boss_front(s):
    out = ''
    if front_vis(s, 0.25):
        out += poly3(s, [(-0.3, 4.95, 0.34), (-0.02, 4.7, 0.5), (-0.14, 4.5, 0.5)], C['CREAM'], sh=0, sw=s.lw * .7, k=0.2)
        out += poly3(s, [(0.3, 4.95, 0.34), (0.02, 4.7, 0.5), (0.14, 4.5, 0.5)], C['CREAM'], sh=0, sw=s.lw * .7, k=0.2)
        out += poly3(s, [(-0.08, 4.78, 0.52), (0.08, 4.78, 0.52), (0.2, 4.5, 0.58), (0.3, 3.4, 0.64), (0.0, 3.05, 0.64), (-0.3, 3.4, 0.64), (-0.2, 4.5, 0.58)], C['TIEY'], k=0.5)
        zz = []
        for i, yy in enumerate((4.35, 4.0, 3.65, 3.3)):
            sd = 1 if i % 2 == 0 else -1
            zz.append((sd * 0.16, yy, 0.66))
        out += line3(s, zz, 1.7, C['MAGENTA'][0])
    return [(0.001, out)]

def build_boss():
    B = body_std(6.0, 0.9, C['SKIN2'], C['BURG'], C['BURG'], C['CHARCOAL'],
                 dict(len=.8, w=.45, h=.28, col=C['INKC'], sole='#FFFFFF'))
    B['torso'] = [(4.93, .27, .22, .2), (4.8, .62, .38, .34), (4.62, .95, .5, .46), (4.2, 1.18, .66, .6), (3.6, 1.26, .72, .62), (3.0, 1.12, .66, .56), (2.55, 0.98, .54, .46)]
    B['arm'].update(up=1.1, lo=1.05, r0=.3, r1=.25, r2=.22)
    B['hand'] = dict(size=0.3)
    B['leg'].update(r0=.34, r1=.3, r2=.26, hipx=.4, up=0.95, lo=1.0)
    B['hip_y'] = 2.4
    B['sh_drop'] = 0.15
    B['neck'] = dict(r=0.28, len=0.05)
    B['deco_front'] = boss_front
    return dict(body=B, head=dict(skin=C['SKIN2'], brow_col=C['BOSSHAIR'][0], hair_fn=hair_boss, extra_fn=moustache, **HS_BOSS), code='BOS')

# ================================================================== SON
HS_SON = dict(rows=head_rows(0.44, 0.40, 0.44, 0.98, 1.08), n=3.0,
    eye=dict(le=28, y=0.48, w=0.064, h=0.058, pupil=0.04, lid=0.1),
    brow=dict(y=0.375, inner=8, outer=46, th=0.075, len_y=0.012, rest_dy=0.0, arch=0.01),
    nose=dict(yb=0.46, y=0.62, len=0.085, w=0.06), mouth=dict(y=0.765, w=22),
    ear=dict(y=0.5, h=0.22, out=0.06, w=0.09))

def hair_son(h, ex):
    col = C['HAIRDK']
    hl = mk_hl(0.18, 0.26, 0.36, 0.44, 0.5)
    s = hair_shell(h, col, 0.016, hl, extra_top=0.025)
    s += strands(h, '#55392c', [-28, -8, 12, 32], 0.14, 0.0, sway=0.2)
    s += tuft(h, col, (-0.15, 0.03, 0.02), [(0, 0, 0), (0, -0.04, 0), (-0.008, -0.075, 0), (-0.03, -0.1, 0), (-0.06, -0.105, 0)], 0, 0, wprof=[0.075, 0.1, 0.09, 0.055, 0.01])
    return s

def beard_pre(h, ex):
    col = ('#4a362c', '#33241d')
    yb = signed_hl([(-180, 0.5), (-110, 0.5), (-80, 0.58), (-50, 0.62), (-22, 0.67), (0, 0.69), (22, 0.67), (50, 0.62), (80, 0.58), (110, 0.5), (180, 0.5)])
    arc = h.region_below(yb, grow=0.012)
    shell = spline_d(h.outline_grown(0.013), closed=True, k=0.9)
    cid = uid('k')
    STATE['defs'].append(f'<clipPath id="{cid}"><path d="{arc}"/></clipPath>')
    s = f'<g clip-path="url(#{cid})">{shape(shell, col, sw=h.lw*1.0, sh=h.H*0.02)}</g>'
    # mouth window (skin) so the grin reads
    if abs(h.th) < 2.0:
        mx, my, mz, mk = h.P(0, 0.765, 0.015)
        if mz > 0:
            s += f'<ellipse cx="{f(mx)}" cy="{f(my)}" rx="{f(h.H*0.11*max(mk,0.5))}" ry="{f(h.H*0.045)}" fill="{C["SKIN2"][0]}"/>'
    return s

def son_front(s):
    out = ''
    if front_vis(s, 0.25):
        out += poly3(s, [(-0.3, 5.98, 0.28), (0.3, 5.98, 0.28), (0.0, 5.55, 0.4)], C['CREAM'], sh=0, sw=s.lw * .7, k=0.2)
    return [(0.001, out)]

def build_son():
    B = body_std(7.1, 1.0, C['SKIN2'], C['ORANGE'], C['CHARCOAL'], C['JEANS'],
                 dict(len=.95, w=.44, h=.34, col=C['INKC'], sole=C['WHITE'][0]))
    B['torso'] = [(6.0, .25, .19, .17), (5.9, .6, .3, .26), (5.74, 1.0, .38, .33), (5.35, .98, .4, .34), (4.6, .85, .38, .32), (3.9, .8, .36, .3), (3.3, .84, .37, .31)]
    B['arm'].update(r0=.27, r1=.22, r2=.2)
    B['hand'] = dict(size=0.3)
    B['leg'].update(r0=.3, r1=.25, r2=.22, hipx=.4)
    B['neck'] = dict(r=0.23, len=0.1)
    B['deco_front'] = son_front
    return dict(body=B, head=dict(skin=C['SKIN2'], brow_col=C['HAIRDK'][0], hair_fn=hair_son, pre_fn=beard_pre, **HS_SON), code='SON')

# ================================================================== DAUGHTER
HS_DAU = dict(rows=head_rows(0.40, 0.37, 0.41, 0.88, 0.95), n=2.5,
    eye=dict(le=28, y=0.5, w=0.075, h=0.08, pupil=0.05, lid=0.0),
    brow=dict(y=0.385, inner=9, outer=44, th=0.045, len_y=0.04, rest_dy=0.0, arch=0.05),
    nose=dict(yb=0.48, y=0.63, len=0.06, w=0.04), mouth=dict(y=0.765, w=22),
    ear=dict(y=0.52, h=0.2, out=0.05, w=0.08))

def dau_under(h, ex):
    col = C['HAIRDK']
    base = (0.0, 0.0, -0.25)
    pts3 = [(0, -0.06, -0.3), (0, -0.2, -0.36), (0, -0.2, -0.55), (0, -0.04, -0.7), (0, 0.22, -0.72), (0, 0.5, -0.66)]
    pts = [h.pt(*(p[0], p[1], p[2]))[:2] for p in pts3]
    w = [0.09, 0.15, 0.17, 0.15, 0.11, 0.03]
    d = ribbon(pts, [x * h.H * 0.5 for x in w])
    return shape(d, col, sw=h.lw, sh=h.H * 0.02)

def hair_dau(h, ex):
    col = C['HAIRDK']
    s = hair_shell(h, col, 0.02, mk_hl(0.16, 0.26, 0.42, 0.5, 0.54), extra_top=0.04)
    s += strands(h, '#55392c', [-30, -10, 10, 30], 0.12, 0.0, sway=0.3)
    s += tuft(h, col, (-0.14, 0.05, 0.1), [(0, 0, 0), (0, -0.04, 0.03), (-0.01, -0.08, 0.06), (-0.04, -0.1, 0.09), (-0.075, -0.09, 0.12)], 0, 0, wprof=[0.065, 0.085, 0.075, 0.05, 0.01])
    # hair tie
    x, y, z = h.pt(0, 0.0, -0.3)
    s += f'<ellipse cx="{f(x)}" cy="{f(y-h.H*0.03)}" rx="{f(h.H*0.06)}" ry="{f(h.H*0.035)}" fill="{C["ORANGE"][0]}" stroke="{INK}" stroke-width="{f(h.lw*0.6)}"/>'
    return s

def dau_front(s):
    out = ''
    rows = [(5.74, .34, .27, .25), (5.62, .44, .31, .29), (5.5, .38, .28, .26)]
    out += shape(s.torso_d(rows, 2.2), C['ORANGE'], sw=s.lw * 1.0, sh=s.H * 0.03)
    if front_vis(s, 0.2):
        out += poly3(s, [(0.12, 5.52, 0.34), (0.28, 5.5, 0.34), (0.34, 4.55, 0.36), (0.18, 4.5, 0.36)], C['ORANGE'], k=0.3)
    return [(0.001, out)]

def build_daughter():
    B = body_std(6.8, 0.74, C['SKIN2'], C['PLUM'], C['PLUM'], C['JEANS'],
                 dict(len=.8, w=.34, h=.24, col=C['WHITE'], sole=INK))
    B['torso'] = [(5.73, .2, .16, .15), (5.62, .45, .26, .22), (5.46, .74, .3, .26), (5.0, .72, .31, .26), (4.3, .62, .29, .25), (3.7, .64, .3, .26), (3.1, .7, .32, .27)]
    B['arm'].update(r0=.2, r1=.16, r2=.14)
    B['hand'] = dict(size=0.26)
    B['leg'].update(r0=.26, r1=.2, r2=.17, hipx=.3)
    B['neck'] = dict(r=0.16, len=0.12)
    B['deco_front'] = dau_front
    return dict(body=B, head=dict(skin=C['SKIN2'], brow_col=C['HAIRDK'][0], under_fn=dau_under, hair_fn=hair_dau, **HS_DAU), code='DAU')

CAST = dict(C=build_child, T=build_teen, A=build_adult, G=build_grand, BUL=build_bully, WIFE=build_wife, TCH=build_teacher, BOS=build_boss, SON=build_son, DAU=build_daughter)
UNITS = dict(C=(72, 4.0), T=(88.8, 6.0), A=(100, 7.0), G=(92.9, 6.5), BUL=(103.6, 7.0), WIFE=(93.8, 6.8), TCH=(105, 7.5), BOS=(90, 6.0), SON=(101.5, 7.1), DAU=(93.8, 6.8))
