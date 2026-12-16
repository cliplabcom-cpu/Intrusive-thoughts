"""Gate 3 (BG4/BG5): plant match cut S41->S42, S42 pull-back, S42 3.7x sharpness. Every number is measured from rendered pixels or analytic camera maths."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_common import *
import cv2, svgcam
from art import shade
A = os.path.join(ART, "ENV-04A"); Hh = os.path.join(ART, "ENV-05H")
A_ORDER = ["ENV-04A_L0_wall", "ENV-04A_L1_floor", "ENV-04A_L2_furniture", "PRP-18_jar", "PRP-13_plant_small", "PRP-mugs"]
H_ORDER = ["ENV-05H_L0_sky", "ENV-05H_L1_far_trees", "ENV-05H_L2_house", "ENV-05H_L3_hedges_lamp", "ENV-05H_L4_drive", "PRP-27_motorcycle_gleaming", "PRP-13b_plant_huge"]
NOM = (0.70 * W, 0.78 * H)                       # nominal anchor from the 3B proposal (1344, 842.4)
SMALL, HUGE = ("PRP-13_plant_small", "#B96F4A"), ("PRP-13b_plant_huge", "#8F8A7E")
TOL = 3.0                                          # px at 1080p: allowed pot-centre mismatch between the two frames


def hexrgb(h): h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)])


def iso(d, layer_pot, cam, ppu=2):
    """Render ONLY the plant layer through the vector camera (transparent bg) and measure it. Units: 1080p px."""
    name, pot = layer_pot
    p = svgcam.frame(d, [name], dict(cam, c0=(cam["x"], cam["y"])), (W * ppu, H * ppu), ppu, os.path.join(OUT, "_iso.png"))
    a = np.array(Image.open(p).convert("RGBA")).astype(int); al = a[..., 3] > 128
    pm = al & np.any([(np.abs(a[..., :3] - hexrgb(c)).max(axis=2) <= 6) for c in (pot, shade(pot))], axis=0)
    ys, xs = np.where(al); py, px = np.where(pm)
    return dict(pot_centre=((px.min() + px.max()) / 2 / ppu, (py.min() + py.max()) / 2 / ppu), pot_w=(px.max() - px.min()) / ppu,
                bbox=(xs.min() / ppu, ys.min() / ppu, xs.max() / ppu, ys.max() / ppu), height=(ys.max() - ys.min()) / ppu)


def solve_cam(d, lp, pot_plate, z, target):
    """Move the camera until the measured pot centre sits on `target` (2 measure-and-correct passes)."""
    cam = dict(x=pot_plate[0] - (target[0] - W / 2) / z, y=pot_plate[1] - (target[1] - H / 2) / z, z=z)
    for _ in range(3):
        m = iso(d, lp, cam); cam["x"] += (m["pot_centre"][0] - target[0]) / z; cam["y"] += (m["pot_centre"][1] - target[1]) / z
    return cam, iso(d, lp, cam)


def t_matchcut():
    c42 = dict(x=1481, y=767, z=3.7)               # 3B S42 frame-0 camera (unchanged)
    m42 = iso(Hh, HUGE, c42); tgt = m42["pot_centre"]
    h1 = iso(A, SMALL, dict(x=1500, y=791, z=1.0))["height"]
    zA = m42["height"] / h1; zB = 1.25
    out = {}
    cams = {}
    for k, z in (("A", zA), ("B", zB)):
        cam, m = solve_cam(A, SMALL, (1500, 791), z, tgt); cams[k] = cam
        out[k] = dict(z=round(z, 2), cam=(round(cam["x"], 1), round(cam["y"], 1)), pot_centre=tuple(round(v, 1) for v in m["pot_centre"]),
                      dx=round(m["pot_centre"][0] - tgt[0], 2), dy=round(m["pot_centre"][1] - tgt[1], 2),
                      plant_height=round(m["height"], 1), height_ratio=round(m["height"] / m42["height"], 3),
                      plant_width=round(m["bbox"][2] - m["bbox"][0], 1))
        out[k]["position_match"] = abs(out[k]["dx"]) <= TOL and abs(out[k]["dy"]) <= TOL
        out[k]["scale_match"] = abs(out[k]["height_ratio"] - 1) <= 0.05
    left = int(np.clip(round(tgt[0] - 607 / 2), 0, W - 607))
    f42 = Image.open(svgcam.frame(Hh, H_ORDER, dict(c42, c0=(c42["x"], c42["y"])), (W, H), 1, os.path.join(OUT, "_s42_f0.png"))).convert("RGB")
    ims = {k: Image.open(svgcam.frame(A, A_ORDER, dict(cams[k], c0=(cams[k]["x"], cams[k]["y"])), (W, H), 1, os.path.join(OUT, f"_s41_{k}.png"))).convert("RGB") for k in "AB"}
    def mark(im):
        im = im.copy(); d = ImageDraw.Draw(im); x, y = tgt; d.line([x - 40, y, x + 40, y], fill=(255, 0, 255), width=2); d.line([x, y - 40, x, y + 40], fill=(255, 0, 255), width=2); return im
    trio = [mark(ims["B"]), mark(ims["A"]), mark(f42)]; lab = [f"S41 end, option B z={out['B']['z']}", f"S41 end, option A z={out['A']['z']}", "S42 frame 0, z=3.7"]
    sheet(trio, lab, 3, os.path.join(OUT, "T_H1_plant_matchcut_16x9.png"), w=700)
    S = Image.new("RGB", (3 * 617, 1080), (30, 30, 34)); [S.paste(t.crop((left, 0, left + 607, 1080)), (i * 617, 0)) for i, t in enumerate(trio)]
    S.resize((S.width // 2, 540)).save(os.path.join(OUT, "T_H1_plant_matchcut_9x16.png"))
    for k in "AB": out[k]["9x16_pot_x_frac"] = round((out[k]["pot_centre"][0] - left) / 607, 3)
    r = dict(test="T-H1 plant match cut S41->S42", S42_frame0=dict(cam=(1481, 767, 3.7), pot_centre=tuple(round(v, 1) for v in tgt), plant_height=round(m42["height"], 1),
             deviation_from_nominal_anchor=(round(tgt[0] - NOM[0], 1), round(tgt[1] - NOM[1], 1))), nominal_anchor=NOM, window_left_9x16=left,
             S42_9x16_pot_x_frac=round((tgt[0] - left) / 607, 3), options=out, tolerance_px=TOL,
             verdict_position="PASS (both options, measured)" if all(out[k]["position_match"] for k in "AB") else "FAIL",
             verdict_scale="PASS option A only (option B plant is %.0f%% of S42 height)" % (out["B"]["height_ratio"] * 100) if out["A"]["scale_match"] and not out["B"]["scale_match"] else "see options",
             decision_needed="Option A needs S41 to end on a z=%.1f push-in (camera-language change) -> user approval; option B keeps the storyboard camera but the plant jumps in size at the cut" % out["A"]["z"],
             before_3B="3B: plant slid 842 px between shots with extra zoom gain, no shared anchor (per 3B report; not re-measurable here)",
             method="pot centre = bbox of pot-colour pixels in an isolated render of the plant layer (vector camera, 2x supersampled); S41 camera solved so its pot lands on the measured S42 pot")
    save("T_H1_plant_matchcut", r); return r


def bboxu(png, ox, oy, k):
    a = Image.open(png).getchannel("A").point(lambda v: 255 if v > 8 else 0); b = a.getbbox(); return (ox + b[0] / k, oy + b[1] / k, ox + b[2] / k, oy + b[3] / k)


def t_s42():
    z0, c0 = 3.7, (1481, 767); end = (1440, 540)
    def pose(f):
        t = f / 24; u = 0 if t < 0.4 else (ease((t - 0.4) / 1.4) if t < 1.8 else 1)
        return dict(x=c0[0] + (end[0] - c0[0]) * u, y=c0[1] + (end[1] - c0[1]) * u, z=z0 + (1 - z0) * u, rot=0, c0=c0)
    cams = [pose(f) for f in range(63)]
    # analytic checks on the raster layers (same maths as the compositor)
    Ls = load(Hh, 1); Ls["ENV-05H_L0_sky"].role = "cover"; Ls["ENV-05H_L4_drive"].role = "cover"
    lay = [Ls[n] for n in H_ORDER]; gaps, first, bbox = coverage_gaps(lay, cams)
    pl, bk = Ls["PRP-13b_plant_huge"], Ls["PRP-27_motorcycle_gleaming"]; drift = 0.0
    for c in cams:
        a, b = screen_pos(pl, (1585, 880), c), screen_pos(bk, (995, 960), c)
        drift = max(drift, abs((a[0] - b[0]) - 590 * c["z"]) + abs((a[1] - b[1]) + 80 * c["z"]))
    # vector frames for the video + sheet (crisp at every zoom)
    frames = [Image.open(svgcam.frame(Hh, H_ORDER, c, (W, H), 1, os.path.join(OUT, "_pb.png"))).convert("RGB") for c in cams]
    video(frames, os.path.join(OUT, "T_H2_S42_pullback.mp4")); idx = [0, 9, 20, 32, 44, 62]
    sheet([frames[i] for i in idx], [f"f{i} z={cams[i]['z']:.2f}" for i in idx], 3, os.path.join(OUT, "T_H2_S42_pullback_sheet.png"), win916=True)
    # element extents (plate units) from the layer PNGs
    house = bboxu(os.path.join(Hh, "ENV-05H_L2_house.png"), 0, 0, 2); bike = bboxu(os.path.join(Hh, "PRP-27_motorcycle_gleaming.png"), 0, 0, 2); plant = bboxu(os.path.join(Hh, "PRP-13b_plant_huge.png"), 1435, 620, 8)
    hw = (house[2] - house[0]) / W; win = (end[0] - 960 + WIN[0], end[0] - 960 + WIN[1]); need = max(bike[2], plant[2]) - min(bike[0], plant[0])
    inside = lambda b: b[0] >= win[0] and b[2] <= win[1]
    # raster density audit: the 4K compositor needs 2*z px/unit; base plates hold 2, the HIRES boxes hold 8
    box_h, box_p = (1200, 600, 1800, 940), (1435, 620, 1735, 900); bad = []
    for i, c in enumerate(cams):
        hx, hy = 960 / c["z"], 540 / c["z"]; vis = (c["x"] - hx, c["y"] - hy, c["x"] + hx, c["y"] + hy)
        inbox = lambda bx: vis[0] >= bx[0] and vis[1] >= bx[1] and vis[2] <= bx[2] and vis[3] <= bx[3]
        if c["z"] > 1.0 and not inbox(box_h): bad.append((i, round(c["z"], 2)))
    r = dict(test="T-H2 S42 pull-back", frames=len(cams), coverage_gap_px=int(gaps), plant_vs_bike_contact_drift_px=round(drift, 5),
             house_bbox_units=tuple(round(v) for v in house), house_width_fraction=round(hw, 3), house_ge_two_thirds=hw >= 2 / 3,
             bike_bbox=tuple(round(v) for v in bike), plant_bbox=tuple(round(v) for v in plant), final_window_plate_x=win,
             bike_inside_9x16_window=inside(bike), plant_inside_9x16_window=inside(plant), width_needed_for_bike_and_plant=round(need), window_width=607,
             raster_4K_frames_below_required_density=len(bad), first_below=bad[0] if bad else None, last_below=bad[-1] if bad else None,
             verdict_16x9="PASS" if gaps == 0 and drift < 0.01 and hw >= 2 / 3 else "FAIL",
             verdict_9x16_final_wide="FAIL: bike+plant need %d units, a 9:16 window at z=1 holds 607 -> S42's wide end needs its own vertical framing" % need if need > 607 else "PASS",
             verdict_raster_density="FAIL: %d of %d frames would be rendered from plates at < required px/unit (HIRES box covers only z>=~3.2); render S42 from vector (svgcam) or enlarge HIRES to the whole move" % (len(bad), len(cams)) if bad else "PASS",
             note="video/sheet frames come from the vector camera; coverage uses sky+drive as cover layers (raster compositor); contact drift is analytic screen_pos of plant vs bike (both speed 1.0)")
    save("T_H2_S42_pullback", r); return r


def t_sharp():
    z, c = 3.7, (1481, 767); cam = dict(x=c[0], y=c[1], z=z, c0=c)
    vec = np.array(Image.open(svgcam.frame(Hh, H_ORDER, cam, (3840, 2160), 2, os.path.join(OUT, "_v4k.png"))).convert("RGB"))
    # (a) default 4K raster path: base plates at 2 px/unit (HIRES crops downsampled to that density by load())
    L = load(Hh, 2); ras = np.array(rend([L[n] for n in H_ORDER], dict(cam, rot=0), 2).convert("RGB"))
    # (b) HIRES stack at native 8 px/unit, cropped to the S42 frame and resampled to 7.4 px/unit
    cv = Image.new("RGBA", (4800, 2720)); 
    for n, ox, oy in (("ENV-05H_L2_house_HIRES", 1200, 600), ("ENV-05H_L3_hedges_lamp_HIRES", 1200, 600), ("ENV-05H_L4_drive_HIRES", 1200, 600), ("PRP-13b_plant_huge", 1435, 620)):
        cv.alpha_composite(Image.open(os.path.join(Hh, n + ".png")).convert("RGBA"), ((ox - 1200) * 8, (oy - 600) * 8))
    x0, y0 = (c[0] - 960 / z - 1200) * 8, (c[1] - 540 / z - 600) * 8; box = (round(x0), round(y0), round(x0 + 1920 / z * 8), round(y0 + 1080 / z * 8))
    hi = cv.crop(box); cover = float((np.array(hi.getchannel("A")) > 250).mean()); hi = np.array(hi.convert("RGB").resize((3840, 2160), Image.LANCZOS))
    lap = lambda a: float(cv2.Laplacian(cv2.cvtColor(a, cv2.COLOR_RGB2GRAY), cv2.CV_64F).var())
    rr, hr = lap(ras) / lap(vec), lap(hi) / lap(vec); mad = float(np.abs(hi.astype(int) - vec.astype(int)).mean())
    for nm, a in (("raster", ras), ("hires", hi), ("vector", vec)): Image.fromarray(a[700:1500, 1300:2500]).save(os.path.join(OUT, f"T_H3_S42_crop_{nm}.png"))
    r = dict(test="T-H3 S42 frame 0 at 3.7x, 4K", sharpness_default_raster_over_vector=round(rr, 3), sharpness_hires_over_vector=round(hr, 3),
             hires_alpha_coverage_of_frame=round(cover, 4), mean_abs_diff_hires_vs_vector_0_255=round(mad, 2),
             verdict_default_raster="FAIL (soft: 2 px/unit plates stretched 3.7x)" if rr < 0.6 else "PASS",
             verdict_hires="PASS" if hr >= 0.85 and cover > 0.999 else "FAIL (cover %.3f, sharp %.2f)" % (cover, hr),
             note="Laplacian-variance ratio vs the vector render of the same frame (1.0 = as sharp). Crops T_H3_S42_crop_*.png are for a human look; HIRES stack = house+hedges+drive+plant composited at native 8 px/unit. The bike is outside this frame.")
    save("T_H3_s42_sharpness", r); return r


if __name__ == "__main__":
    import json
    for f in (t_matchcut, t_s42, t_sharp): print(json.dumps(f(), default=str, indent=1)[:2600])
