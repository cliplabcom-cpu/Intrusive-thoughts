"""House reveal and motorcycle sequence: S42, S43, S51-S60 (STORYBOARD_V2). Uses the approved PRP-27 bike, ENV-05H house
and ENV-05R road art functions unchanged, and REV2 grandfather/son/daughter. usage: python3 -I moto.py [t ...]
Clip clock: S42 0.0 | S43 2.6 | S51 5.2 | S52 7.2 | S53 8.2 | S54 9.7 | S55 11.2 | S56 12.7 | S57 14.2 | S58 15.4 | S59 18.9 | S60 21.4 | end 24.4"""
import os, sys, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
sys.path.insert(0, os.path.join(ROOT, "05_Visual_Assets", "tools3c"))
from art import cel, flat, D, RD, EL, line, text, SWC, SWI, SWD
import bg5 as B5
import itbody
from ithead import MOUTHIN
from itchars2 import CAST
from itfig import figure
from sheetlib import STATE, lib
import childhood as K          # flat close-up helpers and the S04 art reused by S60
import poses as PZ

E = lib(skew=0.03)
U_ = dict(G=(92.9, 6.5), SON=(101.5, 7.1), DAU=(93.8, 6.8))
def Hpx(k, ppm): return U_[k][0] / 100 * 1.75 * ppm / U_[k][1]
def fig(k, theta, x, gy, ppm, pose=None, ex="smile", gap=False, H=None):
    U_.setdefault(k, {"A": (100, 7.0), "WIFE": (93.8, 6.8)}.get(k))
    ch = CAST[k](); n = len(STATE["defs"])
    p = dict(ch["body"].get("neutral_pose", {})); p.update(pose or {})
    hh = H or Hpx(k, ppm)
    e = E[ex] if isinstance(ex, str) else ex
    s = figure(ch, theta, x, gy, hh, pose=p, ex=e, gap=gap)
    fg = itbody.Fig(ch["body"], hh, theta, x, gy, p); fg.draw(None, ch["body"].get("deco_back"), ch["body"].get("deco_front"))
    return "<defs>" + "".join(STATE["defs"][n:]) + "</defs>" + s, fg.head_anchor, hh
def img(body, w=1920, h=1080, cam=None, bg=None):
    STATE["defs"] = []
    if cam:
        cx, cy, z = cam; body = f'<g transform="translate({w/2},{h/2}) scale({z}) translate({-cx},{-cy})">{body}</g>'
    return svg_img(doc((f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else "") + body, w, h)).convert("RGBA")
def sfx(x, y, s, size, rot=0, col="#F2C230"): return K.sfx(x, y, s, size, rot, col)
# ------------------------------------------------------------------ house (90 px/m)
BIKE_X, BIKE_Y = 1300, 960           # moved from x 995 so the S43 walk to the door is a walk, not a 7 m/s sprint
def house(cam, extra="", front="", bike=True, glint=False, sway=0.0):
    cx, cy, z = cam
    def lay(body, sp): return f'<g transform="translate({(cx - 1340) * (1 - sp):.1f} 0)">{body}</g>'
    plant = f'<g transform="rotate({sway:.2f} 1585 850)">' + B5.plant_huge(1585, 880) + "</g>"
    return (lay(B5.sky_house() + flat(RD(-600, -400, 4200, 1500), "none"), .3) + lay(B5.far_trees(), .6) + B5.house() + B5.hedges_lamp() + B5.drive()
            + plant + extra + (B5.bike(.5, BIKE_X, BIKE_Y, glint=glint) if bike else "") + front)
def cam_img(body, cam, w=1920, h=1080): return img(body, w, h, cam, bg=B5.PAL["DAY"]["sky"]).convert("RGB")
def s42(u):
    p = ease(U(u, .4, 1.8)); z0, z1 = 3.7, 1.02
    z = z0 * (z1 / z0) ** p; cx = 1585 + (1330 - 1585) * p; cy = 815 + (560 - 815) * p - 60 * math.sin(math.pi * p)
    cy = min(cy, 1080 - 540 / z)
    glint = 2.0 <= u < 2.35 and int(u * 12) % 2 == 0
    body = house((cx, cy, z), glint=glint, sway=2 * math.sin(u * 3))
    a = cam_img(body, (cx, cy, z))
    tz = z0 * (1.0 / z0) ** p; tx = 1585 + (1400 - 1585) * p; ty = min(815 + (560 - 815) * p, 1080 - 540 / tz)
    b = cam_img(body, (tx, ty, max(tz, 1.0)), 608, 1080)
    if u >= .2:
        k = U(u, .2, .4); a.paste(*_cap("AGE 72", k, (90, 40))); b.paste(*_cap("AGE 72", k, (20, 24), .75))
    return a, b
