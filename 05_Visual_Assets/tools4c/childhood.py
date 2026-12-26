"""Childhood S01-S09 (STORYBOARD_V2 0:00-0:16) with the approved REV2 child (CAST 'C') and teacher (CAST 'TCH').
BG1 classroom is new art built from the BG1 concept board (PROPOSED). usage: python3 -I childhood.py [t ...]"""
import os, sys, math, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
from itbody import Fig
sys.path.insert(0, os.path.join(ROOT, "05_Visual_Assets", "tools3c"))
from art import cel, flat, D, RD, EL, line, text, svg, SWC, SWI, SWD
from sheetlib import STATE, lib
from itchars2 import CAST
from itfig import figure
import poses as PZ

PPM = 300; FLOOR = 900
E = lib(skew=0.03)
H = {k: u / 100 * 1.75 * PPM / h for k, (u, h) in dict(C=(72, 4.0), TCH=(105, 7.5)).items()}
CB = CAST["C"]()["body"]; TB_ = CAST["TCH"]()["body"]
def hd(B, d, r=1.0): return PZ.hand(B, d, r)
def ex(name, **k): e = dict(E[name]); e.update(k); return e
def fig(key, theta, x, feet, pose=None, e=None, gap=False, scale=1.0, head_yaw=0.0):
    ch = CAST[key](); n = len(STATE["defs"])
    p = dict(ch["body"].get("neutral_pose", {})); p.update(pose or {})
    s = figure(ch, theta, x, feet, H[key] * scale, pose=p, ex=e or E["smile"], gap=gap, head_yaw=head_yaw)
    return "<defs>" + "".join(STATE["defs"][n:]) + "</defs>" + s
def to_img(body, cam=(960, 540, 1.0), bg=None):
    STATE["defs"] = []
    cx, cy, z = cam
    cx = min(max(cx, 960 / z), 1920 - 960 / z); cy = min(max(cy, 540 / z), 1080 - 540 / z)
    g = f'<g transform="translate(960,540) scale({z}) translate({-cx},{-cy})">{body}</g>'
    return svg_img(doc((f'<rect width="1920" height="1080" fill="{bg}"/>' if bg else "") + g)).convert("RGB")
def crop(im, x=960):
    x = int(min(max(x, 304), 1616)); return im.crop((x - 304, 0, x + 304, 1080))
# ------------------------------------------------------------------ BG1
def room(party, clock=0.0):
    o = flat(RD(0, 0, 1920, 812), "#EBDDB8") + flat(RD(0, 0, 330, 812), "#D9C69C") + line(330, 0, 330, 812, SWC)     # corner plane, screen-left
    o += cel(RD(610, 210, 770, 340, 6), "#2B3340", SWC) + cel(RD(610, 550, 770, 28), "#8C6A43", SWI)
    o += cel(RD(1480, 400, 330, 260, 4), "#8C6A43", SWC) + flat(RD(1494, 414, 302, 232), "#CFE0E6", SWI) + line(1645, 414, 1645, 646, SWC) + line(1494, 530, 1796, 530, SWC)
    o += flat(EL(1540, 260, 62, 62), "#FFFFFF", SWC)
    for i in range(12):
        a = i * math.pi / 6; o += line(1540 + 50 * math.sin(a), 260 - 50 * math.cos(a), 1540 + 57 * math.sin(a), 260 - 57 * math.cos(a))
    a = math.floor(clock * 2) * math.pi / 30
    o += line(1540, 260, 1540 + 46 * math.sin(a), 260 - 46 * math.cos(a), SWI) + line(1540, 260, 1562, 274, SWC)
    o += flat(RD(0, 786, 1920, 26), "#8C6A43", SWI) + flat(RD(0, 812, 1920, 268), "#C9A06A") + line(0, 812, 1920, 812, SWC)
    for y in (850, 900, 960, 1030): o += line(0, y, 1920, y)
    if party:
        o += line(0, 112, 1920, 112, SWI)
        for i in range(16):
            x = i * 120; o += flat(D([(x, 112), (x + 100, 112), (x + 50, 190)]), ["#D94B4B", "#F2C230", "#6A4C93"][i % 3], SWI)
        for x, y, c in ((110, 420, "#D94B4B"), (182, 486, "#F2C230"), (1800, 420, "#6A4C93"), (1730, 486, "#D94B4B")):
            o += line(x, y + 58, x + 8, y + 150) + cel(EL(x, y, 46, 58), c, SWI)
    return o
