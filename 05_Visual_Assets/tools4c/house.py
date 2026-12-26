"""S44-S50 (STORYBOARD_V2 1:34.4-1:51.1): the shots missing from v02. Rooms are the existing ENV-04W / ENV-04M v2 (A) plates and
ENV-05 road/house art; characters are the REV2 rig. The family photo (toddler/baby) in ENV-04M v2 A is PROPOSED, not approved."""
import os, math
from PIL import Image, ImageDraw, ImageOps
from base import *
import moto as M
import childhood as K
import bg3_v2 as O
from art import cel, flat, D, RD, EL, line, text, SWC, SWI, SWD
import bg5 as B5
import poses as PZ
from itchars2 import CAST

Image.MAX_IMAGE_PIXELS = None
M.U_.update(A=(100, 7.0), WIFE=(93.8, 6.8))
ENV = os.path.join(ROOT, "04_Environments_and_Props")
_P = {}
def room():
    if "w" not in _P:
        base = Image.new("RGBA", (11800, 2160))
        base.alpha_composite(Image.open(f"{ENV}/art_stage3c/ENV-04W/ENV-04W_L0_wall.png").convert("RGBA"))
        ImageDraw.Draw(base).rectangle([4350 * 2, 150 * 2, 5070 * 2, 930 * 2], fill=(0, 0, 0, 0))   # the plate's dado crosses the floor-to-ceiling window: re-open it
        for n in ("L1_floor", "L2_hall_furniture", "L2b_living_furniture", "L5_window_frame"):
            base.alpha_composite(Image.open(f"{ENV}/art_stage3c/ENV-04W/ENV-04W_{n}.png").convert("RGBA"))
        base.alpha_composite(Image.open(f"{ENV}/art_stage3c/ENV-04W/PRP-33_chandelier.png").convert("RGBA"))
        _P["w"] = base
    return _P["w"]
def macro():
    if "m" not in _P: _P["m"] = Image.open(f"{ENV}/art_stage3d/ENV-04M/ENV-04M_macro_photo_wall_v2_A.png").convert("RGB")
    return _P["m"]
def view(plate, cam, w, ox=0, oy=0, zoom=2):
    """camera (cx, cy, z) in scene units on a plate rendered at `zoom` px per unit."""
    cx, cy, z = cam; hw, hh = w / 2 / z, 540 / z
    box = [(cx - hw - ox) * zoom, (cy - hh - oy) * zoom, (cx + hw - ox) * zoom, (cy + hh - oy) * zoom]
    return plate.transform((w, 1080), Image.EXTENT, box, Image.BICUBIC)
def shoot(cam, w, behind="", fg=""):
    """behind shows through the window opening; fg is drawn in front of the room."""
    out = M.img(flat(RD(0, 0, 5900, 1080), "#CFE0E6") + behind, w, 1080, cam).convert("RGBA")
    out.alpha_composite(view(room(), cam, w))
    if fg: out.alpha_composite(M.img(fg, w, 1080, cam))
    return out.convert("RGB")
def g(body, x=0, y=0, s=1.0): return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{body}</g>'
def man(k, theta, x, gy, pose=None, ex="smile", ppm=240): return M.fig(k, theta, x, gy, ppm, pose, ex)
def stride(k, x, x0, ppm=240, st=.75):
    """walk pose whose stance foot stays planted while the body moves from x0 to x."""
    H = M.Hpx(k, ppm); b = CAST[k]()["body"]
    fl, fr = M.walk((x - x0) / .97, st, H); sw = .5 * math.sin((x - x0) / (.97 * st * H) * math.pi)
    return dict(footL=fl, footR=fr, handL=PZ.hand(b, (.1, -1, sw), .95), handR=PZ.hand(b, (.1, -1, -sw), .95), lean=4)
def lid(x, y, H): return cel(f"M{x-H*.5} {y} Q{x-H*.52} {y-H*.7} {x} {y-H*.72} Q{x+H*.52} {y-H*.7} {x+H*.5} {y} Z", "#F2F0EA", 5) + line(x - H * .5, y - H * .1, x + H * .5, y - H * .1, 5)

