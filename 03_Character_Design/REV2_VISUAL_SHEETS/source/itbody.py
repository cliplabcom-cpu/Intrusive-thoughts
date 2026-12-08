"""Mini-3D skeleton body: garment cross-section rows, IK limbs, yaw projection. Units = head heights."""
import math
import numpy as np
from itcore import *

D2R = math.pi / 180


def capsule(p0, p1, r0, r1, n=9):
    p0 = np.array(p0, float); p1 = np.array(p1, float)
    d = p1 - p0
    ln = math.hypot(*d) or 1e-6
    ang = math.atan2(d[1], d[0])
    pts = []
    # cap around p1 (from -90 to +90 relative to direction)
    for i in range(n + 1):
        a = ang - math.pi / 2 + math.pi * i / n
        pts.append((p1[0] + r1 * math.cos(a), p1[1] + r1 * math.sin(a)))
    for i in range(n + 1):
        a = ang + math.pi / 2 + math.pi * i / n
        pts.append((p0[0] + r0 * math.cos(a), p0[1] + r0 * math.sin(a)))
    return pts


def limb_poly(P, R, n=8):
    """P screen pts (>=2), R radii px. Smooth single outline with round caps."""
    P = [np.array(p, float) for p in P]
    m = len(P)
    nrm = []
    for i in range(m):
        a = P[max(i - 1, 0)]; b = P[min(i + 1, m - 1)]
        t = b - a; ln = np.linalg.norm(t) or 1
        nrm.append(np.array([-t[1], t[0]]) / ln)
    left = [P[i] + nrm[i] * R[i] for i in range(m)]
    right = [P[i] - nrm[i] * R[i] for i in range(m)]
    def cap(c, nvec, r, outward):
        ang0 = math.atan2(nvec[1], nvec[0])
        pts = []
        for k in range(1, n):
            a = ang0 + math.pi * k / n * (-1 if outward > 0 else 1)
            pts.append((c[0] + r * math.cos(a), c[1] + r * math.sin(a)))
        return pts
    # end cap at last point: from left to right going around the tip
    dend = P[-1] - P[-2]; dend = dend / (np.linalg.norm(dend) or 1)
    dst = P[1] - P[0]; dst = dst / (np.linalg.norm(dst) or 1)
    pts = [tuple(x) for x in left]
    a0 = math.atan2(nrm[-1][1], nrm[-1][0])
    for k in range(1, n):
        a = a0 - math.pi * k / n
        pts.append((P[-1][0] + R[-1] * math.cos(a), P[-1][1] + R[-1] * math.sin(a)))
    pts += [tuple(x) for x in right[::-1]]
    a1 = math.atan2(-nrm[0][1], -nrm[0][0])
    for k in range(1, n):
        a = a1 - math.pi * k / n
        pts.append((P[0][0] + R[0] * math.cos(a), P[0][1] + R[0] * math.sin(a)))
    return pts


def ik2(S, T, l1, l2, pole):
    S = np.array(S, float); T = np.array(T, float); pole = np.array(pole, float)
    v = T - S
    d = np.linalg.norm(v)
    dmax = (l1 + l2) * 0.999
    if d > dmax:
        v = v / d * dmax; d = dmax
    if d < 1e-6:
        v = np.array([0, -1e-3, 0]); d = 1e-3
    u = v / d
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    hh = math.sqrt(max(l1 * l1 - a * a, 0))
    pp = pole - np.dot(pole, u) * u
    pn = np.linalg.norm(pp)
    pp = pp / pn if pn > 1e-6 else np.array([0, 0, 1.0])
    E = S + u * a + pp * hh
    return E, S + v


