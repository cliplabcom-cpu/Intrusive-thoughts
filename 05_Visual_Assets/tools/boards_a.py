from boards_common import *


def bg1():
    f = lambda *a: a
    wall = G("BG-wall", R(0, 0, 1920, 700, "#EBDDB8"), P([(0, 0), (330, 0), (330, 700), (0, 700)], "#D9C79B"),
             L(330, 0, 330, 700, 8),
             R(620, 120, 760, 320, "#46604F"), R(620, 440, 760, 26, "#8C6B43"),
             C(1560, 170, 62, "#FFFFFF"), L(1560, 170, 1560, 130, 6), L(1560, 170, 1590, 185, 6),
             R(1480, 300, 330, 260, "#CFE0E6"), L(1645, 300, 1645, 560, 6), L(1480, 430, 1810, 430, 6),
             R(0, 680, 1920, 26, "#8C6B43"))
    floor = G("BG-floor", R(0, 706, 1920, 374, "#C9A06A"), *[L(0, 706 + 62 * i, 1920, 706 + 62 * i, 3) for i in range(1, 6)])
    desks = ""
    for x in (330, 650, 970, 1290):  # back row smaller, front row larger = cheap depth, still flat 2D
        desks += R(x, 770, 180, 70, "#B07A4A") + L(x + 20, 840, x + 20, 900, 6) + L(x + 160, 840, x + 160, 900, 6)
    for x in (230, 600, 970, 1340):
        desks += R(x, 860, 230, 90, "#B07A4A") + L(x + 24, 950, x + 24, 1030, 6) + L(x + 206, 950, x + 206, 1030, 6)
    mg = G("MG-desks", R(1000, 610, 360, 120, "#A8703F"), L(1030, 730, 1030, 790), L(1330, 730, 1330, 790),
           R(1130, 550, 100, 60, "#F3D6D6"), *[L(1145 + 20 * i, 550, 1145 + 20 * i, 520, 5) for i in range(5)],
           T(1180, 590, "cake PRP-01", 18, INK, "middle"), desks)
    fg = G("FG-edge", R(-10, 985, 740, 120, "#8C5A2B"))
    bunting = "".join(P([(i * 120, 130), (i * 120 + 100, 130), (i * 120 + 50, 210)],
                         ["#D94B4B", "#F2C230", "#6A4C93"][i % 3], 4) for i in range(16))
    party = G("OV-party", L(0, 130, 1920, 130, 5), bunting, C(90, 330, 46, "#D94B4B"), C(170, 400, 42, "#F2C230"),
              C(1830, 330, 46, "#6A4C93"), C(1750, 400, 42, "#D94B4B"))
    crops = (crop(900, 480, 700, 420, "C2 cake profile") + crop(660, 620, 560, 340, "C3 MCU") +
             crop(0, 800, 760, 280, "C4 desk-edge MCU") + crop(0, 250, 640, 830, "C5 corner (left)"))
    tags = tag(640, 20, "BG", "back wall / board") + tag(1380, 640, "MG", "teacher desk") + tag(20, 940, "FG", "desk edge")
    body = ('<g transform="translate(0,100)">' + wall + floor + mg + fg + party + crops + tags + safe916(0, 0) +
            T(700, 1010, "! corner is outside the centre 9:16 window: needs its own vertical crop (S09-S13)", 24, "#B5382E") + "</g>")
    leg = [("BG", "ENV-01  L0 wall, chalkboard, clock, window · L1 floor + baseboard · corner sits at screen-LEFT (S09 to S10 match frame)"),
           ("MG", "PRP-06 student desks (one size, both ages) + PRP-07 teacher desk; ENV-01X swaps exam sheets X1 / empty desks X2"),
           ("FG", "L3 foreground desk edge for the S07 MCU. Depth cue only, never covers a face"),
           ("OV", "ENV-01P party overlay (bunting, balloons): removable, S01 S03 S04 only"),
           ("FX", "Pink = crops C1 (full) C2-C5 · dotted black = 9:16 window · layout concept, palette provisional")]
    return board("BG1  Classroom  (ENV-01)", "Concept board, 16:9 master plate. Layout and layers, not final art.", 1920, 1180, body, leg)


