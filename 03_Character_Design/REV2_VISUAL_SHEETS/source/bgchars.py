"""Background extras: ~10-20% of main-cast detail. Flat fills (no cel crescent), dot eyes, no nose/blush, one hair shape, one accent."""
from itchars2 import *
from itchars import body_std, torso_rows, head_rows, mk_hl, poly3, line3, front_vis, P3
import itchars2 as c2

MUTED = {  # muted, non-cyan, non-orange clothing set (kept away from protagonist orange / bully violet-grey)
 'MUSTARD': ('#B9923A', '#B9923A'), 'BRICK': ('#A5503C', '#A5503C'), 'SAGE': ('#7C9A7E', '#7C9A7E'),
 'DUSTBLUE': ('#5C74A8', '#5C74A8'), 'GREYLT': ('#B8BCC6', '#B8BCC6'), 'TAUPE': ('#9A8A78', '#9A8A78'),
 'OLIVE': ('#6F7440', '#6F7440'), 'ROSEM': ('#C58A94', '#C58A94'), 'NAVYM': ('#2F3E66', '#2F3E66'),
 'CHARC': ('#3A3F4B', '#3A3F4B'), 'SLATEM': ('#6B6F7C', '#6B6F7C'), 'CREAMM': ('#E4DCC6', '#E4DCC6'),
 'BLK': ('#25252E', '#25252E'), 'BROWN': ('#5A4636', '#5A4636'), 'RED': ('#B03A3A', '#B03A3A')}
M = MUTED
HAIR = {'blk': ('#1E1B22',) * 2, 'dk': ('#3B2A22',) * 2, 'br': ('#6B4A2E',) * 2, 'lt': ('#B08A4E',) * 2, 'gry': ('#A7A9B0',) * 2, 'red': ('#8A4A2E',) * 2}

def hair_fn(style, hc):
    col = HAIR[hc]
    def fn(h, ex):
        if style == 'crop':
            return hair_shell(h, col, 0.02, mk_hl(0.2, 0.3, 0.42, 0.5, 0.56), extra_top=0.02)
        if style == 'side':
            s = hair_shell(h, col, 0.03, mk_hl(0.27, 0.36, 0.45, 0.5, 0.56), extra_top=0.04)
            return s + tuft(h, col, (0.12, 0.05, 0.03), [(0, 0, 0), (-0.1, 0.08, 0.0), (-0.2, 0.14, 0.0)], 0, 0, wprof=[0.1, 0.12, 0.02])
        if style == 'long':
            return hair_shell(h, col, 0.07, mk_hl(0.2, 0.6, 0.9, 1.0, 1.0), extra_top=0.03)
        if style == 'bun':
            s = hair_shell(h, col, 0.02, mk_hl(0.2, 0.3, 0.42, 0.5, 0.56), extra_top=0.02)
            return s + tuft(h, col, (0, -0.02, -0.15), [(0, 0, 0), (0, -0.12, 0), (0, -0.24, 0)], 0, 0, wprof=[0.34, 0.4, 0.3])
        if style == 'puff':
            return hair_shell(h, col, 0.13, mk_hl(0.26, 0.38, 0.55, 0.6, 0.6), extra_top=0.1)
        if style == 'bald':
            return hair_shell(h, col, 0.02, mk_hl(-0.35, -0.2, 0.34, 0.46, 0.5), extra_top=0.0)
        if style == 'flat':
            return hair_shell(h, col, 0.04, mk_hl(0.14, 0.26, 0.4, 0.5, 0.56), extra_top=0.07)
        return ''
    return fn

def hs(kid, **kw):
    a = 0.52 if kid else 0.42
    rows = head_rows(a, a * .9, a * 1.0, 0.92 if kid else 0.93, 1.12 if kid else 1.0)
    d = dict(rows=rows, n=2.5, extra=True,
        eye=dict(le=28, y=0.53 if kid else 0.5, w=0.062, h=0.07, pupil=0.062, lid=0.0),
        brow=dict(y=0.4, inner=9, outer=40, th=0.05, len_y=0.02, rest_dy=0.0, arch=0.0),
        nose=dict(yb=0.5, y=0.64, len=0.05, w=0.04), mouth=dict(y=0.78, w=15),
        ear=dict(y=0.52, h=0.2, out=0.06, w=0.08))
    d.update(kw); return d

def tie_deco(col):
    def f_(s):
        if not front_vis(s, 0.25): return [(0.001, '')]
        return [(0.001, poly3(s, [(-.07, 5.6, .31), (.07, 5.6, .31), (.09, 4.2, .33), (0, 4.0, .33), (-.09, 4.2, .33)], col, sh=0, sw=s.lw * .7, k=0.3))]
    return f_

def bag_back(col, heads):
    def f_(s):
        pts = []
        for x in (-0.45, 0.45):
            for (y, z) in ((heads * .457 + .3, -0.3), (heads - 1.6, -0.32), (heads - 1.5, -0.62), (heads * .457 + .35, -0.66)):
                pts.append(P3(s, x, y, z)[:2])
        return [(-0.6, shape(spline_d(hull(pts), closed=True, k=0.5), col, sw=s.lw * 1.0, sh=None))]
    return f_

