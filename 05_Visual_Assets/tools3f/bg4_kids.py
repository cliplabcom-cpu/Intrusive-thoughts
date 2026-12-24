"""Stage 4A BG4: PROPOSED toddler (TOD) and baby (BAB) designs from BG4_CHARACTER_REQUIREMENTS_STAGE3E.md, built on the REV2 rig
(approved source untouched), the BAB-E01 scream, and new S45 family-photo frames. usage: python3 -I bg4_kids.py"""
import os, sys, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
sys.path.insert(0, os.path.join(HERE, "..", "tools3c"))
import chars as CH, itchars as IC, bg4
from itchars import *
from PIL import Image, ImageDraw, ImageFont
OUT = os.path.join(ROOT, "05_Visual_Assets", "generated", "stage4a", "BG4"); ART = os.path.join(ROOT, "04_Environments_and_Props", "art_stage4a", "ENV-04M")
os.makedirs(OUT, exist_ok=True); os.makedirs(ART, exist_ok=True)
ORANGE = ("#FF7A1A", "#D95A00"); CREAMY = ("#F4EEDF", "#DDD2BA")
def curl(h, ex):                                   # toddler: one small curl, viewer's left of centre
    col = C["HAIRDK"]
    s = hair_shell(h, col, 0.015, mk_hl(0.20, 0.32, 0.42, 0.46, 0.55), extra_top=0.02)
    return s + tuft(h, col, (-0.14, 0.02, 0.02), [(0, 0, 0), (-0.01, -0.06, 0), (-0.06, -0.085, 0), (-0.09, -0.05, 0), (-0.06, -0.03, 0)], 0, 0, wprof=[0.07, 0.07, 0.055, 0.035, 0.012])
def wisp(h, ex):                                   # baby: single thin wisp, same side; blown back when screaming
    col = C["HAIRDK"]
    pts = [(0, 0, 0), (0.01, -0.07, -0.06), (0.03, -0.09, -0.16), (0.05, -0.08, -0.25)] if ex.get("blown") else [(0, 0, 0), (-0.005, -0.06, 0), (-0.035, -0.095, 0), (-0.07, -0.085, 0)]
    return tuft(h, col, (-0.12, 0.02, 0.02), pts, 0, 0, wprof=[0.05, 0.04, 0.028, 0.008][:len(pts)])
def bib(s):                                        # dungaree bib and straps over the cream top
    if not front_vis(s, 0.25): return ""
    h = s.B["heads"]
    return (poly3(s, [(-.36, h - 1.55, .33), (.36, h - 1.55, .33), (.42, h * .31, .34), (-.42, h * .31, .34)], ORANGE, smooth=True, k=.3)
            + line3(s, [(-.3, h - 1.55, .34), (-.38, h - 1.18, .26)], 2.4, ORANGE[1]) + line3(s, [(.3, h - 1.55, .34), (.38, h - 1.18, .26)], 2.4, ORANGE[1]))
def build(heads, hair, torso, leg, shoe_col, extra=None, baby=False):
    base = IC.build_child()
    B = body_std(heads, .5 if baby else .55, C["SKIN2"], torso, torso, leg, dict(len=.5, w=.32, h=.24, col=shoe_col, sole=shoe_col[0] if isinstance(shoe_col, tuple) else shoe_col))
    hy = heads * (.24 if baby else .3); B["hip_y"] = hy
    B["torso"] = torso_rows(heads, .56 if baby else .58, .62, .6, d=.36, hem_y=hy)
    B["arm"].update(up=heads * .14, lo=heads * .125, r0=.19, r1=.17, r2=.14, rest_out=.06)
    B["hand"] = dict(size=.2); B["sh_drop"] = .08
    B["leg"].update(r0=.26, r1=.23, r2=.2, hipx=.26, up=(hy - .22) * .52, lo=(hy - .22) * .52)
    B["neck"] = dict(r=.22, len=.02)
    if extra: B["torso_extra"] = extra
    head = dict(base["head"]); head.update(hair_fn=hair)
    head["brow"] = dict(head["brow"], th=.035, rest_dy=0)                     # not the protagonist's thick mobile brows
    head["eye"] = dict(head["eye"], w=.095 if baby else .092, h=.108 if baby else .1, pupil=.075)
    head["mouth"] = dict(head["mouth"], w=18 if baby else 22)
    return lambda: dict(body=dict(B), head=head, code="BAB" if baby else "TOD")
CH.CAST["TOD"] = build(3.0, curl, C["CREAM"], ORANGE, C["INKC"], extra=bib)
CH.CAST["BAB"] = build(2.5, wisp, CREAMY, CREAMY, ORANGE, baby=True)
CH.UNITS.update(TOD=51, BAB=37.5)
HAPPY = dict(CH._E["grin"], mouth=dict(curve=.02, skew=0, open=.06, w=20))
SCREAM = dict(CH._E["scream"], eye=.02, closed_curve=-.5, mouth=dict(curve=-.01, skew=0, open=.2, w=26), blown=True)
def fig(key, theta, x, feet, ppm, pose=None, ex=None, shake=0.0):
    return CH.fig(key, theta, x + shake, feet, ppm, pose, ex or CH._E["smile"])
