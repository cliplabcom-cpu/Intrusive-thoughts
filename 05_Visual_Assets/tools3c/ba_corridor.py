"""Before/after staging diagram for the bully fight (S15-S25): 3B layout vs Stage 3C layout, REV2 cutouts at 330 px/m. Dimensions come from stage.py constants for 'after' and the 3B report for 'before'."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); REF = os.path.join(HERE, "..", "tests", "ref"); OUT = os.path.join(HERE, "..", "generated", "stage3c", "BEFORE_AFTER_corridor_staging.png")
PPM, FEET, WALL_BASE = 330, 860, 700; X0, X1 = 300, 1500
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
def fig(name, h_m, x, im):
    c = Image.open(os.path.join(REF, name + ".png")).convert("RGBA"); a = c.getchannel("A").getbbox(); c = c.crop(a); h = round(h_m * PPM); c = c.resize((round(c.width * h / c.height), h), Image.LANCZOS)
    im.alpha_composite(c, (round(x - c.width / 2 - X0), FEET - h)); return h
def panel(title, teen_x, bully_x, dent, dent_note):
    im = Image.new("RGBA", (X1 - X0, 1000), (232, 228, 218, 255)); d = ImageDraw.Draw(im)
    for k in range(-2, 12):
        lx = 20 + 120 * k - X0
        d.rectangle([lx, WALL_BASE - 610, lx + 120, WALL_BASE], fill=(115, 137, 168) if k % 2 else (102, 125, 158), outline=(27, 27, 31), width=3)
    d.rectangle([0, WALL_BASE, im.width, FEET + 60], fill=(168, 160, 146))
    d.rectangle([dent[0] - X0, WALL_BASE - 610, dent[1] - X0, WALL_BASE], outline=(214, 50, 43), width=8)
    fh = fig("teen16", 1.55, teen_x, im); bh = fig("bully", 1.81, bully_x, im)
    fy = FEET - round(0.44 * bh); sx = bully_x - X0 - 60
    d.line([sx, fy, teen_x - X0, fy], fill=(214, 50, 43), width=6); d.ellipse([sx - 12, fy - 12, sx + 12, fy + 12], fill=(214, 50, 43))
    d.text((12, 8), title, font=F, fill=(27, 27, 31)); d.text((12, 40), dent_note, font=F, fill=(27, 27, 31))
    d.text((12, 940), "separation teen-bully: %.2f m | red outline = dent locker, red line = punch reach" % ((bully_x - teen_x) / PPM), font=F, fill=(27, 27, 31)); return im
b = panel("BEFORE (3B / 3A staging): teen x=700, bully x=1150", 700, 1150, (480, 600), "dent locker x 480-600 is on the FAR side of the teen: the punch cannot reach it")
a = panel("AFTER (Stage 3C): teen x=800, bully x=1097", 800, 1097, (740, 860), "dent locker x 740-860 is directly BEHIND the teen; fist ends inside it (stage.py, T-C2)")
S = Image.new("RGB", (b.width, 2000)); S.paste(b.convert("RGB"), (0, 0)); S.paste(a.convert("RGB"), (0, 1000)); S.save(OUT)
print(OUT)
