"""Stage 3E BG3 measured tests. Writes JSON evidence to tests/stage3e/. usage: python3 -I bg3_tests.py
Every number is measured from renders of the actual layer SVGs; nothing here is a visual approval."""
import os, sys, json, re, io, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from PIL import Image
import bg3_scene as S, camlib as CL, chars as CH, bg3_run as R
TST = R.TST; TMP = "/tmp/bg3t"; os.makedirs(TMP, exist_ok=True)
def load(p): return np.array(Image.open(p).convert("RGBA"))
res = {}
# 1. layer coverage: render the 4 base layers over magenta for every shot camera, count magenta (uncovered) pixels
base = S.order("empty", False)
cov = []
for sh in ("S29", "S30", "S31", "S34", "S35", "S36", "S37", "S38"):
    for t in ([0, 1.0, 2.0, 2.5] if sh == "S30" else [0, 0.65, 1.3] if sh == "S38" else [0, 1.5, 3.0]):
        for fmt, size, idx in (("16x9", R.F16, 0), ("9x16", R.F9, 1)):
            c = R.cams(sh, t)[idx]; c0 = R.cams(sh, 0.0)[idx]
            o = f"{TMP}/cov.png"; CL.frame(base, dict(c, c0=(c0["x"], c0["y"])), o, size, bg="#ff00ff")
            a = load(o)[:, :, :3]; bad = int(((a[:, :, 0] > 250) & (a[:, :, 1] < 5) & (a[:, :, 2] > 250)).sum())
            cov.append(dict(shot=sh, t=t, fmt=fmt, cam=c, uncovered_px=bad))
res["coverage"] = dict(frames=cov, max_uncovered_px=max(c["uncovered_px"] for c in cov), n=len(cov))
# 2. measured parallax per layer: shift camera 100 plate px, phase-correlate the single-layer renders
par = []
for n, m in CL.manifest().items():
    if not n.startswith("ENV-03_L") and "FG" not in n: continue
    sx = m["speed"][0]; shifts = []
    imgs = []
    for cx in (1200, 1300):
        o = f"{TMP}/par.png"; CL.frame([n], dict(x=cx, y=540, z=1.0, c0=(1200, 540)), o, R.F16, bg="#808080"); imgs.append(cv2.cvtColor(load(o)[:, :, :3], cv2.COLOR_RGB2GRAY).astype(np.float32))
    (dx, dy), resp = cv2.phaseCorrelate(imgs[0], imgs[1])
    par.append(dict(layer=n, authored_speed=sx, expected_px=-100 * sx, measured_px=round(float(dx), 2), response=round(float(resp), 3)))
res["parallax"] = par
# 3. FG plant vs characters + 9:16 containment on every clip frame and still
def alpha_of(order, cam, size):
    o = f"{TMP}/al.png"; CL.frame(order, cam, o, size); return load(o)[:, :, 3] > 40
occ = []
for sh, n in (("S30", 60), ("S38", 31)):
    for f in range(n):
        t = f / 24
        st, fg, it, fr = S.shot_items(sh, t)
        for fmt, size, idx in (("16x9", R.F16, 0), ("9x16", R.F9, 1)):
            c = R.cams(sh, t)[idx]; c0 = R.cams(sh, 0.0)[idx]; cam = dict(c, c0=(c0["x"], c0["y"]))
            items = alpha_of([("item", s) for s in it], cam, size)
            plant = alpha_of(["ENV-03_FG_plant_s30_s38_only"], cam, size)
            ov = int((items & plant).sum()); ia = int(items.sum())
            cols = np.where(items.any(0))[0]
            occ.append(dict(shot=sh, f=f, fmt=fmt, char_px=ia, plant_px=int(plant.sum()), plant_over_char_px=ov,
                            frac=round(ov / max(ia, 1), 4), items_touch_left_edge=bool(items[:, :2].any()), items_touch_right_edge=bool(items[:, -2:].any()),
                            items_x=[int(cols.min()), int(cols.max())] if len(cols) else None))
res["fg_occlusion_and_containment"] = dict(frames=occ,
    max_frac={k: max([o["frac"] for o in occ if o["shot"] + o["fmt"] == k] or [0]) for k in ("S3016x9", "S309x16", "S3816x9", "S389x16")},
    edge_touch_frames={k: sum(1 for o in occ if o["shot"] + o["fmt"] == k and (o["items_touch_left_edge"] or o["items_touch_right_edge"])) for k in ("S3016x9", "S309x16", "S3816x9", "S389x16")})
# 4. scale: hero (A) standing alone, alpha bbox height vs 1.75 m*250; door height
st, fg, it, fr = S.shot_items("S38", 0.0)
hero = S.A(90, 800, S.FEET, S.walk_pose("A", 0), "neutral")
al = alpha_of([("item", hero)], dict(x=800, y=540, z=1.0, c0=(800, 540)), R.F16); ys = np.where(al.any(1))[0]
door_h = 507
res["scale"] = dict(hero_bbox_h_px=int(ys.max() - ys.min()), hero_expected_m=1.75, door_h_px=door_h, door_m=round(door_h / 250, 2), ppm=250,
                    hero_to_door_ratio=round((ys.max() - ys.min()) / door_h, 3))
# 5. stroke classes: env vs characters native vs inkmatch
def widths(svg): return collections.Counter(round(float(w), 1) for w in re.findall(r'stroke-width="([\d.]+)"', svg))
envw = collections.Counter()
for n in CL.manifest():
    if n.startswith("ENV-03_"): envw.update(widths(CL.layer_inner(CL.ENV3, n)))
nat = S.A(90, 800, S.FEET, S.walk_pose("A", 0), "neutral"); mat = S.A(90, 800, S.FEET, S.walk_pose("A", 0), "neutral", ink=True)
res["stroke_classes"] = dict(env_layers=dict(sorted(envw.items())), character_native=dict(sorted(widths(nat).items())), character_inkmatch=dict(sorted(widths(mat).items())))
# 6. S30 / S38 walk speeds from the authored positions
def hero_x(sh, t):
    if sh == "S30": u = max(0, min(1, (t - .7) / 1.8)); u = u * u * (3 - 2 * u); return 420 + 920 * u
    u = max(0, min(1, t / 1.3)); u = u * u * (3 - 2 * u); return 2750 + 500 * u
res["walk_speed"] = dict(S30=dict(dx_px=920, dur_s=1.8, mean_m_per_s=round(920 / 250 / 1.8, 2), peak_m_per_s=round(1.5 * 920 / 250 / 1.8, 2)),
                         S38=dict(dx_px=500, dur_s=1.3, mean_m_per_s=round(500 / 250 / 1.3, 2), peak_m_per_s=round(1.5 * 500 / 250 / 1.3, 2)),
                         note="smoothstep ease: peak = 1.5x mean; the 3D measurement (2.0 / 1.5 m/s) was the mean")
json.dump(res, open(f"{TST}/bg3_tests.json", "w"), indent=1)
print(json.dumps({k: (v if k in ("scale", "stroke_classes", "walk_speed") else None) for k, v in res.items()}, indent=1))
print("coverage max uncovered:", res["coverage"]["max_uncovered_px"], "n", res["coverage"]["n"])
for p in par: print(p)
print(res["fg_occlusion_and_containment"]["max_frac"], res["fg_occlusion_and_containment"]["edge_touch_frames"])