def s44(u):
    p = ease(U(u, 0, 2.8)); cam = (950 + 430 * p, 589, 1.1)
    shut = U(u, 0, .3); door = flat(RD(60 + 216 * shut, 354, 216 * (1 - shut), 576), "#CFE0E6", SWI) if shut < 1 else ""
    fg = door
    for k, x0, x1, t0, t1, delay_ex in (("DAU", 330, 2420, .2, 2.8, "smile"), ("SON", 170, 1890, .35, 2.2, "smug")):
        w = U(u, t0, t1); x = x0 + (x1 - x0) * w
        if k == "SON" and u > 2.5: x = x1 + 1100 * (u - 2.5)
        pose = stride(k, x, x0) if (0 < w < 1 or (k == "SON" and u > 2.5)) else {}
        if k == "SON" and t1 <= u <= 2.5:
            r = U(u, t1, 2.4); pose = dict(handR=PZ.hand(CAST[k]()["body"], (.3, -.2 + 1.0 * r, 1), 1.0))   # hangs it with a flourish
        svg, (hx, hy), H = man(k, 72, x, 1040, pose, delay_ex)
        fg += svg
        if k == "SON":
            if u < t1: fg += lid(x - 40, 800, H)
            elif u < 2.4: fg += lid(x - 40 + (1960 - x + 40) * ease(U(u, t1, 2.4)), 800 - 180 * ease(U(u, t1, 2.4)), H)
    if u >= 2.4: fg += lid(1960, 640, M.Hpx("SON", 240))
    a = shoot(cam, 1920, fg=fg); b = shoot((cam[0] + 60, cam[1], cam[2]), 608, fg=fg)
    return a, b

# photo wall, macro units (photo = 1344 x 1008, centre y 628)
STOPS = [(0.0, 1295, 1350), (0.5, 1295, 1350), (1.0, 1295, 628), (1.5, 1295, 628), (1.8, 3129, 628), (3.1, 3129, 628), (3.4, 4963, 628), (5.0, 5050, 628)]
def s45(u):
    for (t0, x0, y0), (t1, x1, y1) in zip(STOPS, STOPS[1:]):
        if u <= t1: break
    k = ease(U(u, t0, t1)); x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
    plate = macro()
    settled = [s for s in (1.0, 1.8, 3.4) if s <= u < s + 2 / 12]
    if settled:        # 2-frame wiggle of the picture the camera has just settled on
        px = {1.0: 623, 1.8: 2457, 3.4: 4291}[settled[0]]; box = (px * 2, (124 + 1000) * 2, (px + 1344) * 2, (124 + 1008 + 1000) * 2)
        crop = plate.crop(box); plate = plate.copy()
        dx = 14 if u - settled[0] < 1 / 12 else -14
        plate.paste(crop.transform(crop.size, Image.AFFINE, (1, 0, dx, 0, 1, 0), Image.BICUBIC, fillcolor=(217, 209, 184)), box[:2])
    return view(plate, (x, y, 1.0), 1920, oy=-1000), view(plate, (x, y, .43), 608, oy=-1000)

ARMX = 4775
def grandpa(u, rise=0.0, sip=0.0, ex="neutral", paper=True, grin=False):
    """seated in the armchair facing the window/camera-left; rise 0..1 lifts him half out of the chair."""
    B = CAST["G"]()["body"]; H = M.Hpx("G", 240)
    hip = (ARMX - 30 * rise, 872 - 70 * rise)
    hands = ((ARMX - 120, 800 - 90 * sip), (ARMX - 60, 815)) if paper else ((ARMX - 90 + 190 * rise, 880), (ARMX - 40 + 200 * rise, 870))
    pose, ox, gy = M.solve(-45, 4 + 22 * rise, hip, feet=(ARMX - 130, 1000), hands=hands, GB=B, GH=H)
    e = M.E[ex] if isinstance(ex, str) else ex
    svg, (hx, hy), h = M.fig("G", -45, ox, gy, 240, pose, e, H=H)
    return svg, (hx, hy), h
def cup(x, y): return cel(RD(x - 16, y - 24, 32, 28, 5), "#F4EEDF", SWI) + line(x + 16, y - 18, x + 26, y - 10, 4) + line(x - 6, y - 32, x - 2, y - 44, 3, "#FFFFFF")
def newspaper(x, y): return f'<g transform="rotate(-8 {x} {y})">' + cel(RD(x - 62, y - 50, 112, 84), "#FFFDF5", SWI) + "".join(line(x - 50, y - 32 + 16 * i, x + 36, y - 32 + 16 * i, 3) for i in range(4)) + "</g>"
def yard(glint=False):
    """driveway as seen through the window: existing paving + the approved bike, gleaming."""
    o = flat(RD(4300, 820, 850, 200), "#CFC6B2") + line(4300, 820, 5150, 820, 3) + B5.bike(.62, 4420, 912, glint=glint)
    return o
