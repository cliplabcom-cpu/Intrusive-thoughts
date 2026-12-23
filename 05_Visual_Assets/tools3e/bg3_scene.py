"""Stage 3E BG3 scene builder: environment layers + posed REV2 characters + props for S29-S38 previews."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import camlib as CL, chars as CH
from inkmatch import inkmatch
PPM, FEET, DESK_Y = 250, 810, 595
HIS, HER, DOORX = 120, 1500, 3300
def order(state="empty", fg=False, mid_items=(), front_items=()):
    o = ["ENV-03_L0_wall_windows", "ENV-03_L2a_far_back_chairs_monitors"]
    if state != "empty": o.append(f"ENV-03_L2b_far_people_{state}")
    o += ["ENV-03_L2c_far_partition_front", "ENV-03_L1_floor", "ENV-03_L3_cubicles_door"]
    o += [("item", s) for s in mid_items]
    if fg: o.append("ENV-03_FG_plant_s30_s38_only")
    o += [("item", s) for s in front_items]
    return o
def P(name, x, y, s=1.0, rot=0, pivot=(0, 0)): return CL.prop(name, x, y, s, rot, pivot)
def chair(x, feet=FEET, rot=0): return P("PRP-18_chair_upright_profile", x - 75, feet - 270 + 8, 1.0, rot, (75, 262))     # wheels sit on `feet`; x = seat centre
def match(svg, on): return inkmatch(svg, PPM) if on else svg
# ------------------------------------------------------------------ poses (adult A, boss BOS, wife WIFE)
def sit_pose(key, reach=(0, -0.1, 0.9)):
    leg = CH.body(key)["leg"]; L = leg["up"] + leg["lo"]; seat = 112 / CH.hpx(key, PPM)       # seat height in heads
    d = -(L - seat) - 0.10
    return dict(dy=d, hip_dy=d, knee_pole=(0, 0, 1), footL=(0, 0, 1.5), footR=(0, 0, 1.3), lean=4,
                handL=CH.hd(key, reach, .8), handR=CH.hd(key, reach, .8), poleL=(0, -1, .2), poleR=(0, -1, .2))

# ------------------------------------------------------------------ the framed photo carries the approved WIFE bust
def photo(x, y, s=0.5):
    """frame asset (104x126, authored at 2x desk size) + WIFE bust clipped to the mat. x,y = top-left on the plate."""
    from sheetlib import bust, STATE, lib
    ch = CH.CAST["WIFE"](); n0 = len(STATE["defs"])
    b = bust(ch, 0, 50, 28, 26, ex=CH._E["smile"], clipbox=(14, 14, 72, 96))
    inner = "<defs>" + "".join(STATE["defs"][n0:]) + "</defs>" + b
    return P("PRP-29_framed_photo_frame_only", x, y, s) + f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'
def A(theta, x, feet, pose, ex="neutral", ink=False): return match(CH.fig("A", theta, x, feet, PPM, pose, ex), ink)
def BOSS(theta, x, feet, pose, ex="angry", ink=False): return match(CH.fig("BOS", theta, x, feet, PPM, pose, ex), ink)
def WIFE(theta, x, feet, pose, ex="smile", ppm=PPM, ink=False): return match(CH.fig("WIFE", theta, x, feet, ppm, pose, ex), ink)
def walk_pose(key, step, arms=None):
    B = CH.body(key); w = CH.PZ.make(B, "walk")
    if step % 2: w = dict(w, footL=w["footR"], footR=w["footL"], handL=w["handR"], handR=w["handL"])
    if arms: w.update(arms)
    return w

# ------------------------------------------------------------------ shot definitions (plate coordinates)
SEAT_X = 300
def desk_props(kind):
    if kind == "tiny": return [P("PRP-13a_tiny_plant_and_cup", 445 - 52, 595 - 118)]
    return [P("PRP-13b_small_plant", 445 - 60, 595 - 147, .75), photo(165, 532, .5)]
def shot_items(name, t=0.0):
    """returns (state, fg, items, front_items) for a shot at time t (seconds in the shot)."""
    sit = sit_pose("A")
    if name == "S29":
        wp = walk_pose("WIFE", int(t * 8))
        it = desk_props("tiny") + [chair(SEAT_X), A(90, SEAT_X, FEET, sit, "shock" if t > 1.4 else "smile"), WIFE(-90, 700 - 40 * t, 790, wp, "smile", ppm=PPM * .92)]
        return "empty", False, it, []
    if name == "S30":
        u = max(0.0, min(1.0, (t - 0.7) / 1.8)); u = u * u * (3 - 2 * u); x = 420 + 920 * u
        if t < 0.7: pose = dict(sit_pose("A"), lean=-12) if t < 0.3 else dict(sit_pose("A"))
        arms = dict(handL=CH.hd("A", (0.2, -0.1, 1), .85), handR=CH.hd("A", (0.2, -0.1, 1), .85), poleL=(0, -1, 0), poleR=(0, -1, 0))
        if t < 0.7:
            it = [chair(SEAT_X)] + desk_props("tiny")[:0] + [A(90, SEAT_X, FEET, sit, "worried")]
            return "empty", True, it, []
        it = [A(90, x, FEET, walk_pose("A", int(t * 8), arms), "angry"), P("PRP-13a_tiny_plant_and_cup", x + 60 - 52, FEET - 215 - 118)]
        return "empty", True, [chair(SEAT_X)] + it, []
    if name == "S31":
        her = WIFE(-90, 1800, FEET, sit_pose("WIFE", (0, -0.1, .9)), "smile")
        hx = 1500 - 8 * t
        he = A(90, hx, FEET, dict(CH.PZ.make(CH.body("A"), "lean_in"), handL=CH.hd("A", (0.15, -0.35, 1), .6), handR=CH.hd("A", (0.15, -0.35, 1), .6), lean=10), "smile")
        chr_ = CL.prop("PRP-18_chair_upright_profile", 1800 + 75, FEET - 270 + 8, 1.0, 0, (0, 0), flip=True)
        return "empty", False, [chr_, her, he, P("PRP-13a_tiny_plant_and_cup", hx + 52 - 52, FEET - 190 - 118)], []
    if name == "S34":
        it = desk_props("small") + [P("PRP-14_report_CU", 495, 595 - 70, .0875), chair(SEAT_X), A(90, SEAT_X, FEET, sit, "worried"), BOSS(-90, 700 - max(0, 1 - t) * 160, FEET, "point", "angry")]
        return "down", False, it, []
    if name == "S35":
        it = desk_props("small") + [chair(SEAT_X), A(90, SEAT_X, FEET, sit, "strain"), BOSS(-90, 700, FEET, "point", "angry")]
        return "down", False, it, []
    if name in ("S36", "S37"):
        st = "down" if name == "S36" else "frozen"
        ex = "scream" if name == "S36" else "grin"
        he = A(90, SEAT_X + 30, DESK_Y, CH.PZ.make(CH.body("A"), "point"), ex)
        boss = BOSS(-90 if name == "S36" else 90, 700 if name == "S36" else 560, FEET, "point" if name == "S36" else "point", "shock" if name == "S36" else "deadpan")
        it = desk_props("small") + [chair(560, FEET, 0) if False else P("PRP-18_chair_upright_profile", 470 - 75 + 260, FEET - 270 + 8 + 20, 1.0, -78, (75, 262)), he, boss]
        if name == "S37": it.append(P("PRP-16_stapler_cutin_4x", 760, 600 + 40 * t, .25))
        return st, False, it, []
    if name == "S38":
        u = max(0.0, min(1.0, t / 1.3)); u = u * u * (3 - 2 * u); x = 2750 + 500 * u
        arms = dict(handL=CH.hd("A", (0.1, -0.5, 1), .8), handR=CH.hd("A", (0.1, -0.5, 1), .8), poleL=(0, -1, 0), poleR=(0, -1, 0))
        ex = "grin" if t < 0.65 else "sad"
        bx, by = x + 22, FEET - 255
        box = [P("PRP-17_box_back_interior_flaps", bx, by), P("PRP-13b_small_plant", bx + 48 - 60 * .75 + 30, by + 8 - 147 * .75 + 20, .75), P("PRP-29_framed_photo_frame_only", bx + 92, by - 34, .45), P("PRP-17_box_front", bx, by + 8)]
        return "watch", True, [A(90, x, FEET, walk_pose("A", int(t * 8), arms), ex)] + box, []
    raise KeyError(name)
