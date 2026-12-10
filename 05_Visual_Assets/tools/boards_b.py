from boards_common import *

K = 0.3229  # 620 / 1920: one 16:9 frame drawn at panel size


def gold(x, y, w, h):  # trophy: cup + stem + base, flat gold
    return (R(x, y, w, h * 0.5, "#E0B400", 8) + R(x + w * 0.4, y + h * 0.5, w * 0.2, h * 0.25, "#E0B400", 8) +
            R(x + w * 0.2, y + h * 0.75, w * 0.6, h * 0.25, "#B8860B", 8))


def window(x, y, w, h, cols=2):
    return R(x, y, w, h, "#CFE0E6") + "".join(L(x + w * i / cols, y, x + w * i / cols, y + h, 8) for i in range(1, cols))


def shell(wall, floor, plank="#00000030"):
    return R(0, 0, 1920, 760, wall) + R(0, 760, 1920, 320, floor) + R(0, 740, 1920, 26, "#8C6B43", 8)


def bay(kind, name):
    """One 1920x1080 bay. Anchors shared by every dressing: floor y=760, frame centre x=960,
    door at the far left of bay A, window at the right of bay C."""
    if name == "C" and kind == "family":
        return (shell("#E8D9B5", "#B98B5A") + window(1150, 300, 360, 260) + R(120, 520, 300, 240, "#7A6A58") +
                R(150, 440, 240, 150, "#2F3A44") + R(560, 470, 800, 110, "#8F7F6A") + R(560, 540, 800, 220, "#8F7F6A") +
                R(520, 520, 70, 240, "#7E6F5B") + R(1330, 520, 70, 240, "#7E6F5B") + L(1580, 420, 1580, 760, 12) +
                P([(1520, 420), (1640, 420), (1610, 340), (1550, 340)], "#F2D58C") + R(700, 200, 240, 160, "#D9B26F", 8))
    if name == "C" and kind == "apartment":
        return (shell("#E6DCC8", "#B9A58A") + window(1000, 250, 500, 300) + R(640, 490, 640, 100, "#6F86A0") +
                R(640, 560, 640, 200, "#6F86A0") + R(1560, 480, 200, 18, "#8C6B43", 8) + R(1380, 640, 320, 20, "#8C6B43", 8) +
                L(1400, 660, 1400, 760, 10) + L(1680, 660, 1680, 760, 10) + L(1480, 420, 1480, 760, 10) +
                P([(1430, 420), (1530, 420), (1510, 350), (1450, 350)], "#F2D58C"))
    if name == "C" and kind == "wealthy":
        return (shell("#EFE9DD", "#D8D2C6") + window(1100, 60, 700, 700, 3) + R(1380, 640, 60, 28, "#C0392B", 6) +
                C(1395, 668, 14, "#1B1B1F", 4) + C(1470, 668, 14, "#1B1B1F", 4) +  # tiny red bike seen through the glass
                R(300, 770, 1000, 200, "#B9A27A", 8) + R(380, 520, 700, 240, "#4F6D5C") + R(380, 450, 700, 110, "#4F6D5C") +
                R(1180, 500, 240, 260, "#7B5E3B") + L(960, 260, 960, 760, 12) +
                P([(900, 260), (1020, 260), (990, 180), (930, 180)], "#F2D58C") + R(260, 120, 420, 260, "#D9B26F", 8) +
                R(1560, 600, 140, 160, "#8C6B43", 8) + R(1580, 520, 100, 80, "#2F2F2F", 6))
    if name == "A" and kind == "apartment":
        return (shell("#E6DCC8", "#B9A58A") + R(150, 300, 250, 460, "#8C6B43") + C(360, 540, 14, "#E6E0D0", 6) +
                R(480, 680, 260, 80, "#7A6A58", 8) + L(820, 420, 1100, 420, 10) + R(1400, 300, 260, 220, "#CFE0E6"))
    if name == "B" and kind == "apartment":
        return (shell("#E6DCC8", "#B9A58A") + R(300, 620, 640, 60, "#B07A4A") + L(330, 680, 330, 760, 10) + L(910, 680, 910, 760, 10) +
                R(480, 540, 160, 80, "#2F3A44", 8) + R(1150, 620, 600, 140, "#B9B09A") + R(1250, 595, 140, 30, "#4A4A55", 6) +
                R(1450, 560, 70, 60, "#9E9E9E", 6) + R(1150, 300, 600, 18, "#8C6B43", 8))
    if name == "A" and kind == "wealthy":
        return (shell("#EFE9DD", "#D8D2C6") + R(120, 160, 420, 600, "#6B4A2F") + L(330, 160, 330, 760, 8) +
                C(300, 470, 12, "#E6E0D0", 6) + C(360, 470, 12, "#E6E0D0", 6) + L(960, 0, 960, 90, 8) + C(960, 140, 64, "#F2C230", 8) +
                R(1250, 620, 460, 44, "#8C6B43", 8) + L(1280, 664, 1280, 760, 10) + L(1680, 664, 1680, 760, 10))
    raise KeyError((kind, name))


