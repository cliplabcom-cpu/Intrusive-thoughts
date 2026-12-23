"""Stage 3E: ENV-03 office layered artwork (additive; the 3B flat master and every 3C/3D file are untouched).
Layout = the 3B layout exactly: plate 3840 px, 250 px/m, his cubicle x120, her cubicle x1500, door x3300, wall base y700, furniture line y780.
Style = ENVIRONMENT_BIBLE s2 (same helpers as Stage 3C): one ink colour, contour 5 / interior 3 / detail 2, flat fills, one hard shadow tone, no gradients.
Coworkers are the approved REV2 background extras BG-O1..O5 (rendered through the REV2 rig, unaltered).
usage: python3 -I bg3_art.py   (writes 04_Environments_and_Props/art_stage3e/ENV-03/*)"""
import os, sys, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "tools3c"))
from art import *     # noqa  (INK, cel, flat, ink, RD, EL, D, line, shade, light, export, svg ...)
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "04_Environments_and_Props", "art_stage3e", "ENV-03")
PW, YW, YS, PPM = 3840, 700, 780, 250
HIS, HER, DOORX = 120, 1500, 3300
PANEL_H, DESK_H, MON_H, MON_W = 375, 185, 92, 138
DOOR_W, DOOR_H = 225, 507
WALL, WALLS = "#DADFD3", "#C3C9BC"; WIN, WINS = "#CFE0E6", "#B7CDD6"; FLOOR = "#9FA89A"; PANELC = "#8F9BA8"; DESKC = "#B07A4A"; LEGC = "#7A5A38"
MONC = "#2F3A44"; DOORC = "#8C6B43"; PLANTC = "#3F7D4B"; POTC = "#A5503C"; CUP = "#EDE6D3"; CORK = "#C9A877"; PAPER = "#F4F1E4"; CHAIRC = "#4A5066"


# ------------------------------------------------------------------ small drawing helpers
def leaf(x, y, ang, L, W_, col=PLANTC, sw=3, vein=True):
    """tapered leaf from base (x,y) pointing at ang (deg, 0 = up). Hard shadow tone on its lower-right half."""
    a = math.radians(ang); ux, uy = math.sin(a), -math.cos(a); px, py = -uy, ux
    tip = (x + ux * L, y + uy * L)
    p1 = (x + ux * L * .45 + px * W_, y + uy * L * .45 + py * W_); p2 = (x + ux * L * .45 - px * W_, y + uy * L * .45 - py * W_)
    d = f"M{x:.1f} {y:.1f} Q{p1[0]:.1f} {p1[1]:.1f} {tip[0]:.1f} {tip[1]:.1f} Q{p2[0]:.1f} {p2[1]:.1f} {x:.1f} {y:.1f} Z"
    half = f"M{x:.1f} {y:.1f} Q{p1[0]:.1f} {p1[1]:.1f} {tip[0]:.1f} {tip[1]:.1f} L{x:.1f} {y:.1f} Z"
    o = flat(d, col) + flat(half, shade(col)) + ink(d, sw)
    if vein: o += line(x, y, x + ux * L * .8, y + uy * L * .8, max(1.5, sw * .6))
    return o


def pot(x, base, w, h, col=POTC, sw=3):
    d = D([(x - w / 2, base - h), (x + w / 2, base - h), (x + w * .38, base), (x - w * .38, base)])
    o = cel(d, col, sw, off=(max(3, w * .08), 0), shadow=True)
    rim = RD(x - w / 2 - w * .05, base - h - h * .16, w * 1.1, h * .2, 3)
    o += cel(rim, light(col, .06), sw, off=(3, 3))
    return o


def plant(x, base, s=1.0, n=7, seed=1, pot_w=56, pot_h=54, soil=True):
    """potted plant, base-centre (x,base). s scales everything incl. ink. Returns svg."""
    r = random.Random(seed); pw, ph = pot_w * s, pot_h * s; sw = max(2, 3 * s)
    o = ""
    top = base - ph
    angs = [-62, -38, -14, 12, 36, 60, -26, 24][:n]
    for i, a in enumerate(angs):
        L = (92 + 26 * (1 - abs(a) / 70) + r.uniform(-6, 8)) * s; Wd = (17 + r.uniform(-2, 3)) * s
        o += leaf(x + a * .08 * s, top - 4 * s, a + r.uniform(-4, 4), L, Wd, PLANTC if i % 2 else light(PLANTC, .1), sw)
    o += pot(x, base, pw, ph, POTC, sw)
    if soil: o += flat(EL(x, top + 2 * s, pw * .43, 5 * s), "#4A3A2E", sw * .7)
    return o