def table(x, top, w=300, floor=FLOOR, col="#A87040"):
    return (cel(RD(x - w / 2 + 16, top + 20, 18, floor - top - 20), "#7A5634", SWI) + cel(RD(x + w / 2 - 34, top + 20, 18, floor - top - 20), "#7A5634", SWI)
            + cel(RD(x - w / 2, top, w, 30, 5), col, SWC) + cel(RD(x - w / 2 + 14, top + 30, w - 28, 70), "#8C5B32", SWI))
def cake(x, base, t, lean=0.0, wreck=False):
    o = cel(EL(x, base, 118, 16), "#E9E6DF", SWI)
    if wreck:
        o += cel(D([(x - 104, base - 4), (x - 112, base - 46), (x - 70, base - 30), (x - 40, base - 58), (x - 6, base - 22), (x + 30, base - 62), (x + 66, base - 26), (x + 104, base - 56), (x + 104, base - 4)]), "#F6C9D0", SWC)
        for dx, dy in ((-150, -30), (-124, -96), (140, -80), (162, -18), (70, -110)):
            o += cel(EL(x + dx, base + dy, 14, 11), "#FFF4F4", SWI)
        return o
    o += cel(RD(x - 100, base - 76, 200, 76, 10), "#F6C9D0", SWC) + cel(D([(x - 100, base - 70), (x + 100, base - 70), (x + 100, base - 56), (x + 70, base - 46), (x + 40, base - 56), (x + 5, base - 42), (x - 30, base - 56), (x - 65, base - 46), (x - 100, base - 56)]), "#FFF4F4", SWI)
    for i in range(8):
        cx = x - 77 + i * 22; fl = 3 * math.sin(t * 13 + i * 2.1) - lean
        o += cel(RD(cx - 4, base - 106, 8, 30), ["#D94B4B", "#6A4C93"][i % 2], SWD) + flat(f"M{cx} {base-108} q-9 -12 {fl:.1f} -28 q{9-fl:.1f} 16 {-fl:.1f} 28 Z", "#F7B733", SWD)
    return o
def pupil_sil(x, base, s=1.0, down=False, col="#3E4660"):
    """anonymous classmate from behind (same flat silhouette language as the BG2 crowd)."""
    hy = base - (150 if not down else 118) * s; hx = x + (0 if not down else 26 * s)
    return (flat(f"M{x-86*s} {base} q0 {-120*s} {86*s} {-120*s} q{86*s} 0 {86*s} {120*s} Z", col, SWC) + flat(EL(hx, hy, 52 * s, 56 * s), col, SWC))
def caption_box(txt, k):
    if k <= 0: return ""
    s = min(1, k) * (1 + .1 * math.sin(math.pi * min(1, k)))
    return f'<g transform="translate(200 90) scale({s:.3f})">{cel(RD(-130, -46, 260, 92, 8), "#FFFDF5", SWC)}{text(0, 16, txt, 46, anchor="middle")}</g>'
def frosting(hx, chin, h, full=True):
    """splats on the face; the eye band is left clear."""
    top = chin - h; c = "#FFF4F4"
    def P(dx, y): return f"{hx+dx*h:.0f},{top+y*h:.0f}"
    sw = max(2, h * .012)
    if not full: return flat(f"M{P(.17,.71)} Q{P(.27,.66)} {P(.36,.69)} Q{P(.31,.72)} {P(.37,.75)} Q{P(.26,.78)} {P(.19,.75)} Q{P(.23,.73)} {P(.17,.71)} Z", c, sw)
    mask = (f"M{P(-.36,.3)} Q{P(-.3,.06)} {P(-.08,.1)} Q{P(.06,-.03)} {P(.2,.09)} Q{P(.4,.12)} {P(.36,.34)} Q{P(.48,.55)} {P(.36,.72)} Q{P(.38,.93)} {P(.15,.95)} "
            f"Q{P(.02,1.08)} {P(-.14,.96)} Q{P(-.38,.95)} {P(-.35,.73)} Q{P(-.48,.54)} {P(-.36,.3)} Z")
    holes = "".join(EL(hx + sd * .17 * h, top + .52 * h, .115 * h, .09 * h) for sd in (-1, 1))
    mouth = EL(hx + .02 * h, top + .79 * h, .2 * h, .085 * h)
    return f'<path d="{mask} {holes} {mouth}" fill="{c}" fill-rule="evenodd" stroke="{INK}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>'
