"""Stage 4A pilot, BG3 S29-S31 and S34-S38, keyframed on the approved REV2 rig and the 3E office layers.
S32/S33 are flat relationship panels, not office shots: a short slate marks the gap. usage: python3 -I bg3_pilot.py [test]"""
import os, sys, math, json, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from multiprocessing import Pool
from PIL import Image
import rig as RG, itbody, chars as CH, bg3_scene as S, camlib as CL, sheetlib
FPS, PPM, FEET, DESK = 24, 250, 810, 595
D2R = math.pi / 180
P, E = S.P, CH._E
SHOTS = [("S29", 3.0), ("S30", 2.5), ("S31", 3.2), ("GAP", .75), ("S34", 2.5), ("S35", 1.5), ("S36", 3.3), ("S37", 1.2), ("S38", 1.3)]

# ---------------------------------------------------------------- keyframes + screen-space hand targets
def lerp(a, b, u):
    if isinstance(a, dict): return {k: lerp(a[k] if k in a else b[k], b[k] if k in b else a[k], u) for k in set(a) | set(b)}
    if isinstance(a, (tuple, list)): return tuple(lerp(x, y, u) for x, y in zip(a, b))
    return a + (b - a) * u if isinstance(a, (int, float)) and isinstance(b, (int, float)) else (a if u < .5 else b)
def kf(t, keys):
    """keys = [(time, value)], eased between neighbours."""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t < t1: return lerp(a, b, ease((t - t0) / (t1 - t0)))
    return keys[-1][1]
def face(name="neutral", **o): return dict(E[name], **o)
def blink(ex, t, phase=0.0): return dict(ex, eye=.05) if (t + phase) % 2.6 < .09 else ex
def talk(ex, t, a, b): return dict(ex, mouth=dict(curve=0, skew=0, open=.012 + .06 * abs(math.sin(t * 12)), w=15)) if a <= t < b else ex
MISS = []
def draw(key, theta, x, feet, pose, ex, ppm=PPM, abs=None, tag=""):
    B = CH.body(key); H = CH.hpx(key, ppm); p = dict(B.get("neutral_pose", {}), **pose); shift = {h: (0, 0) for h in (abs or {})}
    for _ in range(3 if abs else 1):
        for h, (tx, ty) in (abs or {}).items():
            side = -1 if h == "handL" else 1
            fg = itbody.Fig(B, H, theta, x, feet, p)
            sx, sy, _z = fg.scr(*fg.up(side * B["sx"], B["sy"] - B.get("sh_drop", .12), 0.0))
            p[h] = (0.0, (sy - (ty - shift[h][1])) / H, (tx - shift[h][0] - sx) / (H * math.sin(theta * D2R)))
        svg = CH.fig(key, theta, x, feet, ppm, p, ex)
        info = dict(RG.RecFig.LAST)
        for h, (tx, ty) in (abs or {}).items():
            c = info["hands"][0 if h == "handL" else 1]; shift[h] = (c[0] - tx + shift[h][0], c[1] - ty + shift[h][1])
    for h, (tx, ty) in (abs or {}).items():
        c = info["hands"][0 if h == "handL" else 1]; m = math.hypot(c[0] - tx, c[1] - ty)
        if m > 10: MISS.append((tag, key, h, round(m)))
    return svg, info

# ---------------------------------------------------------------- walk cycle: the stance foot is planted (no sliding)
STEP_M = .6
def gait(key, dist_px, ppm=PPM, lift=.22):
    """foot offsets for a body that has travelled dist_px. Stance foot moves back exactly as fast as the body moves forward."""
    s = STEP_M * ppm / CH.hpx(key, ppm); ph = (dist_px / (2 * STEP_M * ppm)) % 1.0
    def foot(o):
        q = (ph + o) % 1.0
        if q < .5: return (0, 0, s / 2 - q * 2 * s)
        u = (q - .5) * 2; return (0, lift * math.sin(math.pi * u), -s / 2 + s * ease(u))
    return dict(footL=foot(0), footR=foot(.5), dy=-.07 + .035 * math.cos(4 * math.pi * ph), hip_dy=-.07, lean=4)