def _cap(t, k, at, s=1.0):
    im = img(cel(RD(10, 10, 300, 96, 8), "#FFFDF5", SWC) + text(160, 76, t, 52, anchor="middle"), 320, 120)
    f = max(.05, k) * s
    im = im.resize((int(320 * f), int(120 * f)))
    return im, at, im
def walk(dist, stride, H):
    s = stride * H; ph = (dist / s) % 2.0
    def foot(p):
        p %= 2.0
        if p < 1: return (0, 0.0, stride * (.5 - p))
        q = p - 1; return (0, .25 * math.sin(math.pi * q), stride * (-.5 + q))
    return foot(ph), foot(ph + 1)
def s43(u):
    PPM = 90
    tap = math.sin(math.pi * U(u, .2, .7)); lift = ease(U(u, .25, .75))
    turnk = ease(U(u, .9, 1.3)); wk = U(u, 1.3, 2.3); dist = 270 * wk
    out = ""
    for k, x0, ph, ex in (("DAU", 1285, .5, "shock"), ("SON", 1470, 0, "smug")):
        hh = Hpx(k, PPM); b = CAST[k]()["body"]
        theta = (80 if k == "DAU" else -40) + ((75) - (80 if k == "DAU" else -40)) * turnk
        x = x0 + dist
        if 0 < wk < 1:
            fl, fr = walk(dist + ph * .9 * hh, .9, hh)
            sw = .5 * math.sin((dist / (.9 * hh) + ph) * math.pi)
            pose = dict(footL=fl, footR=fr, handL=PZ.hand(b, (.1, -1, sw), .95), handR=PZ.hand(b, (.1, -1, -sw), .95), lean=4)
        else:
            pose = {}
        if k == "DAU" and u < .9: pose = dict(handR=PZ.hand(b, (.05, -.45 + .1 * tap, 1), .9), lean=6 * tap)
        if k == "SON": pose = dict(pose, handL=PZ.hand(b, (.3, -.75 + .25 * lift, .55), .7)) if u < 2.3 else dict(handR=PZ.hand(b, (.1, -.2, 1), 1.0), handL=PZ.hand(b, (.3, -.5, .55), .7))
        svg, (hx, hy), h = fig(k, theta, x, 962 if k == "DAU" else 964, PPM, pose, ex)
        out += svg
        if k == "SON":   # helmet: from the seat to under his arm
            sx_, sy_ = BIKE_X + 26, BIKE_Y - 74; ax, ay = x - 14 * (1 - turnk) + 6, 964 - 92
            px, py = sx_ + (ax - sx_) * lift, sy_ + (ay - sy_) * lift - 26 * math.sin(math.pi * lift)
            out += cel(f"M{px-14} {py+8} Q{px-15} {py-14} {px} {py-14} Q{px+15} {py-14} {px+14} {py+8} Z", "#F2F0EA", 2.5) + line(px - 14, py, px + 14, py, 2.5)
    door = ""
    if u >= 2.3:
        o = U(u, 2.3, 2.55); door = flat(RD(1692, 576, 114, 214), "#F6DFA3", SWI) + cel(RD(1692, 576, 114 * (1 - .8 * o), 214), "#4B3322", SWC)
    cam = (1490, 850, 2.7)
    a = cam_img(house(cam, extra=door + out), cam)
    foc = 1380 + 330 * ease(U(u, 1.2, 2.3))
    tcam = (foc, 870, 2.7); b = cam_img(house(tcam, extra=door + out), tcam, 608, 1080)
    return a, b