def desk_lamp(x, y, s=1.0):
    d = RD(x - 22 * s, y - 6 * s, 44 * s, 6 * s, 2)
    return cel(d, "#5A6070", 3, (3, 3)) + ink(f"M{x} {y-6*s} L{x+22*s} {y-60*s} L{x+52*s} {y-50*s}", 4 * s) + cel(D([(x + 40 * s, y - 62 * s), (x + 74 * s, y - 52 * s), (x + 62 * s, y - 36 * s), (x + 34 * s, y - 46 * s)]), "#E3C25A", 3, (3, 3))


def mug(x, base, s=1.0, col="#EDE6D3", stripe=None):
    w, h = 30 * s, 34 * s
    o = ink(f"M{x+w/2:.1f} {base-h*.7:.1f} q{16*s:.1f} {2*s:.1f} {10*s:.1f} {h*.4:.1f} q{-4*s:.1f} {h*.28:.1f} {-10*s:.1f} {h*.1:.1f}", 4 * s)
    o += cel(RD(x - w / 2, base - h, w, h, 4), col, 3, (4, 0))
    if stripe: o += flat(RD(x - w / 2, base - h * .62, w, h * .16, 0), stripe, 0) + line(x - w / 2, base - h * .62, x + w / 2, base - h * .62, 2) + line(x - w / 2, base - h * .46, x + w / 2, base - h * .46, 2)
    return o


def paper_cup(x, base, s=1.0):
    d = D([(x - 17 * s, base - 40 * s), (x + 17 * s, base - 40 * s), (x + 12 * s, base), (x - 12 * s, base)])
    return cel(d, CUP, 3, (4, 0)) + flat(D([(x - 15.5 * s, base - 32 * s), (x + 15.5 * s, base - 32 * s), (x + 14 * s, base - 24 * s), (x - 14 * s, base - 24 * s)]), "#6F8FB0", 0) + ink(d, 3)


# ------------------------------------------------------------------ L0 wall (speed 0.3)
def wall_layer():
    w = PW; o = flat(RD(0, 0, w, 740), WALL) + flat(RD(0, 0, w, 40), WALLS) + line(0, 40, w, 40, 3)
    o += flat(RD(0, 706, w, 34), WALLS) + line(0, 706, w, 706, 3) + line(0, 740, w, 740, 3)        # baseboard
    for x in range(60, w, 700):                                                                          # ceiling light panels
        o += cel(RD(x, 56, 300, 36, 2), PAPER, 3, (4, 4)) + lines([(x + 100, 56, x + 100, 92), (x + 200, 56, x + 200, 92)], 2)
    for k, x in enumerate(range(300, 3000, 900)):   # no window behind the door (x3300)                                                      # window bands (pale blue-grey, as the approved layout)
        o += flat(RD(x, 190, 460, 300), WIN) + flat(D([(x, 330), (x + 60, 330), (x + 60, 280), (x + 120, 280), (x + 120, 400), (x + 180, 400), (x + 180, 250), (x + 250, 250), (x + 250, 360), (x + 330, 360), (x + 330, 300), (x + 400, 300), (x + 400, 420), (x + 460, 420), (x + 460, 490), (x, 490)]), WINS)
        o += lines([(x + 153, 190, x + 153, 490), (x + 306, 190, x + 306, 490)], 3) + ink(RD(x, 190, 460, 300), 5)
        o += cel(RD(x - 14, 490, 488, 14, 2), PAPER, 3, (4, 4))
    # wall clock + a plain wall switch plate (no text anywhere)
    for cx in (1160, 3040):
        o += cel(EL(cx, 150, 34, 34), PAPER, 4, (5, 5)) + line(cx, 150, cx, 128, 3) + line(cx, 150, cx + 14, 158, 3) + flat(EL(cx, 150, 3, 3), INK)
    o += cel(RD(3580, 440, 22, 34, 3), PAPER, 3, (3, 3)) + line(3591, 448, 3591, 466, 2)
    return [dict(name="ENV-03_L0_wall_windows", svg=o, w=w, h=1080, ox=0, oy=0, z=0, speed=[0.3, 1.0], role="BG",
                 note="wall, window bands, ceiling lights, baseboard, two clocks. Spans the whole plate because c0 = the shot's start camera (a shot starting at x=2850 still needs wall to 3840)")]