def s46(u):
    z = 1.35 * (1 + .03 * u / 2.2); cam = (4600, 690, z)
    sip = math.sin(math.pi * U(u, .7, 1.7))
    e = dict(M.E["neutral"], lid=.45 if sip > .4 else .2)
    svg, (hx, hy), H = grandpa(u, sip=sip, ex=e)
    fg = svg + newspaper(ARMX - 120, 800 - 90 * sip * .2) + cup(ARMX - 60 - 20 * sip, 812 - (812 - (hy - .2 * H)) * sip)
    behind = yard()
    return shoot(cam, 1920, behind, fg), shoot((4680, 700, z), 608, behind, fg)

def sepia(im):
    return ImageOps.colorize(ImageOps.grayscale(im), (50, 34, 20), (244, 226, 190))
def s47(u):
    art = M.img(f'<svg x="0" y="0" width="{O.PW}" height="{O.PH}" viewBox="{O.VIEW[1]}">{O.p2(.5)}</svg>', O.PW, O.PH).convert("RGB")
    ph = sepia(art).resize((1180, int(1180 * O.PH / O.PW)), Image.LANCZOS)
    bg = M.img(flat(RD(0, 0, 1920, 1080), "#D9CDB6") + flat(RD(0, 940, 1920, 140), "#8B6A45") + cel(RD(320, 60, 1280, 940, 14), "#6B4A33", SWC) + flat(RD(350, 90, 1220, 880), "#F4EEDF", SWI)).convert("RGBA")
    ph = ImageOps.fit(ph, (1180, 840))
    bg.paste(ph, (370, 110))
    k = ease(U(u, .2, 1.0))
    ghost = M.img("".join(f'<path d="M{x-46} 420 q46 {-30} 92 0 q-46 30 -92 0 Z" fill="#FFFFFF"/>' + flat(EL(x + 10 * (1 - k), 420, 15, 15), "#32220F", 0) for x in (830, 1090))
                  + f'<path d="M850 640 Q960 {665 + 30 * k} 1070 {640 - 26 * k}" fill="none" stroke="#FFFFFF" stroke-width="12" stroke-linecap="round"/>')
    ghost.putalpha(ghost.getchannel("A").point(lambda v: int(v * .38)))        # his faint reflection in the glass
    bg.alpha_composite(ghost)
    bg.alpha_composite(M.img('<path d="M430 120 L560 120 L400 640 L380 640 Z" fill="#FFFFFF" fill-opacity=".25"/>'))
    bg = bg.convert("RGB")
    z = 1 + .08 * u / 1.2
    def crop(w, cw):
        ch = 1080 / z; cw = cw / z
        return bg.crop((int(960 - cw / 2), int(540 - ch / 2), int(960 + cw / 2), int(540 + ch / 2))).resize((w, 1080), Image.LANCZOS)
    a = crop(1920, 1920)
    b = Image.new("RGB", (608, 1080), "#D9CDB6"); fit = bg.crop((320, 40, 1600, 1020)).resize((int(590 * z), int(452 * z)), Image.LANCZOS); b.paste(fit, ((608 - fit.width) // 2, (1080 - fit.height) // 2))
    return a, b

def s48(u):
    z = 1.75 * (1 + .06 * u / 3.2); cam = (4640, 735, z)
    rise = ease(U(u, .8, 1.5)) * (1 - .35 * ease(U(u, 2.3, 3.0)))
    e = dict(M.E["neutral"], browL=(-.05, -.3, .3), browR=(-.05, -.3, .3)) if .5 <= u < 2.4 else (dict(M.E["grin"], mouth=dict(curve=.026, skew=.08, open=.05, teeth=.03, w=28, shift=4)) if u >= 2.4 else M.E["neutral"])
    svg, (hx, hy), H = grandpa(u, rise=rise, ex=e, paper=False)
    put = ease(U(u, .4, .9))
    cx_, cy_ = ARMX - 90 + (5090 - ARMX + 90) * put, 880 - (880 - 862) * put
    son = M.img(flat(RD(0, 0, 90, 110), "#F4EEDF", 0) + M.fig("SON", 0, 45, 440, 240, None, "smile")[0], 90, 110)
    fg = svg + cup(cx_, cy_) + cel(RD(4940, 790, 104, 128), "#6B4A33", SWC) + cel(RD(4340, 916, 800, 22, 4), "#E9E4D8", SWI)
    def one(w, c):
        im = shoot(c, w, yard(glint=1.0 <= u < 1.4 and int(u * 12) % 2 == 0), fg).convert("RGBA")
        sx, sy = int((4947 - c[0]) * z + w / 2), int((799 - c[1]) * z + 540)
        ph = son.resize((int(90 * z), int(110 * z)), Image.LANCZOS)
        layer = Image.new("RGBA", im.size); layer.paste(ph, (sx, sy)); im.alpha_composite(layer)
        im = im.convert("RGB")
        if .1 <= u < 1.2: caption(im, "Our boy's new bike.")
        elif 1.5 <= u < 2.2: caption(im, "(off-screen) Don't.")
        elif 2.3 <= u: caption(im, "...I wouldn't.")
        return im
    return one(1920, cam), one(608, (4700, 735, z))

def young_drawing(u):
    """cyan burst art: young him on the red bike, hair flying."""
    B = CAST["A"]()["body"]; H = M.Hpx("A", 180)
    pose, ox, gy = M.solve(70, 24, M.SEAT, GB=B, GH=H)
    svg, (hx, hy), h = M.fig("A", 70, ox, gy, 180, pose, M.E["grin"], H=H)
    return B5.bike(1.0, 0, 0) + M.spin(u, 26) + svg + M.helmet(hx, hy, h, 70, False, hair=1.3, t=u)
def s49(u):
    e = dict(M.E["grin"], mouth=dict(curve=.026, skew=.07, open=.06 * U(u, .35, .7), teeth=.036, w=28, shift=4)) if u >= .35 else M.E["neutral"]
    nod = 24 * math.sin(math.pi * U(u, .7, .95)) - 90 * ease(U(u, .95, 1.3))     # tiny nod, then starts to push up
    def head(H, chin):
        return M.fig("G", 0, 960, chin + (M.GB["neck_y"] + .1) * H, 180, None, e, H=H)[0]
    snap = .12 * (1 - ease(U(u, 0, .15)))
    a = K.cu_img(head(760, 930 + nod), 1.0 + snap, 540, "#EDE3CC"); b = K.cu_img(head(500, 960 + nod), 1.0 + snap, 540, "#EDE3CC")
    k = U(u, .05, .22) + U(u, .22, .32)
    drawing = f'<g transform="translate(830 590) scale(1.15)">' + young_drawing(u) + "</g>"
    a = K.burst_on(a, drawing, k, 1600, 300, 320, 250); b = K.burst_on(b, drawing, k, 960, 225, 280, 200)
    return a, K.crop(b)

def s50(u):
    bang = 2300
    cam = (1900, 700, 1.5); H = M.Hpx("G", 240); B = CAST["G"]()["body"]
    take, on = ease(U(u, .05, .25)), ease(U(u, .25, .45)); go = U(u, .55, .95)
    x = 1830 + 760 * go
    if go > 0: pose = stride("G", x, 1830)
    else:
        reach = take * (1 - on)
        pose = dict(handR=PZ.hand(B, (.2, -.6 + 1.0 * max(reach, on * (1 - U(u, .45, .55))), .8), .98))
    svg, (hx, hy), h = man("G", 60 if go > 0 else 35, x, 1010, pose, "grin")
    top = hy - h
    lx, ly = 1960 + (hx - 1960) * on, 640 + (top + .34 * h - 640) * on
    fg = svg + lid(lx, ly, h * .9)
    if on >= 1: fg += cel(EL(hx - .34 * h, hy - .34 * h, .15 * h, .13 * h), "#EFA27C", 4) + cel(EL(hx + .34 * h, hy - .34 * h, .15 * h, .13 * h), "#EFA27C", 4)
    if .55 <= u < .75: fg += K.sfx(x - 40, 870, "KRRK", 44, -10, "#FFFFFF")
    hit = lambda x, s: fg + (K.sfx(x, 560, "BANG!", s, 8) if u >= .8 else "")
    return shoot(cam, 1920, fg=hit(bang, 80)), shoot((1950, 700, 1.5), 608, fg=hit(2040, 52))

SHOTS = [(0.0, s44), (2.8, s45), (7.8, s46), (10.0, s47), (11.2, s48), (14.4, s49), (15.7, s50)]
TOTAL = 16.7
def frame(t):
    s, f = [(s, f) for s, f in SHOTS if t >= s - 1e-9][-1]
    a, b = f(t - s)
    return a.convert("RGB"), b.convert("RGB")
