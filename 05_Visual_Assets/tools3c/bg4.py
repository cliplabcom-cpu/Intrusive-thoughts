"""ENV-04 home family: F (ordinary family home), A (apartment + home-office nook), W (wealthy hall -> photo wall -> living room) and M (macro photo wall).
1080p units, 240 px/m, wall base y 930, feet y 1000, ceiling y 120. The photo wall is ONE source group (macro units, 1400 px/m) drawn at scale 1 in ENV-04M
and scaled by 240/1400 into ENV-04W, so room scale and macro scale are the same art (no hand-matched second drawing)."""
import os, sys, base64, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tests", "ref")
PPM, PPM_M = 240, 1400
CEIL, BASE, FEET, PH = 120, 930, 1000, 1080
GOLD, WALNUT, CREAM = "#D9A93A", "#6B4A33", "#E3D8C3"
K = PPM / PPM_M
MACRO_BOT = 2600


def img(name, x, y, h):
    """REV2 cutout (unaltered, pixel-scaled) at feet (x,y) with height h units, embedded as data URI."""
    from PIL import Image
    im = Image.open(os.path.join(REF, name + ".png")).convert("RGBA"); w = im.width * h / im.height
    im = im.resize((round(w * 2), round(h * 2)), Image.LANCZOS); b = io.BytesIO(); im.save(b, "PNG")
    return f'<image x="{x - w / 2:.1f}" y="{y - h:.1f}" width="{w:.1f}" height="{h:.1f}" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'


# ---------- shared furniture (units: 1080p px at 240 ppm) ----------
def sofa(cx, w=480, col="#7A6A4F", back_h=204, seat_h=108):
    x, top = cx - w / 2, BASE + 40 - back_h - 20           # feet line 1000 -> floor contact y 1000-ish
    base_y = FEET - 6
    o = flat(EL(cx, FEET + 2, w * .52, 10), "#00000022")
    o += cel(RD(x + 6, base_y - back_h, w - 12, back_h - 10, 20), col, SWC, (8, 8))                          # backrest
    o += cel(RD(x - 14, base_y - seat_h - 30, 40, seat_h + 30, 14), shade(col, .92), SWC, (6, 6)) + cel(RD(x + w - 26, base_y - seat_h - 30, 40, seat_h + 30, 14), shade(col, .92), SWC, (6, 6))   # arms
    for i in range(3): o += cel(RD(x + 28 + i * (w - 56) / 3, base_y - seat_h - 4, (w - 56) / 3 - 4, seat_h - 12, 12), light(col, .1), SWI, (5, 5))   # seat cushions
    o += cel(RD(x + 10, base_y - 22, w - 20, 22, 6), shade(col, .7), SWI, (4, 4))
    for lx in (x + 8, x + w - 20): o += cel(RD(lx, base_y, 12, 8, 2), "#3B2A1E", SWD, (2, 2))
    return o


def lamp(cx, y_floor=FEET, h=330, shade_col="#EADBB5", base="#6B4A33"):
    o = cel(RD(cx - 3, y_floor - h, 6, h - 20), base, SWI, (2, 2)) + cel(EL(cx, y_floor - 10, 28, 8), base, SWI, (3, 3))
    o += cel(D([(cx - 44, y_floor - h + 6), (cx - 26, y_floor - h - 54), (cx + 26, y_floor - h - 54), (cx + 44, y_floor - h + 6)]), shade_col, SWC, (6, 6))
    return o


def frame(x, y, w, h, fill="#C9B88F", mat="#F4EEDF", fr="#6B4A33", inner=""):
    return cel(RD(x, y, w, h), fr, SWC, (5, 5)) + flat(RD(x + 8, y + 8, w - 16, h - 16), mat, SWD, INK) + flat(RD(x + 18, y + 18, w - 36, h - 36), fill, SWD, INK) + inner


def table(x, w=288, h=178, col="#8B6A45"):
    top = FEET - h
    o = flat(EL(x + w / 2, FEET + 2, w * .55, 9), "#00000022")
    for lx in (x + 14, x + w - 30): o += cel(RD(lx, top + 14, 16, h - 14, 3), shade(col, .85), SWI, (3, 3))
    return o + cel(RD(x, top, w, 16, 4), col, SWC, (5, 5))


def chair(x, face=1, col="#A58B61", seat=108, back=220):
    top = FEET - seat
    o = cel(RD(x, FEET - back, 14, back - seat + 6, 4), col, SWI, (3, 3)) if face > 0 else cel(RD(x + 60, FEET - back, 14, back - seat + 6, 4), col, SWI, (3, 3))
    o += cel(RD(x, top, 74, 14, 4), light(col, .08), SWC, (4, 4))
    for lx in (x + 4, x + 60): o += cel(RD(lx, top + 14, 10, seat - 14, 2), shade(col, .8), SWI, (2, 2))
    return o


