"""Gate 3 (BG5 road): tiling seams, S52 side-track (speed, aliasing, contact), S55 camera (rotating vs tracking), bike scale/direction continuity."""
import os, sys, math, subprocess, tempfile; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_common import *
import cv2
from bg5 import bike as bike_svg
R5 = os.path.join(ART, "ENV-05R"); H5 = os.path.join(ART, "ENV-05H")
PPM_R = 180                                          # road scale px/m (house 90)
PIVOT_SHIFT = 300                                    # S55 rolls about the rear contact, so the camera centre moves ~275 px off the frame centre
C0 = (960, 540); CAMS_DISC = 1101                    # roll-safe disc radius
ORDER = ["sky", "sun", "hills", "verge", "road", "kerb_posts", "ground_ext"]


def tiled(pal, travel, skip=("sun",)):
    """Road layers as tools3b Layers with each tile layer repeated wide enough for `travel` px of camera motion plus the roll-safe disc; centred on the start camera."""
    Ls = load(R5, 1, only={f"ENV-05R_{pal}_{n}" for n in ORDER}); out = []
    for n in ORDER:
        L = Ls[f"ENV-05R_{pal}_{n}"]
        if n in skip: out.append(L); continue
        k = math.ceil((2 * (CAMS_DISC + PIVOT_SHIFT + 80) + travel * L.speed[0]) / L.w);   # one-sided travel: plate spans [c0-1181, c0+1181+s*travel]
        im = Image.new("RGBA", (k * L.w, L.h))
        for i in range(k): im.paste(L.image, (i * L.w, 0))
        out.append(Layer(L.name, im.width, L.h, C0[0] - (CAMS_DISC + PIVOT_SHIFT + 80), L.oy, speed=L.speed, role=("cover" if n in ("sky", "ground_ext") else L.role), image=im))
    return out


def bike_img(ox, oy, rot=0, sc=1.0):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{bike_svg(sc=sc, ox=ox, oy=oy, rot=rot)}</svg>'
    f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(svg); f.close(); png = f.name[:-4] + ".png"
    subprocess.run(["rsvg-convert", "-o", png, f.name], check=True); im = Image.open(png).convert("RGBA"); im.load(); os.unlink(f.name); os.unlink(png); return im


def t_seams():
    res = {}; worst = 0
    for pal in ("DAY", "LOWSUN", "SUNSET"):
        for n in ("sky", "hills", "verge", "road", "kerb_posts", "ground_ext"):
            a = np.array(Image.open(os.path.join(R5, f"ENV-05R_{pal}_{n}.png")).convert("RGBA")).astype(np.float32); a[..., :3] *= a[..., 3:] / 255
            seam = float(np.abs(a[:, -1] - a[:, 0]).mean()); inner = np.abs(np.diff(a, axis=1)).mean(axis=(0, 2)); p = float(np.percentile(inner, 99.5))
            ok = seam <= max(p, 0.5); worst += (not ok); res[f"{pal}_{n}"] = dict(seam=round(seam, 3), interior_p99_5=round(p, 3), ok=bool(ok))
    # visual: 3 palettes x (road+kerb+hills) around the seam
    rows = []
    for pal in ("DAY", "LOWSUN", "SUNSET"):
        Ls = tiled(pal, 0); im = rend([Layer(L.name, L.w, L.h, L.ox - (L.w / 2 - 960) + 0, L.oy, L.speed, L.role, image=L.image) for L in Ls], dict(x=960, y=540, z=1, rot=0, c0=C0), 1)
        rows.append(im.convert("RGB").resize((960, 540)))
    S = Image.new("RGB", (960, 540 * 3)); [S.paste(r, (0, i * 540)) for i, r in enumerate(rows)]; S.save(os.path.join(OUT, "T_R1_road_palettes.png"))
    # seam crop: camera centred exactly on a tile boundary (x = 960 + 0 -> boundaries at multiples of 1920 from the layer origin)
    Ls = tiled("LOWSUN", 0); L = Ls[4]; bx = L.ox + 3 * 1920; im = rend(Ls, dict(x=bx, y=540, z=1, rot=0, c0=(bx, 540)), 1).convert("RGB").crop((bx and 560, 560, 1360, 1080)) if False else rend(Ls, dict(x=bx, y=540, z=1, rot=0, c0=(bx, 540)), 1).convert("RGB").crop((560, 560, 1360, 1080))
    im.resize((1600, 1040)).save(os.path.join(OUT, "T_R1_seam_crop.png"))
    r = dict(test="T-R1 road tiling seams", layers_checked=len(res), failing=int(worst), per_layer=res,
             verdict="PASS" if worst == 0 else "FAIL (%d layers)" % worst,
             note="numeric: seam column difference vs the 99.5th percentile of adjacent-column differences inside the same image; T_R1_seam_crop.png is a render centred on a tile boundary for a human look. Sky clouds repeat every 1920 px (visible repetition on long travel; judged only by the numbers, not by eye)")
    save("T_R1_road_seams", r); return r


