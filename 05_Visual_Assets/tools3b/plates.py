"""Pilot plates (proxy art, flat blocks) at the scale budget. variant "A" = the 3A plan as drawn
(layer widths = plate width, defaults 0.3/0.6/1.0/1.4, 3A layout); variant "B" = Stage 3B proposal
(layer widths from the rule  w = frame + s * camera_travel + 2*margin, tightened layout)."""
from core import *

MARGIN = 40


def extent(s, cam_lo, cam_hi, c0x):
    """Layer-space x range a layer of speed s must cover for camera centres in [cam_lo, cam_hi] (start centre c0x)."""
    lo = c0x + (cam_lo - c0x) * s - W / 2 - MARGIN
    hi = c0x + (cam_hi - c0x) * s + W / 2 + MARGIN
    return lo, hi - lo


def person(x, base, h, col="#4A4A55"):
    r = h * 0.075
    return C(x, base - h + r, r, col, 8) + R(x - h * 0.17, base - h + 2 * r, h * 0.34, h * 0.62, col, 8)


def bg3(variant, cam_lo, cam_hi, c0x):
    p = PPM["BG3"]
    m = lambda v: v * p
    if variant == "A":  # 3A plate: 4800 wide, her desk 3200, door 4500 (3A board geometry, all layers 4800 wide)
        PW, his, her, door_x, door_h, door_w = 4800, 120, 3200, 4500, 440, 260
    else:
        PW, his, her, door_x, door_h, door_w = 3840, 120, 1500, 3300, round(m(NORM["door"])), round(m(NORM["door_w"]))
    panel_h, desk_h, mon_h = round(m(NORM["panel_h"])), round(m(NORM["desk_h"])), round(m(0.37))
    yw, ys = 700, 780  # wall base, MG stand line
    ly = []
    speeds = dict(wall=0.3, far=0.6, mg=1.0, fg=1.4)
    def ext(s):
        return (0, PW) if variant == "A" else extent(s, cam_lo, cam_hi, c0x)
    ox, w = ext(speeds["wall"])
    wall = R(0, 0, w, 740, "#DADFD3", 5)
    for x in range(int(60), int(w), 700): wall += R(x, 60, 300, 36, "#F4F1E4", 5)
    for x in range(300, int(w), 900): wall += R(x, 190, 460, 300, "#CFE0E6", 5)
    ly.append(Layer("L0 wall+windows", w, 740, ox, 0, (speeds["wall"], 1), "cover", wall))
    ox, w = ext(1.0)
    ly.append(Layer("L1 floor", w, 380, ox, 700, (1, 1), "cover", R(0, 0, w, 380, "#9FA89A", 5) + "".join(L(0, y, w, y, 3) for y in (110, 230))))
    ox, w = ext(speeds["far"])
    far = R(300, 560 - 0, max(w - 600, 100), 140, "#8F9BA8", 5)
    for i in range(4): far += person(700 + 200 * i - ox * 0 + 80, 735, m(1.75) * 0.85)
    ly.append(Layer("L2 far row + silhouettes", w, 760, ox, 0, (speeds["far"], 1), "object", far))
    ox, w = ext(1.0)
    mg = ""
    for cx0 in (his, her):
        x = cx0 - ox
        mg += R(x, ys - panel_h, 450, panel_h, "#8F9BA8", 5) + R(x + 30, ys - desk_h, 390, 24, "#B07A4A", 5)
        mg += R(x + 40, ys - desk_h + 24, 16, desk_h - 24, "#7A5A38", 4) + R(x + 394, ys - desk_h + 24, 16, desk_h - 24, "#7A5A38", 4)
        mg += R(x + 90, ys - desk_h - mon_h, round(m(0.55)), mon_h, "#2F3A44", 5)
    mg += R(door_x - ox, yw - door_h, door_w, door_h, "#8C6B43", 5) + C(door_x - ox + door_w - 24, yw - door_h * 0.45, 9, "#E6E0D0", 4)
    ly.append(Layer("L3 cubicles+desks+door", w, 800, ox, 0, (1, 1), "object", mg))
    # desk props: hero tiny plant (x2 real size) on his desk, rests on L3
    pl = R(his + 300 - ox, ys - desk_h - 36, 30, 36, "#B07A4A", 4) + P([(his + 315 - ox, ys - desk_h - 36), (his + 285 - ox, ys - desk_h - 70), (his + 345 - ox, ys - desk_h - 70)], "#3F7D4B", 4)
    ly.append(Layer("L4 desk props (tiny plant)", w, 800, ox, 0, (1, 1), "object", pl, rests_on="L3 cubicles+desks+door"))
    sh = "".join(R(cx0 - ox, ys - 4, 450, 22, "#00000028", 0) for cx0 in (his, her))
    ly.append(Layer("L5 floor shadows", w, 800, ox, 0, (1, 1), "object", sh, rests_on="L1 floor"))
    ox, w = ext(speeds["fg"])
    fg = "".join(R(x, 540, 70, 240, "#6B4A2F", 5) + P([(x + 35, 540), (x - 60, 380), (x + 130, 380)], "#3F7D4B", 5) for x in range(400, int(w) - 100, 1800))
    ly.append(Layer("L6 foreground plant", w, 800, ox, 0, (speeds["fg"], 1), "object", fg))
    meta = dict(PW=PW, his=his, her=her, door_x=door_x, ppm=p, ys=ys)
    return ly, meta