# ------------------------------------------------------------------ rider (180 px/m, bike origin = rear tyre contact)
GH = Hpx("G", 180); GB = CAST["G"]()["body"]
SEAT, PEG, GRIP, TANK = (62, -142), (122, -66), (214, -218), (160, -180)
def solve(theta, lean, hip, feet=PEG, hands=(GRIP, GRIP), hip_dz=0.0, GB=None, GH=None):
    """rider pose whose pelvis sits at `hip`, soles at `feet` and fists at `hands` (all bike coordinates)."""
    GB, GH = GB or globals()["GB"], GH or globals()["GH"]
    sn, cs = math.sin(math.radians(theta)), math.cos(math.radians(theta))
    ox = hip[0] - hip_dz * sn * GH; gy = hip[1] + (GB["hip_y"] - .12) * GH
    pose = dict(lean=lean, hip_dz=hip_dz, knee_pole=(0, 0, 1), poleL=(0, -.3, -1), poleR=(0, -.3, -1))
    ankle = GB["shoe"]["h"] * .55 + GB["shoe"].get("lift", 0)
    for key, side, (fx, fy) in (("footL", -1, feet), ("footR", 1, feet)):
        dz = (fx - ox - side * GB["leg"]["hipx"] * cs * GH) / (GH * sn) - hip_dz
        pose[key] = (0, (gy - fy) / GH - ankle, dz)
    fg = itbody.Fig(GB, GH, theta, ox, gy, pose)
    for key, side, (tx, ty) in (("handL", -1, hands[0]), ("handR", 1, hands[1])):
        S3 = fg.up(side * GB["sx"], GB["sy"] - GB.get("sh_drop", 0.12), 0.0); sx, sy, _ = fg.scr(*S3)
        pose[key] = (0, (sy - ty) / GH, (tx - sx) / (GH * sn))
    return pose, ox, gy
def helmet(hx, hy, H, theta, goggles_down, hair=0.0, t=0.0):
    top = hy - H; r = .58 * H; cx = hx - .02 * H
    o = ""
    if hair > 0:
        for i, yy in enumerate((.42, .52, .62, .72)):
            wob = 6 * math.sin(t * 22 + i * 1.7)
            o += f'<path d="M{cx-.42*H},{top+yy*H} q{-28*hair},{wob} {-(62+9*i)*hair},{wob*1.6+4*i}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M{cx-.42*H},{top+yy*H} q{-28*hair},{wob} {-(62+9*i)*hair},{wob*1.6+4*i}" fill="none" stroke="#F4F2EC" stroke-width="5" stroke-linecap="round"/>'
    o += cel(f"M{cx-r} {top+.42*H} C{cx-r} {top-.24*H} {cx+r} {top-.24*H} {cx+r} {top+.34*H} L{cx+.1*H} {top+.34*H} L{cx-.16*H} {top+.66*H} Q{cx-r} {top+.7*H} {cx-r} {top+.42*H} Z", "#F2F0EA", clw(H))
    gy = top + (.53 if goggles_down else .24) * H
    o += line(cx - r, gy - .02 * H, cx + .05 * H, gy, 6, "#3A3A40")
    for dx in (.1, .4):
        o += f'<ellipse cx="{cx+dx*H}" cy="{gy}" rx="{.15*H}" ry="{.12*H}" fill="#CFE0E6" fill-opacity="{.45 if goggles_down else 1}" stroke="{INK}" stroke-width="{clw(H)*.8}"/>'
    return o
def spin(t, speed):
    o = ""
    for cx in (0, 252):
        for i in range(3):
            a = t * speed + i * 2.094
            o += f'<path d="M{cx+40*math.cos(a):.1f},{-58+40*math.sin(a):.1f} A40 40 0 0 1 {cx+40*math.cos(a+.9):.1f},{-58+40*math.sin(a+.9):.1f}" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".8"/>'
    return o
def riding(t, angle=0.0, lean=18, ex="grin", speed=0.0, hair=1.0, goggles=False, theta=70):
    """bike + seated rider in bike coordinates, rotated `angle` degrees back about the rear contact (wheelie)."""
    pose, ox, gy = solve(theta, lean, SEAT)
    svg, (hx, hy), H = fig("G", theta, ox, gy, 180, pose, ex)
    o = B5.bike(1.0, 0, 0) + (spin(t, speed) if speed else "") + svg + helmet(hx, hy, H, theta, goggles, hair, t)
    return f'<g transform="rotate({-angle:.2f})">{o}</g>'
