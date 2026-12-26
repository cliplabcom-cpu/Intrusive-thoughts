"""Stage 4B BG3: v01 pilot with new S31 / S36 / S37 staging, boss tie with flutter, line-weight rule (via base),
and S32 + S33 drawn (flat shots) in place of the slate. S29-S30, S34-S35, S38 movement is unchanged v01.
usage: python3 -I bg3_v2.py [clip-times for stills]"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
import bg3_pilot as P
import moto as M, childhood as K, bg5 as B5
from art import cel, flat, RD, EL, line, text, SWC, SWI
from itchars2 import CAST
from PIL import Image

# ---------------------------------------------------------------- office staging fixes
def tie(hx, hy, wind, t):
    """boss's loud tie (boss faces left). wind 0 = hanging on his shirt front, 1 = blown back over his shoulder."""
    x0, y0 = hx - 17, hy + 4; n = 6; L = 74; pts, back = [], []
    for i in range(n + 1):
        u = i / n; ang = math.radians(100 - 118 * wind * min(1, u * 1.4)) + .28 * wind * u * math.sin(t * 26 - u * 6)
        x, y = x0 + L * u * math.cos(ang), y0 + L * u * math.sin(ang); w = 4 + 8 * math.sin(math.pi * min(u, .93))
        nx, ny = -math.sin(ang) * w, math.cos(ang) * w
        pts.append((x + nx, y + ny)); back.append((x - nx, y - ny))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts + back[::-1]) + " Z"
    stripes = "".join(f'<path d="M{pts[i][0]:.1f},{pts[i][1]:.1f} L{back[i + 1][0]:.1f},{back[i + 1][1]:.1f}" stroke="#D93A2B" stroke-width="5"/>' for i in (1, 3))
    return f'<path d="{d}" fill="#F2C230" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + stripes
def s31(t):
    """side two-shot at her desk, both faces readable; he leans in, the lean slips."""
    slip = P.kf(t, [(0, 0.0), (.9, 0.0), (1.02, 1.0), (1.35, 0.0)])
    her_ex = P.kf(t, [(0, P.face("neutral", look=(-1, 0))), (.5, P.face("neutral", browL=(-.04, -.6, .3), look=(-.6, 1))), (1.4, P.face("neutral", browL=(-.04, -.6, .3), look=(-.6, 1))),
                      (1.75, P.face("smile", look=(-1, 0))), (3.2, P.face("smile", look=(-1, 0), lid=.3))])
    her, _ = P.draw("WIFE", -56, 1770, P.FEET, P.S.sit_pose("WIFE", (0, -.25, .8)), P.talk(P.blink(her_ex, t, .7), t, 1.9, 3.1))
    pose = dict(lean=12 + 12 * slip, tilt=-10 * slip, dy=-.05 - .22 * slip, hip_dy=-.05 - .1 * slip, footL=(0, 0, .18), footR=(0, 0, -.22), knee_pole=(0, 0, 1),
                handR=P.CH.hd("A", (.12, -.85, .8), .74), handL=P.CH.hd("A", (-.25, -.9, -.15), .72), poleL=(-1, .2, -.4), poleR=(0, -1, 0))
    ex = P.talk(P.face("shock", eye=1.2) if .95 <= t < 1.3 else P.face("smile"), t, .1, 1.6)
    he, info = P.draw("A", 62, 1530, P.FEET, pose, ex)
    h = info["hands"][1]
    return "empty", False, [], [P.chair(1770), her, he, P.plant(h[0] + 2, h[1] + 22, .55), P.drops(h[0] - 8, h[1] + 30, t, 2)]
def rant_pose(t, point):
    wide = dict(dy=-.14, hip_dy=-.14, footL=(0, 0, .55), footR=(0, 0, -.45), knee_pole=(0, 0, 1), lean=14 + 8 * point)
    fist = P.CH.hd("A", (-.35, -.75, -.1), .7)
    if point < .5:
        return dict(wide, handL=fist, handR=P.CH.hd("A", (.1, -.15 + .25 * math.sin(t * 9), 1), .95), poleL=(-1, .1, -.3), poleR=(0, -1, 0))
    return dict(wide, handL=fist, handR=P.CH.hd("A", (.08, -.5, 1), 1.0), poleL=(-1, .1, -.3), poleR=(0, -1, 0))