def window(x, y, w, h, pane="#CFE0E6", frame_col="#E9E4D8", mullions=1, sill=True):
    o = flat(RD(x, y, w, h), pane, 0)
    o += flat(D([(x + 16, y + 10), (x + 70, y + 10), (x + 22, y + h - 10), (x + 10, y + h - 10)]), light(pane, .55))     # flat glare shape (no gradient)
    for i in range(1, mullions + 1): o += flat(RD(x + w * i / (mullions + 1) - 5, y, 10, h), frame_col, SWI, INK)
    o += ink(RD(x, y, w, h), SWC)
    if sill: o += cel(RD(x - 14, y + h, w + 28, 14), frame_col, SWI, (3, 3))
    return o


def plank_floor(w, col, y0=BASE, y1=PH, seam=ink):
    o = flat(RD(0, y0, w, y1 - y0), col) + flat(RD(0, y0, w, 8), shade(col, .76))
    for i, y in enumerate([y0, 968, 1010, 1050]):
        if i: o += line(0, y, w, y, SWI)
        for x in range(60 if i % 2 else 260, w, 420): o += line(x, y, x, (968, 1010, 1050, 1080)[i], SWD)
    return o + line(0, y0, w, y0, SWC)


def skirting(w, col="#EDE6D6"): return cel(RD(0, BASE - 26, w, 26), col, SWI, (0, 4))


# ---------- ENV-04F: ordinary family home (bay C only) ----------
def f_wall(w=1920):
    o = flat(RD(0, 0, w, BASE), "#E2D3B5") + flat(RD(0, 0, w, CEIL), "#EFE7D3") + line(0, CEIL, w, CEIL, SWC)
    o += lines([(x, CEIL, x, BASE) for x in range(120, w, 240)], SWD)
    o += window(1380, 260, 330, 360, mullions=1) + cel(RD(1346, 250, 22, 400), "#B8A07A", SWI, (4, 0)) + cel(RD(1722, 250, 22, 400), "#B8A07A", SWI, (4, 0))   # curtains
    o += frame(330, 330, 210, 150, fill="#B4A46E") + frame(590, 360, 120, 150, fill="#98836F")                      # small framed pictures
    o += skirting(w)
    return o


def f_furniture():
    o = sofa(960, 520, "#7A6A4F")
    o += cel(RD(150, FEET - 190, 190, 120, 8), "#2D2E33", SWC, (6, 6)) + flat(RD(160, FEET - 180, 170, 100), "#1E1F24", SWD, INK) + cel(RD(170, FEET - 70, 150, 70, 5), "#8B6A45", SWC, (5, 5))   # small TV (off) on stand
    o += lamp(1290)
    o += cel(RD(520, FEET - 72, 120, 72, 5), "#8B6A45", SWC, (5, 5)) + cel(RD(560, FEET - 96, 40, 26, 5), "#C9B88F", SWI, (3, 3))                            # side table, coaster
    return o


# ---------- ENV-04A: apartment (bays A kitchenette, B table + window, C sofa + home-office desk). 2880 wide ----------
def a_wall(w=2880):
    o = flat(RD(0, 0, w, BASE), "#E6DCC4") + flat(RD(0, 0, w, CEIL), "#F1EAD8") + line(0, CEIL, w, CEIL, SWC)
    o += cel(RD(80, 354, 216, 576), "#8B6A45", SWC, (7, 0)) + cel(RD(260, 640, 14, 40, 4), "#C9CED6", SWD, (2, 2))                                  # entry door
    o += cel(RD(440, 300, 400, 150, 4), "#D4C7A8", SWC, (6, 6)) + lines([(540 + i * 100, 300, 540 + i * 100, 450) for i in range(3)], SWD)                  # upper cabinets
    o += window(1280, 280, 420, 330, mullions=1)                                                                                                            # bay B window (dawn)
    o += cel(RD(2080, 300, 330, 22, 4), "#8B6A45", SWC, (4, 4)) + cel(RD(2080, 410, 330, 22, 4), "#8B6A45", SWC, (4, 4))                                    # shelf boards, bay C
    for i, (bx, bh, bc) in enumerate([(2100, 70, "#8B6A45"), (2128, 56, "#C9B27C"), (2152, 64, "#6B7A93"), (2178, 52, "#A58B61"), (2204, 66, "#7A6A4F"), (2300, 52, "#8B6A45"), (2328, 62, "#C9B27C")]):
        o += cel(RD(bx, 300 - bh, 22, bh), bc, SWD, (3, 3))
    o += frame(2520, 330, 190, 140, fill="#B4A46E") + skirting(w)
    return o