def build_extra(p):
    kid = p['heads'] < 5.5
    hd = p['heads']; sx = p['sx']
    B = body_std(hd, sx, C[p['skin']], M[p['top']], M[p['top']] if p.get('sleeve', 'long') == 'long' else C[p['skin']], M[p['bot']] if p['type'] != 'dress' else C[p['skin']],
                 dict(len=.62 if kid else .8, w=.3 if kid else .34, h=.22, col=M['BLK'], sole='#FFFFFF'))
    hem = sx * (1.25 if p['type'] == 'dress' else 1.0) * p.get('belly', 1.0)
    if kid:
        B['torso'] = torso_rows(hd, sx * 1.03, hem * 1.15, sx, d=.32)
        B['arm'].update(up=hd * .138, lo=hd * .125, r0=.2, r1=.17, r2=.15, rest_out=0.04)
        B['hand'] = dict(size=0.22); B['sh_drop'] = 0.08
        B['leg'].update(r0=.26, r1=.22, r2=.2, hipx=.27, up=hd * .195, lo=hd * .19)
        B['neck'] = dict(r=0.22, len=0.06)
    else:
        B['torso'] = torso_rows(hd, sx * .97, hem, sx * .8 * p.get('belly', 1.0), d=.3 * p.get('belly', 1.0)**.5,
                                hem_y=(hd * .33 if p['type'] == 'dress' else None))
        B['arm'].update(r0=.2, r1=.16, r2=.14)
        B['hand'] = dict(size=0.26)
        B['leg'].update(r0=.26, r1=.2, r2=.17, hipx=.3)
        B['neck'] = dict(r=0.17, len=0.12)
    if p['type'] == 'dress':
        B['leg'].update(col=C[p['skin']])
    if p.get('tie'): B['deco_front'] = tie_deco(M[p['tie']])
    if p.get('bag'): B['deco_back'] = bag_back(M[p['bag']], hd)
    spec = hs(kid, skin=C[p['skin']], brow_col=HAIR[p['hc']][0], hair_fn=hair_fn(p['hair'], p['hc']))
    if p.get('glasses'): spec['extra_fn'] = c2.glasses
    return dict(body=B, head=spec, code=p['id'])

# id, label, height (units, adult=100), heads, shoulder, skin, hair style, hair col, top, bottom, type, extras, pose
SCHOOL_KIDS = [
 dict(id='BG-K1', note='tall, thin, flat hair', h=76, heads=4.2, sx=.55, skin='SKIN1', hair='flat', hc='lt', top='SAGE', bot='NAVYM', type='trousers', bag='BROWN', pose='neutral'),
 dict(id='BG-K2', note='short, round, puff hair', h=66, heads=3.9, sx=.68, skin='SKIN3', hair='puff', hc='blk', top='MUSTARD', bot='CHARC', type='trousers', pose='neutral'),
 dict(id='BG-K3', note='mid, bun, dress', h=71, heads=4.0, sx=.58, skin='SKIN2', hair='bun', hc='dk', top='BRICK', bot='BRICK', type='dress', pose='neutral'),
 dict(id='BG-K4', note='mid, glasses, slumped', h=72, heads=4.1, sx=.6, skin='SKIN1', hair='side', hc='red', top='DUSTBLUE', bot='SLATEM', type='trousers', glasses=1, bag='CHARC', pose='slump'),
]
SCHOOL_TEENS = [
 dict(id='BG-T1', note='tall, long hair', h=92, heads=6.2, sx=.8, skin='SKIN2', hair='long', hc='blk', top='ROSEM', bot='NAVYM', type='trousers', pose='neutral'),
 dict(id='BG-T2', note='stocky, buzz', h=86, heads=5.9, sx=.95, skin='SKIN3', hair='crop', hc='blk', top='OLIVE', bot='CHARC', type='trousers', belly=1.1, pose='neutral'),
 dict(id='BG-T3', note='small, glasses, bag', h=83, heads=5.8, sx=.72, skin='SKIN1', hair='side', hc='br', top='GREYLT', bot='BROWN', type='trousers', glasses=1, bag='NAVYM', pose='slump'),
]
OFFICE = [
 dict(id='BG-O1', note='tall, tie, side part', h=104, heads=7.2, sx=.84, skin='SKIN1', hair='side', hc='dk', top='CREAMM', bot='CHARC', type='trousers', tie='RED', pose='neutral'),
 dict(id='BG-O2', note='short, round, bald', h=93, heads=6.6, sx=.92, skin='SKIN2', hair='bald', hc='gry', top='DUSTBLUE', bot='NAVYM', type='trousers', belly=1.18, tie='BLK', pose='neutral'),
 dict(id='BG-O3', note='mid, bun, dress', h=96, heads=6.9, sx=.7, skin='SKIN3', hair='bun', hc='blk', top='SAGE', bot='SAGE', type='dress', pose='neutral'),
 dict(id='BG-O4', note='tall, thin, glasses', h=108, heads=7.4, sx=.66, skin='SKIN1', hair='crop', hc='gry', top='TAUPE', bot='SLATEM', type='trousers', glasses=1, pose='neutral'),
 dict(id='BG-O5', note='mid, long hair, slumped', h=98, heads=6.9, sx=.72, skin='SKIN2', hair='long', hc='br', top='MUSTARD', bot='CHARC', type='trousers', pose='slump'),
]