def sfx(x, y, s, size, rot=0, col="#F2C230"):
    return f'<g transform="translate({x} {y}) rotate({rot})"><text text-anchor="middle" font-family="DejaVu Sans" font-weight="800" font-size="{size}" fill="{col}" stroke="{INK}" stroke-width="{size*.16:.0f}" stroke-linejoin="round" paint-order="stroke">{s}</text></g>'
# ------------------------------------------------------------------ flat close-ups
def face_cu(e, h, chin=930, x=960, theta=0, frost=None, extra="", gap=False, shake=(0, 0), bgc="#EADFC6", pose=None):
    """child bust: draw the whole figure big and let the frame crop it."""
    s = h / H["C"]; feet = chin + (CB["neck_y"] + .1) * h
    body = f'<g transform="translate({shake[0]} {shake[1]})">{fig("C", theta, x, feet, pose, e, gap, s)}'
    if frost is not None: body += frosting(x, chin, h, frost)
    return body + "</g>" + extra
def cu_img(body, z=1.0, cy=540, bgc="#EADFC6"):
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#DCCFB2"/>' for y in range(20, 1080, 46) for x in range(20 + (23 if (y // 46) % 2 else 0), 1920, 46))
    return to_img(f'<rect x="-400" y="-400" width="2720" height="1880" fill="{bgc}"/>' + dots + body, (960, cy, z))
def burst_on(im, drawing, k, cx, cy, rx, ry):
    if k <= 0: return im
    sc = min(1, k) * (1 + .08 * math.sin(math.pi * min(1.0, max(0, k - 1))))
    k_ = rx / 420
    if sc < .01: return im            # thought() cannot resize to 0 px
    return thought(im, f'<g transform="translate({cx} {cy}) scale({k_:.3f}) translate(-960 -450)">{drawing}</g>', sc, cx, cy, rx, ry)
def two(fn_wide, burst=None):
    return fn_wide
SIL = "#3E4660"
def party_wide(t, ex_c, pose_c, cakeit=True, sway=True):
    o = room(True, t) + fig("C", 0, 960, FLOOR, pose_c, ex_c) + table(960, 735, 330) + (cake(960, 737, t) if cakeit else "")
    o += fig("TCH", -18, 1215, FLOOR, dict(handL=hd(TB_, (-.3, -.45, .9), .62), handR=hd(TB_, (-.3, -.45, .9), .62)), E["smile"])
    px, py = 1175, 590
    o += "".join(cel(EL(px, py - i * 9, 44, 9), "#FFFFFF", SWI) for i in range(3))
    k = int(t * 3) % 2 if sway else 0
    for i, x in enumerate((180, 470, 1480, 1760)): o += pupil_sil(x + (8 if (i + k) % 2 else -8), 1110, 1.25)
    return o
CLASP = dict(handL=hd(CB, (-.45, -.75, .55), .8), handR=hd(CB, (-.45, -.75, .55), .8))
# ------------------------------------------------------------------ shots
def s01(t):
    z = 1 + .04 * t / 2
    o = party_wide(t, ex("smile", look=(0, .7)), CLASP) + caption_box("AGE 8", U(t, .2, .4))
    a = to_img(o, (960, 540 + 20 * t / 2, z)); b = crop(to_img(party_wide(t, ex("smile", look=(0, .7)), CLASP), (960, 560, z)), 985)
    cap = to_img(caption_box("AGE 8", 1) , bg="#000000")
    if t >= .2: b.paste(cap.crop((64, 40, 336, 140)).resize((204, 75)), (20, 30))
    if t >= .3: caption(a, "What if you let your intrusive thoughts win?"); caption(b, "What if you let your intrusive thoughts win?")
    return a, b
