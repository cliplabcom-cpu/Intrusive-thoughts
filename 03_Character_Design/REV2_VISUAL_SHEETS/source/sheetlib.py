import sys; sys.path.insert(0,'.')
from itchars2 import *
from itexp import lib

PAPER = '#F6F3EA'; PANEL = '#FFFFFF'; GRID = '#C9C4B4'; MUTE = '#6A6A74'

def bust(ch, theta, cx, top, H, ex=None, w=None, h=None, gap=False, sil=False, pose=None, clipbox=None):
    heads = ch['body']['heads']
    gy = top + heads * H * 1.0 - (H * (1 - 1) )  # head top at 'top'
    # head height in figure == H*hs; chin is at (heads-1)*H above ground
    svg = figure(ch, theta, cx, gy, H, pose=pose or {}, ex=ex, gap=gap, sil=sil)
    if clipbox:
        x, y, ww, hh = clipbox
        svg = clipped(poly_d([(x, y), (x + ww, y), (x + ww, y + hh), (x, y + hh)]), svg)
    return svg

def rect(x, y, w, h, fill=PANEL, stroke=GRID, sw=2, rx=8):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def label(x, y, s, size=20, col=INK, anchor='start', weight='normal', italic=False):
    return text(x, y, s, size, col, anchor, weight, italic)

def hline(y, x0, x1, col='#B9B3A0', dash='6 5', w=1.2):
    return f'<line x1="{x0}" x2="{x1}" y1="{y}" y2="{y}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"/>'

def swatch(x, y, name, pair, size=44):
    base, shade = pair
    out = f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="{base}" stroke="{INK}" stroke-width="2"/>'
    if shade != base:
        out += f'<rect x="{x+size}" y="{y}" width="{size*0.55}" height="{size}" fill="{shade}" stroke="{INK}" stroke-width="2"/>'
    out += label(x + size * 1.65 + 8, y + size * 0.42, name, 15, INK, weight='bold')
    out += label(x + size * 1.65 + 8, y + size * 0.85, base + ('' if shade == base else ' / ' + shade), 13, MUTE)
    return out

def title_bar(W, title, sub, code):
    out = f'<rect x="0" y="0" width="{W}" height="86" fill="{INK}"/>'
    out += label(34, 38, 'INTRUSIVE THOUGHTS', 18, '#F4EEDF', weight='bold')
    out += label(34, 70, title, 30, '#FFFFFF', weight='bold')
    out += label(W - 34, 36, 'REV2 DRAFT: NOT APPROVED. Vector draft art for creative review.', 16, '#FFB27A', 'end', 'bold')
    out += label(W - 34, 62, sub, 15, '#D6D2C4', 'end')
    out += label(W - 34, 80, code, 13, '#9A9AA6', 'end')
    return out

EXTRA_FOOT = 'Heads are rotated, never mirrored. Light from upper-left; one cel-shade tone per fill. No gradients, no cyan.'
