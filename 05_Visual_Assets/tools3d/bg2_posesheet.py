"""BG2 action-pose sheet + separate transparent character layers for each hero pose.
usage: bg2_posesheet.py <framesdir> <outdir>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import bg2_render as R
from scene import svg_png
F, O = sys.argv[1], sys.argv[2]; os.makedirs(f"{O}/layers", exist_ok=True)
HERO = [  # (id, t, caption)  t on the 12 fps grid
 ("P01", 0.0, "S16 face-off 0.90 m"), ("P02", 1.0, "S16 shove (lean, no step)"), ("P03", 2.083, "S17 pack snatch"), ("P04", 2.917, "S17 teen hop - grab misses"),
 ("P05", 3.5, "S17 pack held overhead / cry-mime"), ("P06", 4.0, "S17 pack dropped on head"), ("P07", 4.417, "S17 head pat"), ("P08", 7.667, "S19 palms to chest"),
 ("P09", 8.25, "S19 one-step slide back"), ("P10", 8.5, "S19 cap pops off"), ("P11", 9.667, "S20 MCU beat (wide master)"), ("P12", 11.917, "S21 wind-up"),
 ("P13", 12.25, "S21 fist hits locker (dent)"), ("P14", 12.5, "S21 jab to chin"), ("P15", 13.583, "S22 headlock"), ("P16", 14.25, "S22 drilling knuckles"),
 ("P17", 15.417, "S23 boxer bob"), ("P18", 16.333, "S24 finger flick (ECU)"), ("P19", 16.917, "S25 teen rigid"), ("P20", 17.5, "S25 teen down, bully stoops for cap"),
]
CROP = (560, 90, 1360, 900); cw, ch = CROP[2] - CROP[0], CROP[3] - CROP[1]
cols = 5; rows = (len(HERO) + cols - 1) // cols
S = Image.new("RGB", (cols * cw, rows * (ch + 46)), (24, 24, 28)); d = ImageDraw.Draw(S)
for i, (pid, t, cap) in enumerate(HERO):
    n = int(round(t * 12)); assert abs(n / 12 - t) < .01, (pid, t)
    im = Image.open(f"{F}/clean_{n:04d}.png").convert("RGB"); im.save(f"{O}/layers/{pid}_full_frame.png")
    x, y = (i % cols) * cw, (i // cols) * (ch + 46)
    S.paste(im.crop(CROP), (x, y + 46)); d.text((x + 10, y + 8), f"{pid}  t={t:.2f}s  {cap}", font=R.font(22), fill=(255, 255, 255))
    R.STATE["defs"] = []
    _, ti0, _, _ = R.teen.draw(t); _, bi0, _, _ = R.bully.draw(t)
    ts, ti, _, tst = R.teen.draw(t, link={"head": bi0["head"]}); bs, bi, _, bst = R.bully.draw(t, link={"head": ti0["head"]})
    svg_png(ts, f"{O}/layers/{pid}_teen_REV2.png"); svg_png(bs, f"{O}/layers/{pid}_bully_REV2.png")
S.save(f"{O}/BG2_action_pose_sheet_S16-S25.png")
# phone-size check strip: 9:16 crops at 360x640 (typical phone preview) for 6 hero poses
ph = Image.new("RGB", (6 * 360, 640)); 
for k, pid in enumerate(["P02", "P04", "P08", "P13", "P15", "P20"]):
    im = Image.open(f"{O}/layers/{pid}_full_frame.png").crop((656, 0, 1264, 1080)).resize((360, 640)); ph.paste(im, (k * 360, 0))
ph.save(f"{O}/BG2_phone_size_strip_360x640.png"); print(S.size, len(HERO))