FROSTFACE = (cel(EL(960, 450, 150, 140), "#C9C9C9", 8) + flat(EL(960, 505, 170, 62), "#F0F0F0", 8)
             + flat(EL(905, 425, 26, 14), "#333", 0) + flat(EL(1015, 425, 26, 14), "#333", 0)
             + "".join(flat(RD(832 + i * 37, 270, 14, 62), "#888", 5) + flat(f"M{839+i*37} 268 q-14 -20 0 -46 q14 26 0 46 Z", "#E8E8E8", 5) for i in range(8)))
def s02(t):
    u = t - 2.0; snap = ease(U(u, 0, .18))
    e = ex("smile" if u > 1.9 else "neutral", pupil=.45 + .75 * U(u, .3, 1.0), eye=1.0 + .25 * U(u, .6, .9), browL=(-.05 * U(u, .7, .9), -.3, .3), browR=(-.05 * U(u, .7, .9), -.3, .3))
    nod = 34 * math.sin(math.pi * U(u, 1.8, 2.15))
    body = face_cu(e, 900, chin=920 + nod)
    a = cu_img(body, 1.0 + .08 * snap, 560)
    b = crop(cu_img(face_cu(e, 620, chin=860 + nod * .7), 1.0 + .08 * snap, 560))
    k = U(u, 1.4, 1.6) + U(u, 1.6, 1.75)
    if k > 0:
        wide = burst_on(a, FROSTFACE, k, 1550, 330, 350, 270); tall = burst_on(a, FROSTFACE, k, 960, 260, 300, 215); a, b = wide, crop(tall)
    if 1.7 <= u: caption(a, "(whisper) Do it."); caption(b, "(whisper) Do it.")
    return a, b
CX3, DX3 = 790, 1015      # child, cake
def face_point(theta, pose):
    """centre of the child's face in the upright (un-toppled) figure."""
    ch = CAST["C"](); p = dict(ch["body"].get("neutral_pose", {})); p.update(pose)
    g = Fig(ch["body"], H["C"], theta, CX3, FLOOR, p); g.draw(None, ch["body"].get("deco_back"), ch["body"].get("deco_front"))
    return g.head_anchor[0], g.head_anchor[1] - .45 * H["C"]
def cake_rim(x, base):
    """front wall of the burst cake: drawn over the face so it reads as inside."""
    return (cel(D([(x - 108, base), (x - 116, base - 40), (x - 84, base - 34), (x - 62, base - 52), (x - 34, base - 24), (x - 4, base - 20), (x + 28, base - 30), (x + 54, base - 56), (x + 78, base - 36), (x + 112, base - 46), (x + 108, base)]), "#F6C9D0", SWC)
            + "".join(cel(EL(x + dx, base + dy, rx, ry), "#FFF4F4", SWI) for dx, dy, rx, ry in ((-58, -30, 30, 17), (-8, -20, 46, 18), (56, -34, 32, 19))))
def cake_debris(x, base, v):
    """candles and cream thrown by the impact, v seconds after it."""
    r = random.Random(7); o = ""
    for i in range(22):
        ang = r.uniform(-2.7, -.45); sp = r.uniform(260, 620); px = x + math.cos(ang) * (60 + sp * v); py = base - 50 + math.sin(ang) * sp * v + 1100 * v * v
        py = min(py, 656 + r.uniform(0, 6))          # lands on the table top, never falls through it
        if i < 7: o += f'<g transform="rotate({r.uniform(-400,400)*min(v,.45):.0f} {px:.0f} {py:.0f})">{cel(RD(px-4, py-15, 8, 30), ["#D94B4B","#6A4C93"][i%2], SWD)}</g>'
        else: o += cel(EL(px, py, r.uniform(7, 15), r.uniform(6, 12)), "#FFF4F4", SWD)
    return o