def bg2():
    lock = ""
    for i in range(16):
        x = i * 120
        lock += R(x, 170, 120, 450, "#6F86A0" if i % 2 else "#647C96") + "".join(L(x + 30, 210 + 22 * k, x + 90, 210 + 22 * k, 4) for k in range(4)) + C(x + 95, 400, 8, "#E6E0D0", 4)
    wallg = G("BG-wall-lockers", R(0, 0, 1920, 120, "#D5D0C4"), R(0, 120, 1920, 50, "#C9C2AE"), lock, R(0, 620, 1920, 30, "#8E8776"))
    crowd = ""
    for x in (90, 210, 330, 450, 1330, 1470, 1610, 1750):
        crowd += C(x, 470, 34, "#4A4A55", 4) + R(x - 44, 505, 88, 150, "#4A4A55", 4)
    crowdg = G("BG-crowd-silhouettes", crowd)
    floor = G("BG-floor", R(0, 650, 1920, 430, "#B8A688"), *[L(0, 650 + 70 * i, 1920, 650 + 70 * i, 3) for i in range(1, 6)])
    bench = G("MG-bench-removable", R(60, 560, 330, 40, "#8C6B43"), L(90, 600, 90, 660), L(360, 600, 360, 660))
    dent = G("OV-dent", R(480, 170, 120, 450, "#5A6F88"), P([(500, 360), (580, 340), (560, 420), (505, 430)], "#3F4F63", 5),
             T(540, 150, "dent zone", 20, "#8A6D00", "middle"))
    stage = G("FX-staging", C(700, 900, 70, "none", 5).replace('stroke="#1B1B1F"', 'stroke="#2E7D4F" stroke-dasharray="14 10"'),
              C(1150, 900, 70, "none", 5).replace('stroke="#1B1B1F"', 'stroke="#B5382E" stroke-dasharray="14 10"'),
              T(700, 912, "TEEN", 26, "#2E7D4F", "middle"), T(1150, 912, "BULLY", 26, "#B5382E", "middle"),
              L(790, 900, 1060, 900, 4, "#444", "10 10"), T(925, 880, "line never crossed", 20, "#444", "middle"))
    fg = G("FG-floor-edge", R(-10, 1000, 1940, 100, "#9E8D70"))
    crops = (crop(430, 330, 1060, 750, "C2 medium two-shot") + crop(1000, 380, 520, 520, "C3 bully MCU") +
             crop(520, 560, 420, 300, "C4 forehead ECU") + crop(0, 400, 520, 440, "C5 bench"))
    tags = tag(30, 130, "BG", "locker wall") + tag(40, 500, "MG", "bench (S15 only)") + tag(480, 110, "OV", "ENV-02D") + tag(30, 1010, "FG", "floor edge")
    body = ('<g transform="translate(0,100)">' + wallg + crowdg + floor + bench + dent + stage + fg + crops + tags + safe916(0, 0) + "</g>")
    leg = [("BG", "ENV-02  L0 ceiling + locker wall · L1 crowd silhouettes, own layer, OFF in S15 (laugh / freeze / swivel / ohhh) · L2 floor"),
           ("MG", "Bench = removable far-left layer so it never clutters the fight staging (S15 only)"),
           ("FG", "Floor-edge strip. S16-S25 are crops of THIS ONE PLATE: C1 wide, C2 medium, C3 MCU, C4 ECU"),
           ("OV", "ENV-02D dented locker at the teen's back (S21 haymaker hits it). Clean until 0.6 s of S21, dented S21-S25"),
           ("FX", "Green = teen left, red = bully right (guide 5.5 rule 8). Pink = crops · dotted = 9:16 window")]
    return board("BG2  School corridor  (ENV-02)", "Concept board, 16:9 master plate. One side-on plate serves S15-S25.", 1920, 1180, body, leg)