def wave(key, k=0): return dict(handR=CH.hd(key, (.7, .7 + .2 * k, .3), .95), handL=CH.hd(key, (.4, -.9, .2), .85), poleR=(1, 0, -.4))
def scream_pose(k=0): return dict(handL=CH.hd("BAB", (.8, .2 + .15 * k, .5), .85), handR=CH.hd("BAB", (.8, .2 + .15 * k, .5), .85), poleL=(-1, -.5, 0), poleR=(1, -.5, 0))
# ---- S45 family photo: frames A/B replace the two labelled stand-ins; parents and set are unchanged from 3D
FR = [0]
_orig = bg4.photo_content
def content(kind):
    if kind != "family": return _orig(kind)
    w, h = bg4.PHW, bg4.PHH; k = FR[0]; img = bg4.img
    ppm = 740 / 1.75                                                  # adult cutout is 740 units = 1.75 m
    o = bg4.flat(bg4.RD(0, 0, w, h), "#D9D1B8") + bg4.flat(bg4.RD(0, h * .78, w, h * .22), "#B4A06E") + bg4.cel(bg4.RD(w * .08, 70, w * .26, 250), "#CFE0E6", bg4.SWC, (8, 8))
    o += img("adult", w * .33, h * .96 - 5 * k, 740) + img("wife", w * .67, h * .96 - 5 * k, 690)
    o += fig("TOD", 0, w * .50, h * .965, ppm, wave("TOD", k), HAPPY)
    o += fig("BAB", -15, w * .835, h * .965, ppm, scream_pose(k), SCREAM, shake=5 if k else -5)
    return o
bg4.photo_content = content
def sheet():
    cells = []
    for key, label, theta, pose, ex in (("TOD", "TOD front", 0, None, None), ("TOD", "TOD 3/4", 45, None, None), ("TOD", "TOD-E01 wave", 0, wave("TOD"), HAPPY),
                                        ("BAB", "BAB front", 0, None, None), ("BAB", "BAB 3/4", 45, None, None), ("BAB", "BAB-E01 scream A", 0, scream_pose(0), SCREAM), ("BAB", "BAB-E01 scream B", 0, scream_pose(1), SCREAM)):
        im = svg_img(doc('<rect width="420" height="640" fill="#F6F3EA"/>' + fig(key, theta, 210, 590, 560, pose, ex, shake=8 if label.endswith("B") else 0), 420, 640))
        ImageDraw.Draw(im).text((14, 608), label, font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24), fill=INK); cells.append(im)
    S = Image.new("RGB", (420 * 4, 640 * 2), "#F6F3EA")
    for i, c in enumerate(cells): S.paste(c, (i % 4 * 420, i // 4 * 640))
    S.save(f"{OUT}/TOD_BAB_design_sheet_PROPOSED_v01.png")
if __name__ == "__main__":
    sheet()
    man = []
    for FR[0], tag in ((0, "A"), (1, "B")):
        CH.STATE["defs"] = []
        pw, anc, xend = bg4.photowall()
        L = dict(name=f"ENV-04M_macro_photo_wall_v3_{tag}", svg=pw, w=int(xend + 400), h=bg4.MACRO_BOT + 1000, ox=0, oy=-1000, plate_coords=True, z=0, speed=(1.0, 1.0), role="BG",
                 anchors=anc, ppm=bg4.PPM_M, note="Stage 4A: PROPOSED toddler and baby designs in the family photo (APPROVAL REQUIRED)")
        bg4.export(ART, [L], zoom=1); man.append({k: v for k, v in L.items() if k != "svg"})
        x, y, w, h = anc["family"]
        photo = svg_img(doc(f'<g transform="translate({-x} {-y})"><g transform="translate({x} {y})">{content("family")}</g></g>', int(w), int(h)))
        photo.convert("RGB").save(f"{OUT}/S45_family_photo_{tag}_PROPOSED.png")
    json.dump(man, open(f"{ART}/manifest.json", "w"), indent=1)
    a, b = Image.open(f"{OUT}/S45_family_photo_A_PROPOSED.png"), Image.open(f"{OUT}/S45_family_photo_B_PROPOSED.png")
    a.resize((a.width // 2, a.height // 2)).save(f"{OUT}/S45_family_photo_wiggle_PROPOSED.gif", save_all=True, append_images=[b.resize((b.width // 2, b.height // 2))], duration=170, loop=0)
    print("ok", a.size, os.listdir(ART))
