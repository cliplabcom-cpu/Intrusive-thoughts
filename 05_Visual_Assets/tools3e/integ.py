"""Stage 3E integration previews: approved REV2 characters at each environment's real scale (BG2 from bg2_rev, BG3 from bg3_run, BG4 apartment S39, BG5 drive S43/S51), 16:9 and native 9:16, native vs ink-matched line weight.
usage: python3 -I integ.py  -> generated/stage3e/integration/ + tests/stage3e/integration.json"""
import os, sys, json, re, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import camlib as CL, chars as CH
from inkmatch import inkmatch, inkmatch_rel
ROOT = CL.ROOT; OUT = os.path.join(ROOT, "05_Visual_Assets", "generated", "stage3e", "integration"); TST = os.path.join(ROOT, "05_Visual_Assets", "tests", "stage3e"); os.makedirs(OUT, exist_ok=True)
A4 = os.path.join(ROOT, "04_Environments_and_Props", "art_stage3c", "ENV-04A"); H5 = os.path.join(ROOT, "04_Environments_and_Props", "art_stage3c", "ENV-05H")
F16, F9 = (1920, 1080), (608, 1080); res = {}
def widths(s): return dict(sorted(collections.Counter(round(float(w), 1) for w in re.findall(r'stroke-width="([\d.]+)"', s)).items()))
def sit(key, ppm, seat_m=.45, reach=(0, -0.1, .9)):
    leg = CH.body(key)["leg"]; L = leg["up"] + leg["lo"]; seat = seat_m * ppm / CH.hpx(key, ppm); d = -(L - seat) - 0.10
    return dict(dy=d, hip_dy=d, knee_pole=(0, 0, 1), footL=(0, 0, 1.5), footR=(0, 0, 1.3), lean=4, handL=CH.hd(key, reach, .8), handR=CH.hd(key, reach, .8), poleL=(0, -1, .2), poleR=(0, -1, .2))
def fig(key, theta, x, feet, ppm, pose, ex, ink): 
    s = CH.fig(key, theta, x, feet, ppm, pose, ex); return inkmatch_rel(s) if ink else s
def shot(order, cx, cy, z, dirpath, name, items=()):
    for fmt, size in (("16x9", F16), ("9x16", F9)):
        CL.frame(order, dict(x=cx[fmt] if isinstance(cx, dict) else cx, y=cy, z=z[fmt] if isinstance(z, dict) else z, c0=(cx[fmt] if isinstance(cx, dict) else cx, cy)), f"{OUT}/{name}_{fmt}.png", size, dirpath=dirpath)
# ---------------- BG4 apartment, S39 (sofa; box on lap with small plant; she sits beside). sofa plate x ~2210-2390, seat top y~790, feet y 1000
PPM4 = 240; FEET4 = 1000
def bg4(ink):
    box = CL.prop("PRP-17_box_back_interior_flaps", 2265, 835, .96) + CL.prop("PRP-13b_small_plant", 2270, 760, .72) + CL.prop("PRP-17_box_front", 2265, 843, .96)
    he = fig("A", 25, 2275, FEET4 + 12, PPM4, sit("A", PPM4, .45), "sad", ink); she = fig("WIFE", -25, 2345, FEET4 + 12, PPM4, sit("WIFE", PPM4, .45), "smile", ink)
    o = ["ENV-04A_L0_wall", "ENV-04A_L1_floor", "ENV-04A_L2_furniture", ("item", he), ("item", she), ("item", box)]
    return o, he
for ink in (0, 1):
    o, he = bg4(ink); nm = f"BG4_S39_{'inkmatch' if ink else 'native'}"
    for fmt, size, z in (("16x9", F16, 1.0), ("9x16", F9, 1.0)):
        CL.frame(o, dict(x=2300 if fmt == "9x16" else 1900, y=540, z=z, c0=(2300 if fmt == "9x16" else 1900, 540)), f"{OUT}/{nm}_{fmt}.png", size, dirpath=A4)
    res[f"{nm}_stroke_classes"] = widths(he)
# ---------------- BG5 drive, S43 (son + daughter beside the bike) and S51 (grandfather by the bike), 90 px/m, drive line y=960
PPM5 = 90; FEET5 = 960
def bg5(ink):
    son = fig("SON", -90, 1230, FEET5, PPM5, "neutral", "smile", ink); dau = fig("DAU", -90, 1330, FEET5, PPM5, "neutral", "smile", ink); gf = fig("G", 90, 1560, FEET5, PPM5, "neutral", "neutral", ink)
    o = ['ENV-05H_L0_sky', 'ENV-05H_L1_far_trees', 'ENV-05H_L2_house', 'ENV-05H_L3_hedges_lamp', 'ENV-05H_L4_drive', 'PRP-27_motorcycle_gleaming', ("item", son), ("item", dau), ("item", gf)]
    return o, son
for ink in (0, 1):
    o, son = bg5(ink); nm = f"BG5_S43_inkmatch" if ink else "BG5_S43_native"
    for fmt, size, z, cx in (("16x9", F16, 1.0, 1440), ("9x16", F9, 1.0, 1300)):
        CL.frame(o, dict(x=cx, y=540, z=z, c0=(cx, 540)), f"{OUT}/{nm}_{fmt}.png", size, dirpath=H5)
    res[f"{nm}_stroke_classes"] = widths(son)
# ---------------- scale table (px of a 1.75 m adult at each environment, and the landmark it must agree with)
res["scale"] = {"BG2": dict(ppm=330, adult_px=round(1.75 * 330), landmark="locker 2.0 m (from 3C) = 660 px"), "BG3": dict(ppm=250, adult_px=round(1.75 * 250), landmark="door 507 px = 2.03 m; hero bbox 449 px measured (ratio 0.886)"),
    "BG4": dict(ppm=240, adult_px=round(1.75 * 240), landmark="entrance door 2.4 m declared (hall), apartment door ~2.1 m"), "BG5": dict(ppm=90, adult_px=round(1.75 * 90), landmark="bike 189 px long = 2.1 m")}
json.dump(res, open(f"{TST}/integration_scale_and_weights.json", "w"), indent=1); print(json.dumps(res, indent=1))
