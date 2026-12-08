"""Core vector helpers for INTRUSIVE THOUGHTS character sheets (REV2 draft art).
Flat fills, one cel-shade tone per fill (lower-right), INK outlines. No gradients. No cyan.
"""
import math
import numpy as np

INK = '#1A1A24'
# (base, shade) pairs copied from STAGE_2_CHARACTER_DESIGN_BIBLE_DRAFT.md section 4
C = {
    'WHITE': ('#FFFFFF', '#DCE0E8'), 'CREAM': ('#F4EEDF', '#D6CDB8'),
    'ORANGE': ('#FF7A1A', '#D95A00'), 'CHARCOAL': ('#3A3F4B', '#282C36'),
    'SLATE': ('#6B6F7C', '#4E5260'), 'SILVER': ('#C9CED6', '#9AA1AD'),
    'SKIN1': ('#F6CFA6', '#DDA77C'), 'SKIN2': ('#E8A878', '#C9825A'), 'SKIN3': ('#A9714B', '#82522F'),
    'HAIRDK': ('#3B2A22', '#261A15'), 'WIFEHAIR': ('#1F1A26', '#120F18'),
    'BULLYHAIR': ('#6E4B2A', '#4F3320'), 'TEACHHAIR': ('#7A3B2E', '#552619'),
    'BOSSHAIR': ('#1F1F24', '#12121A'),
    'NAVY': ('#2F3E66', '#212C49'), 'JEANS': ('#343A52', '#252A3D'),
    'PLUM': ('#7A2E5C', '#571E41'), 'ROSE': ('#D98FA8', '#B26D87'), 'GOLD': ('#E8B93C', '#B88A1F'),
    'HOODIEV': ('#4C4470', '#352F52'), 'CAP': ('#EDE6D3', '#CFC6AE'), 'BRIM': ('#2A2A33', '#2A2A33'),
    'BTROU': ('#2B2D38', '#1D1F28'), 'MOSS': ('#2E5E4E', '#1F4236'), 'BURG': ('#6B2A3A', '#4A1C28'),
    'TIEY': ('#F2D12E', '#C9A81A'), 'MAGENTA': ('#D6307A', '#D6307A'),
    'COFFEE': ('#5A3A24', '#5A3A24'), 'INKC': (INK, INK),
}
IRIS = '#4A2E1F'; TEETH = '#FFFDF5'; MOUTHIN = '#8E2F3A'; TONGUE = '#E56B73'; BLUSH = '#F08A7E'

STATE = {'sil': False, 'sil_col': INK, 'uid': 0, 'defs': []}


def uid(p='c'):
    STATE['uid'] += 1
    return f"{p}{STATE['uid']}"


def f(x):
    return f'{x:.1f}'


def sgn(x):
    return 1.0 if x >= 0 else -1.0


def spline_d(pts, closed=False, k=1.0):
    """Catmull-Rom through points -> cubic bezier path d."""
    n = len(pts)
    if n < 3:
        return 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts) + (' Z' if closed else '')
    P = list(pts)
    d = f'M{f(P[0][0])},{f(P[0][1])}'
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = P[(i - 1) % n] if (closed or i > 0) else P[0]
        p1 = P[i]
        p2 = P[(i + 1) % n]
        p3 = P[(i + 2) % n] if (closed or i + 2 < n) else P[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6 * k, p1[1] + (p2[1] - p0[1]) / 6 * k)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6 * k, p2[1] - (p3[1] - p1[1]) / 6 * k)
        d += f' C{f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}'
    return d + (' Z' if closed else '')


def poly_d(pts, closed=True):
    return 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts) + (' Z' if closed else '')


def shape(d, col, sw=3.0, shade=None, sh=None, outline=True, fill=None):
    """Filled path with one cel-shade crescent on lower-right and an INK outline."""
    if STATE['sil']:
        c = STATE['sil_col']
        return f'<path d="{d}" fill="{c}" stroke="{c}" stroke-width="{f(sw*0.6)}" stroke-linejoin="round"/>'
    base, shd = (col, col) if isinstance(col, str) else col
    if STATE.get('flat'):
        sh = None
    if fill:
        base = fill
    st = f'stroke="{INK}" stroke-width="{f(sw)}" stroke-linejoin="round" stroke-linecap="round"' if outline else 'stroke="none"'
    if sh is None or shd == base:
        return f'<path d="{d}" fill="{base}" {st}/>'
    cid = uid('k')
    STATE['defs'].append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    return (f'<g clip-path="url(#{cid})"><path d="{d}" fill="{shd}"/>'
            f'<path d="{d}" fill="{base}" transform="translate({f(-sh)},{f(-sh*0.9)})"/></g>'
            f'<path d="{d}" fill="none" {st}/>' if outline else
            f'<g clip-path="url(#{cid})"><path d="{d}" fill="{shd}"/>'
            f'<path d="{d}" fill="{base}" transform="translate({f(-sh)},{f(-sh*0.9)})"/></g>')


def clipped(d, inner, ):
    """Wrap svg fragment `inner` in a clip of path d."""
    cid = uid('k')
    STATE['defs'].append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    return f'<g clip-path="url(#{cid})">{inner}</g>'


def line(pts, sw, col=INK, closed=False, smooth=True):
    if STATE['sil']:
        return ''
    d = spline_d(pts, closed) if smooth else poly_d(pts, closed)
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{f(sw)}" stroke-linecap="round" stroke-linejoin="round"/>'


def ribbon(pts, widths):
    """Closed polygon (spline) around centreline pts with per-point half-widths. Returns path d."""
    P = np.array(pts, float)
    n = len(P)
    L, R = [], []
    for i in range(n):
        a = P[max(i - 1, 0)]
        b = P[min(i + 1, n - 1)]
        t = b - a
        ln = math.hypot(*t) or 1
        nx, ny = -t[1] / ln, t[0] / ln
        w = widths[i]
        L.append((P[i][0] + nx * w, P[i][1] + ny * w))
        R.append((P[i][0] - nx * w, P[i][1] - ny * w))
    allp = L + R[::-1]
    return spline_d(allp, closed=True, k=0.8)


def ell(cx, cy, rx, ry, rot=0):
    return (f'M{f(cx-rx)},{f(cy)} A{f(rx)},{f(ry)} {rot} 1,0 {f(cx+rx)},{f(cy)} '
            f'A{f(rx)},{f(ry)} {rot} 1,0 {f(cx-rx)},{f(cy)} Z')


def hull(pts):
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in pts))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo = []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    up = []
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def rounded_hull_d(pts, r=0):
    h = hull(pts)
    if r <= 0:
        return poly_d(h)
    # inflate by drawing as spline through hull points (approximate rounding)
    return spline_d(h, closed=True, k=1.0)


def svg_doc(w, h, body, bg='#FFFFFF'):
    defs = ''.join(STATE['defs'])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="DejaVu Sans, sans-serif"><defs>{defs}</defs>'
            f'<rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')


def text(x, y, s, size=14, col=INK, anchor='start', weight='normal', italic=False):
    s = s.replace('&', '&amp;').replace('<', '&lt;')
    return (f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{col}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {"font-style=\"italic\"" if italic else ""}>{s}</text>')


def render_png(svg, path, w, h, scale=1):
    from playwright.sync_api import sync_playwright
    html = f'<html><body style="margin:0;background:#fff">{svg}</body></html>'
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=scale)
        pg.set_content(html)
        pg.screenshot(path=path, full_page=False)
        b.close()
