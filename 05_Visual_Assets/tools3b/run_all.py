"""Runs every Stage 3B pilot test and writes tests/parallax/results.json plus videos and contact sheets."""
import sys, json; sys.path.insert(0, ".")
from pilots import *
from PIL import ImageDraw
os.makedirs(OUTD, exist_ok=True)
RES = {}
V916 = round(H * 9 / 16)


def win916(img, i, c, x0=None):
    d = ImageDraw.Draw(img)
    x = (W - V916) / 2 if x0 is None else x0
    for k in range(0, H, 24):
        d.line([(x, k), (x, k + 12)], fill=(0, 0, 0), width=4); d.line([(x + V916, k), (x + V916, k + 12)], fill=(0, 0, 0), width=4)


def summarize(name, layers, cams, extra=None, covers=True):
    gap = coverage(layers, cams) if covers else (None, None, None)
    r = dict(frames=len(cams), gap_px_worst=gap[0], gap_first_frame=gap[1], gap_bbox=gap[2],
             contact_drift_px=contact_drift(layers, cams), run_out_layers=extent_report(layers, cams),
             px_per_frame_24fps=layer_speeds(layers, cams))
    r.update(extra or {})
    RES[name] = r
    return r

# ---------- T1  BG3 office, S30: static 0.7 s then stride to her desk (1.8 s)
for var in ("A", "B"):
    p = PPM["BG3"]; m0, meta0 = bg3(var, 0, 1, 960)
    xs, xe = meta0["his"] + 300, meta0["her"] - 160
    cx = lambda t, xs=xs, xe=xe: xs + (xe - xs) * ease((t - 0.7) / 1.8)
    camx = lambda t, cx=cx, PW=meta0["PW"]: min(max(cx(t) + 160, W / 2), PW - W / 2)
    cams = cams_from(camx, lambda t: H / 2, 2.5, (960, H / 2))
    lo, hi = min(c["x"] for c in cams), max(c["x"] for c in cams)
    layers, meta = bg3(var, lo, hi, cams[0]["x"])
    layers.insert(5, walker("char adult (REV2 cutout)", cx, meta["ys"] + 20, p))
    d = (xe - xs) / p
    r = summarize(f"T1_S30_BG3_{var}", layers, cams, dict(camera_travel_px=round(hi - lo), char_distance_m=round(d, 1), implied_speed_m_per_s=round(d / 1.8, 1),
                  cartoon_stride_limit_m_per_s=3.3))
    if var == "B":
        make_video(layers, cams, os.path.join(OUTD, "T1_S30_office_track.mp4"), overlay=win916)

# ---------- T2  BG3 S38: exit. A = 3A reading (his desk -> far-right door in 1.3 s); B = proposal (last ~2 m of the walk)
p = PPM["BG3"]
dA = (4500 - 420) / p
RES["T2_S38_BG3_A"] = dict(reading="whole walk from his desk (x=420) to the 3A door (x=4500)", char_distance_m=round(dA, 1), implied_speed_m_per_s=round(dA / 1.3, 1),
                          camera_travel_px=4500 - 960 - 960, note="analytic only: not a walkable shot")
m0, meta0 = bg3("B", 0, 1, 960)
xs, xe = 2750, 3250
cx = lambda t: xs + (xe - xs) * ease(t / 1.3)
camx = lambda t: min(max(cx(t) + 100, W / 2), meta0["PW"] - W / 2)
cams = cams_from(camx, lambda t: H / 2, 1.3, (camx(0), H / 2))
lo, hi = min(c["x"] for c in cams), max(c["x"] for c in cams)
layers, meta = bg3("B", lo, hi, cams[0]["x"])
layers.insert(5, walker("char adult (REV2 cutout)", cx, meta["ys"] + 20, p))
RES["T2_S38_BG3_B"] = dict(char_distance_m=round((xe - xs) / p, 1), implied_speed_m_per_s=round((xe - xs) / p / 1.3, 1)) 
summarize("T2_S38_BG3_B", layers, cams, RES["T2_S38_BG3_B"])
make_video(layers, cams, os.path.join(OUTD, "T2_S38_office_exit.mp4"), overlay=win916)

# ---------- T3  BG4 S44 hall track (hook on wall layer or FG layer)
for var in ("A", "B"):
    x0 = 1920 + 960; x1 = x0 + 0.224 * W
    cams = cams_from(lambda t: x0 + (x1 - x0) * ease(t / 2.8), lambda t: 540, 2.8, (x0, 540))
    layers, meta = bg4_hall(var, x0, x1, x0)
    summarize(f"T3_S44_BG4_hall_{var}", layers, cams)
    if var == "B":
        make_video(layers, cams, os.path.join(OUTD, "T3_S44_hall_track.mp4"), overlay=win916)