def a_furniture():
    o = cel(RD(420, FEET - 216, 480, 216), "#D4C7A8", SWC, (7, 7)) + cel(RD(410, FEET - 232, 500, 18), "#8B6A45", SWC, (4, 4))                           # kitchenette counter
    o += lines([(540 + i * 120, FEET - 200, 540 + i * 120, FEET - 8) for i in range(3)], SWD) + cel(RD(440, FEET - 252, 120, 22, 6), "#C9CED6", SWI, (3, 3))   # sink + cabinet doors
    o += table(1250, 288) + chair(1170, 1) + chair(1556, -1)
    o += sofa(2300, 408, "#6B7A93") + cel(RD(2600, FEET - 178, 230, 14, 3), "#8B6A45", SWC, (4, 4)) + cel(RD(2610, FEET - 164, 14, 164, 2), "#6E7480", SWI, (3, 3)) + cel(RD(2806, FEET - 164, 14, 164, 2), "#6E7480", SWI, (3, 3))   # desk (office nook)
    o += cel(RD(2640, FEET - 232, 120, 54, 4), "#2D2E33", SWC, (4, 4)) + flat(RD(2648, FEET - 226, 104, 40), "#EFE7D3", SWD, INK) + cel(RD(2688, FEET - 180, 40, 6, 2), "#6E7480", SWD, (1, 1))   # laptop
    o += cel(RD(2700, FEET - 150, 90, 8, 2), "#F2EEE4", SWD, (2, 2)) + cel(RD(2540, FEET - 100, 70, 100, 6), "#A58B61", SWI, (4, 4))
    return o


def jar(cx, base_y, h=84, w=58, coins=True):
    k = h / 84
    o = cel(RD(cx - w / 2, base_y - h, w, h, 10 * k), "#DCE6E8", SWC, (5 * k, 5 * k)) + cel(RD(cx - w / 2 - 3 * k, base_y - h - 12 * k, w + 6 * k, 14 * k, 4 * k), "#8B6A45", SWI, (3 * k, 3 * k))
    if coins:
        for dx, dy in [(-14, -10), (4, -10), (-4, -26), (14, -24), (-16, -40), (8, -42), (-2, -58), (12, -9), (-12, -24)]: o += cel(EL(cx + dx * k, base_y + dy * k, 12 * k, 6 * k), GOLD, SWD, (2 * k, 2 * k))
    return o


def plant_small(cx, base_y, s=1.0):
    pot = cel(D([(cx - 34 * s, base_y - 50 * s), (cx + 34 * s, base_y - 50 * s), (cx + 26 * s, base_y), (cx - 26 * s, base_y)]), "#B96F4A", SWC, (5, 5))
    leaves = ""
    for a, ln, col in [(-62, 120, "#4F8A57"), (-28, 150, "#3F7A4A"), (0, 168, "#4F8A57"), (28, 150, "#3F7A4A"), (62, 120, "#4F8A57")]:
        import math; r = math.radians(a - 90); tx, ty = cx + math.cos(r) * ln * s, base_y - 50 * s + math.sin(r) * ln * s
        nx, ny = -math.sin(r) * 20 * s, math.cos(r) * 20 * s
        leaves += cel(D([(cx, base_y - 50 * s), (cx + math.cos(r) * ln * .5 * s + nx, base_y - 50 * s + math.sin(r) * ln * .5 * s + ny), (tx, ty), (cx + math.cos(r) * ln * .5 * s - nx, base_y - 50 * s + math.sin(r) * ln * .5 * s - ny)]), col, SWI, (4, 4))
    return leaves + pot


def mug(cx, base_y, col="#E9E4D8"): return cel(RD(cx - 17, base_y - 34, 34, 34, 6), col, SWI, (3, 3)) + ink(f"M{cx+17} {base_y-26} q16 0 16 10 q0 10 -16 10", SWI)