def panel(x, y, kind, name, label):
    g = (f'<g transform="translate({x},{y}) scale({K})"><clipPath id="c{x}{y}"><rect width="1920" height="1080"/></clipPath>'
         f'<g clip-path="url(#c{x}{y})">' + bay(kind, name) + L(0, 760, 1920, 760, 6, "#C2185B", "20 14") + L(960, 0, 960, 1080, 6, "#C2185B", "20 14") +
         "</g></g>")
    return g + T(x, y - 10, label, 22, INK)


def bg4a():
    body = (panel(15, 165, "family", "C", "C  family home (S26-S28)") + panel(650, 165, "apartment", "C", "C  small apartment (S39, S41 dawn)") +
            panel(1285, 165, "wealthy", "C", "C  wealthy house (S46-S48)") +
            panel(15, 595, "apartment", "A", "A  apartment door bay (S40 dusk)") + panel(650, 595, "apartment", "B", "B  apartment desk + kitchen (S40)") +
            panel(1285, 595, "wealthy", "A", "A  wealthy entry hall (S43-S44, S50)") +
            T(30, 112, "ONE SKELETON, THREE LIFE STAGES. Pink dashed = shared anchors: floor line y=760 and frame centre.", 24, "#C2185B"))
    leg = [("BG", "ENV-04 skeleton: floor line, door at far left of bay A, window at the right of bay C, sofa centred in bay C. Same anchors at every stage"),
           ("MG", "Furniture grows with the life stage but keeps its position: sofa (PRP-22) 3 versions, lamp (PRP-23) 3, armchair (PRP-24) premium only"),
           ("FG", "Rug / floor-level layer is separate so a sofa swap never touches the floor art"),
           ("OV", "Palette sets: day, dusk (S40 door), dawn (S41), warm interior. Flat colour swaps, no gradients, no cyan"),
           ("FX", "Panels are 16:9 frames of the plate. Wealthy bays B1-B4 (hall, photo wall) are on the next board")]
    return board("BG4  Home  (ENV-04 skeleton + ENV-04F / ENV-04A / ENV-04W)", "Concept board. Same layout, three stages of life. Layout concept, not final art.", 1920, 595 + 349 + 20, body, leg)


HEAD = 420  # extra plate height above the frame: the S45 stop-1 tilt-up needs it


def wbay(name):
    if name in ("A", "C"):
        return bay("wealthy", name)
    wall = R(0, 0, 1920, 760, "#EFE9DD") + R(0, 760, 1920, 320, "#D8D2C6") + R(0, 740, 1920, 26, "#8C6B43", 8)
    if name == "B1":  # S44: cabinet left third, magazine centre, hook right third
        cab = R(100, 160, 640, 600, "#5B4636") + R(130, 190, 580, 540, "#E8EEF0")
        cab += "".join(L(130, y, 710, y, 8) for y in (370, 550))
        cab += gold(150, 330, 60, 100) + gold(640, 330, 60, 100) + gold(215, 205, 390, 345)  # hero BEST COFFEE trophy, 20% of frame width
        cab += gold(150, 580, 60, 100) + gold(640, 580, 60, 100) + R(240, 580, 340, 100, "#E0B400", 8) + T(410, 650, "BEST COFFEE", 46, INK, "middle")
        mag = R(800, 200, 580, 580, "#2F2F2F") + R(830, 230, 520, 520, "#F0E4C8", 6) + R(830, 520, 520, 200, "#1B1B1F", 6) + T(1090, 600, "BEST COFFEE", 58, "#FFF", "middle") + T(1090, 680, "IN TOWN", 58, "#FFF", "middle")
        hook = L(1640, 420, 1640, 470, 14) + R(1580, 470, 120, 100, "#4A4A55", 8) + T(1640, 610, "helmet", 30, INK, "middle") + R(260, 700, 0, 0, "none", 0)
        return wall + cab + mag + hook + R(1300, 700, 0, 0, "none", 0)
    if name == "B2":  # stop 1: jar shelf with brass $ plate; photo above (tilt-up)
        return (wall + R(560, 600, 800, 30, "#8C6B43", 8) + R(900, 500, 120, 100, "#D9E8F0", 8) + R(900, 480, 120, 24, "#8C6B43", 6) +
                R(1060, 540, 150, 50, "#B8860B", 6) + T(1135, 575, "$", 30, INK, "middle") + L(700, 480, 700, 600, 12) +
                P([(650, 480), (750, 480), (730, 410), (670, 410)], "#F2D58C") +
                R(290, -380, 1340, 750, "#2F2F2F") + R(330, -340, 1260, 670, "#E9DCC0", 6) + R(560, -120, 800, 340, "#C9B58A", 6) +
                T(960, -200, "SCN-PH1 couple + tiny cafe (COFFEE / OPEN, scissors)", 30, INK, "middle"))
    if name == "B3":
        return (wall + R(290, 80, 1340, 600, "#2F2F2F") + R(330, 120, 1260, 520, "#E9DCC0", 6) + C(800, 340, 70, "#C9B58A", 6) + C(1120, 340, 70, "#C9B58A", 6) +
                R(1000, 560, 260, 40, "#8C6B43", 6) + T(960, 220, "SCN-PH2 wedding (plant on the table)", 30, INK, "middle"))
    if name == "B4":
        return (wall + R(290, 80, 1340, 600, "#2F2F2F") + R(330, 120, 1260, 520, "#E9DCC0", 6) + C(640, 360, 60, "#C9B58A", 6) + C(820, 360, 60, "#C9B58A", 6) +
                C(1020, 420, 40, "#C9B58A", 6) + C(1150, 420, 34, "#C9B58A", 6) + T(960, 220, "SCN-PH3 family: toddler + baby mid-scream", 30, INK, "middle"))
    raise KeyError(name)