class Fig:
    def __init__(s, B, H, theta, ox, ground, pose=None):
        s.B = B; s.H = H; s.th = theta * D2R
        s.cT, s.sT = math.cos(s.th), math.sin(s.th)
        s.ox, s.gy = ox, ground
        s.pose = pose or {}
        s.lean = s.pose.get('lean', 0) * D2R
        s.hipy = B['hip_y']
        s.dy = s.pose.get('dy', 0.0)       # crouch (whole upper body drops)
        s.lw = max(1.8, H * 0.03)

    # body-space (X lateral, Y up, Z forward; heads) -> screen
    def up(s, X, Y, Z):
        """upper-body point: apply forward lean about the hip pivot."""
        dy = Y - s.hipy
        c, sn = math.cos(s.lean), math.sin(s.lean)
        Y2 = s.hipy + dy * c - Z * sn
        Z2 = Z * c + dy * sn
        return X + s.pose.get('hip_dx', 0), Y2 + s.dy, Z2 + s.pose.get('hip_dz', 0)

    def scr(s, X, Y, Z):
        x = X * s.cT + Z * s.sT
        z = Z * s.cT - X * s.sT
        return s.ox + x * s.H, s.gy - Y * s.H, z

    def sec_pts(s, a, bf, bb, Yc, n=2.4, upper=True, cx=0.0):
        pts = []
        for p in np.linspace(0, 360, 72, endpoint=False):
            l = p * D2R
            sl, cl = math.sin(l), math.cos(l)
            g = (abs(sl) ** n + abs(cl) ** n) ** (-1 / n)
            lat = a * sl * g + cx
            dep = (bf if cl >= 0 else bb) * cl * g
            if upper:
                X, Y, Z = s.up(lat, Yc, dep)
            else:
                X, Y, Z = lat, Yc, dep
            pts.append(s.scr(X, Y, Z))
        return pts

    def rows_outline(s, rows, n=2.4, upper=True, step=1):
        L, R, ys = [], [], []
        for (Yc, a, bf, bb, *rest) in rows:
            cx = rest[0] if rest else 0.0
            pp = s.sec_pts(a, bf, bb, Yc, n, upper, cx)
            xs = [p[0] for p in pp]
            i = int(np.argmin(xs)); j = int(np.argmax(xs))
            # use y of section centre for outline height (avoid zig-zag)
            yc = np.mean([p[1] for p in pp])
            L.append((min(xs), yc)); R.append((max(xs), yc))
        return L, R

    def torso_d(s, rows, n=2.4, upper=True):
        L, R = s.rows_outline(rows, n, upper)
        pts = L + R[::-1]
        return spline_d(pts, closed=True, k=0.7)

    def limb(s, p0, p1, r0, r1, col, sw=None):
        a = s.scr(*p0); b = s.scr(*p1)
        pts = capsule((a[0], a[1]), (b[0], b[1]), r0 * s.H, r1 * s.H)
        return shape(poly_d(pts), col, sw=sw or s.lw, sh=s.H * 0.05), (a[2] + b[2]) / 2

    def limb3(s, p3, radii, col, sw=None):
        sc = [s.scr(*p) for p in p3]
        pts = limb_poly([(a[0], a[1]) for a in sc], [r * s.H for r in radii])
        return shape(spline_d(pts, closed=True, k=0.55), col, sw=sw or s.lw, sh=s.H * 0.05), sum(a[2] for a in sc) / len(sc)

    def hand(s, wrist, fdir, skin, size, sleeve_dir=None):
        """mitten hand: palm ellipse + thumb along forearm direction (screen space)."""
        w = s.scr(*wrist)
        f3 = np.array(fdir, float)
        e = s.scr(wrist[0] + f3[0], wrist[1] + f3[1], wrist[2] + f3[2])
        dx, dy = e[0] - w[0], e[1] - w[1]
        ln = math.hypot(dx, dy) or 1
        dx, dy = dx / ln, dy / ln
        r = size * s.H
        cx, cy = w[0] + dx * r * 0.7, w[1] + dy * r * 0.7
        ang = math.degrees(math.atan2(dy, dx))
        d = ell(0, 0, r * 0.95, r * 0.75)
        thumb = ell(r * 0.15, -r * 0.72, r * 0.42, r * 0.3)
        g = (f'<g transform="translate({f(cx)},{f(cy)}) rotate({f(ang)})">'
             f'{shape(thumb, skin, sw=s.lw*0.85)}{shape(d, skin, sw=s.lw*0.9, sh=s.H*0.02)}</g>')
        return g, w[2]

    def shoe(s, ankle, toe_dir_z, B):
        sh = B['shoe']
        X, Y, Z = ankle
        L, Wd, Ht = sh['len'], sh['w'], sh['h']
        pts3 = []
        for dx in (-Wd / 2, Wd / 2):
            for (dz, yy) in ((-L * 0.28, 0), (-L * 0.28, Ht), (L * 0.72, 0), (L * 0.55, Ht * 0.9), (L * 0.2, Ht * 1.05)):
                pts3.append((X + dx, 0.0 + yy + sh.get('lift', 0), Z + dz))
        pts = [s.scr(*p)[:2] for p in pts3]
        h = hull(pts)
        d = spline_d(h, closed=True, k=0.9)
        out = shape(d, sh['col'], sw=s.lw, sh=s.H * 0.02)
        # sole band
        solep = []
        for dx in (-Wd / 2, Wd / 2):
            for (dz, yy) in ((-L * 0.28, 0), (-L * 0.28, Ht * 0.28), (L * 0.72, 0), (L * 0.72, Ht * 0.28)):
                solep.append(s.scr(X + dx, yy + sh.get('lift', 0), Z + dz)[:2])
        hs = hull(solep)
        if not STATE['sil'] and sh.get('sole'):
            out += clipped(d, f'<path d="{poly_d(hs)}" fill="{sh["sole"]}" stroke="{INK}" stroke-width="{f(s.lw*0.6)}"/>')
            out += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{f(s.lw)}" stroke-linejoin="round"/>'
        return out, s.scr(X, 0, Z)[2]

    # ---- the whole figure ----
    def draw(s, head_fn, deco_back=None, deco_front=None):
        B, P = s.B, s.pose
        out = []
        lw = s.lw
        # neck
        # shoulders / hips joints
        sx = B['sx']; sy = B['sy']
        hipx = B['leg']['hipx']
        arms = []
        pole_default = {-1: (-0.2, -0.3, -1.0), 1: (0.2, -0.3, -1.0)}
        for side in (-1, 1):
            key = 'handL' if side < 0 else 'handR'
            S3 = s.up(side * sx, sy - B.get('sh_drop', 0.12), 0.0)
            tgt = P.get(key)
            if tgt is None:
                tgt = (side * (sx + B['arm'].get('rest_out', 0.12)), sy - (B['arm']['up'] + B['arm']['lo']) * 0.97, B['arm'].get('rest_z', 0.0))
                T3 = (tgt[0] + P.get('hip_dx', 0), tgt[1] + s.dy, tgt[2])
                if abs(s.lean) > 0:
                    T3 = tuple(np.array(s.up(*tgt)))
            else:
                # target given relative to shoulder in upper-body space
                T3 = (S3[0] + tgt[0] * (side if P.get('mirror_x', True) else 1), S3[1] + tgt[1], S3[2] + tgt[2])
            pole = P.get('poleL' if side < 0 else 'poleR', pole_default[side])
            E, W = ik2(S3, T3, B['arm']['up'], B['arm']['lo'], pole)
            arms.append((side, S3, E, W))
        legs = []
        hy = B['hip_y'] - 0.12 + s.dy * 0.0
        for side in (-1, 1):
            H3 = (side * hipx + P.get('hip_dx', 0), hy + s.dy * 0.0 + P.get('hip_dy', 0), P.get('hip_dz', 0))
            key = 'footL' if side < 0 else 'footR'
            ft = P.get(key, (0.0, 0.0, 0.0))
            ankle_y = B['shoe']['h'] * 0.55 + B['shoe'].get('lift', 0)
            T3 = (side * hipx + ft[0] + P.get('hip_dx', 0), ankle_y + ft[1], ft[2] + P.get('hip_dz', 0))
            K, A = ik2(H3, T3, B['leg']['up'], B['leg']['lo'], P.get('knee_pole', (0, 0, 1.0)))
            legs.append((side, H3, K, A))
        # head anchor (chin centre) in upper space
        neck_top = s.up(P.get('head_dx', 0), B['neck_y'] + B['neck'].get('len', 0.12), P.get('head_dz', B.get('head_dz', 0)))
        parts = []   # (z, svg)
        skin = B['skin']
        # legs
        for side, H3, K, A in legs:
            lc = B['leg']['col']
            lg, z1 = s.limb3([H3, K, A], [B['leg']['r0'], B['leg']['r1'], B['leg']['r2']], lc)
            sh_svg, zs = s.shoe(A, 1, B)
            parts.append((min(z1, zs) - 1, lg + sh_svg))
        # neck
        nb = s.up(0, B['neck_y'] - 0.05, 0.0)
        nt = neck_top
        a = s.scr(*nb); b = s.scr(*nt)
        nc = capsule((a[0], a[1]), (b[0], b[1]), B['neck']['r'] * s.H, B['neck']['r'] * s.H * 0.95)
        parts.append((-0.5, shape(poly_d(nc), skin, sw=lw, sh=s.H * 0.04)))
        # back deco (hood back, backpack, etc.)
        if deco_back:
            for z, sv in deco_back(s):
                parts.append((z, sv))
        # torso
        td = s.torso_d(B['torso'], B.get('torso_n', 2.4))
        tsv = shape(td, B['torso_col'], sw=lw * 1.15, sh=s.H * 0.07)
        if B.get('torso_extra'):
            tsv += B['torso_extra'](s)
        parts.append((0, tsv))
        # arms
        for side, S3, E, W in arms:
            ac = B['arm']['col']
            ab, z1 = s.limb3([S3, E, W], [B['arm']['r0'], B['arm']['r1'], B['arm']['r2']], ac)
            z2 = z1
            s1 = s2 = ''
            fd = (W - E)
            fd = fd / (np.linalg.norm(fd) + 1e-9) * 0.2
            hsv, hz = s.hand(tuple(W), tuple(fd), skin, B['hand']['size'])
            cuff = ''
            parts.append(((z1 + z2) / 2 + 0.002, ab + (B['arm']['cuff'](s, E, W) if B['arm'].get('cuff') else '') + hsv))
        if deco_front:
            for z, sv in deco_front(s):
                parts.append((z, sv))
        parts.sort(key=lambda t: t[0])
        out = ''.join(sv for z, sv in parts)
        # head
        hx, hy_, hz_ = s.scr(*neck_top)
        s.head_anchor = (hx, hy_)
        return out