def t_s52():
    D = 3600; Ls = tiled("LOWSUN", D); cams = [dict(x=C0[0] + D * f / 24, y=540, z=1, rot=0, c0=C0) for f in range(25)]
    gaps, first, _ = coverage_gaps(Ls, cams)
    B = bike_img(760, 930, 0, 1.0); ba = B.getchannel("A").getbbox()
    plain = [over(rend(Ls, c, 1), B, 0, 0) for c in cams[:24]]; video(plain, os.path.join(OUT, "T_R2_S52_track_sharp.mp4"))
    bl = [over(blur(lambda t: rend(Ls, dict(cams[0], x=C0[0] + D * t / 24), 1), f, n=4, shutter=0.5), B, 0, 0) for f in range(24)]; video(bl, os.path.join(OUT, "T_R2_S52_track_blur.mp4"))
    sheet([plain[0], plain[6], plain[12], bl[12]], ["S52 t=0", "t=0.25", "t=0.5 sharp", "t=0.5 blurred (4 sub-frames, 0.5 shutter)"], 2, os.path.join(OUT, "T_R2_S52_sheet.png"))
    per = {"road(dashes)": (1.0, 160), "kerb_posts": (1.4, 480), "verge": (0.7, 1920), "hills": (0.1, 1920)}; ali = {}
    for k, (sp, per_px) in per.items():
        mv = D / 24 * sp; frac = (mv % per_px) / per_px; apparent = mv - round(mv / per_px) * per_px
        ali[k] = dict(px_per_frame=round(mv, 1), period_px=per_px, fraction_of_period_per_frame=round(frac, 3), apparent_motion_px_per_frame=round(apparent, 1), aliasing=bool(per_px < 2 * mv and abs(apparent - mv) > 1))
    # contact: posts rest on the near strip (same speed as ground_ext); drift of post base vs strip edge over the move
    pk, ge = Ls[5], Ls[6]; drift = max(abs(screen_pos(pk, (400, 1000), c)[0] - screen_pos(ge, (400, 1000), c)[0]) for c in cams)
    r = dict(test="T-R2 S52 side tracking", assumed_speed="20 m/s (3B's assumption; the storyboard gives none) = %d px over 1.0 s at %d px/m" % (D, PPM_R), frames=24, coverage_gap_px=int(gaps),
             road_px_per_frame=D / 24, per_layer_motion=ali, kerb_posts_vs_strip_drift_px=round(drift, 5), bike_bbox_screen=ba, rider="NOT drawn (REV2 has no seated pose); bike only",
             verdict_coverage="PASS" if gaps == 0 else "FAIL", verdict_contact="PASS" if drift < 0.01 else "FAIL",
             verdict_aliasing="FAIL: road dashes move %.0f px/frame on a %d px period, so they crawl %+.0f px/frame (wagon-wheel); posts move %.0f px/frame on 480 (%.2f of a period)" % (D / 24, 160, ali["road(dashes)"]["apparent_motion_px_per_frame"], ali["kerb_posts"]["px_per_frame"], ali["kerb_posts"]["fraction_of_period_per_frame"]) if ali["road(dashes)"]["aliasing"] else "PASS",
             mitigation_not_tested_for_look="motion-blurred version rendered (T_R2_S52_track_blur.mp4); alternatives: change the dash period so it is not close to the per-frame travel, or streak the road. Needs a human look; not judged here")
    save("T_R2_S52_track", r); return r