def s03(t):
    u = t - 4.4
    lean = 4 + 16 * ease(U(u, 0, .75)) - 8 * ease(U(u, .8, .95)) + 24 * ease(U(u, .95, 1.2))
    look_cam = ease(U(u, .7, .9)); hit = u >= 1.2
    theta = 66 - 34 * look_cam * (1 - ease(U(u, 1.0, 1.15)))
    e = ex("neutral", mouth=dict(curve=0, skew=0, open=.05, w=10, pow=.6)) if u < .75 else ex("grin", lid=.3, browL=(.012, .9, 0), browR=(-.03, .2, .3))
    if hit: e = ex("sleepy")
    v = max(0.0, u - 1.2); flail = math.sin(v * 22) * math.exp(-v * 4)
    hL = hd(CB, (.3, -.55, -.5 + .6 * flail), .85); hR = hd(CB, (.3, -.55, -.5 - .6 * flail), .85)
    pose = dict(handL=hL, handR=hR, footL=(0, 0, .25), footR=(0, 0, -.25), lean=lean, hip_dz=.1 * U(u, .95, 1.2))
    # topple about the planted feet so the face travels on an arc into the cake; accelerates like a fall
    k = U(u, .95, 1.2) ** 2
    fx, fy = face_point(66, dict(pose, lean=36, hip_dz=.1))
    tx, ty = DX3 - 12, 630
    phi = math.degrees(math.atan2(ty - FLOOR, tx - CX3) - math.atan2(fy - FLOOR, fx - CX3))
    reach = math.hypot(tx - CX3, ty - FLOOR) - math.hypot(fx - CX3, fy - FLOOR)          # toes lift by this much
    ang = math.radians(math.atan2(ty - FLOOR, tx - CX3) * 180 / math.pi)
    bounce = -10 * math.sin(math.pi * U(v, .06, .24))
    child = fig("C", theta, CX3, FLOOR, pose, e)
    child = f'<g transform="translate({reach*math.cos(ang)*k:.1f} {reach*math.sin(ang)*k+bounce:.1f}) rotate({phi*k:.2f} {CX3} {FLOOR})">{child}</g>'
    o = room(True, t) + child + table(DX3 + 40, 662, 300)
    if not hit:
        o += cake(DX3, 664, t, 20 * ease(U(u, .1, .9)))
        if 1.08 <= u:        # two smear frames trail the head
            o += "".join(f'<path d="M{850+i*30},{470+i*30} q75,30 {110-i*8},{95-i*10}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>' for i in range(3))
    else:
        squash = math.exp(-v * 9) * math.cos(v * 34)
        o += f'<g transform="translate({DX3} 664) scale({1+.28*squash:.3f} {1-.4*squash:.3f}) translate({-DX3} -664)">{cake(DX3, 664, t, wreck=True)}</g>'
        o += f'<clipPath id="face"><rect x="{DX3-110}" y="440" width="220" height="222"/></clipPath><g clip-path="url(#face)">{child}</g>'
        o += f'<g transform="translate({DX3} 664) scale({1+.2*squash:.3f} {1-.3*squash:.3f}) translate({-DX3} -664)">{cake_rim(DX3, 664)}</g>'
        o += cake_debris(DX3, 664, v)
    z = 1.85 + (.16 * ease(U(u, 1.2, 1.3)))
    splat = (lambda x, size: sfx(x, 415, "SPLOOSH!", size, -8, "#FFF4F4")) if hit else (lambda x, size: "")
    a = to_img(o + splat(1010, 74), (935, 590, z)); b = crop(to_img(o + splat(950, 46), (950, 590, z * .86)))
    if 1.2 <= u < 1.25:
        from PIL import Image
        a = Image.new("RGB", a.size, "#FFFFFF"); b = Image.new("RGB", b.size, "#FFFFFF")
    return a, b
def confetti(u, n=90):
    r = random.Random(4); o = ""
    for i in range(n):
        x = r.uniform(0, 1920); y = (r.uniform(-500, 500) + u * r.uniform(260, 430)); a = r.uniform(0, 180) + u * r.uniform(-200, 200)
        o += f'<rect x="{x:.0f}" y="{y:.0f}" width="18" height="10" transform="rotate({a:.0f} {x+9:.0f} {y+5:.0f})" fill="{["#D94B4B","#F2C230","#6A4C93","#FFFFFF"][i%4]}" stroke="{INK}" stroke-width="2"/>'
    return o
