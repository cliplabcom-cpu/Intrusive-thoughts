"""ENV-05 exterior house + driveway (ENV-05H, 90 px/m) and road set (ENV-05R, tiling 1920, 180 px/m) with PRP-27 motorcycle and PRP-13b huge plant.
All layers 1080p units, exported at 2x (plant at 8x for the 3.7x S42 punch-in)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
GROUND, DRIVE_Y = 860, 1080
RED = "#D6322B"
HW, HH = 3000, 1080                      # house plate
PAL = {  # P-DAY / P-LOWSUN / P-SUNSET (bible s4). Only the bike is saturated red; none of these are cyan.
    "DAY": dict(sky="#D5E3E8", sun="#F3EBD0", hills="#8FA68C", hills2="#A9BBA5", verge="#86A56B", road="#6E6E75", strip="#78995F", cloud="#F4F1E8"),
    "LOWSUN": dict(sky="#EBCFA0", sun="#F6E0A6", hills="#A07F6A", hills2="#B8957C", verge="#8C9A62", road="#6A6670", strip="#7C8E55", cloud="#F6E3C0"),
    "SUNSET": dict(sky="#F3C888", sun="#F8DE9A", hills="#9A7E6C", hills2="#B38F78", verge="#7F9A66", road="#6B6872", strip="#6F8A58", cloud="#F8D9A8"),
}


def bush(cx, cy, rx, ry, col): return cel(EL(cx, cy, rx, ry), col, SWI, (6, 6))


def sky_house():
    o = flat(RD(0, -400, HW, HH + 400), PAL["DAY"]["sky"])
    for cx, cy, s in [(420, 150, 1.0), (1500, 90, 1.3), (2500, 170, 0.9)]:     # flat clouds (caption sits in the sky, kept clear of house + bike)
        o += cel(D([(cx - 130 * s, cy + 30 * s), (cx - 90 * s, cy - 10 * s), (cx - 40 * s, cy - 30 * s), (cx + 20 * s, cy - 18 * s), (cx + 80 * s, cy - 8 * s), (cx + 130 * s, cy + 30 * s)]), PAL["DAY"]["cloud"], SWI, (4, 6))
    return o


def far_trees():
    r, o = random.Random(11), ""
    for i, x in enumerate(range(-40, HW + 80, 150)):
        h = r.randint(260, 360); w = r.randint(90, 130); col = ["#7F9B6E", "#6F8E64", "#88A476"][i % 3]
        o += cel(RD(x - 8, 800 - h * .4, 16, h * .4, 3), "#6B4A33", SWI, (3, 3)) + bush(x, 800 - h * .6, w, h * .45, col)
    return o + flat(RD(0, 780, HW, 90), "#6F8E64")


def stone(x, y, w, h, col="#B8AF9E"):
    o = cel(RD(x, y, w, h), col, SWC, (8, 8))
    for i, yy in enumerate(range(int(y) + 24, int(y + h), 24)):
        o += line(x, yy, x + w, yy, SWD)
        for xx in range(int(x) + (30 if i % 2 else 0), int(x + w), 60): o += line(xx, yy, xx, min(yy + 24, y + h), SWD)
    return o


def house():
    o = stone(540, 792, 1400, 68, "#A8A090")                                              # plinth
    o += flat(RD(560, 372, 960, 420), "#4A4D55", SWC, INK)                                  # glass wing frame (charcoal)
    for i in range(4):
        x = 584 + i * 232
        o += flat(RD(x, 396, 214, 372), "#F2D48A", SWC, INK) + flat(RD(x + 8, 404, 198, 356), "#F6DFA3", 0)    # lit panes (flat warm yellow)
        o += cel(RD(x + 28, 660, 120, 60, 10), "#7A6A4F", SWI, (4, 4)) if i % 2 == 0 else cel(RD(x + 40, 520, 60, 160, 4), "#A58B61", SWI, (4, 4))   # hint of interiors (sofa / shelf)
        o += flat(D([(x + 10, 404), (x + 58, 404), (x + 10, 560)]), "#FBF0CC")
    o += cel(RD(520, 330, 1040, 44), "#34363D", SWC, (8, 8))                              # flat roof slab
    o += cel(RD(1520, 300, 420, 492), "#B07A4A", SWC, (8, 8))                              # timber entry block
    o += lines([(1540 + i * 30, 312, 1540 + i * 30, 790) for i in range(13)], SWD)
    o += cel(RD(1500, 286, 460, 34), "#34363D", SWC, (6, 6))
    o += cel(RD(1690, 574, 118, 218), "#4B3322", SWC, (7, 0)) + lines([(1722 + i * 24, 592, 1722 + i * 24, 780) for i in range(4)], SWD) + cel(RD(1782, 668, 10, 36, 3), "#C9A24A", SWD, (2, 2))   # door 2.4 m
    o += cel(RD(1676, 566, 146, 14), "#34363D", SWI, (3, 3))
    o += stone(1890, 420, 70, 372, "#A8A090")                                             # stone pier
    return o


def hedges_lamp():
    o = ""
    for i in range(8):
        x = 540 + i * 120; o += cel(RD(x, 772, 112, 78, 30), "#4F7A4A" if i % 2 else "#5C8A55", SWC, (7, 7))
    o += cel(RD(2128, 520, 12, 340, 3), "#34363D", SWC, (4, 0)) + cel(EL(2134, 506, 30, 30), "#F6E7A8", SWC, (5, 5)) + cel(RD(2112, 852, 44, 14, 4), "#34363D", SWI, (3, 3))
    return o


def drive():
    o = flat(RD(0, GROUND, HW, DRIVE_Y - GROUND), "#CFC6B2") + flat(RD(0, GROUND, HW, 26), "#9C9486") + line(0, GROUND, HW, GROUND, SWC) + line(0, GROUND + 26, HW, GROUND + 26, SWI)
    for y in (940, 1010): o += line(0, y, HW, y, SWI)
    for i, (ya, yb) in enumerate([(GROUND + 26, 940), (940, 1010), (1010, DRIVE_Y)]):
        for x in range(60 if i % 2 else 180, HW, 240): o += line(x, ya, x, yb, SWD)
    return o


def bike(sc=0.5, ox=0, oy=0, old=False, rot=0, glint=False):
    """PRP-27 side-on, facing right; origin = rear tyre contact point; drawn at 378 px length (2.1 m @180 px/m) then scaled by sc. rot pivots about the rear contact point."""
    red = "#9E4A40" if old else RED; chrome = "#A9AEB8" if old else "#E3E7EE"; R_ = 58
    ra, fa = (0, -R_), (252, -R_)
    def wheel(c):
        o = cel(EL(c[0], c[1], R_, R_), "#26272C", SWC, (6, 6)) + cel(EL(c[0], c[1], R_ - 12, R_ - 12), chrome, SWI, (4, 4)) + flat(EL(c[0], c[1], R_ - 24, R_ - 24), "#33353B", SWI, INK)
        for a in range(0, 180, 30): o += line(c[0] + math.cos(math.radians(a)) * (R_ - 14), c[1] + math.sin(math.radians(a)) * (R_ - 14), c[0] - math.cos(math.radians(a)) * (R_ - 14), c[1] - math.sin(math.radians(a)) * (R_ - 14), SWD, chrome)
        return o + cel(EL(c[0], c[1], 9, 9), chrome, SWD, (2, 2))
    o = ""
    o += cel(D([(ra[0] - 4, -R_ - 8), (120, -92), (126, -72), (ra[0] + 6, -R_ + 6)]), "#4A4D55", SWC, (4, 4))                            # swing arm
    o += line(46, -120, 28, -R_ - 4, SWC + 1)                                                                                           # rear shock
    o += cel(D([(150, -74), (150, -64), (20, -64), (-26, -76), (-26, -92), (20, -84)]), chrome, SWC, (4, 4))                              # exhaust: engine to muffler, chrome
    o += cel(D([(96, -128), (206, -128), (214, -70), (100, -66)]), "#7E8591", SWC, (6, 6)) + lines([(116 + i * 22, -126, 118 + i * 22, -70) for i in range(4)], SWD)   # engine block + fins
    o += cel(RD(130, -150, 48, 26, 6), "#4A4D55", SWC, (4, 4))                                                                          # cylinder head
    o += cel(D([(-8, -132), (54, -138), (60, -112), (-2, -104)]), shade(red, .85), SWC, (4, 4))                                           # tail section
    o += cel(D([(112, -172), (214, -178), (232, -150), (206, -128), (118, -132)]), red, SWC, (6, 6))                                      # tank
    o += flat(D([(130, -166), (200, -170), (210, -158), (134, -152)]), "#F7C9C4" if not old else "#B8847C", 0)                              # flat specular strip
    o += cel(D([(14, -146), (112, -140), (110, -124), (22, -122)]), "#2B2C31", SWC, (5, 5))                                              # seat
    o += cel(D([(fa[0] - 8, fa[1]), (fa[0] + 6, fa[1]), (236, -186), (222, -190)]), "#8A919C", SWC, (4, 4))                              # fork
    o += cel(RD(214, -196, 40, 16, 6), "#2B2C31", SWC, (4, 4)) + line(232, -190, 214, -214, SWC + 1) + cel(RD(200, -222, 30, 12, 5), "#2B2C31", SWC, (3, 3))   # headstock, bars + grip
    o += cel(EL(250, -168, 22, 22), chrome, SWC, (4, 4)) + flat(EL(256, -168, 10, 10), "#F6E7A8", SWD, INK)                                # headlight
    o += wheel(ra) + wheel(fa)
    if old: o += scuffs(112, -168, 100, 80, "#D9D1B8", 6, 4, (6, 14), 2)
    if glint: o += flat(D([(186, -166), (192, -184), (198, -166), (216, -160), (198, -154), (192, -136), (186, -154), (168, -160)]), "#FFFFFF", SWD, INK)   # 4-point star glint (2-frame sparkle)
    return f'<g transform="translate({ox} {oy}) scale({sc}) rotate({rot})">' + o + "</g>"


def plant_huge(cx, base, s=1.0):
    """PRP-13b: huge plant in a stone pot. Pot 0.8 m wide x 0.7 m @90 px/m = 72 x 63; plant 1.6 m = 144 px above the pot."""
    pw, ph = 72 * s, 63 * s
    o = ""
    for a, ln, col in [(-80, 100, "#3F7A4A"), (-58, 128, "#4F8A57"), (-36, 146, "#3F7A4A"), (-16, 158, "#4F8A57"), (0, 166, "#3A6E45"), (16, 158, "#4F8A57"), (36, 146, "#3F7A4A"), (58, 128, "#4F8A57"), (80, 100, "#3F7A4A")]:
        r = math.radians(a - 90); px, py = cx, base - ph + 6 * s; tx, ty = px + math.cos(r) * ln * s * .9, py + math.sin(r) * ln * s * .9; nx, ny = -math.sin(r) * 15 * s, math.cos(r) * 15 * s
        mx, my = px + math.cos(r) * ln * .5 * s, py + math.sin(r) * ln * .5 * s
        o += cel(D([(px, py), (mx + nx, my + ny), (tx, ty), (mx - nx, my - ny)]), col, SWI, (3, 3)) + line(px, py, tx, ty, SWD)
    o += cel(D([(cx - pw / 2, base - ph), (cx + pw / 2, base - ph), (cx + pw / 2 - 6 * s, base), (cx - pw / 2 + 6 * s, base)]), "#8F8A7E", SWC, (4, 4)) + cel(RD(cx - pw / 2 - 5 * s, base - ph - 8 * s, pw + 10 * s, 12 * s, 3), "#A8A090", SWI, (3, 3))
    o += lines([(cx - pw / 2 + 12 * s, base - ph + 14 * s, cx - pw / 2 + 12 * s, base - 8 * s), (cx + 6 * s, base - ph + 14 * s, cx + 6 * s, base - 8 * s)], SWD)
    return o


PLANT = (1585, 880)       # pot base centre on the terrace (plate); pot centre = (1585, 880-31.5)
BIKE_AT = (995, 960)      # rear tyre contact on the drive


def build_house():
    L = []
    add = lambda n, b, z, sp, role, w=HW, h=HH, ox=0, oy=0, **k: L.append(dict(name=n, svg=b, w=w, h=h, ox=ox, oy=oy, z=z, speed=sp, role=role, **k))
    add("ENV-05H_L0_sky", sky_house(), 0, (0.3, 0.3), "BG", h=HH + 400, oy=-400, plate_coords=True, cover=True)
    add("ENV-05H_L1_far_trees", far_trees(), 1, (0.6, 0.8), "BG")
    add("ENV-05H_L2_house", house(), 2, (1.0, 1.0), "MG", note="glass wing + timber entry block + door (2.4 m declared exaggeration); house width 1400 units = 15.6 m")
    add("ENV-05H_L3_hedges_lamp", hedges_lamp(), 3, (1.0, 1.0), "MG", rests_on="ENV-05H_L2_house", note="rests on the house base line: shares house speed")
    add("ENV-05H_L4_drive", drive(), 4, (1.0, 1.0), "MG")
    add("PRP-27_motorcycle_gleaming", bike(0.5, *BIKE_AT), 5, (1.0, 1.0), "MG", rests_on="ENV-05H_L4_drive", note="separate layer; rear contact (995,960); 189 px long = 2.1 m @90 px/m")
    box = (1200, 600, 600, 340)       # S42 first frame (3.7x) covers plate x 1222..1741, y 621..913: detail copies at 8 px/unit
    for nm, fn in (("ENV-05H_L2_house", house), ("ENV-05H_L3_hedges_lamp", hedges_lamp), ("ENV-05H_L4_drive", drive)):
        L.append(dict(name=nm + "_HIRES", svg=fn(), plate_coords=True, w=box[2], h=box[3], ox=box[0], oy=box[1], z=next(l["z"] for l in L if l["name"] == nm), speed=(1.0, 1.0), role="MG", zoom=8, note="8 px/unit crop of the S42 punch-in region; stack directly above its base layer (same art, same speed)"))
    cx, base = PLANT
    L.append(dict(name="PRP-13b_plant_huge", svg=plant_huge(cx, base), plate_coords=True, w=300, h=280, ox=cx - 150, oy=base - 260, z=6, speed=(1.0, 1.0), role="FG", zoom=8, rests_on="ENV-05H_L4_drive",
                  note="S41->S42 match-cut anchor; exported at 8 px/unit for the 3.7x punch-in (7.4 px/unit needed); shares drive speed AND zoom gain (3B finding)"))
    return L


# ---------- road set ----------
RW = 1920


def periodic(f, w=RW):
    """draw f(dx) at dx=-w,0,+w so ink strokes that cross the tile seam continue on the other side"""
    return "".join(f(d) for d in (-w, 0, w))


def road_layers(pal):
    P = PAL[pal]; L = []
    sky_h = 2800                                                                  # -900..1900: overlaps the ground strip so a parallax/roll offset between the two never opens a wedge (S55 test)
    add = lambda n, b, z, sp, role, w=RW, h=HH, ox=0, oy=0, **k: L.append(dict(name=f"ENV-05R_{pal}_{n}", svg=b, w=w, h=h, ox=ox, oy=oy, z=z, speed=sp, role=role, tile=RW, **k))
    add("sky", flat(RD(0, -900, RW, sky_h), P["sky"]) + periodic(lambda d: cel(D([(d + 200, 300), (d + 260, 262), (d + 340, 250), (d + 420, 270), (d + 480, 300)]), P["cloud"], SWI, (4, 6)) + cel(D([(d + 1200, 220), (d + 1260, 190), (d + 1350, 184), (d + 1430, 210), (d + 1490, 220)]), P["cloud"], SWI, (4, 6))),
        0, (0.05, 0.05), "BG", h=sky_h, oy=-900, cover=True, plate_coords=True, note="roll-safe: sky spans plate y -900..1900 (900 above the frame top, overlapping the ground strip); tile 1920")
    add("sun", cel(EL(1480, 470, 70, 70), P["sun"], SWC, (6, 6)), 1, (0.05, 0.05), "BG", note="sun disc; low for LOWSUN/SUNSET")
    pts = [(x, 560 - 26 * math.sin(2 * math.pi * x / RW) - 14 * math.sin(2 * math.pi * 3 * x / RW + 1) - 8 * math.sin(2 * math.pi * 5 * x / RW + 2)) for x in range(-40, RW + 41, 20)]
    pts2 = [(x, 600 - 18 * math.sin(2 * math.pi * 2 * x / RW + 3) - 10 * math.sin(2 * math.pi * 4 * x / RW)) for x in range(-40, RW + 41, 20)]
    add("hills", cel(D(pts + [(RW + 40, 700), (-40, 700)]), P["hills2"], SWC, (0, 8)) + cel(D(pts2 + [(RW + 40, 700), (-40, 700)]), P["hills"], SWC, (0, 8)), 2, (0.1, 0.1), "BG", note="periodic profile: tiles seamlessly")
    r = random.Random(3)
    tufts = lambda d: "".join(line(x + d, 660 + (i % 4) * 22, x + d + 8, 640 + (i % 4) * 22, SWD, shade(P["verge"], .7)) for i, x in enumerate(range(20, RW, 60)))
    add("verge", flat(RD(0, 640, RW, 130), P["verge"]) + tufts(-RW) + tufts(0) + tufts(RW) + line(-5, 640, RW + 5, 640, SWC) + line(-5, 770, RW + 5, 770, SWC), 3, (0.7, 1.0), "MG")
    dash = lambda d: "".join(cel(RD(x + d, 842, 100, 16, 4), "#EDE6D3", SWI, (3, 3)) for x in range(0, RW, 160))
    add("road", flat(RD(0, 770, RW, 170), P["road"]) + flat(RD(0, 770, RW, 8), shade(P["road"], .8)) + dash(-RW) + dash(0) + dash(RW) + line(-5, 790, RW + 5, 790, SWI, "#EDE6D3") + line(-5, 920, RW + 5, 920, SWI, "#EDE6D3") + line(-5, 770, RW + 5, 770, SWC) + line(-5, 940, RW + 5, 940, SWC), 4, (1.0, 1.0), "MG", note="road strip y 770..940 only (not a cover layer; the sky + ground strip provide coverage)")
    posts = lambda d: "".join(cel(RD(x + d, 906, 26, 94), "#F2EEE4", SWC, (5, 5)) + flat(RD(x + d + 2, 914, 22, 16), "#2B2C31", 0) for x in range(100, RW, 480))
    add("kerb_posts", flat(RD(0, 940, RW, 60), P["strip"]) + line(-5, 940, RW + 5, 940, SWC) + line(-5, 1000, RW + 5, 1000, SWC) + posts(-RW) + posts(0) + posts(RW), 5, (1.4, 1.0), "FG", note="near-kerb strip + posts at 1.4x; posts every 480 units")
    add("ground_ext", flat(RD(0, 1000, RW, 900), P["strip"]) + line(-5, 1000, RW + 5, 1000, SWC), 5, (1.4, 1.0), "FG", h=900, oy=1000, cover=True, plate_coords=True, note="roll-safe: ground extends 900 units below the strip (disc radius 1101 around frame centre needs y up to 1641)")
    return L


if __name__ == "__main__":
    import json
    out = sys.argv[1]
    for sub, Ls in (("ENV-05H", build_house()), ("ENV-05R", sum((road_layers(p) for p in PAL), []))):
        for l in Ls: l.setdefault("zoom", 2)
        # layers with their own export zoom
        os.makedirs(os.path.join(out, sub), exist_ok=True)
        for l in Ls:
            ex = export(os.path.join(out, sub), [l], zoom=l["zoom"])
        json.dump([{k: v for k, v in l.items() if k != "svg"} for l in Ls], open(os.path.join(out, sub, "manifest.json"), "w"), indent=1)
        print(sub, len(Ls))