def wrow(x, y, names, labels):
    out = ""
    for i, (n, lab) in enumerate(zip(names, labels)):
        bx = x + i * 576
        out += (f'<g transform="translate({bx},{y}) scale(0.3)"><clipPath id="w{n}"><rect width="1920" height="{1080 + HEAD}"/></clipPath>'
                f'<g clip-path="url(#w{n})"><rect width="1920" height="{1080 + HEAD}" fill="#EFE9DD"/><g transform="translate(0,{HEAD})">{wbay(n)}</g>'
                f'<rect y="{HEAD}" width="1920" height="1080" fill="none" stroke="#C2185B" stroke-width="12" stroke-dasharray="40 24"/></g></g>')
        out += T(bx + 6, y - 10, lab, 22)
    return out


def bg4b():
    body = (T(30, 112, "ENV-04W: SIX bays (A, B1-B4, C) = 6 frame widths, plate 1.39x frame height (S45 tilt-up). Pink dashed = the 16:9 frame", 22, "#C2185B") +
            wrow(15, 160, ["A", "B1", "B2"], ["A  entry + chandelier (S43-S44, S50 door)", "B1  cabinet / magazine / hook (S44)", "B2  jar + cafe photo (S45 stop 1)"]) +
            wrow(15, 160 + 450 + 70, ["B3", "B4", "C"], ["B3  wedding photo (S45 stop 2)", "B4  family photo (S45 stop 3)", "C  living room + armchair + window (S46-S48)"]) +
            "")
    leg = [("BG", "L0 walls, floor, window glass layer over the BG5 driveway plate (bike shows through, S46 S48) · crops W1 hall, W2 wall, W3-W5 living"),
           ("MG", "Cabinet + trophies (PRP-30), magazine (SCN-MAG), shelf + jar with brass $ plate (PRP-18), three frames (PRP-29 + SCN-PH1/2/3), sofa, armchair"),
           ("FG", "Chandelier and the foreground hook layer move at a different speed from the wall: that is the parallax for the S44 track"),
           ("OV", "Helmet on hook is a removable state: present S44 end to S50 start, gone after S50. Photos are swappable layers"),
           ("FX", "Track plan: S44 starts at A and moves into B1; S45 stops on B2, B3, B4 with 0.3 s moves; S46 arrives at C")]
    return board("BG4  Wealthy house strip  (ENV-04W)", "Concept board. Environmental storytelling: success shown by objects, no narration. Layout concept, not final art.", 1920, 160 + 450 + 70 + 450, body, leg)