def s04(t):
    u = t - 6.2
    blink = .05 if .25 <= u < .38 else 1.0
    grin = u >= .7
    e = ex("grin", skew=0) if grin else ex("neutral", eye=blink)
    if grin: e = ex("grin", mouth=dict(curve=.026, skew=.05, open=.075, teeth=.038, w=28, shift=4), lid=.12)
    pull = ease(U(u, 0, .9)); z = 2.1 - .75 * pull
    bg = room(True, t) + fig("TCH", -12, 1420, FLOOR, dict(handL=hd(TB_, (.1, -.2, .7), .5), handR=hd(TB_, (.1, -.2, .7), .5)), E["laugh"]) + "".join(cel(EL(1395, 600 - i * 9, 52, 9), "#FFFFFF", SWI) for i in range(3))
    hop = lambda i: -34 * abs(math.sin(u * 7 + i))
    sil = "".join(pupil_sil(x, 1100 + hop(i), 1.25) for i, x in enumerate((300, 620, 1330, 1680)))
    body = bg + face_cu(e, 340, chin=700, gap=grin, frost=True) + sil + confetti(u)
    if .1 <= u < .35: body += fx_burst(1800, 440, 90)
    a = to_img(body, (960, 530, z)); b = crop(to_img(body, (960, 540, max(1.0, z * .9))))
    return a, b
def fx_burst(cx, cy, r): return jagged(cx, cy, r, r, 9, "#FFFFFF", 6)
# ---- exam room
def desk_row(t, writer=True):
    o = ""
    for i, x in enumerate((530, 1340, 1680)):
        bob = 3 * math.sin(t * 16) if (writer and i == 1) else 0
        o += pupil_sil(x, 790 + bob * .3, .82, down=True) + table(x, 752, 250, 900) + flat(RD(x - 46, 742, 92, 12), "#FFFFFF", SWI)
        if writer and i == 1: o += line(x + 40 + bob * 3, 744, x + 62 + bob * 3, 712, SWC, "#F2C230")
    return o
def exam_child(e, pose, frost=True, theta=0, x=960, t=0, vib=0):
    feet = FLOOR - 24
    o = fig("C", theta, x + vib, feet, pose, e)
    if frost: o += frosting(x + vib, feet - (CB["neck_y"] + .12 + pose.get("dy", 0)) * H["C"], H["C"], False)
    return o
FLAT_HANDS = dict(dy=-.28, handL=hd(CB, (-.05, -.78, .6), .92), handR=hd(CB, (-.05, -.78, .6), .92), poleL=(-1, -.2, -.5), poleR=(1, -.2, -.5))
def teacher_back(x=1200): return fig("TCH", 180, x, 830, dict(handR=hd(TB_, (.35, .45, .6), .8)), E["neutral"])
def s05(t):
    u = t - 8.0
    o = room(False, t) + teacher_back(1230) + desk_row(t) + exam_child(ex("neutral", look=(0, 0)), FLAT_HANDS) + table(960, 752, 280) + flat(RD(905, 740, 110, 14), "#FFFFFF", SWI)
    z = 1 + .03 * u / 1.5
    a = to_img(o, (960, 560, z)); b = crop(to_img(o, (960, 590, 1.12 * z)))
    return a, b
SCREAMBOCA = (flat("M700 360 q260 -170 520 0 q-20 290 -260 300 q-240 -10 -260 -300 Z", "#333", 14) + flat("M770 356 q190 -90 380 0 l-14 52 q-175 -44 -352 0 Z", "#FFFFFF", 8)
              + flat("M830 590 q130 -110 260 0 q-120 90 -260 0 Z", "#999", 8))