# ---------- photo wall: ONE source group, macro units (1400 px/m), origin = wall x0, y0 = hang-line frame top ----------
PHW, PHH, GAP = 1344, 1008, 490
SHELF_X, SHELF_W = 0, 1750
def photo_content(kind):
    w, h = PHW, PHH; o = ""
    if kind == "cafe":
        o += flat(RD(0, 0, w, h), "#D9D1B8") + flat(RD(0, h * .72, w, h * .28), "#9C9486")                       # sky/street
        o += cel(RD(w * .42, 130, 640, 640), "#C9B88F", SWC, (10, 10)) + cel(D([(w * .42 - 30, 130), (w * .42 + 670, 130), (w * .42 + 620, 40), (w * .42 + 20, 40)]), "#7A6A4F", SWC, (10, 10))   # tiny cafe + awning
        o += cel(RD(w * .42 + 60, 260, 200, 360), "#6B4A33", SWC, (8, 8)) + cel(RD(w * .42 + 330, 280, 240, 200), "#CFE0E6", SWC, (8, 8))
        o += cel(RD(w * .42 + 130, 90, 400, 80), "#F4EEDF", SWC, (6, 6)) + text(w * .42 + 330, 150, "COFFEE", 62, INK, "middle")                                        # hand-painted COFFEE sign
        o += cel(RD(w * .42 + 320, 498, 230, 72), "#F4EEDF", SWI, (4, 4)) + text(w * .42 + 435, 549, "OPEN", 50, INK, "middle")
        o += img("adult", w * .20, h * .92, 700) + img("wife", w * .30, h * .92, 640)
        o += cel(D([(w * .30 + 40, h * .92 - 520), (w * .30 + 150, h * .92 - 640), (w * .30 + 190, h * .92 - 600), (w * .30 + 100, h * .92 - 470)]), "#C9CED6", SWC, (6, 6))        # giant scissors (flat placeholder)
    elif kind == "wedding":
        o += flat(RD(0, 0, w, h), "#D9D1B8") + cel(RD(w * .1, 120, w * .8, 12), "#8B6A45", SWC, (4, 4))
        o += cel(D([(w * .24, h), (w * .24, 260), (w * .5, 90), (w * .76, 260), (w * .76, h)]), "#E9E4D8", SWC, (10, 10))                        # arch
        o += cel(RD(w * .70, h * .70, 260, 40), "#8B6A45", SWC, (6, 6)) + cel(RD(w * .72, h * .70 + 40, 18, 200), "#6E4B2B", SWC, (4, 4)) + cel(RD(w * .70 + 220, h * .70 + 40, 18, 200), "#6E4B2B", SWC, (4, 4)) + plant_small(w * .775, h * .70, 1.1)
        o += img("adult", w * .42, h * .96, 760) + img("wife", w * .58, h * .96, 700)
        for i in range(18): o += flat(EL(80 + i * 72 % (w - 160), 60 + (i * 97) % 300, 9, 9), ["#D9A93A", "#E5D3D0", "#B98A55"][i % 3], SWD, INK)
    else:  # family: couple + toddler son + baby daughter (children = labelled placeholders, REV2 has no child versions of them)
        o += flat(RD(0, 0, w, h), "#D9D1B8") + flat(RD(0, h * .78, w, h * .22), "#B4A06E")
        o += cel(RD(w * .08, 70, w * .26, 250), "#CFE0E6", SWC, (8, 8))
        o += img("adult", w * .34, h * .96, 740) + img("wife", w * .66, h * .96, 690)
        o += cel(D([(w * .46, h * .96), (w * .46, h * .96 - 300), (w * .5, h * .96 - 360), (w * .54, h * .96 - 300), (w * .54, h * .96)]), "#7A6A4F", SWC, (6, 6)) + cel(EL(w * .5, h * .96 - 396, 54, 56), "#E8A878", SWC, (6, 6)) + ink(f"M{w*.5-30} {h*.96-410} q-6 -40 20 -44", SWI)   # toddler son placeholder + cowlick
        o += cel(EL(w * .84, h * .96 - 150, 78, 64), "#F4EEDF", SWC, (6, 6)) + cel(EL(w * .84, h * .96 - 230, 62, 64), "#E8A878", SWC, (6, 6)) + cel(EL(w * .84, h * .96 - 210, 20, 28), "#7A2E2E", SWD, (2, 2))   # baby daughter placeholder, mouth open (scream pose = S08 reference, not in repo)
        o += flat(D([(w * .84 - 40, h * .96 - 290), (w * .84 - 24, h * .96 - 330), (w * .84 - 8, h * .96 - 296)]), "#3B2A22", SWD, INK)
    return o


def photowall(x0=420, bg=True):
    """Macro units. Returns (svg, anchors, x_end). Wall band y 0..2000. Cafe photo hangs directly ABOVE the jar shelf (S45 stop 1 tilts up from shelf to photo),
    then wedding and family follow to the right on the same hang line."""
    o = ""
    if bg:   # macro plate stands alone: it must carry the same dado/wainscot the room wall has (plate y 692..930 -> macro y 1409..2000)
        o = flat(RD(x0 - 420, -1000, 6400, 2503), "#D9CDB6") + flat(RD(x0 - 420, 1503, 6400, MACRO_BOT - 1503), WALNUT) + cel(RD(x0 - 420, 1409, 6400, 94), "#8B6A45", SWC, (0, 30))
        o += lines([(xx, 1503, xx, MACRO_BOT) for xx in range(x0 - 420, x0 + 5980, 1050)], SWD)   # plate extends y -1000..MACRO_BOT so a 9:16 camera at z~0.43 (2547 units tall) is fully covered
    anchors = {}
    sy = 1700                                                                                               # shelf board top (0.79 m above floor at room scale)
    o += cel(RD(x0 - 60, sy, SHELF_W + 120, 54), WALNUT, SWC, (10, 10)) + cel(RD(x0 + 90, sy + 40, 70, 70), "#3B2A1E", SWC, (6, 6)) + cel(RD(x0 + SHELF_W - 160, sy + 40, 70, 70), "#3B2A1E", SWC, (6, 6))
    o += cel(RD(x0 + 520, sy - 50, 520, 50), "#D9A93A", SWC, (8, 8)) + text(x0 + 780, sy - 10, "$", 52, INK, "middle")                  # brass '$' plate
    o += jar(x0 + 780, sy - 20, 420, 290)                                                                      # old savings jar (macro size)
    o += cel(RD(x0 + 1330, sy - 130, 90, 130, 10), WALNUT, SWC, (8, 8)) + cel(D([(x0 + 1250, sy - 120), (x0 + 1300, sy - 340), (x0 + 1450, sy - 340), (x0 + 1500, sy - 120)]), "#EADBB5", SWC, (10, 10))   # shelf lamp
    x = x0 + (SHELF_W - PHW) // 2
    for kind in ("cafe", "wedding", "family"):
        o += cel(RD(x - 44, 80, PHW + 88, PHH + 88), WALNUT, SWC, (14, 14)) + flat(RD(x - 20, 104, PHW + 40, PHH + 40), "#F4EEDF", SWI, INK)
        o += f'<g transform="translate({x} 124)">' + photo_content(kind) + "</g>" + ink(RD(x, 124, PHW, PHH), SWI)
        anchors[kind] = (x, 124, PHW, PHH); x += PHW + GAP
    anchors["shelf"] = (x0, sy - 480, SHELF_W, 534)
    return o, anchors, x - GAP + 44