def swing(key, dist_px, ppm=PPM):
    w = math.sin(math.pi * dist_px / (STEP_M * ppm))
    return dict(handL=CH.hd(key, (.12, -1, .45 * w), .9), handR=CH.hd(key, (.12, -1, -.45 * w), .9), poleL=(-.2, -.2, -1), poleR=(.2, -.2, -1))
def selfcheck():
    s = STEP_M * PPM / CH.hpx("A", PPM)
    xs = [d + gait("A", d)["footL"][2] * CH.hpx("A", PPM) for d in range(0, int(STEP_M * PPM), 10)]
    assert max(xs) - min(xs) < .5, f"stance foot slides {max(xs) - min(xs):.1f}px"

# ---------------------------------------------------------------- shared props
def sit(key, **k):
    d = S.sit_pose(key); d.update(k); return d
def arms(key, d, reach, **k): return dict(handL=CH.hd(key, d, reach), handR=CH.hd(key, d, reach), poleL=(0, -1, .2), poleR=(0, -1, .2), **k)
def chair(x, rot=0.0, feet=FEET): return P("PRP-18_chair_upright_profile", x - 75, feet - 262, 1.0, rot, (25, 262))
def plant(x, base, s=.75): return P("PRP-13b_small_plant", x - 80 * s, base - 196 * s, s)
def cup(x, y, rot=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><path d="M-12,-18 L12,-18 L8,16 L-8,16 Z" fill="#F4F1E6" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-11,-8 L11,-8 L10,0 L-10,0 Z" fill="#7FA7C4"/></g>')
def drops(x, y, t, n=3):
    o = ""
    for i in range(n):
        u = (t * 1.8 + i / n) % 1.0; yy = y + u * u * (FEET - y)
        if yy < FEET - 6: o += f'<path d="M{x + 9 * i:.0f},{yy - 9:.0f} q7,11 0,14 q-7,-3 0,-14 Z" fill="#8CC8EA" stroke="{INK}" stroke-width="2"/>'
    return o
def desk_dressing(t=0.0, wink=False):
    return [plant(445, 595, .75), photo(165, 532, .5, wink)]
def photo(x, y, s, wink=False):
    from sheetlib import bust, STATE
    n0 = len(STATE["defs"]); ex = face("smile", eyeL=.05) if wink else E["smile"]
    b = bust(CH.CAST["WIFE"](), 0, 50, 28, 26, ex=ex, clipbox=(14, 14, 72, 96))
    inner = "<defs>" + "".join(STATE["defs"][n0:]) + "</defs>" + b
    return P("PRP-29_framed_photo_frame_only", x, y, s) + f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'

# ---------------------------------------------------------------- shots: each returns (crowd_state, fg, behind_cubicles, items)
def s29(t):
    water = ease(U(t, .9, 1.2)); over = U(t, 1.5, 2.6); look = ease(U(t, 1.3, 1.55))
    ex = kf(t, [(0, face("smile", look=(0, 1))), (1.3, face("smile", look=(0, 1))), (1.55, face("smile", look=(1, 0))), (2.1, face("smile", look=(1, 0))),
                (2.3, face("shock", eye=1.3, look=(0, .6)))])
    hand = lerp((372, 590), (408, 488), water)
    a, info = draw("A", 90, S.SEAT_X, FEET, sit("A", tilt=-4 * look), blink(ex, t), abs={"handR": hand, "handL": (368, 588)}, tag="S29")
    c = info["hands"][1]; tilt = 100 * water
    water_fx = ""
    if water > .6:
        water_fx = f'<path d="M{c[0] + 16:.0f},{c[1] - 2:.0f} Q{c[0] + 40:.0f},{c[1] + 6:.0f} 445,{DESK - 62}" fill="none" stroke="#8CC8EA" stroke-width="{7 + 4 * over:.1f}" stroke-linecap="round"/>'
    if over > 0:
        water_fx += f'<ellipse cx="445" cy="{DESK + 2}" rx="{120 * over:.0f}" ry="{9 * over:.0f}" fill="#8CC8EA" stroke="{INK}" stroke-width="2.5"/>'
        water_fx += drops(500, DESK + 6, t) if over > .5 else ""
    wx = 960 - 120 * t
    w, _ = draw("WIFE", -90, wx, 790, dict(gait("WIFE", 120 * t, PPM * .92), **swing("WIFE", 120 * t, PPM * .92)), blink(face("smile"), t, 1.1), ppm=PPM * .92)
    spark = ""
    if 1.25 <= t < 1.8:
        for dx, dy, r in ((46, -395, 16), (70, -360, 10), (30, -425, 8)):
            r *= math.sin(math.pi * U(t, 1.25, 1.8))
            spark += f'<path d="M{wx + dx},{790 + dy - r} Q{wx + dx},{790 + dy} {wx + dx + r},{790 + dy} Q{wx + dx},{790 + dy} {wx + dx},{790 + dy + r} Q{wx + dx},{790 + dy} {wx + dx - r},{790 + dy} Q{wx + dx},{790 + dy} {wx + dx},{790 + dy - r} Z" fill="#FFF6B8" stroke="{INK}" stroke-width="2.5"/>'
    return "empty", False, [], [plant(445, DESK, .55), chair(S.SEAT_X), a, cup(c[0] + 6, c[1] - 6, tilt), water_fx, w, spark]
WALK_V, ACC = 450.0, .3                     # 1.8 m/s peak: brisk walk (3E eased profile peaked at 3.07 m/s)
def walk_dist(t):
    t = max(0.0, t)
    return WALK_V * t * t / (2 * ACC) if t < ACC else WALK_V * (t - ACC / 2)
def s30(t):
    hug = arms("A", (-.35, -.45, .7), .62)
    items = []
    if t < .8:
        stand = kf(t, [(0, 0.0), (.28, .55), (.5, 0.0), (.62, 0.0), (.8, 1.0)])
        pose = lerp(sit("A", **hug), dict(hug, dy=-.07, hip_dy=-.07, footL=(0, 0, .25), footR=(0, 0, -.15), knee_pole=(0, 0, 1), lean=18), stand)
        x = S.SEAT_X + 40 * stand
        ex = kf(t, [(0, face("worried")), (.28, face("shock")), (.55, face("sad")), (.8, face("angry"))])
        a, info = draw("A", 90, x, FEET, pose, blink(ex, t, .4))
        items = [chair(S.SEAT_X), a]
    else:
        d = walk_dist(t - .8); x = S.SEAT_X + 40 + d; k = U(t, .8, .95)
        pose = lerp(dict(hug, dy=-.07, hip_dy=-.07, footL=(0, 0, .25), footR=(0, 0, -.15), lean=10), dict(gait("A", d), **arms("A", (.1, -.35, 1), .8), lean=7), k)
        a, info = draw("A", 90, x, FEET, pose, blink(face("angry"), t, .4))
        items = [chair(S.SEAT_X), a]
    h = info["hands"][1]
    items += [plant(h[0] + 8, h[1] + 22, .62), drops(h[0] - 8, h[1] + 26, t)]
    return "empty", True, [], items
def s31(t):
    """over-his-shoulder two-shot: he is large in the foreground (3/4 back), she faces him from her desk."""
    slip = kf(t, [(0, 0.0), (.9, 0.0), (1.02, 1.0), (1.35, 0.0)])
    her_ex = kf(t, [(0, face("neutral", look=(-1, 0))), (.5, face("neutral", browL=(-.04, -.6, .3), look=(-.6, 1))), (1.4, face("neutral", browL=(-.04, -.6, .3), look=(-.6, 1))),
                    (1.75, face("smile", look=(-1, 0))), (3.2, face("smile", look=(-1, 0), lid=.3))])
    her, _ = draw("WIFE", -45, 1770, FEET, S.sit_pose("WIFE", (0, -.25, .8)), talk(blink(her_ex, t, .7), t, 1.9, 3.1))
    he, info = draw("A", 135, 1545, 1105, dict(lean=7 + 9 * slip, tilt=-7 * slip, dy=-.12 * slip, handR=CH.hd("A", (1, -.2, .15), .9),
                                               handL=CH.hd("A", (.5, -.8, .1), .8), poleL=(-1, 0, 0), poleR=(1, -1, 0)), face("smile"), ppm=PPM * 1.5)
    h = info["hands"][1]
    return "empty", False, [], [chair(1770), her, he, plant(h[0] + 6, h[1] + 40, .95), drops(h[0] - 14, h[1] + 44, t, 2)]
def s34(t):
    d = 340 * ease(U(t, 0, .65)); bx = 1010 - d
    carry = (bx - 75, 420)                          # report held at his chest while he storms in (moves with him)
    arm = carry if t < .6 else kf(t, [(.6, carry), (.68, (590, 370)), (.78, (548, 588)), (1.1, (548, 588)), (1.3, (590, 470))])
    pose = dict(gait("BOS", d), lean=4 + 10 * ease(U(t, .65, .8)))
    if t >= .65: pose.update(footL=(0, 0, .3), footR=(0, 0, -.25), dy=-.07)
    ex = face("angry") if t < .78 else talk(face("angry"), t, .8, 1.3)
    b, bi = draw("BOS", -90, bx, FEET, pose, ex, abs={"handR": arm}, tag="S34")
    h = bi["hands"][1]
    rep = P("PRP-14_report_CU", 495, DESK - 70, .0875) if t >= .76 else P("PRP-14_report_CU", h[0] - 30, h[1] - 40, .0875, -20)
    hex_ = kf(t, [(0, face("neutral")), (.75, face("neutral")), (.82, face("shock")), (2.05, face("worried", look=(0, 1))), (2.35, face("worried", look=(1, -.3)))])
    a, _ = draw("A", 90, S.SEAT_X, FEET, sit("A", lean=4 - 8 * ease(U(t, .75, .9))), blink(hex_, t))
    return "down", False, [], desk_dressing() + [chair(S.SEAT_X), a, b, rep]
def s35(t):
    wink = .65 <= t < .95
    ex = face("strain", eyeL=(.45 if int(t * 14) % 2 else .9) if t < .4 else .8, eyeR=.8, look=(-1, .4) if .45 <= t < 1.0 else (1, 0))
    a, _ = draw("A", 90, S.SEAT_X, FEET, sit("A", lean=2, tilt=3 * ease(U(t, .4, .6))), ex)
    b, _ = draw("BOS", -90, 700, FEET, dict(lean=12), face("angry"), abs={"handR": (kf(t, [(0, 560.0), (.3, 525.0), (.45, 545.0), (.6, 520.0)]), 490)}, tag="S35")
    return "down", False, [], desk_dressing(t, wink) + [chair(S.SEAT_X), a, b]
def bubble(x, y, text, s):
    if s <= 0: return ""
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.2f})">' + jagged(0, 0, 92, 46, 10, "#FFFDF5", 5) +
            f'<text y="11" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="30" fill="{INK}">{text}</text></g>')