def s06(t):
    u = t - 9.5; snap = ease(U(u, 0, .16))
    look = (-1, 0) if .25 <= u < .55 else (0, 0)
    e = ex("neutral", eye=1.2, pupil=.6, look=look, mouth=dict(curve=-.012, skew=0, w=12))
    drop = ""
    if u > .4:
        y = 410 + 120 * U(u, .4, 1.5); drop = flat(f"M1235 {y} q-26 44 0 58 q26 -14 0 -58 Z", "#CFE9F5", 6)
    body = face_cu(e, 900, chin=920, frost=None, extra=drop) + frosting(960, 920, 900, False)
    a = cu_img(body, 1.0 + .08 * snap, 560)
    b = crop(cu_img(face_cu(e, 620, chin=860, extra=drop.replace("1235", "1150")) + frosting(960, 860, 620, False), 1.0 + .08 * snap, 560))
    k = U(u, .8, 1.0) + U(u, 1.0, 1.12)
    if k > 0:
        wide = burst_on(a, SCREAMBOCA, k, 1540, 320, 350, 260); tall = burst_on(a, SCREAMBOCA, k, 960, 250, 300, 215); a, b = wide, crop(tall)
    return a, b
def s07(t):
    u = t - 11.0; build = U(u, 0, 1.4)
    j = 4 * build; vib = (j if int(t * 12) % 2 else -j)
    red = ("#E5484D", .08 + .42 * build)
    if u < 1.4:
        e = ex("strain", eye=1.05 + .35 * build, flush=red, mouth=dict(curve=-.02, skew=0, open=.0, w=12 - 4 * build))
        fists = dict(dy=-.28 + .03 * (int(t * 12) % 2), handL=hd(CB, (.15, -.75, .65), .9), handR=hd(CB, (.15, -.75, .65), .9))
        o = room(False, t) + desk_row(t, False) + exam_child(e, fists, vib=vib) + table(960, 752, 300)
        if build > .4:   # puffed cheeks
            cy = 876 - (CB["neck_y"] - .16) * H["C"] - .2 * H["C"]
            o += "".join(f'<ellipse cx="{960+vib+sd*40}" cy="{cy}" rx="{10+14*build}" ry="{8+10*build}" fill="#F08A7E" stroke="{INK}" stroke-width="3"/>' for sd in (-1, 1))
        cam = (960 + vib, 610, 2.4)
        return to_img(o, cam), crop(to_img(o, (960 + vib, 610, 2.1)))
    op = .02 + .12 * ease(U(u, 1.4, 1.9)); q = .006 * math.sin(t * 40)
    e = ex("neutral", eye=1.35, pupil=.5, flush=red, mouth=dict(curve=-.01, skew=0, open=op + q, w=14, pow=.55, teeth=.02))
    a = cu_img(face_cu(e, 1500, chin=880), 1.0, 540); return a, crop(cu_img(face_cu(e, 700, chin=800), 1.0, 540))
def s08(t):
    u = t - 12.9
    sh = (8 * math.sin(t * 90), 8 * math.cos(t * 77))
    lines_ = "".join(f'<path d="M{960+math.cos(a)*620:.0f},{600+math.sin(a)*440:.0f} L{960+math.cos(a-.03)*1400:.0f},{600+math.sin(a-.03)*1400:.0f} L{960+math.cos(a+.03)*1400:.0f},{600+math.sin(a+.03)*1400:.0f} Z" fill="{INK}"/>' for a in [i * math.pi / 13 for i in range(26)])
    rings = "".join(f'<ellipse cx="960" cy="700" rx="{r}" ry="{r*.72}" fill="none" stroke="#FFFFFF" stroke-width="16"/>' for r in [360 + ((u * 1100 + k * 260) % 780) for k in range(3)])
    e = ex("scream", mouth=dict(curve=-.01, skew=0, open=.3, teeth=.035, w=36, pow=.55, tongue=True), flush=("#E5484D", .3))
    body = rings + face_cu(e, 1150, chin=1030, shake=sh)
    letters = sfx(960 + sh[0], 190 + sh[1], "AAAAAAHHH!", 190 + 30 * math.sin(min(u, .3) * 10), -4)
    bgd = f'<rect x="-200" y="-200" width="2320" height="1480" fill="#F2C230"/>' + lines_
    a = to_img(bgd + body + letters)
    b = crop(to_img(bgd + rings + face_cu(e, 720, chin=900, shake=sh) + sfx(960 + sh[0], 190 + sh[1], "AAAAHHH!", 90, -4)))
    if u < 1 / 24:
        from PIL import Image
        a = Image.new("RGB", a.size, "#FFFFFF"); b = Image.new("RGB", b.size, "#FFFFFF")
    return a, b