# ---------- ENV-04W: wealthy hall -> photo wall -> living room. 5900 wide ----------
WW = 5900
WX0 = 2158                       # macro x=0 maps to plate x 2158 (shelf starts ~2230)
WY0 = 558 - (124 + PHH / 2) * K  # hang line (photo centre) at 1.55 m above the floor
WALL_W, STONE = "#D9CDB6", "#46423F"
WIN = (4350, 150, 720, BASE - 150)   # floor-to-ceiling window opening (3.0 m wide)


def holed(outer, hole, fill): return f'<path d="{outer} {hole}" fill="{fill}" fill-rule="evenodd"/>'


def trophy_cup(cx, base_y, h, w, col=GOLD, handles=True):
    o = cel(RD(cx - w * .32, base_y - h * .14, w * .64, h * .14), shade(col, .75), SWI, (3, 3)) + cel(RD(cx - w * .08, base_y - h * .45, w * .16, h * .32), col, SWI, (3, 3))
    o += cel(D([(cx - w * .4, base_y - h), (cx + w * .4, base_y - h), (cx + w * .3, base_y - h * .5), (cx + w * .1, base_y - h * .42), (cx - w * .1, base_y - h * .42), (cx - w * .3, base_y - h * .5)]), col, SWC, (5, 5))
    if handles:
        o += ink(f"M{cx-w*.4} {base_y-h*.92} q{-w*.2} {h*.05} {-w*.04} {h*.3}", SWC) + ink(f"M{cx+w*.4} {base_y-h*.92} q{w*.2} {h*.05} {w*.04} {h*.3}", SWC)
    return o


def hero_trophy(cx, base_y):          # BEST COFFEE trophy: 389 px wide = 20.3% of the 1920 frame (declared 3x hero exaggeration of a 0.54 m cup)
    w, h = 389, 330
    o = cel(RD(cx - w * .38, base_y - 52, w * .76, 52), "#3B2A1E", SWC, (6, 6)) + cel(RD(cx - w * .35, base_y - 47, w * .70, 44), GOLD, SWI, (3, 3)) + text(cx, base_y - 14, "BEST COFFEE", 31, INK, "middle")   # plate text 31 -> cap 22.6 u = 7.5 px at 640 px wide (Stage 3C phone-legibility fix)
    o += trophy_cup(cx, base_y - 52, h - 52, w)
    o += cel(D([(cx - 80, base_y - 52 - 190), (cx + 80, base_y - 52 - 190), (cx + 60, base_y - 52 - 130), (cx - 60, base_y - 52 - 130)]), light(GOLD, .5), SWD, (3, 3))
    return o


def cabinet(x=380, y=402, w=672, h=528):
    o = cel(RD(x, y, w, h), WALNUT, SWC, (8, 8)) + flat(RD(x + 18, y + 18, w - 36, h - 36), "#F4E3B0", SWC, INK)        # lit interior (flat warm yellow)
    for sy in (y + 150, y + 400): o += cel(RD(x + 18, sy, w - 36, 14), "#8B6A45", SWI, (3, 3))
    o += hero_trophy(x + w / 2, y + 400)
    for i, cx in enumerate([x + 80, x + 150, x + w - 150, x + w - 80]): o += trophy_cup(cx, y + 150, 100 + (i % 2) * 20, 70, GOLD if i % 2 else "#C9CED6")
    for cx in (x + 70, x + w - 70): o += trophy_cup(cx, y + 400, 120, 80)
    for i in range(5): o += cel(RD(x + 40 + i * 120, y + 460 if False else y + 168, 56, 70, 4), ["#F2EEE4", GOLD, "#8B6A45", "#C9CED6", GOLD][i], SWI, (3, 3)) if i in (1, 3) and False else ""
    o += flat(D([(x + 40, y + 30), (x + 120, y + 30), (x + 40, y + 330)]), light("#F4E3B0", .6), 0) + flat(D([(x + w - 160, y + 30), (x + w - 100, y + 30), (x + w - 150, y + 330), (x + w - 210, y + 330)]), light("#F4E3B0", .6), 0)  # flat glass glare shapes
    o += ink(RD(x + 18, y + 18, w - 36, h - 36), SWC) + cel(RD(x + 6, y + h, w - 12, 0 + 6), shade(WALNUT, .8), SWI, (2, 2))
    return o


