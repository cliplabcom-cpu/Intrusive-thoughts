"""Gate 3 (BG4): S44 track, S44->S45 continuity, S45 photo-wall move (16:9 + 9:16), room<->macro line weight. Numbers come from camera maths and rendered pixels."""
import os, sys, re, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_common import *
import cv2, svgcam
DW, DM = os.path.join(ART, "ENV-04W"), os.path.join(ART, "ENV-04M")
W_ORDER = ["ENV-04W_L0_wall", "ENV-04W_L1_floor", "ENV-04W_L2_hall_furniture", "ENV-04W_L2b_living_furniture", "PRP-33_chandelier", "ENV-04W_L5_window_frame"]
K = 240 / 1400; WX0 = 2158; WY0 = 558 - (124 + 504) * K
SKY = (207, 224, 230, 255)                          # stand-in for the BG5 view behind the window
JAR_M, CAFE_M, WED_M, FAM_M = (1295, 1240), (1295, 628), (3129, 628), (4963, 628)
Z_MACRO = 1 / K                                     # room zoom at which the room instance equals the macro plate 1:1
def m2r(p): return (WX0 + p[0] * K, WY0 + p[1] * K)  # macro -> room plate coords


def backdrop(w=5900, h=1080): return Layer("sky", w, h, 0, 0, speed=(1, 1), role="BG", image=Image.new("RGBA", (w, h), SKY))


def t_s44():
    Ls = load(DW, 1); lay = [backdrop()] + [Ls[n] for n in W_ORDER]; c0 = (960, 540)
    cam = lambda f: dict(x=960 + 430 * ease(f / 67.2), y=540, z=1, rot=0, c0=c0); cams = [cam(f) for f in range(68)]
    frames = [rend(lay, c, 1) for c in cams]; video(frames, os.path.join(OUT, "T_I1_S44_track.mp4"))
    sheet([frames[i] for i in (0, 8, 24, 36, 48, 67)], [f"S44 t={i/24:.2f}s" for i in (0, 8, 24, 36, 48, 67)], 3, os.path.join(OUT, "T_I1_S44_track_sheet.png"))
    sx = lambda name, x, c: screen_pos(Ls[name], (x, 600), c)[0]
    F, WL = "ENV-04W_L2_hall_furniture", "ENV-04W_L0_wall"
    tro = [(sx(F, 522, c), sx(F, 911, c)) for f, c in enumerate(cams) if 0.3 <= f / 24 <= 1.4]
    mag = [(sx(WL, 1180, c), sx(WL, 1444, c)) for f, c in enumerate(cams) if 1.4 <= f / 24 <= 2.2]
    hook = [sx(WL, 1960, c) for f, c in enumerate(cams) if 2.0 <= f / 24 <= 2.8]; end = cams[-1]
    vx = np.diff([c["x"] for c in cams]) * 24; gaps, _, _ = coverage_gaps([Layer(L.name, L.w, L.h, L.ox, L.oy, L.speed, "cover", image=L.image) for L in (Ls["ENV-04W_L0_wall"], Ls["ENV-04W_L1_floor"])], cams)
    r = dict(test="T-I1 S44 lateral track", frames=68, travel_px=round(cams[-1]["x"] - cams[0]["x"], 1),
             avg_speed_pct_frame_per_s=round(430 / 2.8 / 1920 * 100, 2), peak_speed_pct_frame_per_s=round(float(np.abs(vx).max()) / 1920 * 100, 2),
             storyboard="about 8% of frame width per second, eased at both ends",
             trophy_in_frame_during_0p3_to_1p4=bool(all(a >= 40 and b <= 1880 for a, b in tro)), trophy_screen_x_range=(round(min(a for a, b in tro)), round(max(b for a, b in tro))),
             magazine_in_frame_during_1p4_to_2p2=bool(all(a >= 40 and b <= 1880 for a, b in mag)), magazine_screen_x_at_1p4=tuple(round(v) for v in mag[0]), magazine_screen_x_at_2p2=tuple(round(v) for v in mag[-1]),
             hook_in_right_third_during_2p0_to_2p8=bool(all(h >= 1280 for h in hook)), hook_screen_x_end=round(hook[-1]),
             cabinet_in_left_third_at_end=bool(sx(F, 1052, end) <= 640), cabinet_right_edge_end=round(sx(F, 1052, end)),
             wall_vs_furniture_parallax_drift_px=round(sx(F, 1000, end) - sx(WL, 1000, end), 1), coverage_gap_px=int(gaps),
             shelf_left_end_screen_x_at_end=round(sx(WL, 2230, end)), jar_screen_x_at_end=round(sx(WL, m2r(JAR_M)[0], end)))
    ok = all(r[k] for k in ("trophy_in_frame_during_0p3_to_1p4", "magazine_in_frame_during_1p4_to_2p2", "hook_in_right_third_during_2p0_to_2p8", "cabinet_in_left_third_at_end")) and gaps == 0
    r["verdict"] = "PASS (camera geometry only)" if ok else "FAIL"
    r["not_modelled"] = "son/daughter foreground action, door close, per-beat timing of the BEST COFFEE read; no character art in the frames"
    save("T_I1_S44_track", r); return r, Ls, cams