# ---- walk: planted-foot gait, stride in head units
def gait(dist_px, stride=.85):
    s = stride * H["C"]; ph = (dist_px / s) % 2.0
    def foot(p):
        p %= 2.0
        if p < 1: return (0, 0.0, stride * (.5 - p))                 # stance: moves back exactly as the body moves forward
        q = p - 1; return (0, .3 * math.sin(math.pi * q), stride * (-.5 + q))
    return foot(ph), foot(ph + 1)
def s09(t):
    u = t - 14.0
    turnk = ease(U(u, .1, .55)); tt = 180 - 248 * turnk
    teach = dict(handR=hd(TB_, (.35, .45, .6), .8)) if turnk < .5 else dict(handL=hd(TB_, (.25, .1, 1), 1.0), handR=hd(TB_, (.5, -.8, .1), .8), poleL=(0, -1, 0))
    x0, x1 = 960, 250
    st = ease(U(u, .25, .45))                                         # gets up
    walk = U(u, .45, 1.8); x = x0 + (x1 - x0) * walk; moving = 0 < walk < 1
    fl, fr = gait((x0 - x) / .88) if moving else ((0, 0, .08), (0, 0, -.08))
    arrived = u >= 1.8
    if u < .45:
        pose = dict(FLAT_HANDS, dy=-.28 * (1 - st)); theta = -62 * st; e = ex("worried")
    else:
        sw = .6 * math.sin((x0 - x) / (.85 * H["C"] * .88) * math.pi) if moving else 0
        pose = dict(footL=fl, footR=fr, handL=hd(CB, (.15, -1, .8 * sw), .93), handR=hd(CB, (.15, -1, -.8 * sw), .93), lean=5, dy=-.05 * abs(sw) / .6 if moving else 0)
        theta = -62; e = ex("neutral", browL=(.008, .8, 0), browR=(.008, .8, 0))
    if arrived:
        theta = -118 + 30 * ease(U(u, 1.85, 1.98)); pose = dict(handL=hd(CB, (.15, -1, 0), .93), handR=hd(CB, (.15, -1, 0), .93))
        e = ex("smug", mouth=dict(curve=.022, skew=.06, w=22, shift=3))
    frozen = room(False, 14.0)
    teacher = fig("TCH", tt, 1230, 830 + 20 * turnk, teach, E["angry"] if turnk >= .5 else E["neutral"])
    child = exam_child(e, pose, theta=theta, x=x, frost=theta > -100)
    papers = "".join(f'<g transform="translate({px} {py+6*math.sin(u*3+i)}) rotate({a})">{flat(RD(-40,-26,80,52),"#FFFFFF",SWI)}{line(-26,-8,26,-8)}{line(-26,8,14,8)}</g>' for i, (px, py, a) in enumerate(((420, 330, -18), (760, 250, 24), (1100, 380, -35), (1420, 210, 12), (1600, 480, 40))))
    chalk = ""
    if u < .6: chalk = line(1300, 440 - 20 * u, 1322, 418 - 26 * u, 9, "#FFFFFF") + line(1334, 428 + 90 * u * u, 1346, 446 + 110 * u * u, 9, "#FFFFFF") + (sfx(1400, 370, "SNAP!", 46, 8, "#FFFFFF") if u < .4 else "")
    order = [desk_row(14.0, False), table(960, 752, 280)]
    body = frozen + teacher + papers + chalk + order[0] + (child + order[1] if u < .45 else order[1] + child)
    a = to_img(body)
    camx = 960 if u < .45 else max(304, x)
    if .1 <= u < .9: camx = 1100 if u < .45 else camx
    b = crop(to_img(body), camx)
    if .5 <= u < 1.2: caption(a, '"Corner."'); caption(b, '"Corner."')
    return a, b
SHOTS = [(0.0, s01), (2.0, s02), (4.4, s03), (6.2, s04), (8.0, s05), (9.5, s06), (11.0, s07), (12.9, s08), (14.0, s09)]
def frame(t):
    return [f for s, f in SHOTS if t >= s - 1e-9][-1](t)
if __name__ == "__main__":
    render("CHILDHOOD_S01-S09", frame, 0.0, 16.0, test=[float(a) for a in sys.argv[1:]] or None)