ONNO = dict(E["shock"], pupil=.35, mouth=dict(curve=-.02, skew=0, open=.06, w=16, teeth=.02))
def s51(u):
    on = ease(U(u, .15, .9)); seated = u >= .9
    def world(cam_t):
        house_bg = f'<g transform="translate(-1700 -1040) scale(2)">{house(cam_t, bike=False)}</g>'
        bx, by = 760, 900
        if not seated:
            # beside the bike, the far leg sweeps up and over the seat
            sw = math.sin(math.pi * on)
            hip = (-10 + 72 * on, -150 - 26 * sw)
            pose, ox, gy = solve(70, 6 + 22 * sw, hip, feet=(20 + 90 * on, -4 - 62 * on), hands=(GRIP, GRIP))
            pose["footR"] = (pose["footR"][0], pose["footR"][1] + 1.7 * sw, pose["footR"][2] - 1.3 * sw)
            svg, (hx, hy), H = fig("G", 70, ox, gy, 180, pose, "grin")
            rider = svg + helmet(hx, hy, H, 70, False)
            body = B5.bike(1.0, 0, 0) + rider
        else:
            pat = math.sin(math.pi * U(u, .9, 1.3))
            right = (GRIP[0] + (TANK[0] - GRIP[0]) * pat, GRIP[1] + (TANK[1] - GRIP[1]) * pat - 8 * abs(math.sin(u * 30)) * pat)
            jolt = 3 * math.sin(u * 90) if u >= 1.4 else 0
            pose, ox, gy = solve(70, 14 + 3 * U(u, 1.4, 1.6), SEAT, hands=(GRIP, right))
            svg, (hx, hy), H = fig("G", 70, ox, gy, 180, pose, "grin")
            body = f'<g transform="translate(0 {jolt:.1f})">' + B5.bike(1.0, 0, 0) + svg + helmet(hx, hy, H, 70, False) + "</g>"
        puff = ""
        if u >= 1.4:
            for i in range(4):
                k = ((u - 1.4) * 3 + i * .27) % 1
                puff += cel(EL(-40 - 120 * k, -66 - 26 * k, 10 + 24 * k, 8 + 18 * k), "#E9E6DF", SWI)
        return house_bg + f'<g transform="translate({bx} {by})">{puff}{body}</g>'
    snap = ease(U(u, 1.4, 1.52))
    cam = (890, 720, 1.7 + .3 * snap); tc = (880, 720, 1.55 + .2 * snap)
    a = cam_img(world((1340, 540, 1)) + (sfx(690, 560, "VROOM!", 70, -8) if u >= 1.45 else ""), cam)
    b = cam_img(world((1340, 540, 1)) + (sfx(830, 500, "VROOM!", 58, -8) if u >= 1.45 else ""), tc, 608, 1080)
    return a, b
# ------------------------------------------------------------------ road (180 px/m)
_road = {}
def road_layers(pal):
    if pal not in _road:
        _road[pal] = []
        for L in B5.road_layers(pal):
            body = f'<g transform="translate({-L["ox"]} {-L["oy"]})">{L["svg"]}</g>' if L.get("plate_coords") else L["svg"]
            _road[pal].append((img(body, L["w"], L["h"]), L["ox"], L["oy"], L["speed"][0]))
    return _road[pal]
def road(pal, scroll, dy=0):
    from PIL import Image
    out = Image.new("RGBA", (1920, 1080), B5.PAL[pal]["sky"])
    for im, ox, oy, sp in road_layers(pal):
        x = int(round(-scroll * sp)) % 1920
        for xx in (x - 1920, x): out.alpha_composite(im, (xx, oy + dy)) if oy + dy >= 0 else out.alpha_composite(im, (xx, 0), (0, -(oy + dy)))
    return out
def on_road(pal, scroll, fg, cam=(960, 540, 1.0), tall_x=960, tall_z=1.0):
    from PIL import Image
    base = road(pal, scroll)
    base.alpha_composite(img(fg))
    def view(cx, cy, z, w):
        hw, hh = w / 2 / z, 540 / z
        cx = min(max(cx, hw), 1920 - hw); cy = min(max(cy, hh), 1080 - hh)
        return base.crop((int(cx - hw), int(cy - hh), int(cx + hw), int(cy + hh))).resize((w, 1080), Image.LANCZOS).convert("RGB")
    return view(cam[0], cam[1], cam[2], 1920), view(tall_x, cam[1], tall_z, 608)