def ink_frac(a): return float((np.abs(a[..., :3].astype(int) - np.array([0x1B, 0x1B, 0x1F])).max(axis=2) <= 40).mean())


def t_transition(Ls, cams44):
    end = cams44[-1]; c0 = (960, 540); jx, jy = m2r(JAR_M)
    tx = c0[0] + (jx - c0[0]) / 0.92; ty = jy                                  # camera that centres the jar on the wall layer (wall speed .92)
    z1 = Z_MACRO; dx0, dy0 = 1984 - 960, jy - 540                               # jar offset from screen centre at S44 end (px)
    def f(u):
        z = math.exp(math.log(z1) * u); lcx, lcy = jx - dx0 * (1 - u) / z, jy - dy0 * (1 - u) / z   # wall-layer centre that puts the jar at its eased screen spot
        return dict(x=c0[0] + (lcx - c0[0]) / 0.92, y=lcy, z=z, c0=c0)
    n = 12; cams = [f(ease(i / n)) for i in range(n + 1)]
    wall = Ls["ENV-04W_L0_wall"]; jar_x = [screen_pos(wall, (jx, jy), dict(c, rot=0))[0] for c in cams]
    jar_y = [screen_pos(wall, (jx, jy), dict(c, rot=0))[1] for c in cams]; steps = np.abs(np.diff(jar_x))
    fr = [Image.alpha_composite(Image.new("RGBA", (W, H), SKY), Image.open(svgcam.frame(DW, W_ORDER, c, (W, H), 1, os.path.join(OUT, "_t.png"))).convert("RGBA")).convert("RGB") for c in cams]
    video(fr, os.path.join(OUT, "T_I2_S44_to_S45_pushin.mp4"))
    # end frame (room instance at 5.83x, vector) vs the macro plate frame S45 stop 1, both 4K
    room4k = Image.alpha_composite(Image.new("RGBA", (3840, 2160), SKY), Image.open(svgcam.frame(DW, W_ORDER, dict(cams[-1]), (3840, 2160), 2, os.path.join(OUT, "_t.png"))).convert("RGBA")).convert("RGB")
    M = load(DM, 2); mac = rend([M["ENV-04M_macro_photo_wall"]], dict(x=JAR_M[0], y=JAR_M[1], z=1, rot=0, c0=JAR_M), 2).convert("RGB")
    g = lambda im: cv2.GaussianBlur(cv2.cvtColor(np.array(im.resize((1920, 1080), Image.LANCZOS)), cv2.COLOR_RGB2GRAY).astype(np.float32), (0, 0), 2)
    shift, _ = cv2.phaseCorrelate(g(room4k), g(mac)); lowpass_mad = float(np.abs(g(room4k) - g(mac)).mean())
    ir, im_ = ink_frac(np.array(room4k)), ink_frac(np.array(mac))
    ex = Image.new("RGB", (1920, 540)); ex.paste(room4k.resize((960, 540)), (0, 0)); ex.paste(mac.resize((960, 540)), (960, 0)); ex.save(os.path.join(OUT, "T_I2_pushin_end_vs_macro.png"))
    # proposal strip: cross-dissolve the last push-in step into the macro frame (NOT a pass/fail, for a human look)
    cd = [Image.blend(room4k, mac, a).resize((640, 360)) for a in (0, 0.33, 0.66, 1)]; S = Image.new("RGB", (4 * 650, 360), (30, 30, 34)); [S.paste(c, (i * 650, 0)) for i, c in enumerate(cd)]; S.save(os.path.join(OUT, "T_I2_crossdissolve_strip.png"))
    sheet([fr[i] for i in (0, 3, 6, 9, 11, 12)], [f"push-in f{i} z={cams[i]['z']:.2f}" for i in (0, 3, 6, 9, 11, 12)], 3, os.path.join(OUT, "T_I2_pushin_sheet.png"))
    r = dict(test="T-I2 S44->S45 continuity",
             s44_end=dict(cam_x=round(end["x"], 1), shelf_left_screen_x=round(screen_pos(wall, (WX0 + 420 * K, jy), dict(end, rot=0))[0]), jar_screen_x=round(jar_x[0]), frame_width=1920),
             option_1_hard_cut=dict(landmark="jar at the right edge in the last S44 frame (x=%d), centred (x=960) in S45 frame 0; direction +x matches; apparent scale jumps %.2fx" % (round(jar_x[0]), Z_MACRO), verdict="not a match: position and scale both jump at the cut; the storyboard's 'track continues' is only implied"),
             option_2_pushin_within_0p5s=dict(frames=n + 1, jar_screen_x_start=round(jar_x[0]), jar_screen_x_end=round(jar_x[-1]), jar_screen_y_end=round(jar_y[-1]),
                 monotonic_toward_centre=bool((np.diff(jar_x) <= 0.01).all() and (np.diff(jar_y) <= 0.01).all()), max_jar_step_px_per_frame=round(float(steps.max()), 1), zoom_end=round(cams[-1]["z"], 3), timing="uses the storyboard's 0.5 s jar hold, so S45 stays 5.0 s; the jar is read while the camera is still arriving"),
             end_frame_vs_macro_stop1=dict(phase_shift_px_1080p=(round(float(shift[0]), 2), round(float(shift[1]), 2)), lowpass_mean_abs_diff_0_255=round(lowpass_mad, 2),
                 ink_pixel_fraction_room_instance=round(ir, 4), ink_pixel_fraction_macro=round(im_, 4), ink_ratio=round(ir / im_, 2)),
             verdict_geometry="PASS: push-in lands on the macro framing within %.2f px (1080p)" % math.hypot(*shift) if math.hypot(*shift) <= 1.0 else "FAIL: push-in does not land on the macro framing (%.2f px)" % math.hypot(*shift),
             verdict_line_weight="FAIL: the room instance scaled up 5.83x carries %.1fx the ink of the macro plate, so swapping room->macro at the end of a push-in pops the line weight (macro lines are 5/3/2 at 1:1)" % (ir / im_) if ir / im_ > 1.5 else "PASS",
             proposals_not_tested=["swap through a 4-frame cross-dissolve (strip rendered for a human look, not judged)", "hard cut with landmark framing", "push-in built entirely from the macro plate (needs a room-scale macro instance with thin strokes)"],
             decision_needed="user chooses cut vs push-in; no option is applied to the storyboard")
    save("T_I2_S44_S45_transition", r); return r