# ------------------------------------------------------------------ L1 floor (speed 1.0)
def floor_layer():
    w = PW; o = flat(RD(0, YW + 40, w, 1080 - YW - 40), FLOOR)
    o += lines([(0, 810, w, 810), (0, 930, w, 930)], 3) + lines([(0, 1010, w, 1010)], 2)
    o += scuffs(0, 760, w, 300, shade(FLOOR, .86), 70, 11, (14, 42), 2)
    return [dict(name="ENV-03_L1_floor", svg=o, w=w, h=1080, ox=0, oy=0, z=1, speed=[1.0, 1.0], role="BG", note="grey-green carpet, tile seams, scuffs")]


# ------------------------------------------------------------------ far row (speed 0.6): back / people / partition
FAR_PPM = PPM * 0.85          # depth scale used by 3B for the far row
FAR_BASE = 735                # the people's feet line (3B)
FAR_TOP = 560                 # partition top (3B)
SLOTS = [660 + 220 * i for i in range(12)]            # plate x of the 12 far workstations (660..3080)
OCC = {"frozen": [1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1], "watch": [0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1], "down": [1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0]}
CAST_ROT = ["BG-O1", "BG-O3", "BG-O5", "BG-O2", "BG-O4"]


def far_back_layer():
    o = ""
    for i, sx in enumerate(SLOTS):
        # high-back chair behind each workstation (peeks above the partition), monitor back to the right
        ch = RD(sx - 52, FAR_TOP - 40, 104, 150, 16)
        o += cel(ch, "#454B5F", 3, (5, 5))
        mx = sx + 72
        o += cel(RD(mx, FAR_TOP - 70, 66, 52, 4), MONC, 3, (4, 4)) + flat(RD(mx + 26, FAR_TOP - 18, 14, 18), "#222B33", 0) + ink(RD(mx + 26, FAR_TOP - 18, 14, 18), 2)
    return [dict(name="ENV-03_L2a_far_back_chairs_monitors", svg=o, w=PW, h=1080, ox=0, oy=0, z=2, speed=[0.6, 1.0], role="MG",
                 note="far-row chairs + monitor backs, always present (the 'empty office' state is this layer alone)")]


def far_partition_layer():
    o = ""
    for i, sx in enumerate(SLOTS):
        o += cel(RD(sx - 105, FAR_TOP, 210, FAR_BASE - FAR_TOP), PANELC, 5, (6, 6))
        o += flat(RD(sx - 105, FAR_TOP, 210, 12), shade(PANELC, .86), 0) + line(sx - 105, FAR_TOP + 12, sx + 105, FAR_TOP + 12, 2)
        if i % 3 == 1: o += cel(RD(sx - 40, FAR_TOP + 40, 54, 40, 1), PAPER, 2, (3, 3)) + line(sx - 30, FAR_TOP + 52, sx + 4, FAR_TOP + 52, 2)   # blank pinned sheet
        if i % 4 == 2: o += mug(sx + 70, FAR_TOP, .75, "#B03A3A")                                                    # mug on the rail
    o += flat(RD(0, FAR_BASE, PW, 6), shade(FLOOR, .9), 0)
    return [dict(name="ENV-03_L2c_far_partition_front", svg=o, w=PW, h=1080, ox=0, oy=0, z=4, speed=[0.6, 1.0], role="MG",
                 note="low partitions that hide the people's legs; drawn IN FRONT of the people layers")]