def s36(t):
    fall = P.ease(P.U(t, .25, .6))
    crouch = dict(dy=-.6, hip_dy=-.45, knee_pole=(0, 0, 1), footL=(0, 0, .5), footR=(0, 0, -.1), lean=26, **P.arms("A", (.1, -.8, -.6), .8))
    air = dict(dy=0, hip_dy=0, knee_pole=(0, 0, 1), footL=(0, .9, .5), footR=(0, .45, -.3), lean=10, **P.arms("A", (.5, .3, .8), .85))
    land = dict(dy=-.55, hip_dy=-.4, knee_pole=(0, 0, 1), footL=(0, 0, .55), footR=(0, 0, -.45), lean=22, **P.arms("A", (.6, -.4, .6), .8))
    pose = P.kf(t, [(0, P.sit("A", **P.arms("A", (.1, -.5, .8), .7))), (.3, crouch), (.55, air), (.8, land), (1.05, rant_pose(1.05, 0)), (1.85, rant_pose(1.85, 0)), (2.05, rant_pose(2.05, 1))])
    if 1.05 <= t < 1.85: pose = rant_pose(t, 0)
    x = P.kf(t, [(0, 300.0), (.3, 315.0), (.8, 385.0)])
    feet = P.FEET if t < .3 else (P.lerp(P.FEET, P.DESK - 90, P.ease(P.U(t, .3, .58))) if t < .58 else P.lerp(P.DESK - 90, P.DESK, P.U(t, .58, .8) ** 2))
    ex = P.face("angry") if t < .9 else P.talk(P.face("scream"), t, .9, 3.0)
    a, _ = P.draw("A", 68, x, feet, pose, ex)
    blown = P.ease(P.U(t, .9, 1.15))
    b, bi = P.draw("BOS", -72, 690 + 30 * blown, P.FEET, dict(lean=4 - 16 * blown, **P.arms("BOS", (.3, -.6 + .3 * blown, .8), .72)),
                   P.face("angry") if t < .9 else P.face("shock", eye=1.35), tag="S36")
    hx, hy = bi["head"]
    fx = tie(hx, hy, blown, t)
    if t > 1.0: fx += "".join(f'<path d="M{hx - 120 + 12 * i},{hy - 80 + 34 * i + 6 * math.sin(t * 30 + i):.0f} q40,-8 70,2" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for i in range(4))
    for i, (start, word) in enumerate(((1.0, "COFFEE!"), (1.45, "JOKES!"), (1.9, "TIE!"))):
        u = P.U(t, start, start + .55)
        if 0 < u < 1: fx += P.bubble(470 + 190 * u, 250 + 60 * i + 40 * u, word, min(1, u * 4) * .9)
    if t >= 2.05:
        s = 1 + .5 * (1 - P.ease(P.U(t, 2.05, 2.25)))
        fx += f'<text transform="translate(640 180) scale({s:.2f}) rotate(-6)" text-anchor="middle" font-family="DejaVu Sans" font-weight="900" font-size="96" fill="#FFD23F" stroke="{INK}" stroke-width="14" paint-order="stroke">CRIME!</text>'
    return "down", False, [], P.desk_dressing() + [P.chair(P.lerp(300, 215, fall), -88 * fall), b, a, fx]
def s37(t):
    point = P.ease(P.U(t, .15, .35))
    a, _ = P.draw("A", 68, 385, P.DESK, rant_pose(0, 1), P.face("grin"))
    bp = P.lerp(dict(lean=-10, **P.arms("BOS", (.3, -.6, .8), .72)), dict(lean=8, handR=P.CH.hd("BOS", (.15, .05, 1), 1.0), handL=P.CH.hd("BOS", (.2, -1, .1), .8), poleR=(0, -1, 0), poleL=(-1, 0, -.2)), point)
    b, bi = P.draw("BOS", 72, 620, P.FEET, bp, P.talk(P.face("deadpan"), t, .35, 1.1))
    hx, hy = bi["head"]
    tint = f'<ellipse cx="{hx + 4:.0f}" cy="{hy - 42:.0f}" rx="36" ry="40" fill="{"#D93A2B" if t < .35 else "#FFFFFF"}" opacity="{.45 if t < .35 else .4 * P.U(t, .35, .55):.2f}"/>'
    fall = max(0.0, t - .1); y = min(P.FEET - 8, P.DESK - 12 + 1400 * fall * fall); landed = y >= P.FEET - 8
    st = P.P("PRP-16_stapler_cutin_4x", 540, y - 12, .25, 0 if landed else 300 * fall, (80, 33))
    hang = f'<g transform="translate({2 * hx:.0f} 0) scale(-1 1)">{tie(hx, hy, 0, t)}</g>'     # he has turned to face right
    return "frozen", False, [], P.desk_dressing() + [P.chair(215, -88), a, b, hang, tint, st]
_cams = P.cams
def cams(shot, t):
    if shot == "S31":
        z = 1.9 + .12 * P.ease(t / 3.2); return dict(x=1675, y=590, z=z), dict(x=1672, y=575, z=1.55 + .08 * P.ease(t / 3.2))
    return _cams(shot, t)
P.cams = cams; P.FN.update(S31=s31, S36=s36, S37=s37)

# ---------------------------------------------------------------- S32: flat reaction
def heart(x, y, r, col="#F0607A"): return flat(f"M{x},{y+r} C{x-1.7*r},{y-.1*r} {x-.8*r},{y-1.3*r} {x},{y-.4*r} C{x+.8*r},{y-1.3*r} {x+1.7*r},{y-.1*r} {x},{y+r} Z", col, SWI)
def dots():
    return flat(RD(-600, -600, 3200, 2400), "#EDE3CC", 0) + "".join(f'<circle cx="{x + (y // 42 % 2) * 21}" cy="{y}" r="4" fill="#D9CBA8"/>' for x in range(-300, 2300, 42) for y in range(-200, 1400, 42))
def plant(x, base, s): return f'<g transform="translate({x} {base}) scale({s}) translate(-1585 -880)">{B5.plant_huge(1585, 880)}</g>'
A_B = CAST["A"]()["body"]
def s32(t):
    from itfig import figure
    pump = P.ease(P.U(t, .15, .4)) - .25 * math.sin(math.pi * P.U(t, .55, .85))
    wet = t >= .5
    ex = M.E["shock"] if t < .25 else M.E["laugh"]
    body = ""
    for i in range(12):
        a = i * math.pi / 6 + .3; r = 260 + 300 * P.ease(P.U(t, 0, .45)) + 30 * (i % 3)
        x, y = 960 + r * 1.25 * math.cos(a), 470 + r * .8 * math.sin(a)
        body += heart(x, y, 20 + 9 * (i % 3)) if i % 2 == 0 else M.fx_star(x, y)
    up = -.45 + 1.35 * pump
    svg, info = P.draw("A", 30, 940, 1390, dict(handR=P.CH.hd("A", (-.12, up, .6), .9), handL=P.CH.hd("A", (.12, up, .6), .9), lean=-3), ex, ppm=600)
    hx, hy = info["head"]; H = 150
    (ax, ay), (bx, by) = [h[:2] for h in info["hands"]]
    body += svg + plant((ax + bx) / 2, (ay + by) / 2 + 40, 1.0)
    if wet:
        k = (t - .5)
        for i in range(9):
            dx, dy = -150 + 38 * i, -H * .9 + 140 * k + 700 * k * k + 26 * (i % 3)
            body += f'<path d="M{hx+dx:.0f},{hy+dy:.0f} q13,20 0,26 q-13,-6 0,-26 Z" fill="#8CC8EA" stroke="{INK}" stroke-width="3"/>'
        if k < .35: body += K.sfx(1260, 420, "SPLASH!", 80, 8, "#8CC8EA")
    z = 1.0 + .22 * P.ease(P.U(t, 0, .12)); sh = 10 * math.sin(t * 70) * max(0, 1 - t / .4)
    wide = M.img(dots() + body, cam=(960 + sh, 560, z)).convert("RGB")
    tall = M.img(dots() + body, 608, 1080, cam=(950 + sh, 560, z * .78), bg="#EDE3CC").convert("RGB")
    return wide, tall

# ---------------------------------------------------------------- S33: four-panel comic page (panel art 800 x 450)
PW, PH = 800, 450
HOODIE = (("#7A2E5C", "#8A8F99"), ("#571E41", "#6A6F7A"))
def person(k, theta, x, gy, pose, ex, H): return M.fig(k, theta, x, gy, 200, pose, ex, H=H)[0]
def seated(k, theta, hipx, seat_y, ex, hands, lean=4, H=None):
    B = CAST[k]()["body"]; H = H or (58 if k == "A" else 56)
    pose, ox, gy = M.solve(theta, lean, (hipx, seat_y), feet=(hipx + 95 * (1 if theta > 0 else -1), seat_y + 108), hands=(hands, hands), GB=B, GH=H)
    return M.fig(k, theta, ox, gy, 200, pose, ex, H=H)
def bgfill(c): return f'<rect x="-50" y="-50" width="900" height="550" fill="{c}"/>'
def table(y): return cel(RD(250, y, 300, 18, 6), "#9C6B43", SWC) + cel(RD(385, y + 18, 30, 140), "#7A5232", SWC)
def p1(u):     # DATE 1: both stiff, he sweats and spills soup
    laugh = M.E["smile"] if u < .7 else M.E["laugh"]
    spill = P.ease(P.U(u, .5, .9))
    o = bgfill("#4B3A55") + seated("A", 72, 215, 330, M.E["strain"], (318, 300 - 10 * spill), -2)[0] + seated("WIFE", -72, 590, 330, laugh, (548, 232), 4)[0]
    o += table(300) + plant(400, 300, .5)
    o += cel(f"M290 {296} Q318 {316} 346 {296} Z", "#E9E6DF", SWI)
    if spill: o += f'<path d="M340,297 q{40*spill},2 {62*spill},6 l0,{70*spill}" fill="none" stroke="#E2862B" stroke-width="10" stroke-linecap="round"/>'
    for i in range(3): o += f'<path d="M{158-9*i},{150+28*i+14*((u*2+i*.3)%1):.0f} q9,14 0,17 q-9,-3 0,-17 Z" fill="#8CC8EA" stroke="{INK}" stroke-width="2.5"/>'
    for x in (470, 340): o += cel(RD(x - 4, 250, 8, 50), "#F4F1E6", 2.5) + f'<path d="M{x},222 q13,18 0,27 q-13,-9 0,-27" fill="#FFD23F" stroke="{INK}" stroke-width="2.5"/>'
    return o
def p2(u):     # 3 DAYS LATER: the old red bike, both helmeted, her arms around his waist
    bob = 4 * math.sin(u * 28)
    def rider(k, hipx, grip, H, lean, ex):
        B = CAST[k]()["body"]; pose, ox, gy = M.solve(70, lean, (hipx, M.SEAT[1]), hands=(grip, grip), GB=B, GH=H)
        svg, (hx, hy), h = M.fig(k, 70, ox, gy, 180, pose, ex, H=H)
        return svg + M.helmet(hx, hy, h, 70, False)
    wife_h = M.Hpx("A", 180) * .935
    bike = B5.bike(1.0, 0, 0, old=True) + M.spin(u, 26)
    o = bgfill("#F3C888") + flat(RD(-50, 355, 900, 140), "#6E6A72") + line(-50, 355, 850, 355, SWC)
    speed = "".join(f'<path d="M{250-((u*900+i*170)%330):.0f},{90+i*55} l-110,0" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>' for i in range(5))
    body = bike + rider("WIFE", 18, (95, -168), wife_h, 14, M.E["sleepy"]) + rider("A", 82, M.GRIP, M.Hpx("A", 180), 18, M.E["grin"])
    o += speed + f'<g transform="translate(290 {395 + bob:.1f}) scale(.9)">{body}</g>'
    return o
def p3(u):     # 3 WEEKS LATER: one dessert, two spoons, foreheads together
    k = P.ease(P.U(u, .1, .5)); clash = math.sin(math.pi * P.U(u, .6, 1.0))
    o = bgfill("#F6D7D2")
    o += seated("A", 72, 255 + 34 * k, 330, M.E["sleepy"], (388, 258), 8 + 20 * k)[0] + seated("WIFE", -72, 545 - 34 * k, 330, M.E["sleepy"], (412, 258), 8 + 20 * k)[0]   # foreheads together
    o += table(300) + cel("M372 300 L360 262 L440 262 L428 300 Z", "#E9E6DF", SWI) + cel("M362 262 Q400 214 438 262 Z", "#F0A0B0", SWI) + cel(EL(400, 226, 10, 10), "#D93A2B", 2.5)
    for sd in (-1, 1): o += line(400 + sd * 12, 258 - 8 * clash, 400 - sd * 2, 240 - 14 * clash, 5, "#B9C2CB")
    for i, (x, y, r) in enumerate(((400, 80, 24), (330, 120, 14), (475, 118, 17))):
        o += heart(x, y - 12 * P.U(u, .2 * i, .2 * i + 1), r * P.ease(P.U(u, .15 * i, .15 * i + .25)) + .1)
    if clash > .5: o += M.fx_star(400, 236)
    return o
def p4(u):     # 6 MONTHS LATER: couch, she in his hoodie, one takeout box, bigger plant
    rest = P.ease(P.U(u, .5, 1.0))
    o = bgfill("#B9C9B4") + line(560, 130, 790, 130, 8, "#7A5232") + plant(680, 128, .95)
    o += cel(RD(120, 170, 520, 150, 34), "#5A6FA8", SWC)
    o += seated("A", 62, 290, 320, M.E["smile"], (385, 262), -6)[0]
    svg, (hx, hy), h = seated("WIFE", -55, 470 - 42 * rest, 320, M.E["grin"], (400, 262), -4 - 10 * rest)
    for plum, grey in HOODIE: svg = svg.replace(plum, grey)          # his hoodie = her own torso/sleeve construction, recoloured
    hood = cel(f"M{hx-40} {hy-4} Q{hx-52} {hy+34} {hx} {hy+40} Q{hx+52} {hy+34} {hx+40} {hy-4} Z", "#767B86", SWI)     # behind the neck
    strings = "".join(line(hx + dx, hy + 16, hx + dx * 1.2, hy + 44, 3, "#F4F1E6") for dx in (-10, 4))
    o += hood + svg + strings
    o += cel(RD(372, 244, 54, 44, 4), "#F4F1E6", SWI) + line(398, 244, 430, 196, 4, "#9C6B43") + line(408, 244, 446, 204, 4, "#9C6B43")
    o += cel(RD(100, 300, 560, 70, 20), "#46598C", SWC)
    return o
PANELS = [(p1, "DATE 1"), (p2, "3 DAYS LATER"), (p3, "3 WEEKS LATER"), (p4, "6 MONTHS LATER")]
VIEW = ["130 75 540 304", "150 100 540 304", "170 70 460 259", "110 70 580 326"]
_done = {}
def panel(i, u):
    u = min(u, 1.5); key = (i, round(u * 12))
    if key not in _done:
        fn, label = PANELS[i]
        body = f'<svg x="0" y="0" width="{PW}" height="{PH}" viewBox="{VIEW[i]}">{fn(u)}</svg>'
        im = M.img(body, PW, PH).convert("RGB")
        chip = M.img(cel(RD(6, 6, 40 + 24 * len(label), 58, 6), "#FFFDF5", SWC) + text(26, 47, label, 34), PW, PH)
        im.paste(chip, (6, PH - 70), chip)
        from PIL import ImageDraw
        ImageDraw.Draw(im).rectangle([0, 0, PW - 1, PH - 1], outline=(26, 26, 30), width=9)
        _done[key] = im
    return _done[key]
def s33(t):
    out = []
    for size, pos in (((1920, 1080), [(130, 62), (990, 62), (130, 568), (990, 568)]), ((608, 1080), [(74, 26), (74, 290), (74, 554), (74, 818)])):
        pw, ph = (800, 450) if size[0] == 1920 else (460, 259)
        page = M.img(dots(), size[0], size[1], bg="#EDE3CC").convert("RGB")
        for i, (x, y) in enumerate(pos):
            u = t - 1.5 * i
            if u < 0: continue
            s = {0: .9, 1: 1.05}.get(int(u * FPS), 1.0)
            if i == 3: s *= 1 + .05 * P.ease(P.U(u, .2, 1.5))
            w, h = int(pw * s), int(ph * s)
            page.paste(panel(i, u).resize((w, h), Image.LANCZOS), (x + (pw - w) // 2, y + (ph - h) // 2))
        out.append(page)
    return tuple(out)

# ---------------------------------------------------------------- timeline: v01 order, slate replaced by S32 (1.3 s) + S33 (6 s)
SHOTS = [("S29", 3.0), ("S30", 2.5), ("S31", 3.2), ("S32", 1.3), ("S33", 6.0), ("S34", 2.5), ("S35", 1.5), ("S36", 3.3), ("S37", 1.2), ("S38", 1.3)]
FLAT = dict(S32=s32, S33=s33)
def office(shot, t):
    tmp = "/tmp/p_bg3v2"; os.makedirs(tmp, exist_ok=True)
    return tuple(P.render(shot, t, v, tmp) for v in (False, True))
def frame(t):
    at = 0.0
    for shot, dur in SHOTS:
        if t < at + dur - 1e-9: break
        at += dur
    u = t - at
    if shot in FLAT:
        a, b = FLAT[shot](u)
    else:
        a, b = office(shot, u)
    if shot == "S34" and u < .25:          # page-turn wipe out of the comic page
        old = s33(6.0); k = P.ease(u / .25); out = []
        for o, n in zip(old, (a, b)):
            n = n.copy(); x = int(o.width * (1 - k))
            if x > 0: n.paste(o.crop((o.width - x, 0, o.width, o.height)), (0, 0))
            out.append(n)
        a, b = out
    return a, b
TOTAL = sum(d for _, d in SHOTS)
if __name__ == "__main__":
    render("BG3_S29-S38", frame, 0.0, TOTAL, test=[float(a) for a in sys.argv[1:]] or None)
