"""BG2 S17-S25 v02: three-quarter staging, a real final punch (user request; storyboard S24 had a finger flick, kept in v01),
kneeling cap pick-up, over-shoulder teen in S20, S18 burst moved off the face. usage: python3 -I bg2_v2.py [t ...]"""
import os, sys, math, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
import bg2_pilot as P          # runs the v01 set-up (patched keys, life, backpack) without rendering
R, C, RG, Key, Track = P.R, P.C, P.RG, P.Key, P.Track
import anim as A
assert Track is A.Track
TB, BB, hd, ft, bs, ts_ = C.TB, C.BB, C.hd, C.ft, C.bp, C.tp
EXT = dict
def turn(th): return 56.0 if th == 90 else -62.0 if th == -90 else th
tk = [k for k in P.teen.keys]; bk = [k for k in P.bully.keys]
for k in tk + bk: k.theta = turn(k.theta)
def near(keys, t): return min(keys, key=lambda k: abs(k.t - t))
SM = C.BP.E_("bully")["smile"]; ANGRY = dict(C.FURIOUS, nocap=True, spiky=True); SMUG = dict(SM, nocap=True, spiky=True)
# ---------- teen: guard -> sees it coming -> impact -> head snaps back -> rigid -> (existing plank fall)
FISTS = dict(C.FISTS, lean=8)
def E(**k):
    base = dict(eye=1.0, look=(1, 0), browL=(-.03, -.6, .2), browR=(-.03, -.6, .2), mouth=dict(curve=-.01, skew=0, w=14)); base.update(k); return base
SEE = E(eye=1.3, browL=(-.05, -1.2, .3), browR=(-.05, -1.2, .3), mouth=dict(curve=-.02, skew=0, open=.05, w=14))
HIT = E(eye=.08, browL=(.02, 1.0, 0), browR=(.02, 1.0, 0), mouth=dict(curve=-.02, skew=0, open=.09, w=18, teeth=.02))
DAZE = E(eye=1.0, look=(0, 0), cross=1, browL=(-.04, -.5, .2), browR=(-.04, -.5, .2), mouth=dict(curve=0, skew=0, open=.05, w=8, pow=.6))
def tkey(t, pose, ex, x=800, theta=56, **kw): return Key(t, x=x, theta=theta, pose=pose, ex=ex, nopack=True, **kw)
FLING = dict(handL=hd(TB, (.9, .2, -.5), .95), handR=hd(TB, (.6, .5, -.3), .9), poleL=(0, -1, 0), poleR=(0, -1, 0))
punch_teen = [
    tkey(16.0, ts_(**FISTS), E()),
    tkey(16.22, ts_(**{**FISTS, "lean": 4}), SEE),
    tkey(16.34, ts_(**{**FISTS, "lean": 4}), SEE),
    tkey(16.38, ts_(**{**FISTS, "lean": 0}, tilt=-8), HIT, x=796, mode="l"),
    tkey(16.5, ts_(lean=-16, tilt=-26, head_yaw=-22, hip_dz=-.1, footL=ft(0, .25, .35), footR=ft(0, 0, -.35), **FLING), HIT, x=778, theta=46),
    tkey(16.68, ts_(lean=-22, tilt=-30, head_yaw=-26, hip_dz=-.15, footL=ft(0, .1, .45), footR=ft(0, 0, -.45), **FLING), HIT, x=764, theta=46),
    tkey(16.95, ts_(lean=-5, tilt=-8, handL=hd(TB, (0, -1, .3), .95), handR=hd(TB, (0, -1, .3), .95)), DAZE, x=772, pivx=-25, rot=3),
]
falls = [k for k in tk if k.t >= 17.0]
for k in falls: k.x = 772; k.theta = 56
tk = [k for k in tk if k.t < 15.99] + punch_teen + falls
# ---------- bully: coil (anticipation) -> drive from the back foot -> contact + hit-stop -> follow-through -> recover
def bkey(t, pose, ex=ANGRY, x=1097, theta=-62, **kw): return Key(t, x=x, theta=theta, pose=pose, ex=ex, **kw)
COIL = dict(handR=hd(BB, (.55, .25, -.8), .8), poleR=(.4, -1, -.3), handL=hd(BB, (-.1, -.1, .7), .55), poleL=(0, -1, 0), footL=ft(0, 0, .55), footR=ft(0, 0, -.5))
teen_t = Track("teen16", tk, 330, C.GY)
_, inf, _, _ = teen_t.draw(16.36)
ex_, ey_ = [sum(v) / len(inf["eyes"]) for v in zip(*inf["eyes"])]
HITPT = (ex_ + 34, ey_ + 30)                 # just below/beside the near eye so both eyes stay readable
def strike(t, dx, dy, lean, x, theta=-70, hip=.25, mode="l", ex=ANGRY):
    return bkey(t, bs(lean=lean, hip_dz=hip, footL=ft(0, 0, .8), footR=ft(0, 0, -.65), poleR=(.3, -1, 0), handL=hd(BB, (-.3, -.5, -.4), .6), poleL=(0, -1, -.3)),
                ex, x=x, theta=theta, abs={"handR": (HITPT[0] + dx, HITPT[1] + dy)}, mode=mode)