def stops_path():
    """(t_start, t_end, from, to) segments of the S45 camera in macro units; moves eased (smoothstep)."""
    return [(0, .5, JAR_M, JAR_M), (.5, .7, JAR_M, CAFE_M), (.7, 1.5, CAFE_M, CAFE_M), (1.5, 1.8, CAFE_M, WED_M), (1.8, 3.1, WED_M, WED_M), (3.1, 3.4, WED_M, FAM_M), (3.4, 5.0, FAM_M, FAM_M)]


def pos(t):
    for a, b, p, q in stops_path():
        if a <= t <= b: u = ease((t - a) / (b - a)) if b > a else 1; return (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)
    return FAM_M


def t_photowall():
    M = load(DM, 1); L = M["ENV-04M_macro_photo_wall"]; cover = Layer(L.name, L.w, L.h, L.ox, L.oy, L.speed, "cover", image=L.image)
    cam = lambda p, z=1.0: dict(x=p[0], y=p[1], z=z, rot=0, c0=JAR_M)
    cams = [cam(pos(f / 24)) for f in range(120)]
    frames = [rend([L], c, 1) for c in cams]; video(frames, os.path.join(OUT, "T_I3_S45_photowall_16x9.mp4"))
    px = np.abs(np.diff([c["x"] for c in cams]))
    sidx = [6, 17, 40, 70, 100, 118]; sheet([frames[i] for i in sidx], [f"S45 t={i/24:.2f}s" for i in sidx], 3, os.path.join(OUT, "T_I3_S45_stops_sheet.png"), win916=True)
    mid = 1.65 * 24; blurred = blur(lambda t: rend([L], cam(pos(t / 24)), 1), mid, n=5, shutter=1.0)
    Image.fromarray(np.hstack([np.array(frames[int(mid)].convert("RGB").resize((960, 540))), np.array(blurred.convert("RGB").resize((960, 540)))])).save(os.path.join(OUT, "T_I3_S45_move_sharp_vs_blur.png"))
    # coverage + neighbour check at the stops (16:9 z=1 and 9:16 z=607/1344)
    z916 = 607 / 1344 * 0.95; res = {}
    for name, z, win in (("16x9", 1.0, None), ("9x16", z916, WIN)):
        worst = 0
        for p in (JAR_M, CAFE_M, WED_M, FAM_M):
            a = np.array(render([cover], cam(p, z), (W, H), only={"cover"}).getchannel("A")); a = a if win is None else a[:, win[0]:win[1]]; worst = max(worst, int((a < 250).sum()))
        res[name] = worst
    wid = {k: (1344 * z) / (1920 if k == "16x9" else 607) for k, z in (("16x9", 1.0), ("9x16", z916))}
    vis_w = 1920 / z916; neigh = 490 > (vis_w - 1344) / 2   # gap between photos (macro units) vs margin that the 9:16 window shows beside a photo
    svg = open(os.path.join(DM, "ENV-04M_macro_photo_wall.svg")).read(); caps = sorted({(re.search(r">([^<]+)<", t).group(1), round(0.73 * float(re.search(r'font-size="([\d.]+)"', t).group(1)))) for t in re.findall(r"<text[^>]*>[^<]*</text>", svg)}, key=lambda x: -x[1])
    phone = {"16x9_at_640w": 640 / 1920, "9x16_at_360w": 360 / 607 * z916}
    legible = {k: {s: round(h * v, 1) for s, h in caps} for k, v in phone.items()}
    r = dict(test="T-I3 S45 photo-wall move", frames=120, stops_macro_units=dict(jar=JAR_M, cafe=CAFE_M, wedding=WED_M, family=FAM_M),
             schedule="0-0.5 jar hold; 0.5-0.7 tilt-up (0.2 s, my assumption: the storyboard gives jar 0.5 s + photo 1.0 s = 1.5 s and leaves no time for the tilt); 1.5-1.8 move; 3.1-3.4 move",
             horizontal_move_units=int(WED_M[0] - CAFE_M[0]), tilt_units=int(JAR_M[1] - CAFE_M[1]),
             px_per_frame_avg_move=round((WED_M[0] - CAFE_M[0]) / 7.2, 1), px_per_frame_peak=round(float(px.max()), 1), px_per_frame_3B_reported=397,
             move_as_pct_of_frame_width=round((WED_M[0] - CAFE_M[0]) / 1920 * 100), photo_width_pct_of_16x9_frame=round(wid["16x9"] * 100, 1), photo_width_pct_of_9x16_window=round(wid["9x16"] * 100, 1),
             photo_hold_s=dict(cafe=0.8, wedding=1.3, family=1.6, storyboard_cafe=1.0),
             coverage_gap_px=res, text_cap_height_macro_units=dict(caps), text_cap_height_px_at_phone=legible, neighbour_photo_visible_in_9x16_window=bool(neigh),
             stops_land_on_anchors=bool(all(math.hypot(*(np.array(pos(t)) - np.array(a))) < 1e-6 for t, a in ((.25, JAR_M), (1.0, CAFE_M), (2.5, WED_M), (4.0, FAM_M)))), verdict_motion="PASS (camera geometry)" if all(math.hypot(*(np.array(pos(t)) - np.array(a))) < 1e-6 for t, a in ((.25, JAR_M), (1.0, CAFE_M), (2.5, WED_M), (4.0, FAM_M))) else "FAIL",
             verdict_coverage_16x9="PASS" if res["16x9"] == 0 else "FAIL (%d gap px)" % res["16x9"], verdict_coverage_9x16="PASS" if res["9x16"] == 0 else "FAIL: %d px of the 9:16 window show no wall (macro plate too short above/below at z=%.3f)" % (res["9x16"], z916),
             note="3B reported ~397 px/frame; with the 0.3 s smoothstep move I get avg %.0f and peak %.0f (peak within 5%% of 3B, so 3B most likely quoted a peak). That is ~20%% of the frame width per frame: the move needs motion blur or smear (sharp-vs-blur frame saved). Photo figures are static; the 2-frame wiggle is not modelled." % ((WED_M[0] - CAFE_M[0]) / 7.2, px.max()))
    save("T_I3_S45_photowall", r); return r


if __name__ == "__main__":
    import json
    a, Ls, cams = t_s44(); print(json.dumps(a, default=str, indent=1))
    print(json.dumps(t_transition(Ls, cams), default=str, indent=1)); print(json.dumps(t_photowall(), default=str, indent=1))
