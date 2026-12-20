"""BG2 S15 (seated on the bench, SUSPENDED stamp, grin sags into 'oh no', 2-pose swap) - 12 fps clip + stills. usage: bg2_s15.py <outdir>"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scene import *
import bg2_poses as BP, fx
from bg2_render import font
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
TB = BP.TB; GY = 860; CX = -240;   # camera: plate x 0..1920 (the plate starts at 0; centring on the bench would show 333 px of void)
BX = 627 - PLATE0                         # bench centre (plate x 627) in frame coords
SMUG, WORR = BP.E_("teen16")["smug"], BP.E_("teen16")["worried"]
A, Bp = BP.TEEN["T01_sit_smug"], BP.TEEN["T02_sit_sag"]
teen = Track("teen16", [Key(0, x=BX, theta=90, pose=A["pose"], ex=SMUG, nopack=True, mode="h"), Key(1.0, x=BX, theta=90, pose=A["pose"], ex=SMUG, nopack=True, mode="h"),
                        Key(1.0833, x=BX, theta=90, pose=Bp["pose"], ex=WORR, nopack=True, mode="h"), Key(2.0, x=BX, theta=90, pose=Bp["pose"], ex=WORR, nopack=True, mode="h")], 330, GY)
def stamp(t):
    if t < 0.4: return ""
    u = min(1, (t - 0.4) / 0.1); s = 1.9 - 0.9 * u                 # slams from 1.9x to 1.0x in 0.1 s then rests
    o = fx.burst(BX + 30, 285, 150, 14, 0) if 0.5 <= t < 0.7 else ""
    o += f'<g transform="translate({BX+30},{285}) rotate(-12) scale({s:.3f})" opacity="{min(1,u*1.5):.2f}"><rect x="-340" y="-70" width="680" height="140" rx="10" fill="none" stroke="#B3201F" stroke-width="12"/><text x="0" y="36" font-size="104" font-weight="900" text-anchor="middle" font-family="DejaVu Sans" fill="#B3201F">SUSPENDED</text></g>'
    return o
def render(f):
    t = f / 12; STATE["defs"] = []; cz = 1.0 + 0.06 * min(1, max(0, (t - 0.4) / 0.2)) if t >= 0.4 else 1.0   # 6% punch-in on the stamp
    sv, inf, miss, st = teen.draw(t)
    body = fx.pack(BX - 150, 846, 90) + stamp(t) + sv   # stamp behind the figure so the face swap stays readable
    im = compose(bg(CX, 540, cz, crowd=None, bench=True), body, (CX, 540, cz)).convert("RGB")
    return im, inf
frames = []; infos = []
for f in range(25): im, inf = render(f); frames.append(im); im.save(f"{OUT}/S15_{f:02d}.png"); infos.append(inf)
import subprocess; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "12", "-i", f"{OUT}/S15_%02d.png", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", f"{OUT}/BG2_S15_bench_stamp_12fps.mp4"], check=True)
S = Image.new("RGB", (1920, 540 * 2)); d = ImageDraw.Draw(S)
for k, (f, l) in enumerate(((0, "S15 0.00 smug"), (6, "0.50 stamp slam"), (11, "0.92 grin holds"), (14, "1.17 pose swap: sag / oh no"))):
    S.paste(frames[f].resize((960, 540)), ((k % 2) * 960, (k // 2) * 540)); d.text(((k % 2) * 960 + 8, (k // 2) * 540 + 6), l, font=font(24), fill=(0, 0, 0))
S.save(f"{OUT}/BG2_S15_sheet.png")
for f in range(25): os.remove(f"{OUT}/S15_{f:02d}.png")
print("ok", infos[0]["head"])
