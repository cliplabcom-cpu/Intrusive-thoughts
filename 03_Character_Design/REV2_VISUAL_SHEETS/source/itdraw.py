"""Compose a full head from a Head model + a character spec + an expression dict."""
import math
from itcore import *
from ithead import Head


def hair_shell(h, col, thick, hl, extra_top=0.0, sw=None, grow_arc=0.0, ytop_fade=0.35, lift=None):
    sw = sw or h.lw
    shell = h.outline_grown(thick, extra_top, ytop_fade)
    d_shell = spline_d(shell, closed=True, k=0.9)
    d_clip = h.region_above(hl, grow=grow_arc)
    cid = uid('k')
    STATE['defs'].append(f'<clipPath id="{cid}"><path d="{d_clip}"/></clipPath>')
    inner = shape(d_shell, col, sw=sw * 1.0, sh=h.H * 0.025)
    return f'<g clip-path="url(#{cid})">{inner}</g>'


def strands(h, col, lams, y0, y1, grow=0.02, sway=0.0, sw=None, n=7):
    """light hair lines along the scalp surface from y0 (front) to y1 (up/back)."""
    out = []
    for lam in lams:
        pts = []
        for i in range(n):
            t = i / (n - 1)
            y = y0 + (y1 - y0) * t
            x, yy, z, k = h.P(lam + sway * t * 20, y, grow)
            if z < 0.0:
                pts = []
                break
            pts.append((x, yy))
        if len(pts) > 2:
            out.append(line(pts, (sw or h.lw) * 0.45, col))
    return ''.join(out)


def tuft(h, col, base, offs, w0, w1=0.0, sw=None, wprof=None):
    """base=(lat,y,dep) in head units; offs=list of (dlat,dy,ddep) polyline offsets; widths w0->w1 (H units)."""
    sw = sw or h.lw
    pts = []
    for (dl, dy, dd) in offs:
        x, y, z = h.pt(base[0] + dl, base[1] + dy, base[2] + dd)
        pts.append((x, y))
    n = len(pts)
    if wprof:
        widths = [wprof[i] * h.H * 0.5 for i in range(n)]
    else:
        widths = [(w0 + (w1 - w0) * (i / (n - 1)) ** 0.9) * h.H * 0.5 for i in range(n)]
    d = ribbon(pts, widths)
    return shape(d, col, sw=sw, sh=h.H * 0.015)


def stubble(h, y0, y1, n, col, seed=1):
    import random
    r = random.Random(seed)
    out = []
    c0 = -math.degrees(h.th)
    for _ in range(n):
        lam = c0 + r.uniform(-75, 75)
        y = r.uniform(y0, y1)
        x, yy, z, k = h.P(lam, y, 0.002)
        if z > 0.03:
            out.append(f'<circle cx="{f(x)}" cy="{f(yy)}" r="{f(h.lw*0.28)}" fill="{col}" opacity="0.8"/>')
    return ''.join(out)


def draw_head(h, spec, ex=None, gap=False, theta_hint=None):
    """spec keys: skin, hair, hair_fn(h, ex)->svg, extra_fn(h, ex)->svg (drawn after hair), under_fn (before head)."""
    ex = ex or {}
    if STATE['sil']:
        out = []
        if spec.get('under_fn'): out.append(spec['under_fn'](h, ex))
        out.append(h.ear(-1, spec['skin'], spec['skin'], False))
        out.append(h.ear(1, spec['skin'], spec['skin'], False))
        out.append(shape(spline_d(h.outline(), closed=True, k=0.9), spec['skin'], sw=h.lw))
        if spec.get('pre_fn'): out.append(spec['pre_fn'](h, ex))
        out.append(h.ear(-1, spec['skin'], spec['skin'], True))
        out.append(h.ear(1, spec['skin'], spec['skin'], True))
        if spec.get('hair_fn'): out.append(spec['hair_fn'](h, ex))
        if spec.get('extra_fn'): out.append(spec['extra_fn'](h, ex))
        return ''.join(out)
    skin, shade = spec['skin']
    out = []
    if spec.get('under_fn'):
        out.append(spec['under_fn'](h, ex))
    out.append(h.ear(-1, skin, shade, False))
    out.append(h.ear(1, skin, shade, False))
    d = spline_d(h.outline(), closed=True, k=0.9)
    out.append(shape(d, (skin, shade), sw=h.lw * 1.15, sh=h.H * 0.035))
    # face
    face = []
    if ex.get('flush'):
        face.append(f'<path d="{d}" fill="{ex["flush"][0]}" opacity="{ex["flush"][1]}"/>')
    if spec.get('face_fn'):
        face.append(spec['face_fn'](h, ex))
    if spec.get('blush', True) and not ex.get('noblush') and not spec.get('extra'):
        for sd in (-1, 1):
            x, y, z, k = h.P(sd * spec['eye']['le'] * 1.15, spec['eye']['y'] + 0.13)
            if z > 0.05:
                face.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(h.H*0.07*max(k,0.3))}" ry="{f(h.H*0.04)}" fill="{BLUSH}" opacity="0.30"/>')
    out.append(clipped(d, ''.join(face)))
    if spec.get('pre_fn'):
        out.append(spec['pre_fn'](h, ex))
    if not spec.get('extra'):
        out.append(h.nose(skin, shade, ex))
    out.append(h.eye(-1, ex, skin))
    out.append(h.eye(1, ex, skin))
    out.append(h.brow(-1, ex, spec['brow_col']))
    out.append(h.brow(1, ex, spec['brow_col']))
    gp = 0.5 if gap else None
    out.append(h.mouth(ex, skin, tooth_gap=gp))
    if spec.get('face2_fn'):
        out.append(spec['face2_fn'](h, ex))
    out.append(h.ear(-1, skin, shade, True))
    out.append(h.ear(1, skin, shade, True))
    if spec.get('hair_fn'):
        out.append(spec['hair_fn'](h, ex))
    if spec.get('extra_fn'):
        out.append(spec['extra_fn'](h, ex))
    return ''.join(out)