def walker(name, x_of_t, base_y, ppm, flip=False):
    img = figure("adult", ppm, flip)
    L_ = Layer(name, img.width, img.height, 0, base_y - img.height, (1, 1), "object", image=img)
    L_.mover = lambda t: (x_of_t(t) - img.width / 2, 0)
    return L_


# ---------------------------------------------------------------- BG4 wealthy: room-scale hall (S44) -----------
def bg4_hall(variant, cam_lo, cam_hi, c0x):
    """Bays A,B1 (+C). variant A = 3A: hook on the FOREGROUND layer (1.3), chandelier FG 1.3, wall 0.9.
    variant B = hook is wall-mounted so it rides the wall layer (0.9); only the chandelier is FG."""
    p = PPM["BG4"]
    PW = 5760
    ext = (lambda s: (0, PW)) if variant == "A" else (lambda s: extent(s, cam_lo, cam_hi, c0x))
    ly = []
    ox, w = ext(0.9)
    wall = R(0, 0, w, 760, "#EFE9DD", 5)
    # magazine cover (framed enlargement) and hook, wall-mounted in B1 = x 1920..3840
    mag = R(1920 + 800 - ox, 200, 580, 580, "#2F2F2F", 5) + R(1920 + 830 - ox, 230, 520, 520, "#F0E4C8", 4) + R(1920 + 830 - ox, 520, 520, 200, INK, 4)
    hook = L(1920 + 1640 - ox, 420, 1920 + 1640 - ox, 470, 12) + R(1920 + 1580 - ox, 470, 120, 40, "#4A4A55", 5)
    ly.append(Layer("L0 back wall", w, 760, ox, 0, (0.9, 1), "cover", wall))
    ly.append(Layer("L1 magazine (wall-mounted)", w, 800, ox, 0, (0.9, 1), "object", mag, rests_on="L0 back wall"))
    if variant == "A":
        ox2, w2 = 0, PW
        ly.append(Layer("L4 hook (3A: foreground layer)", w2, 800, ox2, 0, (1.3, 1), "object", hook, rests_on="L0 back wall"))
    else:
        ly.append(Layer("L1b hook (wall-mounted)", w, 800, ox, 0, (0.9, 1), "object", hook, rests_on="L0 back wall"))
    ox, w = ext(1.0)
    ly.append(Layer("L2 floor", w, 320, ox, 760, (1, 1), "cover", R(0, 0, w, 320, "#D8D2C6", 5)))
    cab = R(1920 + 100 - ox, 160, 640, 600, "#5B4636", 5) + R(1920 + 130 - ox, 190, 580, 540, "#E8EEF0", 4)
    ly.append(Layer("L3 trophy cabinet", w, 800, ox, 0, (1.0, 1), "object", cab))
    ox, w = ext(1.3)
    chand = L(960 - ox, 0, 960 - ox, 90, 6) + C(960 - ox, 140, 64, "#F2C230", 6)
    ly.append(Layer("L5 chandelier (FG)", w, 300, ox, 0, (1.3, 1), "object", chand))
    return ly, dict(PW=PW, ppm=p)


