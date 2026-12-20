"""Stage 3D props and comic FX drawn in the project style (INK outline, flat fills, one palette; no cyan, no gradients)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *
import itchars2 as c2
from ithead import Head
INKC = INK
def pack(x, y, rot=0, s=1.0, strap=True):
    """backpack prop, 3/4 view, anchored at its top-centre (x,y); 62x190 px at s=1 (rig pack is 1.0 x 2.4 heads wide/tall, 0.4 deep)."""
    w, h = 62 * s, 190 * s; lw = 3 * s
    col, shd = C["CHARCOAL"]
    d = f'M{-w/2},{12*s} Q{-w/2},0 {-w*0.3},0 L{w*0.3},0 Q{w/2},0 {w/2},{12*s} L{w/2},{h-14*s} Q{w/2},{h} {w*0.3},{h} L{-w*0.3},{h} Q{-w/2},{h} {-w/2},{h-14*s} Z'
    o = f'<path d="{d}" fill="{col}" stroke="{INKC}" stroke-width="{lw}" stroke-linejoin="round"/>'
    o += f'<path d="M{w*0.12},2 L{w/2-1},{12*s} L{w/2-1},{h-14*s} Q{w/2-1},{h-2} {w*0.3},{h-2} L{w*0.05},{h-2} Z" fill="{shd}" opacity="1"/>'
    o += f'<path d="M{-w*0.34},{h*0.52} L{w*0.34},{h*0.52} L{w*0.3},{h*0.9} L{-w*0.3},{h*0.9} Z" fill="{col}" stroke="{INKC}" stroke-width="{lw*0.8}" stroke-linejoin="round"/>'
    o += f'<path d="M{-w*0.16},0 Q{-w*0.16},{-18*s} 0,{-18*s} Q{w*0.16},{-18*s} {w*0.16},0" fill="none" stroke="{INKC}" stroke-width="{lw*1.3}" stroke-linecap="round"/>'
    if strap: o += f'<path d="M{-w*0.3},{h*0.2} Q{-w*0.62},{h*0.5} {-w*0.34},{h*0.84}" fill="none" stroke="{INKC}" stroke-width="{lw*2.2}" stroke-linecap="round"/><path d="M{-w*0.3},{h*0.2} Q{-w*0.62},{h*0.5} {-w*0.34},{h*0.84}" fill="none" stroke="{col}" stroke-width="{lw*1.2}" stroke-linecap="round"/>'
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})">{o}</g>'
def cap(x, y, rot=0, size=115, theta=40):
    """detachable cap prop exactly as the REV2 cap-prop sheet (Head + cap_parts)."""
    h = Head(size, c2.HS_BULLY, theta, x, y - size * 0.26, lw=max(2.0, size * 0.035))
    crown, brim = c2.cap_parts(h, {})
    return f'<g transform="rotate({rot:.1f} {x:.1f} {y:.1f})">{crown + brim}</g>'
def burst(x, y, r=60, n=10, rot=0, col="#FFFDF5", text=None, ts=26):
    pts = []
    for i in range(2 * n):
        a = (i / (2 * n)) * 2 * math.pi + rot * math.pi / 180; rr = r if i % 2 == 0 else r * 0.55
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    o = f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{col}" stroke="{INKC}" stroke-width="5" stroke-linejoin="round"/>'
    if text: o += f'<text x="{x:.1f}" y="{y+ts*0.35:.1f}" font-size="{ts}" font-weight="bold" text-anchor="middle" fill="{INKC}" font-family="DejaVu Sans">{text}</text>'
    return o
def star(x, y, r=14, rot=0):
    pts = []
    for i in range(10):
        a = i * math.pi / 5 - math.pi / 2 + rot * math.pi / 180; rr = r if i % 2 == 0 else r * 0.42
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{C["GOLD"][0]}" stroke="{INKC}" stroke-width="3" stroke-linejoin="round"/>'
def spiral(x, y, r=26, turns=2.2, rot=0):
    pts = [(x + r * (i / 40) * math.cos(rot * math.pi / 180 + i / 40 * turns * 2 * math.pi), y + r * 0.5 * (i / 40) * math.sin(rot * math.pi / 180 + i / 40 * turns * 2 * math.pi)) for i in range(41)]
    return f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{INKC}" stroke-width="4" stroke-linecap="round"/>'
def speed(x0, y0, x1, y1, n=3, gap=14, w=4):
    o = ""
    for i in range(n):
        dy = (i - (n - 1) / 2) * gap
        o += f'<line x1="{x0:.1f}" y1="{y0+dy:.1f}" x2="{x1:.1f}" y2="{y1+dy:.1f}" stroke="{INKC}" stroke-width="{w}" stroke-linecap="round"/>'
    return o
def sfx_text(x, y, s, size=40, rot=0, col="#FFFDF5"):
    s = s.replace("&", "&amp;")
    return (f'<g transform="rotate({rot} {x:.1f} {y:.1f})"><text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="900" text-anchor="middle" font-family="DejaVu Sans" '
            f'fill="{col}" stroke="{INKC}" stroke-width="{size*0.2:.1f}" paint-order="stroke" stroke-linejoin="round">{s}</text></g>')
def finger(x, y, ang=0, s=1.0, skin=C["SKIN1"]):
    """cocked index finger (curled behind the thumb) drawn on the bully's fist; pointing along ang (deg, 0 = +x)."""
    f_ = f'<ellipse cx="{14*s}" cy="0" rx="{15*s}" ry="{6.5*s}" fill="{skin[0]}" stroke="{INKC}" stroke-width="{3*s}"/>'
    th = f'<ellipse cx="{4*s}" cy="{-3*s}" rx="{9*s}" ry="{6*s}" fill="{skin[0]}" stroke="{INKC}" stroke-width="{3*s}"/>'
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">{f_}{th}</g>'