def magazine(x=1180, y=380, w=264, h=360):
    cover = flat(RD(0, 0, w - 36, h - 36), "#F2EEE4", 0) + flat(RD(0, 0, w - 36, 58), "#6B4A33", SWD, INK) + text((w - 36) / 2, 41, "TOWN LIFE", 31, "#F2EEE4", "middle")
    cover += cel(RD(30, 76, w - 96, 130), "#C9B88F", SWI, (4, 4)) + cel(RD(30, 76, w - 96, 28), "#7A6A4F", SWI, (3, 3)) + cel(RD(w - 140, 110, 40, 60), "#CFE0E6", SWI, (3, 3)) + text(112, 100, "COFFEE", 15, INK, "middle")
    cover += img("adult", 70, 214, 120) + img("wife", 100, 214, 108)
    cover += text((w - 36) / 2, 252, "BEST COFFEE", 34, INK, "middle") + text((w - 36) / 2, 284, "IN TOWN", 34, INK, "middle")
    return frame(x, y, w, h, fill="#F2EEE4", mat="#F4EEDF", inner="") + f'<g transform="translate({x + 18} {y + 18})">' + cover + "</g>"


def hook(x=1960, y=546):
    return cel(RD(x - 26, y - 14, 52, 120, 8), "#C9A24A", SWC, (4, 4)) + cel(D([(x - 8, y + 20), (x + 8, y + 20), (x + 8, y + 52), (x + 36, y + 70), (x + 30, y + 82), (x - 2, y + 66), (x - 8, y + 52)]), "#C9A24A", SWI, (3, 3))


def chandelier(cx=680):
    o = line(cx, CEIL, cx, 220, SWC) + cel(EL(cx, 226, 36, 16), "#C9A24A", SWI, (3, 3))
    for rx, y in [(170, 330), (110, 276)]:
        o += cel(RD(cx - rx, y - 8, rx * 2, 16, 8), "#C9A24A", SWC, (5, 5))
        for i in range(7):
            bx = cx - rx + 12 + i * (rx * 2 - 24) / 6; o += line(bx, y - 8, bx, y - 36, SWI) + cel(D([(bx - 9, y - 36), (bx + 9, y - 36), (bx, y - 62)]), "#F6E7A8", SWI, (2, 2))
    o += line(cx - 80, 276, cx - 130, 322, SWI) + line(cx + 80, 276, cx + 130, 322, SWI) + cel(D([(cx - 14, 336), (cx + 14, 336), (cx, 372)]), "#F6E7A8", SWI, (3, 3))
    return o


def w_wall():
    o = holed(RD(0, 0, WW, BASE), RD(*WIN), WALL_W) + flat(RD(0, 0, WW, CEIL), "#EFE7D3") + cel(RD(0, CEIL - 6, WW, 40), "#EFE7D3", SWC, (0, 6))      # cornice
    o += flat(RD(0, 704, WW, BASE - 704), WALNUT) + lines([(x, 704, x, BASE) for x in range(0, WW, 180)], SWD) + cel(RD(0, 692, WW, 16), "#8B6A45", SWC, (0, 5))   # dado rail 0.94 m
    o += cel(RD(60, 354, 216, 576), "#4B3322", SWC, (8, 0)) + lines([(110 + i * 38, 380, 110 + i * 38, 900) for i in range(4)], SWD) + cel(RD(236, 640, 14, 46, 4), "#C9A24A", SWI, (2, 2))     # entry door (2.4 m, declared exaggeration)
    o += magazine(y=330) + hook()
    pw, anc, xend = photowall(bg=False)
    import re   # line weight is a screen-space property: pre-scale strokes by 1/K so they print at 5/3/2 units after the K scale-down
    pw = re.sub(r'stroke-width="([\d.]+)"', lambda m: 'stroke-width="%.2f"' % (float(m.group(1)) / K), pw)
    o += f'<g transform="translate({WX0} {WY0:.2f}) scale({K:.6f})">' + pw + "</g>"
    o += frame(3700, 330, 380, 260, fill="#B98A55", mat="#F4EEDF", inner=flat(D([(3730, 560), (3830, 440), (3900, 520), (3960, 400), (4050, 560)]), "#7A6A4F", SWD, INK) + flat(EL(3980, 440, 28, 28), "#D9A93A", SWD, INK))
    o += cel(RD(0, BASE - 26, WW, 26), "#EDE6D6", SWI, (0, 4))
    return o