# ---------------------------------------------------------------- BG4 macro wall (S45) ----------------------------
def bg4_macro(variant, cam_lo, cam_hi, c0x):
    """S45 photo wall. variant A = 3A: same room-scale strip (ppm 240): photos 1340 px wide = 5.6 m.
    variant B = macro plate (ppm 1400): the same 1340 px photo is 0.96 m. Bays are 1920 px; HEAD = 420 for the tilt-up."""
    p = PPM["BG4"] if variant == "A" else PPM["BG4M"]
    PW = 5760
    ext = (lambda s: (0, PW)) if variant == "A" else (lambda s: extent(s, cam_lo, cam_hi, c0x))
    ly = []
    ox, w = ext(0.9)
    wall = R(0, 0, w, 1500, "#EFE9DD", 5)
    fr = ""
    for k in range(3):  # same hang line for all three photos (v2); 3A hung B3/B4 420 px lower than B2
        bx = 960 + 1920 * k - 670 - ox
        fr += R(bx, 40, 1340, 750, "#2F2F2F", 5) + R(bx + 40, 80, 1260, 670, "#E9DCC0", 4)
    ly.append(Layer("L0 wall", w, 1500, ox, -420, (0.9, 0.9), "cover", wall))
    ly.append(Layer("L1 photo frames (wall-mounted)", w, 1500, ox, -420, (0.9, 0.9), "object", fr.replace('y="40"', 'y="40"'), rests_on="L0 wall"))
    ox, w = ext(1.0)
    shelf = R(560 - ox, 600 + 420 - 420 + 0, 800, 30, "#8C6B43", 5) + R(900 - ox, 500, 120, 100, "#D9E8F0", 5) + R(1060 - ox, 540, 150, 50, "#B8860B", 5)
    ly.append(Layer("L2 console + jar", w, 700, ox, 0, (1.0, 1.0), "object", shelf))
    return ly, dict(PW=PW, ppm=p, photo_w_m=1340 / p)


# ---------------------------------------------------------------- BG5 house front (S42 pull-back) ---------------
def bg5_house(variant):
    """ppm 90. 1920x1080 plate + 60 px overscan. variant A = 3A (FG plant gain 1.6, sky gain 0.3, bike gain 1.0).
    variant B = objects that stand on the drive share the drive's gain; only the sky is a free layer."""
    OS = 60
    ox = oy = -OS
    w, h = W + 2 * OS, H + 2 * OS
    t = lambda x, y: (x + OS, y + OS)
    sky = R(0, 0, w, h, "#CFE0E6", 0)
    trees = "".join(C(x + OS, 520 + OS, 150, "#7C9A6B", 6) for x in range(60, 1960, 260))
    house = (R(200 + OS, 560 + OS, 1360, 220, "#B7AFA0", 5) + R(280 + OS, 300 + OS, 860, 340, "#CFE0E6", 5) +
             "".join(R(300 + 210 * i + OS, 330 + OS, 170, 280, "#F2D58C", 5) for i in range(4)) + R(240 + OS, 250 + OS, 1360, 56, "#4A4A55", 5) +
             R(1140 + OS, 380 + OS, 200, 260, "#B07A4A", 5) + R(1400 + OS, 564 + OS, 108, 216, "#6B4A2F", 5) + C(1490 + OS, 680 + OS, 6, "#E6E0D0", 3))
    hedge = "".join(C(x + OS, 770 + OS, 40, "#5E7F52", 5) for x in range(220, 1360, 80)) + R(1700 + OS, 420 + OS, 12, 360, INK, 3) + C(1706 + OS, 400 + OS, 30, "#F2D58C", 5)
    drive = P([(OS + 0, OS + 1080), (OS + 1920, OS + 1080), (OS + 1920, OS + 780), (OS + 0, OS + 780)], "#CFC7B5", 5) + L(OS, OS + 1040, OS + 1920, OS + 1040, 4)
    r = round(0.33 * PPM["BG5H"])
    bike = (C(700 + OS, 960 + OS - r, r, INK, 5) + C(889 + OS, 960 + OS - r, r, INK, 5) + R(730 + OS, 960 + OS - 2 * r - 38, 130, 38, "#C0392B", 5))
    pot = R(1290 + OS, 726 + OS, 54, 54, "#8E8A80", 5) + "".join(P([(1317 + OS, 726 + OS), (1317 + OS + 40 * c, 560 + OS - 14 * abs(c)), (1317 + OS + 12 * c, 480 + OS)], "#3F7D4B", 5) for c in (-2, -1, 0, 1, 2))
    g_plant = 1.6 if variant == "A" else 1.0
    return [Layer("L0 sky", w, h, ox, oy, (1, 1), "cover", sky, gain=0.3),
            Layer("L1 far trees", w, h, ox, oy, (1, 1), "object", trees, gain=0.8),
            Layer("L2 house", w, h, ox, oy, (1, 1), "object", house, gain=1.0),
            Layer("L3 hedge+lamp", w, h, ox, oy, (1, 1), "object", hedge, gain=1.0),
            Layer("L4 drive", w, h, ox, oy, (1, 1), "cover", drive, gain=1.0),
            Layer("L5 motorcycle", w, h, ox, oy, (1, 1), "object", bike, rests_on="L4 drive", gain=1.0),
            Layer("L6 plant in pot (FG)", w, h, ox, oy, (1, 1), "object", pot, rests_on="L4 drive", gain=g_plant)]