def bg3():
    s = 0.4
    r = lambda x, y, w, h, c: R(x, y, w, h, c, 14)
    el = [r(0, 0, 4800, 700, "#DADFD3"), r(0, 700, 4800, 380, "#9FA89A")]
    for x in range(200, 4800, 700):
        el.append(r(x, 60, 360, 40, "#F4F1E4"))  # ceiling lights
    for x in (700, 2100, 3500):
        el.append(r(x, 180, 460, 300, "#CFE0E6"))  # window bands
    # cubicle panels and desks
    for x, nm in ((120, "his"), (2000, "mid"), (3200, "her")):
        el.append(r(x, 420, 640, 300, "#8F9BA8"))
        el.append(r(x + 40, 640, 780, 70, "#B07A4A"))
        el.append(r(x + 120, 520, 220, 130, "#2F3A44"))  # monitor
    el.append(r(1400, 520, 600, 190, "#8F9BA8"))  # far cubicle row
    for x in (1500, 1800, 2500, 2800):  # coworker silhouettes (3 reusable variants)
        el.append(f'<circle cx="{x}" cy="470" r="46" fill="#4A4A55" stroke="{INK}" stroke-width="14"/>' + r(x - 60, 520, 120, 190, "#4A4A55"))
    el.append(r(4500, 260, 260, 440, "#8C6B43"))  # door
    el.append(C(4720, 500, 14, "#E6E0D0", 10))
    strip = '<g transform="translate(0,120) scale(%s)">' % s + "".join(el) + "</g>"
    ann = ""
    ann += crop(int(320 * s), int((120 + 260 * s)), int(1280 * s), int(720 * s), "C1 his desk (medium)")
    ann += crop(0, 120, int(1920 * s), int(1080 * s), "C4 wide (S37)", "#1565C0")
    ann += crop(int(3300 * s), int(120 + 200 * s), int(1280 * s), int(720 * s), "C3 her desk")
    ann += crop(int(3500 * s), int(120 + 330 * s), int(1280 * s), int(720 * s), "C5 exit (S38 end)", "#6A1B9A")
    ann += L(int(500 * s), 120 + 560 * s, int(3300 * s), 120 + 560 * s, 6, "#C2185B", "10 8") + T(int(900 * s), 120 + 530 * s, "C2 floor-strip pan, S30 (left to right)", 22, "#C2185B")
    ann += T(8, 120 + 432 + 34, "x = 0                                                      plate is 2.5 x frame width (4800 x 1080 master)                                                      x = 4800", 18, "#444", weight="500")
    ann += tag(1000, 130, "BG", "back wall + windows") + tag(60, 330, "MG", "his cubicle") + tag(1330, 330, "MG", "coworker silhouettes x3") + tag(700, 330, "MG", "her cubicle")
    leg = [("BG", "ENV-03  L0 wall, windows, ceiling lights · L1 carpet floor. ONE long plate; S30 and S38 are pans across it"),
           ("MG", "Cubicle panels + desks (his at left, hers at right, door at far right) · coworker silhouettes x3 are a removable layer"),
           ("FG", "Plant (PRP-13 tiny then small), her photo frame (PRP-29) and the report (PRP-14) are props placed on the desk layer"),
           ("OV", "S29 starts on a bare desk with the tiny plant + paper cup; from S34 her framed photo stands beside the small plant"),
           ("FX", "Pink = crops · blue = wide · purple = exit. 9:16 window not drawn: the S30 / S38 pans carry it as a moving window")]
    body = strip + ann
    return board("BG3  Office  (ENV-03)", "Concept board: whole 2.5x master strip at 40% scale, with crop windows.", 1920, 120 + 432 + 50, body, leg)
