"""Stage 3E BG4 review boards. Re-uses the Stage 3D art unchanged (no new camera/timing is implemented); adds labels only.
Outputs to generated/stage3e/BG4/. usage: python3 -I bg4_review.py"""
import os
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, ".."))
G3D = os.path.join(ROOT, "generated", "stage3d", "BG4"); OUT = os.path.join(ROOT, "generated", "stage3e", "BG4"); os.makedirs(OUT, exist_ok=True)
ENV = os.path.abspath(os.path.join(ROOT, "..", "04_Environments_and_Props", "art_stage3d", "ENV-04M"))
F = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", n)
INK = (27, 27, 31); CREAM = (246, 243, 234)
def tag(d, xy, s, size=26, fill=(255, 226, 120)):
    w = d.textlength(s, font=F(size)); x, y = xy
    d.rectangle([x, y, x + w + 20, y + size + 14], fill=fill, outline=INK, width=3); d.text((x + 10, y + 5), s, font=F(size), fill=INK)
# ---- 1. photo wall: frames A and B at review size, stand-ins labelled
tiles = []
for v in "AB":
    im = Image.open(os.path.join(ENV, f"ENV-04M_macro_photo_wall_v2_{v}.png")).convert("RGB").resize((1824, 1080)); d = ImageDraw.Draw(im)
    tag(d, (1255, 250), "TODDLER = PLACEHOLDER (REV2 child8 stand-in)", 22); tag(d, (1255, 290), "BABY = PLACEHOLDER (blob)", 22)
    d.line([(1490, 330), (1490, 520)], fill=INK, width=4); d.line([(1625, 330), (1625, 520)], fill=INK, width=4)
    tag(d, (20, 20), f"S45 photo wall, life frame {v}: composition preserved from Stage 3D. NOT APPROVED. Toddler/baby designs required.", 24, (255, 190, 150))
    tiles.append(im)
S = Image.new("RGB", (1824, 2160), CREAM); [S.paste(t, (0, i * 1080)) for i, t in enumerate(tiles)]; S.resize((1368, 1620)).save(f"{OUT}/BG4_photowall_placeholders_labelled_A_B.png")
# ---- 2. options board: S44->S45 transition (A/B/C) and S45 timing (O1/O2/O3/O2m): PROPOSED, nothing selected
rows = [("S44 to S45 transition. Option A: hard cut", "BG4_S44-S45_A_strip.png"), ("Option B: 6-frame cross-dissolve", "BG4_S44-S45_B_strip.png"),
        ("Option C: ink-matched push-in then invisible swap (Stage 3D recommended, NOT SELECTED)", "BG4_S44-S45_C_strip.png"), ("S45 timing options O1 / O2 / O3 / O2m (O2 was recommended in 3D, NOT SELECTED)", "BG4_S45_timing_options.png")]
W = 1900; H = 60; ims = []
for lab, f in rows:
    im = Image.open(os.path.join(G3D, f)).convert("RGB"); r = W / im.width; im = im.resize((W, int(im.height * r))); ims.append((lab, im)); H += im.height + 56
B = Image.new("RGB", (W + 40, H + 80), CREAM); d = ImageDraw.Draw(B); y = 16; d.text((20, y), "BG4 review board: PROPOSED alternatives, none implemented, none approved. Decision belongs to the director.", font=F(28), fill=INK); y += 60
for lab, im in ims: d.text((20, y), lab, font=F(24), fill=INK); y += 40; B.paste(im, (20, y)); y += im.height + 16
B.save(f"{OUT}/BG4_review_board_S44-S45_and_S45_timing_PROPOSED.png"); print("ok", B.size)