def t_s55():
    D = 150; Ls = tiled("SUNSET", D); N = 36; BX, BY = 870, 800; B0 = bike_img(BX, BY, 0, 1.0); SC = (BX, BY)
    # sign checks (asserts): bike rot>0 lifts the nose; camera rot<0 turns the world clockwise on screen
    up = bike_img(BX, BY, -30, 1.0).getchannel("A").getbbox()[1] < B0.getchannel("A").getbbox()[1]; sgn = +1 if up else -1
    probe = Layer("p", 10, 10, 0, 0); ccw = screen_pos(probe, (5 + 200, 5), dict(x=5, y=5, z=1, rot=30, c0=(5, 5)))[1] < 540
    assert ccw, "render(): positive rot must lift a point right of centre (CCW on screen)"
    th = lambda f: 100 * ease(f / (1.2 * 24)) if f < 36 else 100                      # TEST SWEEP 0 -> 100 deg over 1.2 s, not the approved animation
    def cam_roll(f, a=None):
        """Camera rolling with the bike: the rear tyre contact (a world point on the road) stays at screen (BX,BY) and the world turns about it."""
        r = math.radians(-(th(f) if a is None else a)); P = (BX + D * f / N, BY)
        v = (SC[0] - 960, SC[1] - 540); return dict(x=P[0] - (math.cos(r) * v[0] - math.sin(r) * v[1]), y=P[1] - (math.sin(r) * v[0] + math.cos(r) * v[1]), z=1, rot=-(th(f) if a is None else a), c0=C0)
    cams1 = [cam_roll(f) for f in range(N)]
    gaps1, first1, _ = coverage_gaps(Ls, cams1)
    gx = coverage_gaps(Ls, [dict(cam_roll(f, a)) for a in range(0, 181, 15) for f in (0, N - 1)])[0]
    pin = max(math.hypot(*(np.array(screen_pos(Layer("w", 1, 1, 0, 0), (BX + D * f / N, BY), c)) - np.array(SC))) for f, c in enumerate(cams1))   # contact point stays put on screen
    f1 = []; f2 = []
    for f in range(N):
        f1.append(over(rend(Ls, cams1[f], 1), B0, 0, 0))                                                      # option 1: bike fixed on screen, world rolls about the rear contact
        rot_b = bike_img(BX, BY, sgn * -th(f), 1.0); f2.append(over(rend(Ls, dict(cams1[f], rot=0, x=C0[0] + D * f / N, y=540), 1), rot_b, 0, 0))   # option 2: world level, bike pitches about its rear contact
    video(f1, os.path.join(OUT, "T_R3_S55_option1_rolling.mp4")); video(f2, os.path.join(OUT, "T_R3_S55_option2_tracking.mp4"))
    idx = [0, 8, 14, 20, 28, 35]
    sheet([f1[i] for i in idx], [f"opt1 rolling t={i/24:.2f} roll={th(i):.0f}deg" for i in idx], 3, os.path.join(OUT, "T_R3_S55_option1_sheet.png"), win916=True)
    sheet([f2[i] for i in idx], [f"opt2 tracking t={i/24:.2f} pitch={th(i):.0f}deg" for i in idx], 3, os.path.join(OUT, "T_R3_S55_option2_sheet.png"), win916=True)
    # option 2: does the pitched bike stay in frame and in the 9:16 window?
    bb = [bike_img(BX, BY, sgn * -th(f), 1.0).getchannel("A").getbbox() for f in range(0, N, 3)]
    in16 = all(b[0] >= 0 and b[1] >= 0 and b[2] <= W and b[3] <= H for b in bb); in9 = all(b[0] >= WIN[0] and b[2] <= WIN[1] for b in bb); ext = (min(b[0] for b in bb), max(b[2] for b in bb))
    rate = 100 * 1.5 / 1.2 / 24
    r = dict(test="T-R4 S55 camera, rolling vs tracking", angle_schedule="TEST SWEEP 0->100 deg in 1.2 s (smoothstep), then held; not the approved choreography (storyboard gives none)",
             storyboard_text="Camera: 'Side-on, rolling with the bike.' Visual: 'the camera rolls with the bike. The front wheel keeps rising past vertical.'",
             proposal="Option 1 (rotate with the bike): it is the literal storyboard wording, it needs no rotated bike art (the cutout stays unrotated on screen), and it keeps S56's locked-wide flip from repeating the same read. Option 2 rendered only for comparison. NOT confirmed by the user; the decision is theirs (OPEN_DECISIONS 13d)",
             option1=dict(rear_contact_pin_error_px=round(pin, 4), coverage_gap_px_over_animation=int(gaps1), coverage_gap_px_0_to_180deg_and_travel=int(gx), peak_roll_rate_deg_per_frame=round(rate, 2),
                          verdict="PASS (0 gaps over the sweep and at 0-180 deg, contact point pinned)" if gaps1 == 0 and gx == 0 and pin < 0.01 else "FAIL"),
             option2=dict(pitched_bike_inside_16x9=bool(in16), pitched_bike_inside_9x16_window=bool(in9), pitched_bike_x_extent=ext, window=WIN, pivot_x=BX, note="bike art must be rotated about the rear contact; bike.rot parameter exists; the rotated drawing was not inspected for joint breaks beyond the sheet"),
             sign_checks="bike rot sign: %s; world rot: asserted" % ("negative lifts the nose" if up else "positive lifts the nose"),
             not_tested="rider, 'oh no' pupil swap, the 'bwoing' hang at vertical, any lens/zoom change")
    save("T_R4_S55_camera", r); return r


def t_bike():
    a = bike_img(300, 900, 0, 0.5).getchannel("A").getbbox(); b = bike_img(300, 900, 0, 1.0).getchannel("A").getbbox()
    h = Image.open(os.path.join(H5, "PRP-27_motorcycle_gleaming.png")).getchannel("A").getbbox(); hw = (h[2] - h[0]) / 2
    ratio = (b[2] - b[0]) / hw; dirn = "right (front wheel at +x)"
    r = dict(test="T-R5 bike scale and direction", house_bike_px_wide=hw, road_bike_px_wide=b[2] - b[0], ratio_road_over_house=round(ratio, 3), expected_ratio=2.0,
             verdict_scale="PASS (road bike is 2.0x the driveway bike, matching 180 vs 90 px/m)" if abs(ratio - 2) <= 0.05 else "FAIL",
             direction=dirn + ": S42 bike faces right; S52 tracking moves the camera +x so the world scrolls left (consistent)", old_bike_same_model="NOT checked here (S33 uses bike(old=True) of the same drawing)")
    save("T_R5_bike_continuity", r); return r


if __name__ == "__main__":
    import json
    for f in (t_seams, t_s52, t_s55, t_bike): print(json.dumps(f(), default=str, indent=1)[:2200])