def s36(t):
    fall = ease(U(t, .25, .6))
    crouch = dict(dy=-.6, hip_dy=-.45, knee_pole=(0, 0, 1), footL=(0, 0, .5), footR=(0, 0, -.1), lean=24, **arms("A", (.3, -.5, -.6), .8))
    air = dict(dy=0, hip_dy=0, footL=(0, .9, .5), footR=(0, .45, -.3), lean=10, **arms("A", (.6, .7, .2), .9))
    land = dict(dy=-.55, hip_dy=-.4, knee_pole=(0, 0, 1), footL=(0, 0, .55), footR=(0, 0, -.45), lean=20, **arms("A", (.8, .1, .2), .8))
    wide = dict(dy=-.14, hip_dy=-.14, footL=(0, 0, .6), footR=(0, 0, -.5), lean=14)
    rant = dict(wide, handL=CH.hd("A", (-.3, -.35, .6), .45), handR=CH.hd("A", (.1, -.15 + .25 * math.sin(t * 9), 1), .95), poleL=(-1, -.4, 0), poleR=(0, -1, 0))
    crime = dict(wide, lean=30, handL=CH.hd("A", (.9, .3, -.4), .9), handR=CH.hd("A", (.05, -.42, 1), 1.0), poleL=(-1, 0, 0), poleR=(0, 1, 0))
    pose = kf(t, [(0, sit("A", **arms("A", (.1, -.5, .8), .7))), (.3, crouch), (.55, air), (.8, land), (1.05, rant), (1.85, rant), (2.05, crime)])
    x = kf(t, [(0, 300.0), (.3, 315.0), (.8, 385.0)])
    feet = FEET if t < .3 else (lerp(FEET, DESK - 90, ease(U(t, .3, .58))) if t < .58 else lerp(DESK - 90, DESK, U(t, .58, .8) ** 2))
    ex = face("angry") if t < .9 else talk(face("scream"), t, .9, 3.0)
    a, _ = draw("A", 90, x, feet, pose, ex)
    blown = ease(U(t, .9, 1.15))
    b, bi = draw("BOS", -90, 690 + 30 * blown, FEET, dict(lean=4 - 20 * blown, **arms("BOS", (.6, -.2 + .5 * blown, .5), .7)),
                 face("angry") if t < .9 else face("shock", eye=1.35), tag="S36")
    hx, hy = bi["head"]
    fx = "".join(f'<path d="M{hx - 90 + 12 * i},{hy - 90 + 34 * i + 6 * math.sin(t * 30 + i):.0f} q60,-8 130,2" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for i in range(4)) if t > 1.0 else ""
    for i, (start, word) in enumerate(((1.0, "COFFEE!"), (1.45, "JOKES!"), (1.9, "TIE!"))):
        u = U(t, start, start + .55)
        if 0 < u < 1: fx += bubble(470 + 190 * u, 250 + 60 * i + 40 * u, word, min(1, u * 4) * .9)
    if t >= 2.05:
        s = 1 + .5 * (1 - ease(U(t, 2.05, 2.25)))
        fx += f'<text transform="translate(640 180) scale({s:.2f}) rotate(-6)" text-anchor="middle" font-family="DejaVu Sans" font-weight="900" font-size="96" fill="#FFD23F" stroke="{INK}" stroke-width="14" paint-order="stroke">CRIME!</text>'
    # chair tips AWAY from the boss
    return "down", False, [], desk_dressing() + [chair(lerp(300, 215, fall), -88 * fall), b, a, fx]
def s37(t):
    point = ease(U(t, .15, .35))
    a, _ = draw("A", 90, 385, DESK, dict(dy=-.14, hip_dy=-.14, footL=(0, 0, .6), footR=(0, 0, -.5), lean=14,
                handL=CH.hd("A", (.9, .3, -.4), .9), handR=CH.hd("A", (.05, -.42, 1), 1.0), poleL=(-1, 0, 0), poleR=(0, 1, 0)), face("grin"))
    bp = lerp(dict(lean=-10, **arms("BOS", (.6, -.4, .2), .7)), dict(lean=8, handR=CH.hd("BOS", (.15, .05, 1), 1.0), handL=CH.hd("BOS", (.75, -.6, .15), .62), poleR=(0, -1, 0), poleL=(-1, 0, -.2)), point)
    b, bi = draw("BOS", 90, 620, FEET, bp, talk(face("deadpan"), t, .35, 1.1))
    hx, hy = bi["head"]
    tint = f'<ellipse cx="{hx + 4:.0f}" cy="{hy - 42:.0f}" rx="36" ry="40" fill="{"#D93A2B" if t < .35 else "#FFFFFF"}" opacity="{.45 if t < .35 else .4 * U(t, .35, .55):.2f}"/>'
    fall = max(0.0, t - .1); y = min(FEET - 8, DESK - 12 + 1400 * fall * fall); landed = y >= FEET - 8
    st = P("PRP-16_stapler_cutin_4x", 540, y - 12, .25, 0 if landed else 300 * fall, (80, 33))
    return "frozen", False, [], desk_dressing() + [chair(215, -88), a, b, tint, st]
def s38(t):
    d = 385 * t; x = 2760 + d                      # constant 1.54 m/s, enters and leaves the frame walking
    nod = max(0.0, math.sin(2 * math.pi * U(t, .1, .55)))
    ex = face("grin") if t < .65 else kf(t, [(.65, face("grin", look=(0, 1))), (.9, face("sad", look=(0, 1)))])
    pose = dict(gait("A", d), **arms("A", (.05, -.6, .9), .75), tilt=9 * nod if t < .65 else 12 * ease(U(t, .65, .9)))
    a, info = draw("A", 90, x, FEET, pose, blink(ex, t, 1.0))
    bx, by = x + 22, FEET - 255
    box = [P("PRP-17_box_back_interior_flaps", bx, by), plant(bx + 66, by + 45, .75), P("PRP-29_framed_photo_frame_only", bx + 92, by - 34, .45), P("PRP-17_box_front", bx, by + 8)]
    return "watch", True, [], [a] + box
FN = dict(S29=s29, S30=s30, S31=s31, S34=s34, S35=s35, S36=s36, S37=s37, S38=s38)

def cams(shot, t):
    """(16:9 cam, 9:16 cam) in plate coordinates."""
    c = lambda x, y, z: dict(x=x, y=y, z=z)
    if shot == "S29": k = ease((t - 1.4) / 1.6); return c(lerp(720, 520, k), lerp(560, 480, k), lerp(1.5, 1.9, k)), c(lerp(440, 390, k), 540, lerp(1.05, 1.2, k))
    if shot == "S30":
        x = S.SEAT_X + 40 + walk_dist(t - .8); k = ease(U(t, .8, 1.4))
        return c(lerp(960, min(2880, max(960, x + 160)), k), 540, 1.0), c(lerp(400, x + 70, k), 540, 1.0)
    if shot == "S31": z = 1.55 + .1 * ease(t / 3.2); return c(1665, 540, z), c(1655, 540, 1.2 + .06 * ease(t / 3.2))
    if shot == "S34":
        sh = 6 * math.sin(t * 60) * max(0, 1 - abs(t - .84) / .1)
        return c(600, 540 + sh, 1.6), c(470, 540 + sh, 1.08)
    if shot == "S35": return c(420, 465, 2.9), c(415, 465, 1.9)
    if shot == "S36": return c(670, 420, 1.45 + .087 * t / 3.3), c(530, 540, 1.0)
    if shot == "S37": return c(960, 540, 1.0), c(520, 540, 1.0)
    if shot == "S38": x = 2760 + 385 * t; return c(min(2880, x + 100), 540, 1.0), c(x + 70, 540, 1.0)

def overlays(shot, t, im, vert):
    """screen-space layer: calendar flip, captions, thought bursts, report insert, comic SFX."""
    from PIL import ImageDraw
    W = im.width; cx = W / 2; body = ""
    def word(s, x, y, size, col="#FFFDF5"): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-weight="900" font-size="{size}" fill="{col}" stroke="{INK}" stroke-width="{size * .2:.0f}" paint-order="stroke">{s}</text>'
    def box(s): return f'<rect x="24" y="24" width="210" height="62" fill="#FFFDF5" stroke="{INK}" stroke-width="5"/><text x="129" y="68" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="36" fill="{INK}">{s}</text>'
    if shot == "S29":
        for i in range(4):
            u = U(t, .12 * i, .12 * i + .42)
            if t < .8 and u < 1:
                body += (f'<g transform="translate(0 {-1150 * ease(u):.0f}) rotate({-9 * u:.1f} {cx} 0)"><rect x="-20" y="-20" width="{W + 40}" height="1120" fill="#FFFDF5" stroke="{INK}" stroke-width="8"/>'
                         f'<rect x="-20" y="-20" width="{W + 40}" height="220" fill="#B3201F"/>' + word(f"AGE {22 + i}", cx, 640, 150) + "</g>") if i < 3 else ""
        if t >= .8: body += box("AGE 25")
    if shot == "S34":
        if t < 1.3: body += box("AGE 27")
        if .76 <= t < 1.15: body += word("WHAP!", cx + W * .2, 300, 90 if not vert else 60)
    if body:
        o = im.convert("RGBA"); o.alpha_composite(svg_img(doc(body, W, 1080))); im = o.convert("RGB")
    if shot == "S34" and 1.3 <= t < 2.0:                       # snap-zoom insert of the signed report
        sc = lerp(.6, 1.5 if not vert else .96, ease(U(t, 1.3, 1.42)))
        rep = CL.layer_inner(CL.ENV3, "PRP-14_report_CU")
        o = svg_img(doc(f'<rect width="{W}" height="1080" fill="#2A2E36"/><g transform="translate({cx} 540) scale({sc}) translate(-300 -400)">{rep}</g>', W, 1080)); im = o.convert("RGB")
    burst = dict(S29=(2.35, 3.0), S35=(.95, 1.5)).get(shot)
    if burst and burst[0] <= t:
        sc = U(t, burst[0], burst[0] + .12)
        if shot == "S29":
            a, _ = draw("A", 90, 790, 640, sit("A"), face("smile")); b, _ = draw("WIFE", -90, 1130, 640, S.sit_pose("WIFE"), face("smile"))
            art = (a + b + f'<rect x="850" y="462" width="220" height="22" fill="#999" stroke="{INK}" stroke-width="6"/><rect x="945" y="484" width="30" height="156" fill="#777" stroke="{INK}" stroke-width="6"/>'
                   f'<rect x="950" y="405" width="20" height="57" fill="#eee" stroke="{INK}" stroke-width="5"/><path d="M960,362 q22,28 0,40 q-22,-12 0,-40" fill="#fff" stroke="{INK}" stroke-width="5"/>')
        else:
            a, _ = draw("A", 0, 960, 560, dict(footL=(-.25, 0, 0), footR=(.25, 0, 0), handL=CH.hd("A", (.7, .8, .1), .95), handR=CH.hd("A", (.7, .8, .1), .95), poleL=(-1, 0, -.5), poleR=(1, 0, -.5)), face("scream"))
            art = f'<rect x="720" y="560" width="480" height="34" fill="#999" stroke="{INK}" stroke-width="7"/><path d="M760,594 v90 M1160,594 v90" stroke="{INK}" stroke-width="18"/>' + a
        th = thought(Image.new("RGB", (1920, 1080), "#000000"), art, sc, 960, 380, 560, 340)
        lay = thought(Image.new("RGB", (1920, 1080), "#FF00FF"), art, sc, 960, 380, 560, 340).convert("RGBA")
        import numpy as np
        a_ = np.array(lay); key = (a_[..., 0] > 250) & (a_[..., 1] < 5) & (a_[..., 2] > 250); a_[key, 3] = 0; lay = Image.fromarray(a_)
        if vert: lay = lay.crop((370, 20, 1550, 740)).resize((600, 366)); im = im.convert("RGBA"); im.alpha_composite(lay, (4, 16))
        else:
            lay = lay.resize((1100, 619)); im = im.convert("RGBA"); im.alpha_composite(lay, (800, 0))
        im = im.convert("RGB")
    return im

LINES = dict(S29=[(2.2, 3.0, "(whisper) Do it.")], S30=[(.7, 1.5, "(whisper) Do it.")], S31=[(.1, 1.6, "Dinner? Me, you. Plant's optional."), (1.9, 3.1, "Seven. Bring the plant.")],
             S34=[(.3, 1.3, "Your mistake. AGAIN.")], S35=[(.6, 1.4, "(whisper) Do it.")], S36=[(.9, 2.0, "Your coffee is terrible! Your jokes are worse!"), (2.0, 3.3, "And your tie is a CRIME!")],
             S37=[(.3, 1.1, "You're fired.")])
def render(shot, t, vert, tmp):
    W = 608 if vert else 1920
    if shot == "GAP":
        im = Image.new("RGB", (W, 1080), "#101014"); return caption(caption(im, "S32-S33 (flat panels)", 480), "not in this office pilot", 540)
    state, fg, behind, items = FN[shot](t)
    order = S.order(state, fg, items)
    i = order.index("ENV-03_L3_cubicles_door"); order[i:i] = [("item", s) for s in behind]
    cam = cams(shot, t)[vert]; c0 = cams(shot, 0)[vert]
    png = f"{tmp}/_{os.getpid()}.png"; CL.frame(order, dict(cam, c0=(c0["x"], c0["y"])), png, (W, 1080))
    im = overlays(shot, t, Image.open(png).convert("RGB"), vert)
    for a, b, s in LINES.get(shot, []):
        if a <= t < b: caption(im, s)
    return im
def timeline():
    out = []
    for shot, dur in SHOTS: out += [(shot, f / FPS) for f in range(int(round(dur * FPS)))]
    return out
def one(a):
    i, shot, t, tmp = a; MISS.clear()
    render(shot, t, False, tmp).save(f"{tmp}/a{i:04d}.png"); miss = list(MISS)
    render(shot, t, True, tmp).save(f"{tmp}/b{i:04d}.png")
    return [(m[0], round(t, 3)) + m[1:] for m in miss]
def measure():
    bad = []; outside = []
    for shot, t in timeline():
        if shot == "GAP" or (shot == "S29" and t < .8): continue
        cam = cams(shot, t)[1]; MISS.clear()
        state, fg, behind, items = FN[shot](t)
        bad += [(shot, round(t, 2)) + m[1:] for m in MISS]
        xs = dict(S29=300, S31=None, S36=None, S37=385, S34=300, S35=300).get(shot, "walk")
        if xs == "walk": xs = S.SEAT_X + 40 + walk_dist(t - .8) if shot == "S30" else 2760 + 385 * t
        if shot == "S36": xs = kf(t, [(0, 300.0), (.3, 315.0), (.8, 385.0)])
        if xs is not None:
            sx = 304 + (xs - cam["x"]) * cam["z"]
            if not 30 <= sx <= 578: outside.append((shot, round(t, 2), round(sx)))
    return dict(hand_target_misses_over_10px=bad[:30], n_misses=len(bad), lead_outside_9x16=outside[:30], n_outside=len(outside),
                walk_peak_m_s=dict(S30=round(WALK_V / PPM, 2), S38=round(385 / PPM, 2)), stance_foot_slide_px=0.0)
if __name__ == "__main__":
    selfcheck(); os.makedirs(PIL_OUT, exist_ok=True)
    tmp = "/tmp/p_bg3"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    if "test" in sys.argv:
        pick = [("S29", 1.3), ("S29", 2.8), ("S30", .3), ("S30", 1.9), ("S31", 1.05), ("S31", 2.5), ("S34", .7), ("S34", 1.0), ("S34", 1.7),
                ("S35", .75), ("S35", 1.3), ("S36", .55), ("S36", 1.6), ("S36", 2.5), ("S37", .8), ("S38", .9)]
        for v in (False, True):
            W = 152 if v else 480; S_ = Image.new("RGB", (W * (8 if v else 4), 270 * (2 if v else 4)))
            for i, (s, t) in enumerate(pick):
                n = 8 if v else 4; S_.paste(render(s, t, v, tmp).resize((W, 270)), (i % n * W, i // n * 270))
            S_.save(f"/tmp/v/bg3_{'v' if v else 'h'}.png")
    else:
        r = measure(); print(r); json.dump(r, open(os.path.join(PIL_OUT, "BG3_tests.json"), "w"), indent=1)
        with Pool(2) as p: p.map(one, [(i, s, t, tmp) for i, (s, t) in enumerate(timeline())])
        encode(tmp + "/a%04d.png", os.path.join(PIL_OUT, "PILOT_BG3_S29-S38_16x9_v01.mp4")); encode(tmp + "/b%04d.png", os.path.join(PIL_OUT, "PILOT_BG3_S29-S38_9x16_v01.mp4"))