def w_floor():
    o = flat(RD(0, BASE, WW, PH - BASE), STONE) + flat(RD(0, BASE, WW, 8), shade(STONE, .7))
    for y in (968, 1020): o += line(0, y, WW, y, SWI)
    for i, (ya, yb) in enumerate([(BASE, 968), (968, 1020), (1020, 1080)]):
        for x in range(90 if i % 2 else 330, WW, 480): o += line(x, ya, x, yb, SWD)
    for x in range(200, WW, 700): o += flat(D([(x, BASE + 4), (x + 110, BASE + 4), (x + 10, 1070), (x - 100, 1070)]), light(STONE, .10))        # polished-stone sheen (flat)
    o += cel(RD(3700, 962, 1500, 30, 4), "#7C7A5B", SWC, (5, 5)) + lines([(3700 + i * 100, 962, 3700 + i * 100 + 30, 992) for i in range(15)], SWD)        # rug
    return o + line(0, BASE, WW, BASE, SWC)


def w_hall_furniture():
    o = cabinet() + flat(EL(716, FEET + 2, 380, 10), "#00000022")
    o += cel(RD(1150, FEET - 216, 320, 20, 4), "#8B6A45", SWC, (5, 5)) + cel(RD(1170, FEET - 196, 14, 196, 2), "#6B4A33", SWI, (3, 3)) + cel(RD(1436, FEET - 196, 14, 196, 2), "#6B4A33", SWI, (3, 3))   # console table
    o += cel(D([(1170, FEET - 216), (1230, FEET - 216), (1242, FEET - 290), (1158, FEET - 290)]), "#CFE0E6", SWC, (5, 5)) + plant_small(1200, FEET - 290, .45)
    return o


def w_living_furniture():
    o = sofa(3950, 576, CREAM, back_h=204) + cel(RD(4640, FEET - 108 - 70, 270, 178, 26), "#E3D8C3", SWC, (8, 8)) + cel(RD(4660, FEET - 108, 230, 30, 8), light(CREAM, .2), SWI, (4, 4))
    o += cel(RD(4640, FEET - 20, 270, 14, 4), "#3B2A1E", SWI, (2, 2))
    o += cel(RD(4980, FEET - 100, 120, 14, 4), "#8B6A45", SWC, (4, 4)) + cel(RD(4990, FEET - 86, 10, 86, 2), "#6B4A33", SWI, (2, 2)) + cel(RD(5084, FEET - 86, 10, 86, 2), "#6B4A33", SWI, (2, 2)) + cel(RD(5010, FEET - 134, 40, 34, 6), "#F2EEE4", SWI, (3, 3))
    o += ink(f"M5300 {FEET-6} L5300 520 Q5300 420 5200 420", SWC) + cel(D([(5160, 420), (5240, 420), (5224, 470), (5176, 470)]), "#C9A24A", SWC, (5, 5)) + cel(EL(5300, FEET - 6, 34, 8), "#C9A24A", SWI, (3, 3))   # designer arc lamp
    return o


def w_window_frame():
    x, y, w, h = WIN
    return flat(D([(x + 40, y + 20), (x + 140, y + 20), (x + 40, y + 420)]), light("#CFE0E6", .6)) + flat(D([(x + w - 220, y + 20), (x + w - 140, y + 20), (x + w - 300, y + 560), (x + w - 380, y + 560)]), light("#CFE0E6", .6)) \
        + "".join(flat(RD(x + w * i / 3 - 6, y, 12, h), "#2D2E33", SWI, INK) for i in (1, 2)) + ink(RD(x, y, w, h), SWC + 2) + cel(RD(x - 16, y - 12, w + 32, 16), "#2D2E33", SWI, (3, 3))


def build_W():
    L = []
    def add(name, body, z, speed, role, w=WW, h=PH, ox=0, oy=0, **k): L.append(dict(name=name, svg=body, w=w, h=h, ox=ox, oy=oy, z=z, speed=speed, role=role, **k))
    add("ENV-04W_L0_wall", w_wall(), 0, (0.92, 1.0), "BG", note="hall + living wall incl. entry door, magazine frame (SCN-MAG), wall hook (wall-mounted: shares wall speed), photo wall (scaled instance of ENV-04M art), painting; window opening is TRANSPARENT so BG5 shows through")
    add("ENV-04W_L1_floor", w_floor(), 1, (1.0, 1.0), "MG", note="polished dark stone + rug; furniture rests on it (speed 1.0)")
    add("ENV-04W_L2_hall_furniture", w_hall_furniture(), 2, (1.0, 1.0), "MG", note="trophy cabinet with BEST COFFEE hero trophy (389 px = 20.3% of frame width) + console table")
    add("ENV-04W_L2b_living_furniture", w_living_furniture(), 2, (1.0, 1.0), "MG", note="premium sofa, armchair, tea table, arc lamp")
    add("PRP-33_chandelier", chandelier(), 3, (0.92, 1.0), "MG", note="hangs from the ceiling: shares wall speed (contact rule)")
    add("ENV-04W_L5_window_frame", w_window_frame(), 4, (0.92, 1.0), "OV", note="mullions + flat glare over the window opening; BG5 view sits BEHIND ENV-04W_L0_wall")
    return L


