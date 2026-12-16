"""ENV-02 school corridor, illustrated, layered. Plate 3500 x 1080 units (7000 x 2160 px at 4K). 330 px/m. S16 frame = plate x 1200..3120; S15 frame = 200..2120."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
PW, PH = 3500, 1080
WALL_BASE, FEET, LW, G0 = 700, 860, 120, 20
LA, LB = "#7389A8", "#667D9E"
DENT_K = 16                      # locker k spans plate x 1940..2060 = S16 frame 740..860, directly behind the teen (x 800)
DENT_C = (2025, 395)             # contact point (plate) = frame (825,395) from tools3c/stage.py
FLOOR = "#A8A092"


def locker(x, k, state="closed", y0=90, h=610):
    w, col = LW, (LA if k % 2 == 0 else LB)
    o = cel(RD(x, y0, w, h), col, SWC)
    o += flat(RD(x + 9, y0 + 9, w - 18, h - 62), light(col, 0.07), SWD, INK)       # door panel
    o += flat(RD(x + 6, y0 + h - 40, w - 12, 34), shade(col, 0.82), SWD, INK)        # kick plate
    for i in range(4): o += line(x + 28, y0 + h - 33 + i * 7, x + w - 28, y0 + h - 33 + i * 7, SWD)
    for i in range(4): o += flat(RD(x + 28, y0 + 24 + i * 15, w - 56, 6, 3), INK)   # vent slots
    o += cel(RD(x + w - 36, y0 + 238, 18, 70, 5), "#C9CED6", SWD, (3, 3))            # handle plate
    o += flat(RD(x + w - 33, y0 + 262, 12, 22, 3), "#8A919C", SWD, INK)
    o += cel(RD(x + 30, y0 + 120, 40, 22, 3), "#D9DDE3", SWD, (3, 3))                # blank number plate (no readable digits)
    o += scuffs(x + 14, y0 + 150, w - 40, 380, light(col, 0.28), 3, k * 7 + 1, (8, 18), 2)
    return o


def dent_locker(x, k, state):
    col = LA if k % 2 == 0 else LB; cx, cy = DENT_C[0], DENT_C[1]
    if state == "open":
        o = flat(RD(x, 90, LW, 610), "#2A2F3C", SWC, INK)
        o += flat(RD(x + 10, 98, LW - 20, 594), "#383E4E", SWD, INK) + line(x + 10, 330, x + LW - 10, 330, SWI)
        for i, (bc, bw) in enumerate([("#8B6A45", 70), ("#C9B27C", 56), ("#6B7A93", 64)]):   # books on the shelf: muted, no orange/cyan
            o += cel(RD(x + 16, 330 - 24 * (i + 1), bw, 22), bc, SWD, (3, 3))
        o += cel(RD(x + 18, 560, 40, 130, 5), "#52596B", SWD, (3, 3))
        o += cel(D([(x, 90), (x - 28, 82), (x - 28, 712), (x, 700)]), col, SWC, (5, 0))   # door swung open toward camera, left hinge
        o += lines([(x - 22, 120 + i * 14, x - 6, 122 + i * 14) for i in range(4)], SWD)
        return o
    o = locker(x, k)
    bowl = 30 if state == "dented" else 22
    # folds: lit / shaded wedges radiating from the contact point (concave bowl lit from upper left -> upper-left inside is in shadow)
    for ang, ln in [(-150, 64), (-35, 52), (28, 70), (150, 46), (95, 58)]:
        import math; a = math.radians(ang); b = math.radians(ang + 14)
        pts = [(cx + math.cos(a) * bowl * .8, cy + math.sin(a) * bowl * .8), (cx + math.cos(a) * (bowl + ln), cy + math.sin(a) * (bowl + ln)), (cx + math.cos(b) * bowl * .8, cy + math.sin(b) * bowl * .8)]
        pts = [(min(max(px, x + 6), x + LW - 6), min(max(py, 99), 640)) for px, py in pts]
        o += flat(D(pts), shade(col, 0.74), SWD, INK)
    o += cel(EL(cx, cy, bowl, bowl * .9), shade(col, 0.70), SWI, (-5, -5), sh=light(col, 0.12))   # shadow toward upper-left rim
    if state == "fist":      # torn hole where the fist is stuck (fist itself is on the character layer)
        o += flat(D([(cx - 14, cy), (cx - 6, cy - 14), (cx + 2, cy - 8), (cx + 12, cy - 14), (cx + 12, cy), (cx + 14, cy + 12), (cx + 2, cy + 8), (cx - 8, cy + 14)]), "#1F2430", SWD, INK)
    else:
        o += flat(D([(cx - 6, cy - 4), (cx + 2, cy - 8), (cx + 10, cy - 2), (cx + 3, cy + 6)]), "#D9DDE3", SWD, INK)   # paint chip -> bare metal
        o += flat(D([(cx - 24, cy + 20), (cx - 16, cy + 16), (cx - 20, cy + 28)]), "#D9DDE3", SWD, INK)
    return o


def person(x, feet, h, v, pose, seed):
    """Flat crowd silhouette (backgrounds only). pose: laugh | freeze | swivel | ohhh. Mid-dark desaturated blue-grey so it sits behind the foreground leads."""
    c = "#434B60"; hr = h * .072; sw = h * .125
    bob = -h * .012 if pose == "laugh" else 0; tilt = -12 if pose == "laugh" else 0
    hy = feet - h + hr + bob; ty = feet - h * .83 + bob
    o = cel(RD(x - sw * .8, feet - h * .46, sw * .72, h * .46, 5), shade(c, .9), SWI, (4, 0)) + cel(RD(x + sw * .08, feet - h * .46, sw * .72, h * .46, 5), c, SWI, (4, 0))
    if v == 0: o += cel(RD(x + sw * .6, ty + 12, 26, h * .27, 9), shade(c, .82), SWI, (3, 3))      # backpack
    o += cel(D([(x - sw, ty + 14), (x - sw + 14, ty), (x + sw - 14, ty), (x + sw, ty + 14), (x + sw * .9, ty + h * .40), (x - sw * .9, ty + h * .40)]), c, SWI, (6, 6))
    arm = {"laugh": 0, "freeze": 1, "swivel": 1, "ohhh": 2}[pose]
    for s_ in (-1, 1):
        sx = x + s_ * sw
        if arm == 2: o += cel(D([(sx - s_ * 8, ty + 18), (sx + s_ * 12, ty - 6), (x + s_ * hr * 1.0, hy + hr * .2), (x + s_ * hr * .5, hy + hr * .9), (sx - s_ * 10, ty + 34)]), c, SWI, (3, 3))
        elif arm == 0: o += cel(D([(sx - s_ * 6, ty + 14), (sx + s_ * 6, ty + 60), (x + s_ * 16, ty + h * .26), (x + s_ * 4, ty + h * .22), (sx - s_ * 14, ty + 30)]), c, SWI, (3, 3))
        else: o += cel(RD(sx - (0 if s_ > 0 else 14), ty + 10, 14, h * .33, 7), c, SWI, (3, 3))
    hx = x + (12 if pose == "swivel" else 0)
    head = f'<g transform="rotate({tilt} {x} {hy + hr})">' + cel(EL(hx, hy, hr * (.82 if pose == "swivel" else 1), hr * 1.12), c, SWI, (4, 4))
    if v == 1: head += cel(D([(hx - hr, hy), (hx - hr * 1.15, hy + hr * 2.3), (hx + hr * .1, hy + hr * 1.5), (hx + hr, hy)]), shade(c, .8), SWI, (3, 3))   # long hair
    if v == 2: head += cel(EL(hx, hy - hr * 1.0, hr * .5, hr * .5), shade(c, .8), SWI, (2, 2))                                                           # bun
    return o + head + "</g>"


def crowd(pose):
    o, r = "", random.Random(5)
    for i, x in enumerate([1340, 1480, 1630, 2560, 2700, 2840, 2990]):
        o += person(x, 770, 520 * (0.94, 1.0, 1.06, 0.97)[i % 4], i % 3, pose, i)
    return o


def wall():
    o = flat(RD(0, 0, PW, WALL_BASE), "#D7CDB8")
    o += flat(RD(0, 0, PW, 56), "#D8D3C6", 0) + flat(RD(0, 56, PW, 34), "#BDB7A8", SWI, INK) + line(0, 56, PW, 56, SWI)
    for x in range(120, PW, 520):                         # ceiling light panels
        o += cel(RD(x, 8, 300, 36, 6), "#F6F1D8", SWI, (4, 4))
    o += cel(RD(40, 30, 297, 670), "#8B6A45", SWC, (8, 0))                                    # classroom door (2.03 m)
    o += flat(RD(66, 90, 245, 170, 6), "#CFE0E6", SWI, INK) + flat(D([(80, 100), (130, 100), (95, 248), (80, 248)]), light("#CFE0E6", .5), 0)
    o += flat(RD(66, 330, 245, 330, 6), shade("#8B6A45", .88), SWI, INK) + cel(RD(290, 440, 16, 70, 5), "#C9CED6", SWD, (3, 3))
    for k in range(3, 29):
        x = G0 + k * LW
        if 10 <= k < 14: continue                          # bulletin board bay replaces 4 lockers (plate x 1220..1700)
        o += locker(x, k)
    o += cel(RD(1220, 90, 480, 610), "#D7CDB8", SWC, (8, 0)) + flat(RD(1236, 150, 448, 400, 8), "#8B6A45", SWC, INK) + flat(RD(1250, 164, 420, 372), "#B98A55", SWI, INK)
    for i, (px, py, pw, ph, pc) in enumerate([(1275, 190, 110, 130, "#F2EEE4"), (1410, 205, 120, 96, "#EBDDA8"), (1555, 190, 95, 140, "#D9E3C9"), (1285, 345, 130, 100, "#E5D3D0"), (1445, 335, 100, 140, "#F2EEE4"), (1560, 360, 90, 120, "#EBDDA8")]):
        o += cel(RD(px, py, pw, ph), pc, SWI, (4, 4)) + flat(EL(px + pw / 2, py + 10, 6, 6), "#8A6D00", SWD, INK)
        o += lines([(px + 14, py + 34 + j * 16, px + pw - 14 - (j % 2) * 18, py + 34 + j * 16) for j in range(max(2, (ph - 50) // 16))], SWD, "#7A756B")   # scribble lines, deliberately unreadable
    o += flat(RD(0, 684, PW, 16), "#5C5A55", SWI, INK)                                       # base
    return o


def floor():
    o = flat(RD(0, WALL_BASE, PW, PH - WALL_BASE), FLOOR)
    ys = [WALL_BASE, 742, 792, 856, 940, 1048]
    for i, y in enumerate(ys[1:], 1):
        o += line(0, y, PW, y, SWI)
        y1 = ys[i - 1] if i > 1 else WALL_BASE
        for x in range(0 if i % 2 else 180, PW, 360): o += line(x, y1, x, y, SWD)
    for x in range(260, PW, 520):                         # light-panel sheen: flat lighter parallelograms
        o += flat(D([(x, 702), (x + 90, 702), (x - 10, 1000), (x - 100, 1000)]), light(FLOOR, .07))
    o += flat(RD(0, WALL_BASE, PW, 6), shade(FLOOR, .78))   # wall-contact shadow
    o += line(0, WALL_BASE, PW, WALL_BASE, SWC)
    return o


def bench():
    x, y, w = 330, FEET - 148, 594
    o = flat(EL(x + w / 2, FEET + 4, w * .52, 12), shade(FLOOR, .8))
    for lx in (x + 38, x + w - 56):
        o += cel(RD(lx, y + 30, 18, 118, 4), "#8A919C", SWI, (4, 0)) + cel(RD(lx - 22, FEET - 10, 62, 10, 3), "#6E7480", SWI, (3, 3))
    o += line(x + 47, y + 100, x + w - 47, y + 100, SWI, "#1B1B1F")
    o += cel(RD(x, y, w, 34, 6), "#8B6A45", SWC, (6, 6)) + lines([(x + 8, y + 17, x + w - 8, y + 17)], SWD)
    o += scuffs(x + 12, y + 6, w - 40, 22, light("#8B6A45", .35), 7, 3, (14, 40), 2)
    return o


def floor_edge():
    return flat(RD(0, 1030, PW, 50), shade(FLOOR, .74), 0) + line(0, 1030, PW, 1030, SWC)


def build():
    L = []
    add = lambda name, body, z, speed, role, w=PW, h=PH, ox=0, oy=0, **k: L.append(dict(name=name, svg=body, w=w, h=h, ox=ox, oy=oy, z=z, speed=speed, role=role, **k))
    add("ENV-02_L0_wall_lockers", wall(), 0, (0.94, 1.0), "BG", note="soffit + 26 lockers (alt two blues) + door + bulletin board bay; dent locker k=16 is baked CLEAN")
    for p in ("laugh", "freeze", "swivel", "ohhh"):
        add(f"ENV-02_L1_crowd_{p}", crowd(p), 1, (1.0, 1.0), "MG", note="OFF in S15; one state visible at a time; dark silhouettes kept outside the 9:16 window (plate x 1856..2463)")
    add("ENV-02_L2_floor", floor(), 2, (1.0, 1.0), "MG", note="stage floor; characters + bench + crowd feet rest on it, so they share speed 1.0")
    add("ENV-02_L3_bench", bench(), 3, (1.0, 1.0), "MG", note="removable; S15 only; seat 0.45 m")
    return L


if __name__ == "__main__":
    import sys, json, os
    out = sys.argv[1]
    Ls = build()
    # dent overlays are cropped layers: draw the locker at local coordinates
    for st in ("open", "fist", "dented"):
        x = G0 + DENT_K * LW; body = f'<g transform="translate({-(x-40)} {-82})">' + dent_locker(x, DENT_K, st) + "</g>"
        Ls.append(dict(name=f"ENV-02D_{st}", svg=body, w=LW + 80, h=640, ox=x - 40, oy=82, z=4, speed=(0.94, 1.0), role="OV", note=f"replaces locker k=16 (plate x {x}..{x+LW}); wall speed (contact rule)"))
    Ls.append(dict(name="ENV-02_FG_floor_edge", svg=floor_edge(), w=PW, h=PH, ox=0, oy=0, z=5, speed=(1.2, 1.0), role="FG", note="near floor edge, parallax 1.2"))
    export(out, Ls)
    json.dump([{k: v for k, v in l.items() if k != "svg"} for l in Ls], open(os.path.join(out, "manifest.json"), "w"), indent=1)
    print([l["name"] for l in Ls])