punch_bully = [
    bkey(15.55, bs(lean=-4, dy=-.12, hip_dy=-.1, **COIL), x=1090),
    bkey(16.05, bs(lean=-13, dy=-.32, hip_dy=-.22, hip_dz=-.18, tilt=4, **COIL), x=1100, theta=-46),
    bkey(16.22, bs(lean=-14, dy=-.34, hip_dy=-.24, hip_dz=-.2, tilt=4, **COIL), x=1102, theta=-44, mode="l"),
    strike(16.29, 120, 38, 8, 1055, -60, .12),
    strike(16.36, 0, 0, 20, 1005),
    strike(16.46, -6, 1, 21, 1002, mode="e"),
    strike(16.62, -48, 34, 26, 996, -76),
    bkey(16.9, bs(lean=6, handR=hd(BB, (0, -.5, .5), .7), footL=ft(0, 0, .4), footR=ft(0, 0, -.3)), SMUG, x=1060),
]
def late(k):
    if 17.2 < k.t < 18.45 and k.theta > 0: k.theta = 62
    return k
for k in bk:
    if 11.79 <= k.t <= 12.66: k.x -= 24
bk = [k for k in bk if k.t < 15.4] + punch_bully + [late(k) for k in bk if k.t >= 16.99]
# ---------- S25: kneel to the cap instead of the folded squat
KNEEL = bs(lean=50, dy=-1.75, hip_dy=-1.45, hip_dx=-.1, knee_pole=(0, 0, 1), footL=ft(0, 0, .95), footR=ft(0, .12, -.85), handR=hd(BB, (0, -1, .5), 1.0), poleR=(0, 0, -1), handL=hd(BB, (-.2, -.4, .8), .6))
for t, ab in ((17.44, {}), (17.5, {"handR": (1140, 848)})):
    k = near(bk, t); k.pose = KNEEL; k.abs = ab; k.x = 1098
bk.append(Key(17.36, x=1095, theta=62, pose=bs(lean=20, dy=-.7, hip_dy=-.6, footL=ft(0, 0, .6), footR=ft(0, .05, -.5), knee_pole=(0, 0, 1)), ex=dict(SM, nocap=True, spiky=True)))
bk.append(Key(17.64, x=1095, theta=62, pose=bs(lean=18, dy=-.7, hip_dy=-.6, footL=ft(0, 0, .6), footR=ft(0, .05, -.5), knee_pole=(0, 0, 1)), ex=SM, abs={"handR": (1140, 720)}))
# Rev 2 fluidity: v02 eased every key segment to a dead stop. Monotone Hermite keeps the same keys but carries
# velocity through them (stops only where a value reverses or holds), so there is no overshoot.
_at = Track.at
def _herm(vals, ts, i, u):
    if isinstance(vals[1], (tuple, list)):
        return tuple(_herm([v[j] if v is not None else None for v in vals], ts, i, u) for j in range(len(vals[1])))
    p0, p1, p2, p3 = vals; t0, t1, t2, t3 = ts; h = t2 - t1
    d = (p2 - p1) / h
    def tan(prev, tp):
        if prev is None or prev * d <= 0: return 0.0
        return 2 * prev * d / (prev + d)
    m1 = tan(None if p0 is None or t1 - t0 < 1e-6 else (p1 - p0) / (t1 - t0), t1); m2 = tan(None if p3 is None or t3 - t2 < 1e-6 else (p3 - p2) / (t3 - t2), t2)
    u2, u3 = u * u, u * u * u
    return (2*u3 - 3*u2 + 1) * p1 + (u3 - 2*u2 + u) * h * m1 + (-2*u3 + 3*u2) * p2 + (u3 - u2) * h * m2
