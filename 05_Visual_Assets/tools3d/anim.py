"""Stage 3D: keyframe animation of the REV2 rig for BG2 S15-S25. Pose params interpolate numerically; contact-critical
hand targets are given in SCREEN coordinates ('abs') and solved to shoulder-relative IK targets every frame.
Every frame records how far each abs target was missed (reach shortfall) so contact claims are measured, not assumed."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *
import bg2_poses as BP
import itbody, itchars2 as c2
from ithead import Head
D2R = math.pi / 180
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def lerp(a, b, u):
    if isinstance(a, (tuple, list)): return tuple(lerp(x, y, u) for x, y in zip(a, b))
    return a + (b - a) * u
BODY = {"teen16": BP.TB, "bully": BP.BB}
POSE0 = {"teen16": BP.tp(), "bully": BP.bp()}
DEF = dict(lean=0, dy=0, hip_dx=0, hip_dz=0, hip_dy=0, head_yaw=0, tilt=0, footL=(0, 0, 0), footR=(0, 0, 0))

def abs_to_rel(who, theta, x, gy, ppm, pose, side, tx, ty):
    """screen target (tx,ty) -> shoulder-relative hand target in heads (lateral 0), for a figure with the given pose."""
    B = BODY[who]; H = hpx(who, ppm)
    fg = itbody.Fig(B, H, theta, x, gy, pose)
    S3 = fg.up(side * B["sx"], B["sy"] - B.get("sh_drop", 0.12), 0.0)
    sx, sy, _ = fg.scr(*S3)
    sT = math.sin(theta * D2R); cT = math.cos(theta * D2R)
    # screen dx = X*cT + Z*sT ; take X=0 (pure side view targets); for |sT|<0.5 use X instead
    if abs(sT) >= 0.5: X, Z = 0.0, (tx - sx) / (H * sT)
    else: Z, X = 0.0, (tx - sx) / (H * cT)
    Y = (sy - ty) / H
    return (X * side * (1 if True else 1), Y, Z), (sx, sy)

def interp_pose(a, b, u, who):
    out = {}
    for k in set(a) | set(b):
        va = a.get(k, DEF.get(k)); vb = b.get(k, DEF.get(k))
        if va is None or vb is None: out[k] = va if vb is None else vb; continue
        out[k] = lerp(va, vb, u) if not isinstance(va, str) else va
    return out

class Key:
    def __init__(s, t, x=None, theta=None, pose=None, ex=None, rot=0.0, lift=0.0, abs=None, mode="e", **extra):
        s.t, s.x, s.theta, s.pose, s.ex, s.rot, s.lift, s.abs, s.mode, s.extra = t, x, theta, pose or {}, ex, rot, lift, abs or {}, mode, extra

class Track:
    def __init__(s, who, keys, ppm=330, gy=860): s.who, s.keys, s.ppm, s.gy = who, sorted(keys, key=lambda k: k.t), ppm, gy
    def at(s, t):
        K = s.keys
        if t <= K[0].t: i = 0; u = 0.0
        elif t >= K[-1].t: i = len(K) - 2 if len(K) > 1 else 0; u = 1.0
        else:
            i = max(j for j in range(len(K)) if K[j].t <= t); u = (t - K[i].t) / max(1e-6, K[i + 1].t - K[i].t)
        a, b = K[i], K[min(i + 1, len(K) - 1)]
        if a.mode == "h": u = 0.0
        else: u = ease(u) if a.mode == "e" else u
        o = dict(x=lerp(a.x, b.x, u), theta=lerp(a.theta, b.theta, u), rot=lerp(a.rot, b.rot, u), lift=lerp(a.lift, b.lift, u),
                 pose=interp_pose(a.pose, b.pose, u, s.who), ex=(a.ex if u < 0.5 else b.ex), nopack=(a.extra.get("nopack", False) if u < 0.5 else b.extra.get("nopack", False)))
        ab = {}
        for h in ("handL", "handR"):
            def _ab(v): return v
            if h in a.abs and h in b.abs and isinstance(a.abs[h][0], str) != isinstance(b.abs[h][0], str): ab[h] = a.abs[h] if u < 0.5 else b.abs[h]
            elif h in a.abs and h in b.abs and isinstance(a.abs[h][0], str): ab[h] = (a.abs[h][0],) + lerp(a.abs[h][1:], b.abs[h][1:], u)
            elif h in a.abs and h in b.abs: ab[h] = lerp(a.abs[h], b.abs[h], u)
            elif h in a.abs and u < 0.5: ab[h] = a.abs[h]
            elif h in b.abs and u >= 0.5: ab[h] = b.abs[h]
        o["abs"] = ab; o["extra"] = {k: (a.extra[k] if u < 0.5 else b.extra.get(k, a.extra[k])) for k in a.extra}
        return o
    def draw(s, t, link=None):
        """link = {'head': (x,y)} of the OTHER figure; an abs target ('head', dx, dy) is relative to that head anchor (skipped when link is None)."""
        st = s.at(t); p0 = dict(st["pose"]); miss = {}
        st["abs"] = {h: ((link["head"][0] + v[1], link["head"][1] + v[2]) if isinstance(v[0], str) else v) for h, v in st["abs"].items()
                     if not (isinstance(v[0], str) and link is None)}
        e = st["ex"]; e = BP.E_(s.who)[e] if isinstance(e, str) else (e or BP.E_(s.who)["smile"])
        if st["extra"].get("exo"): e = dict(e); e.update(st["extra"]["exo"])
        gy = s.gy - st["lift"]
        shift = {h: (0.0, 0.0) for h in st["abs"]}
        for it in range(2 if st["abs"] else 1):      # pass 2 re-aims the wrist so that the hand CENTRE (not the wrist) lands on the target
            p = dict(p0)
            for h, (tx, ty) in st["abs"].items():
                side = -1 if h == "handL" else 1
                rel, _ = abs_to_rel(s.who, st["theta"], st["x"], gy, s.ppm, p, side, tx - shift[h][0], ty - shift[h][1])
                p[h] = rel
            svg, info = fig2(s.who, st["theta"], st["x"], gy, s.ppm, p, ex=e, nopack=st["nopack"])
            for h, (tx, ty) in st["abs"].items():
                hc = info["hands"][0 if h == "handL" else 1]; shift[h] = (hc[0] - tx + shift[h][0], hc[1] - ty + shift[h][1])
                miss[h] = math.hypot(hc[0] - tx, hc[1] - ty)
        if st["rot"]:
            px, py = st["x"] + st["extra"].get("pivx", 0), s.gy
            svg = f'<g transform="rotate({st["rot"]:.2f} {px:.1f} {py:.1f})">{svg}</g>'
        return svg, info, miss, st
