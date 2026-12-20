"""Stage 3D BG4: macro photo wall v2 (ADDITIVE, Stage 3C plate untouched). Two plates A/B for a subtle 2-frame life: figures breathe (-5 macro units),
baby placeholder shakes (+-4 units). Toddler son = REV2 child8 cutout as a LABELLED STAND-IN (no approved toddler design exists); baby stays a placeholder (S08 scream pose not in repo).
usage: bg4_photowall_v2.py <outdir>"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools3c"))
import bg4
from bg4 import *
FR = 0
_img = bg4.img
def img_f(name, x, y, h): return _img(name, x, y - (5 if FR else 0), h)
def content(kind):
    if kind != "family":
        global_img = bg4.img; bg4.img = img_f
        try: return _orig(kind)
        finally: bg4.img = global_img
    w, h = PHW, PHH; bg4.img = img_f
    try:
        o = flat(RD(0, 0, w, h), "#D9D1B8") + flat(RD(0, h * .78, w, h * .22), "#B4A06E") + cel(RD(w * .08, 70, w * .26, 250), "#CFE0E6", SWC, (8, 8))
        o += img_f("adult", w * .34, h * .96, 740) + img_f("wife", w * .66, h * .96, 690)
        o += img_f("child8", w * .50, h * .96, 370)                                                      # STAND-IN toddler son (REV2 child8, scaled) - APPROVAL REQUIRED
        bx = w * .84 + (4 if FR else -4)                                                                 # baby daughter PLACEHOLDER (cheek-shake 2 frames)
        o += cel(EL(bx, h * .96 - 150, 78, 64), "#F4EEDF", SWC, (6, 6)) + cel(EL(bx, h * .96 - 230, 62, 64), "#E8A878", SWC, (6, 6)) + cel(EL(bx, h * .96 - 210, 20, 28), "#7A2E2E", SWD, (2, 2))
        o += flat(D([(bx - 40, h * .96 - 290), (bx - 24, h * .96 - 330), (bx - 8, h * .96 - 296)]), "#3B2A22", SWD, INK)
        return o
    finally: bg4.img = _img
_orig = bg4.photo_content
bg4.photo_content = content
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(os.path.join(out, "ENV-04M"), exist_ok=True); man = []
    for FR, tag in ((0, "A"), (1, "B")):
        pw, anc, xend = bg4.photowall()
        L = dict(name=f"ENV-04M_macro_photo_wall_v2_{tag}", svg=pw, w=int(xend + 400), h=MACRO_BOT + 1000, ox=0, oy=-1000, plate_coords=True, z=0, speed=(1.0, 1.0), role="BG", anchors=anc, ppm=PPM_M,
                 note="Stage 3D v2 photo wall, frame " + tag + ": toddler = REV2 child8 STAND-IN, baby = placeholder; B frame: figures -5 units, baby +-4 units")
        Lc = dict(L); export(os.path.join(out, "ENV-04M"), [Lc], zoom=2); man.append({k: v for k, v in Lc.items() if k != "svg"})
    json.dump(man, open(os.path.join(out, "ENV-04M", "manifest.json"), "w"), indent=1); print([m["name"] for m in man])