def smooth_at(tr, t):
    o = _at(tr, t); K = tr.keys
    if not K[0].t < t < K[-1].t: return o
    i = max(j for j in range(len(K)) if K[j].t <= t)
    a, b = K[i], K[i + 1]
    if a.mode != "e": return o
    nb = [K[i - 1] if i else None, a, b, K[i + 2] if i + 2 < len(K) else None]
    if nb[0] is not None and nb[0].mode == "h": nb[0] = None
    ts = [k.t if k else 0.0 for k in nb]; u = (t - a.t) / (b.t - a.t)
    def f(get): return _herm([None if k is None else get(k) for k in nb], ts, i, u)
    for n in ("x", "theta", "rot", "lift"): o[n] = f(lambda k: getattr(k, n))
    zero = (0, 0, 0)
    for n in list(o["pose"]):
        va, vb = a.pose.get(n, A.DEF.get(n)), b.pose.get(n, A.DEF.get(n))
        if va is None or vb is None or isinstance(va, str): continue
        fill = A.DEF.get(n, va)
        o["pose"][n] = f(lambda k: k.pose.get(n, fill))
    for h in o["abs"]:
        if h in a.abs and h in b.abs and not isinstance(a.abs[h][0], str) and not isinstance(b.abs[h][0], str):
            o["abs"][h] = _herm([None if k is None or h not in k.abs or isinstance(k.abs[h][0], str) else k.abs[h] for k in nb] if all(k is None or (h in k.abs and not isinstance(k.abs[h][0], str)) for k in nb) else [None, a.abs[h], b.abs[h], None], ts, i, u)
    return o
Track.at = smooth_at
teen = Track("teen16", tk, 330, C.GY); bully = Track("bully", bk, 330, C.GY)
P.alive(teen, .9); P.alive(bully, 0, True)
# Rev 2 body mechanics for the final punch: hips lead, shoulders follow, head drags; feet stay planted except while stepping.
def lag(tr, t0, t1, offs):
    base = tr.at
    def at(t):
        st = base(t)
        if t0 <= t < t1:
            w = min(1.0, (t - t0) / .15, (t1 - t) / .15)
            for names, dt in offs:
                other = base(t + dt * w)
                for n in names:
                    if n == "x": st["x"] = other["x"]
                    elif n in other["pose"]: st["pose"] = dict(st["pose"], **{n: other["pose"][n]})
        return st
    tr.at = at
lag(bully, 15.6, 17.0, ((("x", "dy", "hip_dy", "hip_dz"), .035), (("tilt",), -.04)))
lag(teen, 16.36, 17.0, ((("lean",), .0), (("tilt", "head_yaw"), .03), (("handL", "handR"), -.05)))
def plant(tr, t0, t1, key, side, steps):
    """steps = [(a, b, lift_heads)]: the foot lifts and travels only inside these windows; elsewhere its screen x is fixed."""
    B = A.BODY[tr.who]; H = A.hpx(tr.who, tr.ppm); base = tr.at
    def natural(t):
        st = base(t); sn, cs = math.sin(st["theta"] * A.D2R), math.cos(st["theta"] * A.D2R)
        return st["x"] + (side * B["leg"]["hipx"] * cs + (st["pose"].get("hip_dz", 0) + st["pose"].get(key, (0, 0, 0))[2]) * sn) * H
    def world(t):
        x, lift = natural(t0), 0.0
        for a, b, l in steps:
            if t >= b: x = natural(b)
            elif t > a: u = (t - a) / (b - a); x += (natural(b) - x) * ease(u); lift = l * math.sin(math.pi * u)
        return x, lift
    def at(t):
        st = base(t)
        if t0 < t < t1:
            x, lift = world(t); sn, cs = math.sin(st["theta"] * A.D2R), math.cos(st["theta"] * A.D2R)
            f = st["pose"].get(key, (0, 0, 0))
            dz = (x - st["x"] - side * B["leg"]["hipx"] * cs * H) / (H * sn) - st["pose"].get("hip_dz", 0)
            st["pose"] = dict(st["pose"], **{key: (f[0], f[1] * 0 + lift, dz)})
        return st
    tr.at = at
plant(bully, 15.45, 16.99, "footL", -1, [(16.22, 16.36, .28), (16.8, 16.98, .16)])     # front foot steps into the punch, then back
plant(bully, 15.45, 16.99, "footR", 1, [(16.34, 16.5, .12), (16.82, 16.98, .14)])       # back foot drags up after contact
C.teen = R.teen = teen; R.bully = P.bully = bully
# ---------- camera, FX, S20 over-the-shoulder
_cam = R.camera
def camera(t):
    if 16.0 <= t < 16.7:
        sh = 12 * math.sin(t * 95) * max(0, 1 - (t - 16.36) / .16) if t >= 16.36 else 0
        u = ease(U(t, 16.2, 16.36)); z = 1.7 + .45 * u
        return ((TALL[0] if TALL[0] else ex_ + 130 - 75 * u) + sh, ey_ + 80 - 15 * u + sh * .5, z)
    return _cam(t)
R.camera = camera
R.fx.finger = lambda *a, **k: ""
_sfx = R.fx.sfx_text
R.fx.sfx_text = lambda x, y, s, *a: "" if s == "TINK!" else _sfx(x, y, s, *a)
_fig2 = R.fig2
def fig2(who, theta, x, gy, ppm, pose=None, **k):
    if k.get("sil") and k.get("sil_col") == "#3E4C69":
        return _fig2("teen16", 118, OTS[0], GY + 34, 372, pose, nopack=True, ex=C.BP.E_("teen16")["angry"])
    return _fig2(who, theta, x, gy, ppm, pose, **k)