def at(x, y, body): return f'<g transform="translate({x} {y})">{body}</g>'
V = 150 * FPS            # px/s = 20 m/s at 180 px/m
def s52(u):
    bob = 3 * math.sin(u * 30)
    fg = at(820, 888 + bob, riding(u, ex="grin", speed=26))
    return on_road("LOWSUN", V * u, fg, (930, 700, 1.95), 930, 1.55)
def s53(u):
    e = dict(E["grin"], mouth=dict(curve=.026, skew=.07, open=.06, teeth=.036, w=28, shift=4))
    nod = 26 * math.sin(math.pi * U(u, 1.0, 1.3))
    def head(H, chin):
        svg, (hx, hy), h = fig("G", 0, 960, chin + (GB["neck_y"] + .1) * H, 180, None, e, H=H)
        return svg + front_helmet(960, chin, H)
    body = K.cu_img(head(760, 930 + nod), 1.0, 540, "#EDE3CC")
    tall = K.cu_img(head(500, 960 + nod), 1.0, 540, "#EDE3CC")
    k = U(u, .3, .5) + U(u, .5, .62)
    drawing = (f'<g transform="translate(850 560) rotate(-45) scale(1.1)">' + B5.bike(1.0, 0, 0) + "</g>")
    a = K.burst_on(body, drawing, k, 1610, 290, 310, 240); b = K.burst_on(tall, drawing, k, 960, 215, 270, 190)
    a, b = a, K.crop(b)
    if u >= .6: caption(a, "(whisper) Do it."); caption(b, "(whisper) Do it.")
    return a, b
def front_helmet(x, chin, H):
    top = chin - H
    o = cel(f"M{x-.6*H} {top+.45*H} C{x-.62*H} {top-.3*H} {x+.62*H} {top-.3*H} {x+.6*H} {top+.45*H} L{x+.47*H} {top+.4*H} Q{x} {top+.06*H} {x-.47*H} {top+.4*H} Z", "#F2F0EA", 8)
    gy = top + .52 * H
    o += line(x - .56 * H, gy, x + .56 * H, gy, 16, "#3A3A40")
    for sd in (-1, 1):
        o += f'<ellipse cx="{x+sd*.19*H}" cy="{gy}" rx="{.17*H}" ry="{.13*H}" fill="#CFE0E6" fill-opacity=".3" stroke="{INK}" stroke-width="10"/>'
    return o
def speed_lines(x, y, n=6, L=260):
    return "".join(f'<path d="M{x-i%3*40},{y+i*34} l{-L},0" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>' for i in range(n))
def s54(u):
    ang = 4 + 36 * ease(U(u, .15, 1.3))
    fg = at(760, 900, riding(u, ang, lean=18 - 30 * ease(U(u, .15, 1.0)), speed=30)) + speed_lines(560, 660)
    a, b = on_road("SUNSET", V * .5 * u, fg + sfx(850, 482, "VRRROOOM!", 70, -10), (900, 700, 1.7), 880, 1.3)
    return a, b
def s55(u):
    ang = 40 + 52 * ease(U(u, 0, .9)) + (3 * math.sin((u - .9) * 9) if u > .9 else 0)
    oh = u >= .55
    fg = at(900, 930, riding(u, ang, lean=-10, ex=ONNO if oh else "grin", speed=14))
    cam = (870, 700, 1.72 + .06 * u / 1.5)
    a, b = on_road("SUNSET", V * .35 * (u - u * u / 4), fg, cam, 815, 1.34)
    if u >= .5: caption(a, '(echo) "Don\'t."'); caption(b, '(echo) "Don\'t."')
    return a, b