# ---------------------------------------------------------------- BG5 road set (S52 / S55) ------------------------
def bg5_road(variant, cam_lo, cam_hi, c0x, roll_safe=False):
    """ppm 180. Layers: sky (fixed), hills 0.1, verge 0.7, road 1.0, near kerb strip 1.4 with posts.
    variant A: 3A as drawn: kerb posts at 1.4 standing on the ROAD layer (1.0). variant B: posts stand on a near-kerb
    strip that moves at the same 1.4. roll_safe=True extends sky upward and ground downward by 1200 px for camera roll."""
    ext = lambda s: extent(s, cam_lo, cam_hi, c0x)
    up = 1200 if roll_safe else 0
    ly = []
    ox, w = ext(0.0)
    if roll_safe: ox, w = ox - 400, w + 800  # rotated window needs a disc of radius ~1101 px, not a 1920 rectangle
    ly.append(Layer("L0 sky", w, 700 + up, ox, -up, (0, 1), "cover", R(0, 0, w, 700 + up, "#F2C98B", 0)))
    ox, w = ext(0.1)
    hills = P([(0, 300), (300, 210), (620, 290), (980, 180), (1400, 300), (w, 230), (w, 420), (0, 420)], "#9A7F6E", 5)
    ly.append(Layer("L1 far hills", w, 420, ox, 280, (0.1, 1), "object", hills))
    ox, w = ext(0.7)
    ly.append(Layer("L2 verge", w, 440 + up, ox, 640, (0.7, 1), "cover", R(0, 0, w, 440 + up, "#7C9A6B", 0) + R(0, 40, w, 6, INK, 0)))
    ox, w = ext(1.0)
    ly.append(Layer("L3 road", w, 280 + up, ox, 800, (1, 1), "cover", R(0, 0, w, 280 + up, "#6B6B70", 0) + L(0, 150, w, 150, 6, "#F4F1E4", "60 40")))
    sp = 1.4
    ox, w = ext(sp)
    if variant == "A":
        posts = "".join(R(x, 0, 12, 90, INK, 3) for x in range(60, int(w), 380))
        ly.append(Layer("L4 kerb posts", w, 120, ox, 905, (sp, 1), "object", posts, rests_on="L3 road"))
    else:
        ly.append(Layer("L4a near kerb strip", w, 100 + up, ox, 980, (sp, 1), "cover", R(0, 0, w, 100 + up, "#5E5E64", 0)))
        posts = "".join(R(x, 0, 12, 90, INK, 3) for x in range(60, int(w), 380))
        ly.append(Layer("L4b kerb posts", w, 120, ox, 900, (sp, 1), "object", posts, rests_on="L4a near kerb strip"))
    return ly