OTS = [648]; TALL = [0]; GY = C.GY; R.fig2 = fig2
def punch_fx(t):
    o = ""
    if 16.29 <= t < 16.4:
        for i, dy in enumerate((-16, 4, 24)):
            o += f'<path d="M{HITPT[0]+170},{HITPT[1]+dy+34} Q{HITPT[0]+100},{HITPT[1]+dy+14} {HITPT[0]+46+i*8},{HITPT[1]+dy}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    if 16.36 <= t < 16.52:
        o += R.fx.burst(HITPT[0] - 4, HITPT[1] - 2, 40 + 120 * (t - 16.36), 11, 8 + 60 * (t - 16.36))
    if 16.36 <= t < 16.66: o += _sfx(HITPT[0] + 20, HITPT[1] - 112, "WHAM!", 46, -7)
    return o
def knuckles(t, bi):
    if not 16.0 <= t < 16.66 or len(bi["hands"]) < 2: return ""
    x, y, r = bi["hands"][1]
    return "".join(f'<path d="M{x-r*.75},{y+dy} q{r*.35},{r*.1} {r*.55},0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>' for dy in (-r * .35, 0, r * .35))
_cp = R.compose
def compose(im, body, cam=(960, 540, 1.0), tmp=None):
    t = P._T[0]
    if 16.3 <= t < 16.45: body = re.sub(r'<ellipse cx="845" cy="394"[^>]*/>', "", body)
    if 16.0 <= t < 16.66:
        _, ti0, _, _ = teen.draw(t); _, bi, _, _ = bully.draw(t, link={"head": ti0["head"]})
        body += punch_fx(t) + knuckles(t, bi)
    return _cp(im, body, cam, tmp)
R.compose = compose
# ---------- S18: burst to the upper right so the eyes stay clear (16:9)
def s18(t):
    u = t - 4.6; im = P.s18(t, False)
    if not 1.5 <= u < 2.3: return im
    lay = P.s18_burst(None, u).crop((180, 0, 1740, 880)).resize((720, 406))
    out = im.convert("RGBA"); out.alpha_composite(lay, (1190, 8)); return out.convert("RGB")
def frame(t):
    if 4.6 <= t < 7.2: a = s18(t); b = P.frame916_s18(t)
    else:
        P._T[0] = t; OTS[0] = 648; a, _ = R.frame(t); b = a.crop((656, 0, 1264, 1080))
        if 9.0 <= t < 11.2:
            OTS[0] = 752; b = R.frame(t)[0].crop((656, 0, 1264, 1080))
        if 16.0 <= t < 16.7:
            TALL[0] = HITPT[0] + 8 if t >= 16.22 else HITPT[0] + 70; b = R.frame(t)[0].crop((656, 0, 1264, 1080)); TALL[0] = 0
        if 16.36 <= t < 16.40:
            from PIL import Image
            a = Image.blend(a, Image.new("RGB", a.size, "#FFFFFF"), .4); b = Image.blend(b, Image.new("RGB", b.size, "#FFFFFF"), .4)
    line = "Wah. Wah. Wah." if 2.9 <= t < 4.0 else "...You pushed me?" if 9.8 <= t < 10.9 else None
    if line: caption(a, line); caption(b, line)
    return a, b
def measure():
    miss = []; out = []; contact = None
    for f in range(48, int(18.4 * 24)):
        t = f / 24
        if 4.6 <= t < 7.2: continue
        _, ti0, _, _ = teen.draw(t); _, bi0, _, _ = bully.draw(t)
        _, ti, tm, _ = teen.draw(t, link={"head": bi0["head"]}); _, bi, bm, _ = bully.draw(t, link={"head": ti0["head"]})
        miss += [(round(t, 3), w, h, round(v)) for w, m in (("teen", tm), ("bully", bm)) for h, v in m.items() if v > 10]
        cx, cy, z = R.camera(t)
        for who, i in (("teen", ti), ("bully", bi)):
            x = (i["head"][0] - cx) * z + 960
            if z == 1.0 and not 656 <= x <= 1263: out.append((round(t, 3), who, round(x)))
    _, bi, m, _ = bully.draw(16.36)
    return dict(hand_target_miss_over_10px=miss, punch_contact_error_px=round(m.get("handR", -1), 1), punch_point=[round(v) for v in HITPT], heads_outside_9x16_wide=out)
if __name__ == "__main__":
    r = measure(); print(json.dumps(r)[:900]); os.makedirs(OUT, exist_ok=True); json.dump(r, open(os.path.join(OUT, "BG2_v03_tests.json"), "w"), indent=1)
    render("BG2_S17-S25", frame, 2.0, 18.4, test=[float(a) for a in sys.argv[1:]] or None)
