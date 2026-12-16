"""Stage 3C Gate 1A: bully-fight staging + contact-point sheet. Geometry only (REV2 cutouts, ppm 330). Built BEFORE the corridor art.
Every number printed on the sheet is computed here and asserted; nothing is hand-typed."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools3b"))
from core import figure, fig_px, PPM, W, H, ROOT
from PIL import Image, ImageDraw, ImageFont
OUT = os.path.join(ROOT, "05_Visual_Assets", "generated", "stage3c")
ppm = PPM["BG2"]; FEET = 860; WALL_BASE = 700; LOCK_H = round(1.85 * ppm); LW = 120  # locker width px (0.36 m)
TEEN_X, BULLY_X = 800, 1097            # figure centre x in the S16 frame
GRID0 = 20                             # locker grid phase: boundaries at x = 20 + 120k  -> a locker spans 740..860
DENT = (825, 395)                      # contact point on screen (x, y); y = bully head-height haymaker line
REACH = (0.40, 0.48)                   # shoulder->fist reach as a fraction of bully height (REV2 sheet: cuff ~0.40, fist beyond ~0.46)
bh, th = fig_px("bully", ppm), fig_px("teen16", ppm)
sep_px = BULLY_X - TEEN_X
lock_l = GRID0 + ((TEEN_X - GRID0) // LW) * LW
checks = []
def chk(name, ok, detail): checks.append((name, bool(ok), detail)); assert ok, (name, detail)
chk("separation 0.9 m", abs(sep_px / ppm - 0.9) < 0.01, f"{sep_px}px = {sep_px/ppm:.2f} m")
chk("dent locker directly behind teen", lock_l <= TEEN_X < lock_l + LW and lock_l <= DENT[0] < lock_l + LW, f"locker x {lock_l}..{lock_l+LW}, teen x {TEEN_X}, dent x {DENT[0]}")
fx = [BULLY_X - r * bh for r in REACH]  # fist x at full extension, no lean/step
chk("S21 fist reaches dent locker over whole reach window", all(lock_l + 20 < x < lock_l + LW for x in fx), f"fist x {fx[1]:.0f}..{fx[0]:.0f} vs locker {lock_l}..{lock_l+LW}")
lean = [BULLY_X - r * bh - DENT[0] for r in REACH]
chk("S21 lean/step needed <= 0.15 m", max(abs(v) for v in lean) / ppm <= 0.15, f"{min(lean):.0f}..{max(lean):.0f}px = {max(abs(v) for v in lean)/ppm:.2f} m")
teen_reach = 0.44 * th; bully_chest = BULLY_X - 0.325 * bh * 0.7  # hoodie half-width ~ 0.23 h
chk("S19 teen palms reach bully chest without moving feet", TEEN_X + teen_reach > BULLY_X - 0.23 * bh, f"palms x {TEEN_X+teen_reach:.0f} vs chest x {BULLY_X-0.23*bh:.0f}")
forehead = TEEN_X + 0.085 * th          # teen head half-width ~0.085 H (REV2 sheet) -> front of forehead
tips = [BULLY_X - r * bh for r in REACH]; lean_flick = max(0, max(tips) - forehead)
chk("S24 flick reaches forehead (lean allowance <= 0.10 m)", lean_flick / ppm <= 0.10, f"fingertip x {min(tips):.0f}..{max(tips):.0f} vs forehead front x {forehead:.0f}: lean needed {lean_flick:.0f}px = {lean_flick/ppm:.2f} m at the shortest reach")
chk("S22 headlock needs a visible bully step", (sep_px - 0.44 * bh) / ppm <= 0.35, f"gap beyond reach {(sep_px-0.44*bh):.0f}px = {(sep_px-0.44*bh)/ppm:.2f} m (<=0.35 m: one step)")
chk("9:16 window holds both figures", 656 <= TEEN_X - 80 and BULLY_X + 0.5 * 0.9 * bh * 0.6 <= 1263, f"window 656..1263; teen {TEEN_X-80}.. bully ..{BULLY_X+0.27*bh:.0f}")

f = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else None, s)
S = 2
im = Image.new("RGB", (W, H + 330), (250, 247, 240)); d = ImageDraw.Draw(im)
d.rectangle([0, 0, W, 90], fill=(209, 213, 220)); d.rectangle([0, 90, W, WALL_BASE], fill=(120, 140, 165))
for k in range(-1, W // LW + 2):
    x = GRID0 + k * LW; col = (112, 132, 158) if k % 2 else (126, 146, 172)
    d.rectangle([x, 90, x + LW, WALL_BASE], fill=col, outline=(27, 27, 31), width=3)
d.rectangle([lock_l, 90, lock_l + LW, WALL_BASE], fill=(92, 112, 140), outline=(138, 109, 0), width=6)
d.rectangle([0, WALL_BASE, W, H], fill=(184, 164, 130)); d.line([0, FEET, W, FEET], fill=(60, 60, 60), width=2)
bully = figure("bully", ppm, flip=True); teen = figure("teen16", ppm)
im.paste(teen, (TEEN_X - teen.width // 2, FEET - teen.height), teen); im.paste(bully, (BULLY_X - bully.width // 2, FEET - bully.height), bully)
d.rectangle([656, 0, 1263, H], outline=(0, 0, 0), width=4)
shoulder_y = FEET - bully.height + 0.19 * bully.height
for r, col in zip(REACH, [(200, 30, 60), (200, 30, 60)]):  # reach arcs
    R = r * bh; d.arc([BULLY_X - R, shoulder_y - R, BULLY_X + R, shoulder_y + R], 90, 270, fill=col, width=3)
cx, cy = DENT; d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], outline=(220, 20, 60), width=5); d.line([cx - 26, cy, cx + 26, cy], fill=(220, 20, 60), width=3); d.line([cx, cy - 26, cx, cy + 26], fill=(220, 20, 60), width=3)
yy = FEET + 40; d.line([TEEN_X, yy, BULLY_X, yy], fill=(0, 0, 0), width=4)
for xx in (TEEN_X, BULLY_X): d.line([xx, yy - 14, xx, yy + 14], fill=(0, 0, 0), width=4)
d.text((TEEN_X + 20, yy + 10), f"{sep_px} px = {sep_px/ppm:.2f} m", font=f(26), fill=(0, 0, 0))
d.text((cx + 34, cy - 12), "S21 contact point (dent)", font=f(26), fill=(220, 20, 60))
d.text((lock_l - 5, 98), "DENT LOCKER (ENV-02D)", font=f(22), fill=(138, 109, 0))
d.text((20, 20), "BG2 STAGING + CONTACT SHEET S16-S25 | S16 frame 1920x1080 @330 px/m | box = 9:16 window | red arcs = bully reach 0.40-0.48 h", font=f(20), fill=(27, 27, 31))
d.text((TEEN_X - 100, FEET + 90), "TEEN x=800", font=f(24), fill=(20, 120, 60)); d.text((BULLY_X - 20, FEET + 90), "BULLY x=1097", font=f(24), fill=(180, 40, 40))
y0 = H + 10
d.rectangle([0, H, W, H + 330], fill=(255, 255, 255))
d.text((20, y0), "COMPUTED CHECKS (geometry only; animation is tested separately in Gate 3)", font=f(26), fill=(0, 0, 0))
for i, (n, ok, det) in enumerate(checks):
    d.text((20, y0 + 40 + i * 34), f"{'PASS' if ok else 'FAIL'}  {n}: {det}", font=f(22), fill=(0, 110, 40) if ok else (200, 0, 0))
os.makedirs(OUT, exist_ok=True); im.save(os.path.join(OUT, "BG2_staging_contact_sheet.png"))
import json; json.dump(dict(ppm=ppm, teen_x=TEEN_X, bully_x=BULLY_X, dent=DENT, locker=[lock_l, lock_l + LW], checks=checks), open(os.path.join(OUT, "BG2_staging.json"), "w"), indent=1)
print("\n".join(f"{'PASS' if ok else 'FAIL'} {n}: {det}" for n, ok, det in checks))
