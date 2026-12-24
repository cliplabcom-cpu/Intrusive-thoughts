"""Stage 4A BG5: (1) S41->S42 vertical plant match, solved and measured, (2) S52 road speed re-check, (3) S55 rolling demo in 16:9 and 9:16.
usage: python3 -I bg5_3f.py"""
import os, sys, json, math, shutil, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
sys.path.insert(0, os.path.join(HERE, "..", "tools3c"))
import numpy as np
from PIL import Image
import svgcam_ink as SC
import t_road as TR
ENV = os.path.join(ROOT, "04_Environments_and_Props", "art_stage3c")
OUT = os.path.join(ROOT, "05_Visual_Assets", "generated", "stage4a", "BG5"); os.makedirs(OUT, exist_ok=True)
res = {}
# ---- 1. plant match (9:16)
H5, A4 = os.path.join(ENV, "ENV-05H"), os.path.join(ENV, "ENV-04A"); PPU = 1080 / 607; V = (1080, 1920)
def shot(d, names, cam, ink=False):
    p = tempfile.mktemp(suffix=".png"); SC.frame(d, names, cam, V, PPU, p, ink=ink); im = Image.open(p).convert("RGBA"); im.load(); os.unlink(p); return im
def box(d, name, cam):
    a = np.array(shot(d, [name], cam))[..., 3] > 20; ys, xs = np.where(a); return np.array([xs.min(), ys.min(), xs.max(), ys.max()], float)
mid = lambda b: np.array([(b[0] + b[2]) / 2, (b[1] + b[3]) / 2])
cam42 = dict(x=1585, y=767, z=3.0, c0=(1585, 767)); b42 = box(H5, "PRP-13b_plant_huge", cam42)
small = "PRP-13_plant_small_HIRES"
z = 4.57; cam41 = dict(x=1500, y=730, z=z, c0=(1500, 730))
for _ in range(3):
    b41 = box(A4, small, cam41); z *= (b42[2] - b42[0]) / (b41[2] - b41[0]); d = (mid(b41) - mid(b42)) / (z * PPU)
    x, y = cam41["x"] + d[0], cam41["y"] + d[1]; cam41 = dict(x=x, y=y, z=z, c0=(x, y))
b41 = box(A4, small, cam41)
res["S41_S42_plant_match_9x16"] = dict(S41_end_camera=dict(x=round(cam41["x"], 1), y=round(cam41["y"], 1), z=round(z, 2)), S42_start_camera=dict(x=1585, y=767, z=3.0),
    width_px=[round(b41[2] - b41[0]), round(b42[2] - b42[0])], height_px=[round(b41[3] - b41[1]), round(b42[3] - b42[1])], centre_offset_px=[round(float(v), 1) for v in mid(b41) - mid(b42)])
a41 = shot(A4, ["ENV-04A_L0_wall", "ENV-04A_L1_floor", "ENV-04A_L2_furniture", "PRP-18_jar", small], cam41)
a42 = shot(H5, ["ENV-05H_L0_sky", "ENV-05H_L1_far_trees", "ENV-05H_L2_house", "ENV-05H_L3_hedges_lamp", "ENV-05H_L4_drive", "PRP-27_motorcycle_gleaming", "PRP-13b_plant_huge"], cam42)
S = Image.new("RGB", (1100, 960), "white"); S.paste(a41.resize((540, 960)).convert("RGB"), (0, 0)); S.paste(a42.resize((540, 960)).convert("RGB"), (560, 0)); S.save(f"{OUT}/S41end_S42start_9x16_match_v01.png")
# ---- 2. S52: re-run the forward-motion measurement on the V2 road (period 480, dash 300) built by the 3D code
D, PER, DASH = 3600, 480, 300
Ls = TR.tiled("LOWSUN", D); out = []
for L in Ls:
    if not L.name.endswith("_road"): out.append(L); continue
    w = L.image.width
    ov = svg_img(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="1080"><rect x="0" y="834" width="{w}" height="30" fill="#6A6670"/>' + "".join(
        f'<rect x="{x}" y="842" width="{DASH}" height="16" rx="4" fill="#EDE6D3" stroke="#1B1B1F" stroke-width="3"/>' for x in range(0, w, PER)) + "</svg>")
    im = L.image.copy(); im.alpha_composite(ov); out.append(TR.Layer(L.name, L.w, L.h, L.ox, L.oy, L.speed, L.role, image=im))
g = [np.array(TR.rend(out, dict(x=TR.C0[0] + D * f / 24, y=540, z=1, rot=0, c0=TR.C0), 1).convert("L"))[846:854].astype(np.float32).mean(0) for f in range(8)]
lags = []
for a, b in zip(g, g[1:]):
    sc = {s: float(np.abs(a[1100 + s:1600 + s] - b[1100:1600]).mean()) for s in range(-200, 201)}; m = min(sc.values()); lags.append(min((abs(s), s) for s, v in sc.items() if v <= m + .5)[1])
res["S52"] = dict(measured_shift_px_per_frame=lags, expected=D / 24, road_px_per_m=TR.PPM_R, implied_speed_m_s=round(D / TR.PPM_R, 1), note="speed is a director choice; the storyboard gives none")
# ---- 3. S55 rolling demo (same maths as 3C t_s55 option 1; 100 deg sweep is a test schedule)
D55, N, BX, BY = 150, 36, 870, 800
Ls = TR.tiled("SUNSET", D55); bike = TR.bike_img(BX, BY, 0, 1.0)
tmp = tempfile.mkdtemp()
for f in range(N):
    th = 100 * ease(f / (1.2 * 24)); r = math.radians(-th); P = (BX + D55 * f / N, BY); v = (BX - 960, BY - 540)
    cam = dict(x=P[0] - (math.cos(r) * v[0] - math.sin(r) * v[1]), y=P[1] - (math.sin(r) * v[0] + math.cos(r) * v[1]), z=1, rot=-th, c0=TR.C0)
    im = TR.over(TR.rend(Ls, cam, 1), bike, 0, 0).convert("RGB")
    im.save(f"{tmp}/a{f:03d}.png"); im.crop((BX - 304, 0, BX + 304, 1080)).save(f"{tmp}/b{f:03d}.png")
encode(f"{tmp}/a%03d.png", f"{OUT}/S55_rolling_demo_16x9_v01.mp4"); encode(f"{tmp}/b%03d.png", f"{OUT}/S55_rolling_demo_9x16_bike_centred_v01.mp4"); shutil.rmtree(tmp)
res["S55"] = dict(recommended="rolling", nine_by_sixteen_window=[BX - 304, BX + 304], standard_window=[656, 1264], note="9:16 crop is centred on the bike (x 566..1174), not the standard centre crop; no rider art")
json.dump(res, open(f"{OUT}/BG5_tests.json", "w"), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