# ---------- T4  BG4 S45 photo wall: tilt-up in stop 1, two 0.3 s moves between three stops (A = 3A room-scale strip, B = macro plate)
def s45cam(t):
    x = 960 + 1920 * (ease((t - 1.5) / 0.3) + ease((t - 3.1) / 0.3))
    y = 540 - 420 * ease((t - 0.5) / 0.3)
    return x, y
cams = [dict(x=s45cam(i / FPS)[0], y=s45cam(i / FPS)[1], z=1.0, rot=0, c0=(960, 540), t=i / FPS) for i in range(int(5.0 * FPS) + 1)]
for var in ("A", "B"):
    layers, meta = bg4_macro(var, 960, 4800, 960)
    r = summarize(f"T4_S45_BG4_wall_{var}", layers, cams, dict(
        ppm=meta["ppm"], photo_width_m=round(1340 / meta["ppm"], 2), photo_norm_m=1.0, photo_vs_norm_x=round(1340 / meta["ppm"] / 1.0, 2)))
    if var == "B":
        r["whip_px_per_frame_24fps"] = round(max(abs(cams[i + 1]["x"] - cams[i]["x"]) for i in range(len(cams) - 1)), 1)
        r["whip_px_per_step_12fps"] = r["whip_px_per_frame_24fps"] * 2
        make_video(layers, cams, os.path.join(OUTD, "T4_S45_photo_wall.mp4"), overlay=win916)

# ---------- T5  BG5 house S42 pull-back: zoom 3.7 -> 1 over 1.4 s with crane-up; plant FG gain 1.6 (A) vs shared gain (B)
Z0 = 3.7
for var in ("A", "B"):
    layers = bg5_house(var)
    zf = lambda t: Z0 ** (1 - ease(t / 1.4)) if t < 1.4 else 1.0
    cams = cams_from(lambda t: 1245 + (960 - 1245) * ease(t / 1.4), lambda t: 620 + (540 - 620) * ease(t / 1.4), 2.6, (960, 540), zf=zf)
    r = summarize(f"T5_S42_BG5_pullback_{var}", layers, cams, dict(start_zoom=Z0, source_px_per_output_px_at_start_1080p=round(1 / Z0, 3),
                  upscale_needed_at_1080p=Z0, upscale_needed_at_4k=round(Z0 / 2, 2)))
    if var == "B":
        make_video(layers, cams, os.path.join(OUTD, "T5_S42_house_pullback.mp4"), overlay=win916)

# ---------- T6  BG5 road S52: bike-relative tracking at 20 m/s for 1.0 s
v = 20 * PPM["BG5R"]
cams = cams_from(lambda t: 960 + v * t, lambda t: H / 2, 1.0, (960, H / 2))
for var in ("A", "B"):
    layers = bg5_road(var, cams[0]["x"], cams[-1]["x"], 960)
    r = summarize(f"T6_S52_BG5_road_{var}", layers, cams, dict(bike_speed_m_per_s=20, road_px_per_s=round(v)))
    if var == "B":
        bike = Layer("bike+rider (screen-locked)", 420, 300, 0, 0, (1, 1), "object", R(40, 180, 340, 60, "#C0392B", 6) + C(100, 250, 40, INK, 6) + C(320, 250, 40, INK, 6),
                     mover=lambda t: (960 + v * t - 210, 700))
        L2 = layers + [bike]
        make_video(L2, cams, os.path.join(OUTD, "T6_S52_road_parallax.mp4"), overlay=win916)

# ---------- T7  BG5 road S55: camera roll 0..90 deg. gaps per angle, plate as drawn vs roll-safe (sky/ground extended 1200 px)
for safe in (False, True):
    layers = bg5_road("B", 710, 1210, 960, roll_safe=safe) if safe else bg5_road("B", 960, 960, 960)
    per = {}
    for ang in (0, 15, 30, 45, 60, 75, 90):
        cam = dict(x=960, y=540, z=1.0, rot=ang, c0=(960, 540), t=0)
        per[ang] = coverage(layers, [cam])[0]
    RES[f"T7_S55_roll_{'roll_safe' if safe else 'as_drawn'}"] = dict(gap_px_by_angle_deg=per)
    if safe:
        cams = cams_from(lambda t: 960, lambda t: 540, 1.5, (960, 540), rf=lambda t: 90 * ease(t / 1.5))
        make_video(layers, cams, os.path.join(OUTD, "T7_S55_roll.mp4"), overlay=None)

json.dump(RES, open(os.path.join(OUTD, "results.json"), "w"), indent=1)
for k, v_ in RES.items():
    print(k, {a: b for a, b in v_.items() if a not in ("px_per_frame_24fps",)})
