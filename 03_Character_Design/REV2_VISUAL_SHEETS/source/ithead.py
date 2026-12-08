"""Head model: row-profile superellipse head with true yaw projection.
theta>0 turns the face toward the viewer's RIGHT. lam>0 = viewer's right on the front view.
Features are placed by (lam, y) material coordinates, so an identity feature (e.g. tuft at lam=-25)
stays on the same side of the face in every view, and heads are never mirrored.
"""
import math
import numpy as np
from itcore import *

D2R = math.pi / 180


def _smooth(a, k=7):
    p = k // 2
    ap = np.pad(a, (p, p), mode='edge')
    return np.convolve(ap, np.ones(k) / k, mode='valid')


class Head:
    def __init__(s, H, spec, theta, cx, ytop, lw=None, tilt=0.0):
        s.H = H
        s.sp = spec
        s.th = theta * D2R
        s.cT, s.sT = math.cos(s.th), math.sin(s.th)
        s.cx, s.yt = cx, ytop
        s.lw = lw or max(1.6, H * 0.03)
        s.tilt = tilt
        keys = np.array(spec['rows'], float)
        s.Y = np.linspace(0, 1, 160)
        s.A = _smooth(np.interp(s.Y, keys[:, 0], keys[:, 1]))
        s.BF = _smooth(np.interp(s.Y, keys[:, 0], keys[:, 2]))
        s.BB = _smooth(np.interp(s.Y, keys[:, 0], keys[:, 3]))
        s.n = spec.get('n', 2.6)

    # ---- geometry ----
    def ab(s, y):
        y = min(max(y, 0), 1)
        return (float(np.interp(y, s.Y, s.A)), float(np.interp(y, s.Y, s.BF)), float(np.interp(y, s.Y, s.BB)))

    def _sec(s, lam, a, bf, bb, grow=0.0):
        l = lam * D2R
        sl, cl = math.sin(l), math.cos(l)
        n = s.n
        g = (abs(sl) ** n + abs(cl) ** n) ** (-1 / n)
        b = bf if cl >= 0 else bb
        return (a + grow) * sl * g, (b + grow) * cl * g

    def surf(s, lam, y, grow=0.0):
        a, bf, bb = s.ab(y)
        lat, dep = s._sec(lam, a, bf, bb, grow)
        x = lat * s.cT + dep * s.sT
        z = dep * s.cT - lat * s.sT
        return s.cx + x * s.H, s.yt + y * s.H, z

    def P(s, lam, y, grow=0.0):
        x, yy, z = s.surf(lam, y, grow)
        x1, _, _ = s.surf(lam + 1.5, y, grow)
        x0, _, _ = s.surf(lam - 1.5, y, grow)
        a = s.ab(y)[0]
        k = abs(x1 - x0) / (3 * D2R * a * s.H + 1e-9)
        return x, yy, z, max(min(k, 1.2), 0.0)

    def pt(s, lat, y, dep):
        """3D point (lat,dep in head units) -> screen."""
        x = lat * s.cT + dep * s.sT
        z = dep * s.cT - lat * s.sT
        return s.cx + x * s.H, s.yt + y * s.H, z

    def outline(s):
        L, R = [], []
        phis = np.linspace(0, 360, 120, endpoint=False)
        for y, a, bf, bb in zip(s.Y, s.A, s.BF, s.BB):
            xs = []
            for p in phis:
                lat, dep = s._sec(p, a, bf, bb)
                xs.append(lat * s.cT + dep * s.sT)
            L.append(min(xs)); R.append(max(xs))
        L = np.array(L); R = np.array(R)
        pts = []
        idx = list(range(0, 160, 4)) + [159]
        for i in idx:
            pts.append((s.cx + L[i] * s.H, s.yt + s.Y[i] * s.H))
        for i in reversed(idx):
            pts.append((s.cx + R[i] * s.H, s.yt + s.Y[i] * s.H))
        return pts

    def outline_grown(s, grow, extra_top=0.0, ytop_fade=0.35):
        pts = np.array(s.outline(), float)
        n = len(pts)
        cxy = pts.mean(axis=0)
        out = []
        for i in range(n):
            a = pts[(i - 1) % n]; b = pts[(i + 1) % n]
            t = b - a
            ln = math.hypot(*t) or 1
            nx, ny = t[1] / ln, -t[0] / ln
            # orient outward
            if (pts[i][0] - cxy[0]) * nx + (pts[i][1] - cxy[1]) * ny < 0:
                nx, ny = -nx, -ny
            yfrac = (pts[i][1] - s.yt) / s.H
            g = grow * s.H
            if extra_top and yfrac < ytop_fade:
                g += extra_top * s.H * (1 - max(yfrac, 0) / ytop_fade)
            out.append((pts[i][0] + nx * g, pts[i][1] + ny * g))
        return out

    def ring_arc(s, yfun, n=61, grow=0.0):
        """visible arc of a ring at height yfun(lam) -> list of screen points left to right."""
        c0 = -math.degrees(s.th)
        pts = []
        for lam in np.linspace(c0 - 90, c0 + 90, n):
            x, y, z, _ = s.P(lam, yfun(lam), grow)
            pts.append((x, y))
        return pts

    def region_above(s, yfun, grow=0.0, big=None):
        big = big or s.H * 1.5
        arc = s.ring_arc(yfun, grow=grow)
        x0, y0 = arc[0]; x1, y1 = arc[-1]
        top = s.yt - big
        return poly_d([(x0 - big * 0.4, y0)] + arc + [(x1 + big * 0.4, y1), (x1 + big * 0.4, top), (x0 - big * 0.4, top)])

    def region_below(s, yfun, grow=0.0, big=None):
        big = big or s.H * 1.5
        arc = s.ring_arc(yfun, grow=grow)
        x0, y0 = arc[0]; x1, y1 = arc[-1]
        bot = s.yt + s.H + big
        return poly_d([(x0 - big * 0.4, y0)] + arc + [(x1 + big * 0.4, y1), (x1 + big * 0.4, bot), (x0 - big * 0.4, bot)])

    # ---- feature drawing ----
    def eye(s, side, ex, skin):
        sp = s.sp['eye']
        lam = side * sp['le']
        y = sp['y'] + ex.get('eye_dy', 0)
        x, yy, z, k = s.P(lam, y)
        if z < 0.02 or abs(s.th) > 2.2:
            return ''
        k = max(k, 0.42 if z > 0.1 else 0.22)
        o = ex.get('eyeL' if side < 0 else 'eyeR', ex.get('eye', 1.0))
        ew = sp['w'] * s.H * k
        eh = sp['h'] * s.H
        lw = s.lw
        out = []
        look = ex.get('look', (0, 0))
        lid = ex.get('lid', sp.get('lid', 0.0))          # heavy resting lid (0..1)
        if o <= 0.08:
            # closed: curved line
            curve = ex.get('closed_curve', 0.45)
            pts = [(x - ew, yy), (x, yy + eh * curve), (x + ew, yy)]
            return line(pts, lw * 1.1)
        ry = eh * min(o, 1.3)
        base = ell(x, yy, ew, ry)
        out.append(f'<path d="{base}" fill="#FFFFFF" stroke="{INK}" stroke-width="{f(lw*0.8)}"/>')
        # iris + pupil
        pr = sp['pupil'] * s.H * ex.get('pupil', 1.0)
        gx = look[0] * ew * 0.55
        gy = look[1] * ry * 0.5
        px, py = x + gx, yy + gy
        pw = pr * max(k, 0.55)
        pc = ex.get('pupil_col', IRIS)
        body = (f'<ellipse cx="{f(px)}" cy="{f(py)}" rx="{f(pw*1.05)}" ry="{f(pr*1.05)}" fill="{pc}"/>'
                f'<ellipse cx="{f(px)}" cy="{f(py)}" rx="{f(pw*0.6)}" ry="{f(pr*0.62)}" fill="{INK}"/>')
        if not ex.get('no_glint'):
            body += f'<circle cx="{f(px - pw*0.3)}" cy="{f(py - pr*0.35)}" r="{f(pr*0.2)}" fill="#FFFFFF"/>'
        # lid cover (skin colour) from the top
        cover = ''
        if lid > 0.01:
            cover = (f'<rect x="{f(x-ew-2)}" y="{f(yy-ry-2)}" width="{f(ew*2+4)}" height="{f(ry*2*lid+2)}" '
                     f'fill="{skin}" stroke="none"/>'
                     f'<line x1="{f(x-ew)}" x2="{f(x+ew)}" y1="{f(yy-ry+ry*2*lid)}" y2="{f(yy-ry+ry*2*lid)}" '
                     f'stroke="{INK}" stroke-width="{f(lw*0.95)}"/>')
        out.append(clipped(base, body + cover))
        out.append(f'<path d="{base}" fill="none" stroke="{INK}" stroke-width="{f(lw*0.9)}"/>')
        # upper lash accent for flagged eyes
        if sp.get('lash'):
            sx = 1 if side > 0 else -1
            out.append(line([(x - ew * 0.9, yy - ry * 0.3), (x - ew * 1.1, yy - ry * 0.9), (x - ew * 0.5, yy - ry * 1.15)], lw * 0.9)
                       if False else '')
            out.append(f'<path d="M{f(x-ew)},{f(yy-ry*0.1)} Q{f(x)},{f(yy-ry*1.5)} {f(x+ew)},{f(yy-ry*0.1)}" fill="none" stroke="{INK}" stroke-width="{f(lw*1.5)}" stroke-linecap="round"/>')
            # lash flick on the outer corner
            ox = x + sx * ew
            out.append(f'<path d="M{f(ox)},{f(yy-ry*0.1)} l{f(sx*ew*0.45)},{f(-ry*0.55)}" stroke="{INK}" stroke-width="{f(lw*1.2)}" stroke-linecap="round"/>')
        return ''.join(out)

    def brow(s, side, ex, hair):
        sp = s.sp['brow']
        key = 'browL' if side < 0 else 'browR'
        dy, ang, bend = ex.get(key, (0, 0, 0))
        rest = sp.get('rest_dy', 0) if side > 0 else 0   # viewer's-right brow sits higher at rest: rest_dy negative
        y0 = sp['y'] + dy + rest
        li, lo = sp['inner'], sp['outer']
        n = 6
        pts, widths = [], []
        for i in range(n):
            t = i / (n - 1)
            lam = side * (li + (lo - li) * t)
            yy = y0 + ang * (0.5 - t) * sp['len_y'] - bend * 4 * t * (1 - t) * sp.get('arch', 0.02) * 1 + sp.get('droop', 0.0) * t
            x, ypx, z, k = s.P(lam, yy, grow=0.004)
            pts.append((x, ypx))
            widths.append(sp['th'] * s.H * (1.0 - 0.62 * t ** 1.3) * (0.45 + 0.55 * max(k, 0.2)) * 0.5 * (1.15 if t < 0.2 else 1))
        if s.P(side * (li + lo) / 2, y0)[2] < 0.0:
            return ''
        if STATE['sil']:
            return ''
        d = ribbon(pts, widths)
        return f'<path d="{d}" fill="{hair}" stroke="{INK}" stroke-width="{f(s.lw*0.7)}" stroke-linejoin="round"/>'

    def nose(s, skin, shade, ex=None):
        sp = s.sp['nose']
        yb, yn, ln, w = sp['yb'], sp['y'], sp['len'], sp['w']
        a, bf, bb = s.ab(yn)
        tipd = bf + ln
        if abs(s.sT) < 0.18 and s.cT > 0:
            # front: comma + nostril hint
            x, y, z = s.pt(0, yn, bf)
            r = w * s.H
            d = (f'M{f(x-r)},{f(y)} Q{f(x-r*0.2)},{f(y+r*0.85)} {f(x+r*0.6)},{f(y+r*0.4)} '
                 f'Q{f(x+r*1.15)},{f(y+r*0.2)} {f(x+r*1.0)},{f(y-r*0.35)}')
            sh = line([(x - r * 1.0, y - r * 0.55), (x - r * 0.15, y - r * 0.7)], s.lw * 0.5) if False else ''
            return (f'<path d="M{f(x-r*0.9)},{f(y-r*0.1)} Q{f(x-r*0.1)},{f(y+r*0.95)} {f(x+r*0.85)},{f(y-r*0.2)}" '
                    f'fill="none" stroke="{INK}" stroke-width="{f(s.lw*0.8)}" stroke-linecap="round"/>'
                    f'<ellipse cx="{f(x+r*0.1)}" cy="{f(y-r*0.15)}" rx="{f(r*0.8)}" ry="{f(r*0.65)}" fill="{shade}" opacity="0.55"/>')
        if abs(s.th) > 2.2:
            return ''
        side = -sgn(s.sT)
        b0 = s.pt(0, yb, bf * 0.97)
        tip = s.pt(0, yn - 0.008, tipd)
        und = s.pt(0, yn + 0.02, tipd - ln * 0.8)
        alb = s.pt(side * w * 1.1, yn + 0.022, bf + ln * 0.05)
        alt = s.pt(side * w * 0.9, yn - 0.03, bf + ln * 0.02)
        tt = s.pt(0, yn - 0.035, tipd - ln * 0.25)
        d = spline_d([b0[:2], tt[:2], tip[:2], und[:2], alb[:2], alt[:2]], closed=True, k=0.8)
        nx, ny, _ = s.pt(side * w * 0.5, yn + 0.012, bf + ln * 0.3)
        nostril = f'<ellipse cx="{f(nx)}" cy="{f(ny)}" rx="{f(s.H*0.011)}" ry="{f(s.H*0.007)}" fill="{INK}"/>'
        return shape(d, (skin, shade), sw=s.lw * 0.9, sh=s.H * 0.012) + nostril

    def ear(s, side, skin, shade, front):
        sp = s.sp['ear']
        lam = side * 90
        a, bf, bb = s.ab(sp['y'])
        lat = side * (a + sp['out'] * 0.35)
        x, y, z = s.pt(lat, sp['y'], -0.02)
        facing = -side * s.sT  # >0 means ear faces viewer
        if (facing > 0.25) != front:
            return ''
        if facing < -0.55 and False:
            return ''
        outw = sp['out'] * abs(s.cT) + sp['w'] * abs(s.sT) * 0.9
        rx = max(outw * s.H, s.H * 0.02)
        ry = sp['h'] * s.H * 0.5
        # outward shift for the handle look when seen from the front
        sh_x = side * sp['out'] * s.H * 0.3 * abs(s.cT)
        d = ell(x + sh_x, y, rx, ry, 0)
        out = shape(d, (skin, shade), sw=s.lw * 0.9, sh=s.H * 0.012)
        if front and abs(s.sT) > 0.35:
            out += line([(x + sh_x - rx * 0.3, y - ry * 0.4), (x + sh_x + rx * 0.2, y), (x + sh_x - rx * 0.2, y + ry * 0.5)], s.lw * 0.45)
        return out

    def mouth(s, ex, skin, tooth_gap=None):
        sp = s.sp['mouth']
        m = ex.get('mouth', {})
        w = m.get('w', sp['w']) * (1 + 0.9 * s.sT * s.sT)
        ym = sp['y'] + m.get('dy', 0)
        c = m.get('curve', 0.012)       # corner lift (smile) in H
        sk = m.get('skew', 0.0)          # + = viewer's-right corner higher
        op = m.get('open', 0.0)
        shift = m.get('shift', 0.0)      # lateral shift in degrees (smirk off-centre)
        pw = m.get('pow', 0.7)
        if abs(s.sT) > 0.85:
            op = min(op, 0.012 * 0)
        N = 17
        up, lo = [], []
        for i in range(N):
            t = -1 + 2 * i / (N - 1)
            lam = t * w + shift
            yu = ym - c * t * t - sk * t * 0.5 + m.get('lipdrop', 0) * (1 - t * t)
            x, y, z, k = s.P(lam, yu, grow=0.002)
            up.append((x, y, z))
            yl = yu + op * (max(1 - t * t, 0) ** pw)
            x2, y2, z2, _ = s.P(lam, yl, grow=0.002)
            lo.append((x2, y2))
        if abs(s.th) > 2.2:
            return ''
        upp = [(u[0], u[1]) for u in up]
        lw = s.lw
        if op <= 0.002:
            return line(upp, lw * 1.05)
        d = poly_d(upp + lo[::-1])
        out = [f'<path d="{d}" fill="{MOUTHIN}" stroke="none"/>']
        inner = ''
        if m.get('tongue', True) and op > 0.03:
            # tongue: ellipse low in the mouth
            midx = (up[N // 2][0]); midy = lo[N // 2][1]
            inner += f'<ellipse cx="{f(midx + (m.get("tongue_dx",0))*s.H)}" cy="{f(midy)}" rx="{f(abs(up[-1][0]-up[0][0])*0.28)}" ry="{f((lo[N//2][1]-up[N//2][1])*0.55)}" fill="{TONGUE}"/>'
        th = m.get('teeth', 0)           # upper teeth band height (H)
        if th > 0:
            band = [(u[0], u[1]) for u in up] + [(u[0], u[1] + th * s.H * (1 - 0.6 * abs(-1 + 2 * i / (N - 1)) ** 2)) for i, u in enumerate(up)][::-1]
            inner += f'<path d="{poly_d(band)}" fill="{TEETH}" stroke="none"/>'
            if tooth_gap is not None:
                # gap: viewer's-right of mouth centre, on the high side of the grin
                gl = tooth_gap
                gx, gy, gz, gk = s.P(shift + gl * w, ym - c * gl * gl - sk * gl * 0.5, grow=0.002)
                gw = s.H * 0.036 * max(gk, 0.3)
                if gz > 0.0:
                    inner += f'<rect x="{f(gx-gw/2)}" y="{f(gy-2)}" width="{f(gw)}" height="{f(th*s.H*0.95+3)}" fill="{MOUTHIN}"/>'
            tl = m.get('teeth_lo', 0)
            if tl > 0:
                band2 = [(l[0], l[1] - tl * s.H * (1 - 0.6 * abs(-1 + 2 * i / (N - 1)) ** 2)) for i, l in enumerate(lo)] + lo[::-1]
                inner += f'<path d="{poly_d(band2)}" fill="{TEETH}" stroke="none"/>'
        out.append(clipped(d, inner))
        out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{f(lw*1.0)}" stroke-linejoin="round"/>')
        return ''.join(out)