def build_M():
    pw, anc, xend = photowall()
    return [dict(name="ENV-04M_macro_photo_wall", svg=pw, w=int(xend + 400), h=MACRO_BOT + 1000, ox=0, oy=-1000, plate_coords=True, z=0, speed=(1.0, 1.0), role="BG", anchors=anc, ppm=PPM_M,
                 note="macro photo wall: jar shelf, then cafe -> wedding -> family on ONE hang line (photo 1344x1008 units = 0.96 m at 1400 px/m); same source group as the scaled instance inside ENV-04W")]


def build_F():
    return [dict(name="ENV-04F_L0_wall", svg=f_wall(), w=1920, h=PH, ox=0, oy=0, z=0, speed=(0.92, 1.0), role="BG"),
            dict(name="ENV-04F_L1_floor", svg=plank_floor(1920, "#7A5A40"), w=1920, h=PH, ox=0, oy=0, z=1, speed=(1.0, 1.0), role="MG"),
            dict(name="ENV-04F_L2_furniture", svg=f_furniture(), w=1920, h=PH, ox=0, oy=0, z=2, speed=(1.0, 1.0), role="MG", note="old 3-seat sofa centred, small TV (off), plain lamp; NO first-aid/parent/explanatory object (fight-injury question stays open)")]


def build_A():
    jx, jy = 1410, FEET - 178 - 16
    return [dict(name="ENV-04A_L0_wall", svg=a_wall(), w=2880, h=PH, ox=0, oy=0, z=0, speed=(0.92, 1.0), role="BG"),
            dict(name="ENV-04A_L1_floor", svg=plank_floor(2880, "#7A5A40"), w=2880, h=PH, ox=0, oy=0, z=1, speed=(1.0, 1.0), role="MG"),
            dict(name="ENV-04A_L2_furniture", svg=a_furniture(), w=2880, h=PH, ox=0, oy=0, z=2, speed=(1.0, 1.0), role="MG", note="kitchenette, table + 2 chairs, compact sofa, desk/laptop (home-office nook)"),
            dict(name="PRP-18_jar", svg=jar(jx, jy), w=2880, h=PH, ox=0, oy=0, z=3, speed=(1.0, 1.0), role="MG", rests_on="ENV-04A_L2_furniture", note="table top y=%d" % jy),
            dict(name="PRP-13_plant_small", svg=plant_small(1500, jy, 0.6), w=2880, h=PH, ox=0, oy=0, z=3, speed=(1.0, 1.0), role="MG", rests_on="ENV-04A_L2_furniture", note="S41 match-cut anchor: pot base (1500,%d); pot centre y=%d" % (jy, jy - 15)),
            dict(name="PRP-13_plant_small_HIRES", svg=plant_small(1500, jy, 0.6), plate_coords=True, w=160, h=160, ox=1420, oy=jy - 150, z=3, speed=(1.0, 1.0), role="MG", zoom=12, rests_on="ENV-04A_L2_furniture", note="12 px/unit detail copy for the S41 end frame (Option A needs ~12 px/unit at 4K); replaces PRP-13_plant_small in that shot"),
            dict(name="PRP-18_jar_HIRES", svg=jar(jx, jy), plate_coords=True, w=100, h=120, ox=jx - 50, oy=jy - 110, z=3, speed=(1.0, 1.0), role="MG", zoom=12, rests_on="ENV-04A_L2_furniture", note="12 px/unit detail copy of the jar"),
            dict(name="PRP-mugs", svg=mug(1350, jy) + mug(1590, jy, "#C9B27C"), w=2880, h=PH, ox=0, oy=0, z=3, speed=(1.0, 1.0), role="MG", rests_on="ENV-04A_L2_furniture")]


if __name__ == "__main__":
    import json
    out = sys.argv[1]
    for sub, fn in (("ENV-04F", build_F), ("ENV-04A", build_A), ("ENV-04W", build_W), ("ENV-04M", build_M)):
        Ls = fn()
        for l in Ls: export(os.path.join(out, sub), [l], zoom=l.pop("zoom", 2) if False else l.get("zoom", 2))
        json.dump([{k: v for k, v in l.items() if k != "svg"} for l in Ls], open(os.path.join(out, sub, "manifest.json"), "w"), indent=1)
        print(sub, [l["name"] for l in Ls])