def bird(x, y, t): f = 9 * math.sin(t * 14); return f'<path d="M{x-22},{y-f} Q{x-10},{y-8} {x},{y} Q{x+10},{y-8} {x+22},{y-f}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
def s56(u):
    k = U(u, 0, .4)
    fg = bird(1150 + 60 * u, 300 - 12 * u, u)
    if k < 1: fg += at(900 - 1150 * k * k, 930 - 620 * k + 200 * k * k, riding(u, 92 + 200 * k, lean=-14, ex=ONNO))
    if u >= 1.0: fg += sfx(520, 640, "KA-DUNK", 46, -6, "#FFFFFF")
    a, _ = on_road("SUNSET", 0, fg, (960, 540, 1.0))
    _, b = on_road("SUNSET", 0, bird(900 + 60 * u, 300 - 12 * u, u) + (fg if k < 1 else "") + (sfx(860, 640, "KA-DUNK", 46, -6, "#FFFFFF") if u >= 1.0 else ""), (960, 540, 1.0), 900, 1.0)
    return a, b
def grass(extra="", at_=(960, 540)):
    o = flat(RD(at_[0] - 6000, at_[1] - 4000, 12000, 8000), "#7F9A66")
    import random
    r = random.Random(8)
    for _ in range(420):
        x, y = at_[0] + r.uniform(-2200, 2200), at_[1] + r.uniform(-1500, 1500); o += f'<path d="M{x:.0f},{y:.0f} l8,-26 l6,26 l10,-18" fill="none" stroke="#5E7A4C" stroke-width="4" stroke-linecap="round"/>'
    return o + extra
def s57(u):
    decay = 9 * (u - u * u / 2.6)
    bike = f'<g transform="translate(1040 470) rotate(180) scale(1.5) translate(-126 100)">{B5.bike(1.0, 0, 0)}{spin(decay, 1.0)}</g>'
    horizon = flat(RD(-600, -600, 3200, 930), "#F3C888") + line(0, 330, 1920, 330, SWC)
    k = ease(U(u, .1, .95)); hx = 1850 - 1240 * k; rattle = 9 * math.sin(u * 40) * max(0, u - .9) * (1.2 - u) * 8
    helm = (f'<g transform="translate({hx:.0f} 800) rotate({-720*(1-k)+rattle:.1f})">' + cel("M-85 40 C-95 -100 95 -100 85 40 L40 40 L10 75 Q-80 85 -85 40 Z", "#F2F0EA", SWC)
            + line(-85, -10, 60, -18, 12, "#3A3A40") + cel(EL(42, -20, 24, 20), "#CFE0E6", SWC) + cel(EL(0, -24, 24, 20), "#CFE0E6", SWC) + "</g>")
    body = grass() + horizon + bike + helm
    a = cam_img(body, (960, 540, 1.0)); b = cam_img(body, (935, 540, .74), 608, 1080)
    return a, b
OLDH = 600
def lying(face_ex, gap=False, leaf=0.0):
    """grandfather on the grass; figure authored large so the push-in keeps 5 px ink."""
    theta = 24
    svg, (hx, hy), H = fig("G", theta, 0, 0, 180, dict(handL=PZ.hand(GB, (.8, -.6, 0), .9), handR=PZ.hand(GB, (.8, -.6, 0), .9)), face_ex, gap=gap, H=OLDH)
    R = -76
    a = math.radians(R); fx_, fy_ = hx, hy - .48 * H
    cx, cy = fx_ * math.cos(a) - fy_ * math.sin(a), fx_ * math.sin(a) + fy_ * math.cos(a)
    lf = ""
    if leaf > 0:
        lx, ly = cx + 250 - 190 * leaf + 60 * math.sin(leaf * 7), cy - 700 + 760 * leaf
        lf = f'<g transform="translate({lx:.0f} {ly:.0f}) rotate({140*(1-leaf)+20:.0f})">' + cel("M-60 0 Q0 -46 60 0 Q0 46 -60 0 Z", "#C98A3C", SWC) + line(-60, 0, 74, 0, SWI) + "</g>"
    return f'<g transform="rotate({R})">{svg}</g>' + lf, (cx, cy)
CALM = dict(E["sleepy"], mouth=dict(curve=.022, skew=.05, w=22, shift=3))
def s58(u):
    body, (cx, cy) = lying(CALM, leaf=U(u, .6, 2.4))
    p = ease(U(u, .2, 3.4)); z = .26 * (1.15 / .26) ** p
    a = cam_img(grass(body, (cx, cy)), (cx + 260 * (1 - p), cy, z))
    b = cam_img(grass(body, (cx, cy)), (cx + 90 * (1 - p), cy, z * .72), 608, 1080)
    return a, b