def people_layers():
    """coworker states drawn with the approved REV2 extras through the REV2 rig. Returns layer dicts (svg strings)."""
    sys.path.insert(0, os.path.join(ROOT, "03_Character_Design", "REV2_VISUAL_SHEETS", "source"))
    import bgchars as bg                         # noqa
    from sheetlib import STATE, figure, lib      # noqa
    import poses as PZ                           # noqa
    E = lib(skew=0.0); P = {p["id"]: p for p in bg.OFFICE}
    STATE["flat"] = True
    out = []
    for state, occ, theta, ex, pose_for in (
            ("down", OCC["down"], 70, "neutral", lambda B, i: dict(B.get("neutral_pose", {}), lean=9)),
            ("frozen", OCC["frozen"], 0, "worried", lambda B, i: dict(B.get("neutral_pose", {}))),
            ("watch", OCC["watch"], 0, "smile", lambda B, i: (PZ.make(B, "arms_up") if False else dict(B.get("neutral_pose", {}))))):
        STATE["defs"] = []; STATE["uid"] = 200000 + 20000 * len(out)      # rig clip ids must not collide with the environment's c0..cN ids
        body = ""; n = 0
        for i, sx in enumerate(SLOTS):
            if not occ[i]: continue
            p = P[CAST_ROT[(i * 2 + 1) % 5 if state != "frozen" else (i + (i // 5)) % 5]]
            ch = bg.build_extra(p); heads = ch["body"]["heads"]; hpx = p["h"] / 100 * 1.75 * FAR_PPM / heads
            th = theta + (0 if state != "down" else (10 if i % 2 else -5)); st = state
            body += figure(ch, th, sx, FAR_BASE, hpx, pose=pose_for(ch["body"], i), ex=E[ex], gap=False); n += 1
        body = "<defs>" + "".join(STATE["defs"]) + "</defs>" + body      # the rig keeps clip paths in STATE['defs']; without them faces are not drawn
        out.append(dict(name=f"ENV-03_L2b_far_people_{state}", svg=body, w=PW, h=1080, ox=0, oy=0, z=3, speed=[0.6, 1.0], role="MG",
                        note=f"state '{state}': {n} REV2 extras (BG-O1..O5, repeated, never named) behind the partition. " + {"down": "S34-S36 heads down at their monitors", "frozen": "S37 frozen, facing the camera, wide eyes", "watch": "S38 watching, smiling"}[state]))
    return out, STATE


# ------------------------------------------------------------------ mid layer: cubicles, door (speed 1.0)
def cubicle(x0, hero):
    o = ""
    # floor shadow (hard tone, lower right)
    o += flat(D([(x0 + 10, YS), (x0 + 450, YS), (x0 + 482, YS + 22), (x0 + 36, YS + 22)]), shade(FLOOR, .84))
    # back panel + posts
    o += cel(RD(x0, YS - PANEL_H, 450, PANEL_H), PANELC, 5, (7, 7))
    o += flat(RD(x0, YS - PANEL_H, 450, 16), shade(PANELC, .82), 0) + line(x0, YS - PANEL_H + 16, x0 + 450, YS - PANEL_H + 16, 3)
    o += lines([(x0 + 150, YS - PANEL_H + 16, x0 + 150, YS), (x0 + 300, YS - PANEL_H + 16, x0 + 300, YS)], 2)       # fabric panel joints
    for px in (x0 - 9, x0 + 441): o += cel(RD(px, YS - PANEL_H - 10, 18, PANEL_H + 10), shade(PANELC, .72), 4, (4, 4))
    # pinboard (blank: no names)
    pbx = x0 + 262 if hero else x0 + 40
    o += cel(RD(pbx, 450, 150, 104, 3), CORK, 3, (5, 5))
    if hero: o += cel(RD(pbx + 14, 462, 46, 58, 1), PAPER, 2, (3, 3)) + cel(RD(pbx + 72, 470, 60, 44, 1), "#F0D9A0", 2, (3, 3)) + flat(EL(pbx + 37, 464, 3.5, 3.5), "#B03A3A", 1.5)
    else: o += cel(RD(pbx + 12, 462, 56, 50, 1), PAPER, 2, (3, 3)) + cel(RD(pbx + 84, 466, 50, 66, 1), "#E9C9CE", 2, (3, 3)) + flat(EL(pbx + 40, 466, 3.5, 3.5), "#3F7D4B", 1.5)
    # desk: top, left leg, pedestal
    dy = YS - DESK_H
    o += cel(RD(x0 + 40, dy + 24, 16, DESK_H - 24), LEGC, 3, (3, 0))
    ped = RD(x0 + 292, dy + 24, 118, DESK_H - 24)
    o += cel(ped, shade(DESKC, .86), 3, (5, 5)) + line(x0 + 292, dy + 24 + 70, x0 + 410, dy + 24 + 70, 3) + flat(RD(x0 + 337, dy + 24 + 28, 28, 6, 2), INK) + flat(RD(x0 + 337, dy + 24 + 100, 28, 6, 2), INK)
    o += cel(RD(x0 + 30, dy, 390, 24, 2), DESKC, 5, (5, 5)) + line(x0 + 30, dy + 8, x0 + 420, dy + 8, 2)
    # monitor + keyboard (+ her desk: lamp, tidy paper stack)
    mx = x0 + 90
    o += cel(RD(mx + 52, dy - 14, 34, 14, 2), "#222B33", 3, (3, 3)) + cel(RD(mx + 30, dy - 6, 78, 6, 2), "#222B33", 3, (3, 3))
    o += cel(RD(mx, dy - MON_H, MON_W, MON_H - 8, 6), MONC, 5, (6, 6))
    o += flat(RD(mx + 10, dy - MON_H + 10, MON_W - 20, MON_H - 28, 2), "#3B4560" if hero else "#4A5575") + lines([(mx + 22, dy - MON_H + 26, mx + 88, dy - MON_H + 26), (mx + 22, dy - MON_H + 40, mx + 106, dy - MON_H + 40), (mx + 22, dy - MON_H + 54, mx + 70, dy - MON_H + 54)], 3, "#8D97B3")
    o += cel(RD(mx + 6, dy - 10, 98, 10, 3), "#454B5F", 3, (3, 3))
    if hero:
        o += cel(RD(x0 + 258, dy - 26, 52, 26, 2), PAPER, 3, (3, 3)) + lines([(x0 + 266, dy - 16, x0 + 300, dy - 16)], 2)      # a closed folder
    else:
        o += desk_lamp(x0 + 345, dy, .9) + cel(RD(x0 + 232, dy - 22, 54, 22, 2), PAPER, 3, (3, 3)) + cel(RD(x0 + 236, dy - 40, 46, 18, 2), "#F0D9A0", 3, (3, 3))
    return o


def door():
    x, top = DOORX, YW - DOOR_H
    o = cel(RD(x - 12, top - 12, DOOR_W + 24, DOOR_H + 12), shade(DOORC, .8), 5, (6, 6))
    o += cel(RD(x, top, DOOR_W, DOOR_H), DOORC, 5, (8, 8))
    o += cel(RD(x + 22, top + 24, DOOR_W - 44, 150, 3), WIN, 3, (4, 4)) + line(x + DOOR_W / 2, top + 24, x + DOOR_W / 2, top + 174, 2)          # vision panel
    o += cel(RD(x + 22, top + 206, DOOR_W - 44, 128, 3), light(DOORC, .1), 3, (5, 5)) + cel(RD(x + 22, top + 352, DOOR_W - 44, 130, 3), light(DOORC, .1), 3, (5, 5))
    o += cel(RD(x + DOOR_W - 58, top + 250, 12, 72, 4), "#B9B3A0", 3, (3, 3)) + flat(EL(x + DOOR_W - 52, top + 290, 9, 9), "#E6E0D0", 3)
    o += flat(D([(x - 12, YW), (x + DOOR_W + 12, YW), (x + DOOR_W + 44, YW + 22), (x + 6, YW + 22)]), shade(FLOOR, .84))
    return o


def mid_layer():
    o = cubicle(HIS, True) + cubicle(HER, False) + door()
    return [dict(name="ENV-03_L3_cubicles_door", svg=o, w=PW, h=1080, ox=0, oy=0, z=5, speed=[1.0, 1.0], role="MG",
                 note="his cubicle x120, her cubicle x1500, door x3300 (3B layout). Desk top y595, panel 375, monitor 92, door 507. Props, plants and the chair are NOT baked in")]


# ------------------------------------------------------------------ foreground (speed 1.4)
def fg_layer():
    fx = 2320; base = 1000
    o = flat(D([(fx - 64, base), (fx + 96, base), (fx + 128, base + 26), (fx - 40, base + 26)]), shade(FLOOR, .8))
    o += plant(fx, base, 2.4, 8, 5, 56, 54)
    return [dict(name="ENV-03_FG_plant_s30_s38_only", svg=o, w=PW, h=1080, ox=0, oy=0, z=8, speed=[1.4, 1.0], role="FG",
                 note="ONLY for S30 and S38. Placed at x2320: with the S30 16:9 camera it slides in from the right edge and stops outside the 9:16 window around the walker; with the native 9:16 camera it never enters; in the S38 16:9 frame it sits left of the walk path (screen x about 430). REMOVE for S29/S31/S34-S37 (it would sit in the S31 window). The plant that stood in front of his desk in the 3B master is gone")]


# ------------------------------------------------------------------ props (separate, removable; each authored at its plate size, origin = base centre)
def prop(name, body, w, h, ox, oy, note, ppm_note=""):
    return dict(name=name, svg=body, w=w, h=h, ox=ox, oy=oy, z=6, speed=[1.0, 1.0], role="PROP", note=note)


def props():
    P = []
    # PRP-13 tiny plant + PRP paper cup (S29-S33): authored in a 140x120 box, base centre (70,118)
    o = plant(52, 118, .7, 4, 2, 40, 36) + paper_cup(108, 118, .9)
    P.append(prop("PRP-13a_tiny_plant_and_cup", o, 140, 124, 0, 0, "S29-S33: tiny potted plant (3 leaf pairs) + paper cup. Base line y118 in the asset"))
    # PRP-13b small plant (S34-S41)
    P.append(prop("PRP-13b_small_plant", plant(80, 196, 1.0, 7, 4, 56, 54), 160, 200, 0, 0, "S34-S38 (desk, then box) and S39/S41: the SAME plant, grown. Base y196"))
    # PRP-29 framed photo (her portrait is the approved WIFE bust) 46x58 at plate scale; authored 3x for the close-ups
    P.append(prop("PRP-29_framed_photo_frame_only", cel(RD(4, 4, 92, 116, 4), "#6B4A2F", 5, (6, 6)) + flat(RD(14, 14, 72, 96, 2), "#F4F1E4", 3) , 104, 126, 0, 0, "frame + mat; the portrait is composited from the REV2 WIFE bust (see bg3_props_photo.py) so she stays the approved design. Authored at 2x desk size"))
    # PRP-14 report (S34 snap-zoom). Authored 600 x 800 (A4 ratio, 0.21 x 0.28 m -> scale 0.0875 on the desk). The signature is the heaviest mark on the page.
    r = cel(RD(10, 10, 580, 780, 6), PAPER, 6, (10, 10))
    r += flat(RD(50, 50, 500, 46, 0), "#454B5F", 0) + line(50, 130, 330, 130, 5, "#8D97B3") + line(50, 130, 330, 130, 0)
    for i, yy in enumerate((170, 220, 270, 320, 370, 470)): r += flat(RD(50, yy, 500 - (i % 3) * 70, 16, 3), "#B8BCC6", 0)
    r += flat(RD(50, 420, 430, 16, 3), "#6B6F7C", 0) + f'<ellipse cx="270" cy="428" rx="250" ry="34" fill="none" stroke="#B3201F" stroke-width="10"/>'   # red-circled error line
    r += f'<text x="50" y="640" font-size="38" font-weight="800" font-family="DejaVu Sans" fill="#1B1B1F">APPROVED BY</text>' + line(50, 700, 420, 700, 6)
    r += f'<path d="M70 690 C 90 610 130 600 150 650 C 170 700 100 720 120 660 C 150 560 260 640 300 690 L 330 570 L 360 700 L 440 640" fill="none" stroke="#1B1B1F" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
    r += cel(RD(430, 600, 130, 56, 4), "#EDE6D3", 5, (5, 5)) + f'<text x="495" y="637" font-size="30" font-weight="800" text-anchor="middle" font-family="DejaVu Sans" fill="#1B1B1F">SIGNED</text>'
    P.append(prop("PRP-14_report_CU", r, 600, 800, 0, 0, "S34 report, vector, authored large for the snap-zoom (0.0875 on the desk = 52x70 px). Red circle on the error line, heavy 22-unit signature (the heaviest stroke), SIGNED tag. Red conflicts with the red-only-motorcycle rule: storyboard S34 calls for a red-circled error; APPROVAL REQUIRED"))
    # chair (profile, facing right) 0.55 m wide, seat 0.45 m = 112, back 0.95 m = 237: 150x260 box, base y258
    ch = cel(RD(66, 178, 18, 78), "#2B2F3B", 3, (3, 3)) + cel(D([(30, 252), (120, 252), (110, 262), (40, 262)]), "#2B2F3B", 3, (3, 3))
    for wx in (36, 75, 114): ch += cel(EL(wx, 264, 7, 7), "#1B1B1F", 2, (2, 2), shadow=False)
    ch += cel(RD(30, 158, 100, 22, 8), CHAIRC, 4, (5, 5))                                   # seat top y158 = 112 px above the wheel bottom (0.45 m)
    ch += cel(RD(22, 34, 24, 130, 10), CHAIRC, 4, (5, 5))                                   # back (left of the seat: he faces right)
    ch += cel(RD(86, 122, 40, 12, 5), "#2B2F3B", 3, (3, 3))                                 # arm rest
    P.append(prop("PRP-18_chair_upright_profile", ch, 160, 270, 0, 0, "swivel chair, profile facing right, seat 112 px = 0.45 m. S29-S36; crashes back in S36 (rotate about the rear wheel)"))
    # boss mug (S34, S36)
    P.append(prop("PRP-15_boss_mug", mug(24, 44, 1.15, "#EDE6D3", "#B03A3A"), 56, 50, 0, 0, "boss mug: cream with a red band, 35 px at plate scale. S34, S36"))
    # stapler (S37) 38 px at plate scale: authored 4x as a cut-in (viewBox scales)
    stp = cel(RD(4, 30, 150, 26, 6), "#454B5F", 4, (4, 4)) + cel(D([(8, 30), (150, 30), (140, 12), (22, 8)]), "#B03A3A", 4, (4, 4)) + line(30, 50, 130, 50, 3, "#8D97B3")
    P.append(prop("PRP-16_stapler_cutin_4x", stp, 160, 66, 0, 0, "stapler 0.15 m = 38 px at plate scale; this asset is the 4x CUT-IN version (S37 needs a cut-in in both formats). Scale 0.25 for the wide"))
    # box back / front (S38). Box 0.40 x 0.30 m = 100 x 75; authored 1x with 18 px flaps; interior shows contents between the two layers
    bk = cel(RD(6, 20, 130, 8, 0), "#C79A5E", 3, (3, 3)) + flat(D([(8, 26), (134, 26), (126, 6), (16, 6)]), shade("#C79A5E", .88), 3) + ink(D([(8, 26), (134, 26), (126, 6), (16, 6)]), 3)
    P.append(prop("PRP-17_box_back_interior_flaps", bk, 142, 34, 0, 0, "S38 cardboard box: back flaps + interior line. The plant and photo sit between this and the _front layer"))
    fr = cel(RD(6, 0, 130, 92, 2), "#C79A5E", 4, (6, 6)) + flat(RD(48, 0, 46, 12, 0), "#E2C48E", 0) + line(48, 0, 48, 12, 2) + line(94, 0, 94, 12, 2) + line(94, 12, 48, 12, 2) + flat(D([(4, 0), (22, -18 + 18), (4, 8)]), "none")
    P.append(prop("PRP-17_box_front", fr, 142, 96, 0, 0, "S38 box front face with a tape strip; 130x92 px at plate scale (0.52 x 0.37 m: a little larger than the 0.40 m 3A note so the plant and photo fit; flagged)"))
    return P


def build():
    os.makedirs(OUT, exist_ok=True)
    layers = wall_layer() + floor_layer() + far_back_layer()
    people, _ = people_layers()
    layers += people + far_partition_layer() + mid_layer() + fg_layer() + props()
    # props do not use the plate-wide size; export them tight
    export(OUT, layers, 2)
    man = []
    for L in layers:
        man.append({k: L[k] for k in ("name", "w", "h", "ox", "oy", "z", "speed", "role", "note", "png", "px")})
    json.dump(man, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(layers), "layers ->", OUT)


if __name__ == "__main__":
    build()
