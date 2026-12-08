from sheetlib import *
import poses as PZ

W, Hh = 2800, 1940

def figure_views(ch, views, GY, Hpx, x0, dx, pose=None, ex=None, gap=False, sil=False, labels=True, label_y=None):
    out = ''
    for i, (th, lab) in enumerate(views):
        cx = x0 + i * dx
        out += figure(ch, th, cx, GY, Hpx, pose=pose, ex=ex, gap=gap, sil=sil)
        if labels:
            out += label(cx, label_y or GY + 34, lab, 20, MUTE, 'middle', 'bold')
    return out

def guides(ch, GY, Hpx, x0, x1):
    B = ch['body']; sp = ch['head']
    heads = B['heads']
    top = GY - heads * Hpx
    out = ''
    items = [(top, 'top of head'), (top + sp['eye']['y'] * Hpx, 'eye line'), (GY - (heads - 1) * Hpx, 'chin'), (GY - B['hip_y'] * Hpx, 'hip / crotch'), (GY, 'ground')]
    for y, t in items:
        out += hline(y, x0, x1)
        out += label(x0 + 4, y - 5, t, 13, '#8A8570')
    return out

def pill(x, y, text_, col='#FFF3E0'):
    w = 14 + 9.2 * len(text_)
    return f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="13" fill="{col}" stroke="{INK}" stroke-width="1.5"/>' + label(x + 10, y + 18, text_, 14, INK, weight='bold'), w

def model_sheet(key, title, code, exprs, poses, palette, notes, fname, ex_theta=0, extra_row=None, cap_note=None, turn_pose=None, bg_desc=None, skew=0.0, turn_ex=None, gap=False):
    ch = CAST[key]()
    ch['skew'] = skew; ch['gap'] = gap
    B = ch['body']
    out = rect(0, 0, W, Hh, PAPER, PAPER, 0, 0) + title_bar(W, title, 'Model sheet: turnaround (front, three-quarter, side, back; right-facing and left-facing) / expressions / poses / silhouettes / palette', code)
    # --- turnaround panel
    out += rect(24, 108, W - 48, 720)
    out += label(44, 140, 'TURNAROUND: neutral standing pose at one scale. Left-facing views are true rotations of the head model (never mirrored).', 20, INK, weight='bold')
    GY = 790; heads = B['heads']
    Hpx = 585 / heads
    out += guides(ch, GY, Hpx, 40, W - 40)
    views = [(0, 'FRONT'), (40, '3/4 RIGHT-FACING'), (90, 'SIDE RIGHT-FACING'), (180, 'BACK'), (-40, '3/4 LEFT-FACING'), (-90, 'SIDE LEFT-FACING')]
    pose = turn_pose if turn_pose is not None else PZ.make(B, 'neutral')
    E = lib(skew=ch.get('skew', 0.03))
    out += figure_views(ch, views, GY, Hpx, 250, 460, pose=pose, ex=turn_ex or E['smile'], gap=ch.get('gap', False))
    # --- expressions
    out += rect(24, 846, W - 48, 470)
    out += label(44, 878, 'EXPRESSION SHEET (heads at one scale, same character in every cell)', 20, INK, weight='bold')
    n = len(exprs); cw = (W - 80) / n
    HE = 215
    for i, (lab, ex, th, gp) in enumerate(exprs):
        cx = 40 + cw * (i + 0.5)
        top = 925
        out += bust(ch, th, cx, top, HE * ch.get('hs', 1.0) if False else HE, ex=ex, gap=gp, clipbox=(cx - cw / 2 + 6, top - 52, cw - 12, 330))
        out += label(cx, 1290, lab, 16, INK, 'middle', 'bold')
    # --- poses + silhouette + palette
    out += rect(24, 1334, W - 48, Hh - 1334 - 24)
    out += label(44, 1366, 'KEY POSES / SILHOUETTES / PALETTE', 20, INK, weight='bold')
    GY2 = 1830; H2 = 400 / heads
    px = 130; SP = 255
    def lab2(x, y, t, size=13):
        words = t.split(' '); l1 = ''; l2 = ''
        for w_ in words:
            if len(l1) + len(w_) < 22 and not l2: l1 += (' ' if l1 else '') + w_
            else: l2 += (' ' if l2 else '') + w_
        o = label(x, y, l1, size, INK, 'middle', 'bold')
        if l2: o += label(x, y + 17, l2, size, INK, 'middle', 'bold')
        return o
    for i, (lab, pname, th, ex) in enumerate(poses):
        p = PZ.make(B, pname) if isinstance(pname, str) else pname
        out += figure(ch, th, px + i * SP, GY2, H2, pose=p, ex=ex or E['smile'], gap=ch.get('gap', False))
        out += lab2(px + i * SP, GY2 + 26, lab)
    sx0 = px + len(poses) * SP - 60
    for j, (th, lab) in enumerate([(0, 'FRONT SILHOUETTE'), (90, 'SIDE SILHOUETTE')]):
        out += figure(ch, th, sx0 + 110 + j * 200, GY2, H2, pose=PZ.make(B, 'neutral'), sil=True)
        out += lab2(sx0 + 110 + j * 200, GY2 + 26, lab)
    pxl = sx0 + 420
    out += label(pxl, 1400, 'PALETTE (base / shade; Bible section 4)', 16, INK, weight='bold')
    for i, (nm, pair) in enumerate(palette):
        col = i // 5
        out += swatch(pxl + col * 300, 1418 + (i % 5) * 52, nm, pair, 36)
    nx = pxl
    out += rect(nx - 10, 1690, W - nx - 14, 190, '#FFFDF5', GRID, 1.5)
    out += label(nx, 1714, 'DESIGN NOTES', 15, INK, weight='bold')
    for i, t in enumerate(notes[:7]):
        out += label(nx, 1738 + i * 22, '- ' + t, 13, '#2A2A33')
    out += label(40, Hh - 40, EXTRA_FOOT + '  Not approved; the creative director decides.', 13, MUTE, italic=True)
    svg = svg_doc(W, Hh, out, PAPER)
    render_png(svg, fname, W, Hh, 1)
    return ch