def smile(gap):
    return dict(E["sleepy"], mouth=dict(curve=.03, skew=.07, open=.075, teeth=.04, w=30, shift=4))
def old_grin(u, w=1920):
    """the loose tooth is drawn exactly in the rig's own gap, so it is part of the smile until it drops."""
    H = 760 if w == 1920 else 540
    svg, _, _ = fig("G", 0, 960, (930 if w == 1920 else 860) + (GB["neck_y"] + .1) * H, 180, None, smile(True), gap=True, H=H)
    m = re.search(r'<rect x="([\d.-]+)" y="([\d.-]+)" width="([\d.-]+)" height="([\d.-]+)" fill="%s"/>' % MOUTHIN, svg)
    x, y, tw, th = map(float, m.groups())
    tooth = cel(f"M{-tw/2} 0 L{tw/2} 0 L{tw*.42} {th*.72} Q{tw*.25} {th*1.02} 0 {th*.8} Q{-tw*.25} {th*1.02} {-tw*.42} {th*.72} Z", "#FFFFFF", max(3, H * .004))
    v = u - 1.5
    if v < 0:        # still attached; wiggles about its root only in the last 0.45 s (stillness first, per storyboard)
        amp = 13 * U(u, 1.05, 1.45)
        place = f'translate({x+tw/2:.1f} {y:.1f}) rotate({amp*math.sin((u-1.05)*30):.1f})'
    else:            # free fall: small pop, then gravity, tumbling, growing a little as it passes the lens
        place = f'translate({x+tw/2-90*v:.1f} {y-120*v+1600*v*v:.1f}) rotate({250*v:.0f}) scale({1+.9*min(v, .8):.2f})'
    return svg + f'<g transform="{place}">{tooth}</g>'
def s59(u):
    spark = fx_star(1120, 760) if 1.7 <= u < 1.95 else ""
    a = K.cu_img(old_grin(u) + spark, 1.06, 560, "#C9D6B4").convert("RGB")
    b = K.crop(K.cu_img(old_grin(u, 608), 1.06, 560, "#C9D6B4").convert("RGB"))
    return a, b
def fx_star(x, y): return flat(f"M{x} {y-42} L{x+10} {y-10} L{x+42} {y} L{x+10} {y+10} L{x} {y+42} L{x-10} {y+10} L{x-42} {y} L{x-10} {y-10} Z", "#FFFFFF", SWI)
def s60(u):
    from PIL import Image, ImageDraw
    old = s59(2.45); kid = K.s04(7.95)
    out = []
    for o, k, mouth in ((old[0], kid[0], (960, 720)), (old[1], kid[1], (304, 700))):
        im = Image.blend(o, k, ease(U(u, 0, .6)))
        p = ease(U(u, .6, 2.4)); R = 1500 * (1 - p)
        m = Image.new("L", im.size, 0)
        if R > 1: ImageDraw.Draw(m).ellipse([mouth[0] - R, mouth[1] - R, mouth[0] + R, mouth[1] + R], fill=255)
        out.append(Image.composite(im, Image.new("RGB", im.size, "#000000"), m))
    return out[0], out[1]
SHOTS = [(0.0, s42), (2.6, s43), (5.2, s51), (7.2, s52), (8.2, s53), (9.7, s54), (11.2, s55), (12.7, s56), (14.2, s57), (15.4, s58), (18.9, s59), (21.4, s60)]
def frame(t):
    """full S42-S60: S44-S50 (house.py, 16.7 s) sit between S43 and S51; the SHOTS clock above is the clock without them."""
    import house as HS
    if 5.2 <= t < 5.2 + HS.TOTAL: return HS.frame(t - 5.2)
    if t >= 5.2: t -= HS.TOTAL
    s, f = [(s, f) for s, f in SHOTS if t >= s - 1e-9][-1]
    a, b = f(t - s)
    return a.convert("RGB"), b.convert("RGB")
if __name__ == "__main__":
    render("HOUSE_AND_RIDE_S42-S60", frame, 0.0, 41.1, test=[float(a) for a in sys.argv[1:]] or None)