def bg5():
    sky = R(0, 0, 1920, 1080, "#CFE0E6", 0)
    trees = "".join(C(x, 520, 150, "#7C9A6B", 8) for x in range(60, 1960, 260))
    house = (R(200, 560, 1360, 220, "#B7AFA0") + R(280, 300, 860, 340, "#CFE0E6") + "".join(R(300 + 210 * i, 330, 170, 280, "#F2D58C", 8) for i in range(4)) +
             R(1140, 380, 380, 260, "#B07A4A") + R(240, 250, 1360, 56, "#4A4A55") + R(1380, 440, 130, 340, "#6B4A2F") + C(1420, 620, 10, "#E6E0D0", 5))
    hedge = "".join(C(x, 770, 52, "#5E7F52", 8) for x in range(220, 1560, 100))
    lamp = R(1700, 420, 14, 360, INK, 4) + C(1707, 400, 34, "#F2D58C", 8)
    drive = P([(300, 1080), (1500, 1080), (1560, 800), (360, 800)], "#CFC7B5") + L(300, 1050, 1500, 1050, 6) + L(360, 830, 1560, 830, 6)
    bike = (C(680, 950, 56, "#1B1B1F", 6) + C(960, 950, 56, "#1B1B1F", 6) + C(680, 950, 22, "#E6E0D0", 4) + C(960, 950, 22, "#E6E0D0", 4) +
            P([(740, 890), (880, 870), (920, 915), (760, 930)], "#C0392B") + R(700, 860, 100, 26, "#8C1D18", 6) + R(730, 945, 140, 18, "#9E9E9E", 5) +
            L(960, 950, 925, 850, 12) + L(925, 850, 955, 832, 10) + T(820, 1040, "PRP-27 bike (gleaming)", 22, INK, "middle"))
    pot = R(1180, 640, 130, 140, "#8E8A80") + "".join(P([(1245, 640), (1245 + 90 * c, 560 - 20 * abs(c)), (1245 + 40 * c, 470)], "#3F7D4B", 8) for c in (-2, -1, 0, 1, 2))
    house_layers = G("house", sky, G("L1-far-trees", trees), G("L2-house", house), G("L3-hedge-lamp", hedge, lamp), G("L4-drive", drive), G("L5-bike", bike), G("L6-FG-plant", pot))
    crops = (crop(1080, 400, 520, 400, "C1 plant+door (S42 start)") + crop(200, 500, 1560, 580, "C3 driveway wide (S43)") + crop(560, 760, 560, 300, "C4 bike low-medium (S51)", "#6A1B9A"))
    top = '<g transform="translate(0,100)">' + house_layers + crops + safe916(0, 0) + "</g>"
    # road strip (parallax set), drawn at 1920 x 420
    y0 = 100 + 1080 + 40
    road = (R(0, y0, 1920, 420, "#F2C98B", 0) + C(1500, y0 + 150, 70, "#F7E2A0", 6) +
            P([(0, y0 + 240), (300, y0 + 150), (620, y0 + 230), (980, y0 + 120), (1400, y0 + 240), (1920, y0 + 170), (1920, y0 + 300), (0, y0 + 300)], "#9A7F6E") +
            R(0, y0 + 290, 1920, 70, "#7C9A6B") + R(0, y0 + 350, 1920, 70, "#6B6B70") + L(0, y0 + 385, 1920, y0 + 385, 8, "#F4F1E4", "60 40") +
            "".join(R(x, y0 + 300, 12, 70, INK, 3) for x in range(80, 1920, 380)) + P([(500, y0 + 80), (520, y0 + 70), (540, y0 + 80), (520, y0 + 88)], "#1B1B1F", 4) +
            T(10, y0 + 28, "ENV-05R road set, low sun / sunset palette", 22, INK) +
            T(1900, y0 + 236, "far hills 0.1x", 18, INK, "end") + T(1900, y0 + 330, "verge 0.7x", 18, INK, "end") + T(1900, y0 + 410, "road 1.0x  ·  kerb posts 1.4x", 18, INK, "end"))
    leg = [("BG", "ENV-05H  L0 sky · L1 far trees · L2 house (glass, stone, timber; lit windows) · plus ENV-05R: sky, far hills, verge, road"),
           ("MG", "L3 hedges + lamp post · L4 paved drive with stone border · L5 PRP-27 motorcycle (separate layer so S43 / S51 can reposition it)"),
           ("FG", "L6 huge plant in stone pot beside the door: the S41 to S42 match-cut anchor. Same frame position as the small plant in S41"),
           ("OV", "Palette sets for the road: low sun (S52), sunset (S54-S56). Verge is a crop of the near layer (ENV-05V), not a new painting"),
           ("FX", "Bike red is the only saturated red in the plate: keep the house desaturated so the bike is the first read (S42). Dotted = 9:16 window")]
    return board("BG5  Exterior, driveway and road  (ENV-05H / ENV-05R / ENV-05V)", "Concept board. Layout and parallax layers, not final art.", 1920, y0 + 420, top + road, leg)
