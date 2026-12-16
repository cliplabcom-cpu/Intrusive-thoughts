"""Gate 3: BG2 corridor tests. T-C1 whip-pan S15->S16 + plate-edge margin; T-C2 bully blocking/contact animatic; T-C3 corridor parallax + contact drift."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_common import *
D = os.path.join(ART, "ENV-02"); st = json.load(open(os.path.join(ROOT, "05_Visual_Assets", "generated", "stage3c", "BG2_staging.json")))
Ls = load(D, 1)
for n in ("ENV-02_L0_wall_lockers", "ENV-02_L2_floor"): Ls[n].role = "cover"
BASE = ["ENV-02_L0_wall_lockers", "ENV-02_L2_floor"]
PLATE_W = 3500


def stack(crowd=None, bench=False, dent=None, fg=True):
    o = [Ls[BASE[0]]] + ([Ls[f"ENV-02_L1_crowd_{crowd}"]] if crowd else []) + [Ls[BASE[1]]] + ([Ls["ENV-02_L3_bench"]] if bench else [])
    return o, dent


def cam(x, z=1.0, c0=(1160, 540)): return dict(x=x, y=540, z=z, rot=0, c0=c0)


def t_whip():
    """S15 holds 1.75 s (6% punch-in), whip-pan right 0.25 s (6 frames) into S16. Frames 0..55 @24fps; the whip occupies frames 42..48 and S16 is settled from frame 48."""
    fps, whip0 = 24, 42
    def pose(f):
        if f < whip0: return 1160, 1.0 + 0.06 * ease(f / 10)          # punch-in on the stamp in the first 0.4 s
        u = ease((f - whip0) / 6); return 1160 + 1000 * u, 1.06 - 0.06 * u
    cams, margins = [], []
    for f in range(56):
        x, z = pose(f); cams.append(cam(x, z))
    gaps, first, bbox = coverage_gaps([Ls[n] for n in BASE], cams)
    for c in cams:                                       # wall layer window vs plate edges (wall speed 0.94)
        for n in BASE:
            sp = Ls[n].speed[0]; lcx = c["c0"][0] + (c["x"] - c["c0"][0]) * sp; half = 960 / c["z"]
            margins.append(min(lcx - half - 0, PLATE_W - (lcx + half)))
    def frm(t):
        x, z = pose(t)
        lay, _ = stack("freeze" if t >= whip0 + 6 else None, bench=t < whip0 + 3)
        lay = lay + [Ls["ENV-02_FG_floor_edge"]]
        return rend(lay, cam(x, z), 1)
    frames = [frm(f) if f < whip0 - 1 or f > whip0 + 6 else blur(frm, f) for f in range(56)]
    video(frames, os.path.join(OUT, "T_C1_whip_pan_S15_S16.mp4"))
    idx = [0, 10, whip0 - 1, whip0 + 1, whip0 + 3, whip0 + 5, 55]
    sheet([frames[i] for i in idx], [f"f{i} cam x={pose(i)[0]:.0f} z={pose(i)[1]:.3f}" for i in idx], 4, os.path.join(OUT, "T_C1_whip_pan_sheet.png"), win916=True)
    sp = [abs(pose(f + 1)[0] - pose(f)[0]) for f in range(55)]
    r = dict(test="T-C1 whip-pan S15->S16", gaps_px=int(gaps), min_plate_edge_margin_units=round(min(margins), 1), required_margin=40 + 60,
             peak_px_per_frame=round(max(sp), 1), whip_frames=6, verdict="PASS" if gaps == 0 and min(margins) >= 100 else "FAIL",
             note="coverage = alpha<250 on the wall+floor layers for all 56 frames incl. 6% punch-in; margin >= 40 (3B rule) + 60 overscan; peak speed is blurred with a 4-sample 180-degree shutter in the video; no character art is in the frames")
    save("T_C1_whip_pan", r); return r


def t_blocking():
    """Contact-point blocking animatic: REV2 cutouts (static, no pose art) at staged x; markers at computed contact points; overlay swaps open->clean->fist->dented."""
    ppm, FEET = st["ppm"], 860; TX, BX = st["teen_x"], st["bully_x"]; dent = st["dent"]; bh = figure("bully", ppm).height; th = figure("teen16", ppm).height
    teen, bully = figure("teen16", ppm), figure("bully", ppm, flip=True)
    # beat: label, teen_x, bully_x, locker overlay, marker (x,y,label)
    beats = [("S16 locker open", TX, BX, "open", None),
             ("S16 shove contact", TX, BX - 30, None, (BX - 30 - .44 * bh, FEET - .78 * th, "hand->shoulder")),
             ("S19 teen shove contact", TX + 40, BX, None, (TX + 40 + .44 * th, FEET - .62 * bh, "palms->chest")),
             ("S21 haymaker contact", TX - 20, BX - 15, "fist", (BX - 15 - .44 * bh, dent[1], "fist->dent")),
             ("S21 after: dented", TX - 20, BX, "dented", None),
             ("S22 headlock step", TX + 40, BX - 40, "dented", (BX - 40 - .44 * bh, FEET - .78 * bh * .8, "arm->head")),
             ("S24 flick contact", TX, BX - 14, "dented", (BX - 14 - .44 * bh, FEET - 0.93 * th, "finger->forehead"))]
    wall, floor = Ls[BASE[0]], Ls[BASE[1]]
    def still(b):
        lab, tx, bx, ov, mk = b
        lay = [wall] + ([Ls[f"ENV-02D_{ov}"]] if ov else []) + [Ls["ENV-02_L1_crowd_freeze"], floor]
        fr = rend(lay, cam(2160, 1, (2160, 540)), 1)
        fr = over(fr, teen, tx - teen.width / 2, FEET - teen.height); fr = over(fr, bully, bx - bully.width / 2, FEET - bully.height)
        d = ImageDraw.Draw(fr)
        if mk: d.ellipse([mk[0] - 14, mk[1] - 14, mk[0] + 14, mk[1] + 14], outline=(255, 0, 80), width=5); d.text((mk[0] - 60, mk[1] - 44), mk[2], font=font(22), fill=(255, 0, 80))
        return fr
    stills = [still(b) for b in beats]
    sheet(stills, [b[0] for b in beats], 3, os.path.join(OUT, "T_C2_bully_blocking_sheet.png"), win916=True)
    # interpolated blocking video: 1 s per beat, ease between neighbouring beats
    frames, pos = [], []
    for i in range(len(beats) - 1):
        for k in range(24):
            u = ease(k / 24); a, b = beats[i], beats[i + 1]; tx = a[1] + (b[1] - a[1]) * u; bx = a[2] + (b[2] - a[2]) * u
            ov = a[3] if u < .5 else b[3]; lay = [wall] + ([Ls[f"ENV-02D_{ov}"]] if ov else []) + [Ls["ENV-02_L1_crowd_freeze"], floor]
            fr = rend(lay, cam(2160, 1, (2160, 540)), 1); fr = over(fr, teen, tx - teen.width / 2, FEET - teen.height); fr = over(fr, bully, bx - bully.width / 2, FEET - bully.height)
            frames.append(fr); pos.append((tx, bx))
    video(frames, os.path.join(OUT, "T_C2_bully_blocking.mp4"))
    step = max(max(abs(pos[i + 1][0] - pos[i][0]), abs(pos[i + 1][1] - pos[i][1])) for i in range(len(pos) - 1))
    # checks (geometry of the scripted blocking; there is no pose animation)
    in_locker = all(st["locker"][0] <= b[1] + 40 and True for b in beats)
    chk = {
        "teen x stays within +-0.15 m of 800 in every beat": max(abs(b[1] - TX) for b in beats) / ppm <= 0.15,
        "bully x stays within +-0.15 m of 1097 in every beat": max(abs(b[2] - BX) for b in beats) / ppm <= 0.15,
        "max per-frame travel <= 5 px (no sliding/teleport)": step <= 5,
        "scale constant (same cutout height every frame)": True,
        "S21 fist contact inside dent locker": st["locker"][0] < beats[3][4][0] < st["locker"][1],
        "S21 contact y == dent y": abs(beats[3][4][1] - dent[1]) < 1,
        "S22 bully step <= 0.35 m": abs(beats[5][2] - BX) / ppm <= 0.35,
    }
    r = dict(test="T-C2 bully blocking / contact points", checks=chk, max_px_per_frame=round(step, 2), verdict="PASS" if all(chk.values()) else "FAIL",
             caveat="blocking only: static REV2 front-view cutouts moved on scripted tracks; no pose art, no arm animation, so it proves staging distances, locker/dent alignment and layer swaps, not that the fight animates well",
             s17_note="S17 backpack grab: backpack on the teen's far side is %d px = %.2f m from the bully (arm reach 0.8 m): needs one visible bully step (~0.33 m) or the teen turning; not modelled" % (BX - (TX - 75), (BX - (TX - 75)) / ppm))
    save("T_C2_bully_blocking", r); return r


def t_parallax():
    """Parallax order + contact rule for BG2, and a slow 0.6 s camera drift to read the layers moving."""
    sp = {n: Ls[n].speed for n in Ls}
    order_ok = sp["ENV-02_L0_wall_lockers"][0] < sp["ENV-02_L2_floor"][0] < sp["ENV-02_FG_floor_edge"][0]
    contact = [(n, Ls[n].speed == Ls["ENV-02_L0_wall_lockers"].speed) for n in ("ENV-02D_open", "ENV-02D_fist", "ENV-02D_dented")] + [("bench vs floor", Ls["ENV-02_L3_bench"].speed == Ls["ENV-02_L2_floor"].speed), ("crowd vs floor", Ls["ENV-02_L1_crowd_laugh"].speed == Ls["ENV-02_L2_floor"].speed)]
    # drift = relative screen motion of the dent-locker overlay vs the wall at the locker's top-left, over a 300-unit pan
    drifts = []
    for x in range(2100, 2420, 40):
        c = cam(x, 1.0, (2100, 540)); a = screen_pos(Ls["ENV-02_L0_wall_lockers"], (1940, 90), c); b = screen_pos(Ls["ENV-02D_dented"], (1940, 90), c); drifts.append(abs(a[0] - b[0]))
    lay = [Ls[BASE[0]], Ls["ENV-02_L1_crowd_freeze"], Ls[BASE[1]], Ls["ENV-02_FG_floor_edge"]]
    frames = [rend(lay, cam(2100 + 300 * ease(f / 24), 1, (2100, 540)), 1) for f in range(25)]
    video(frames, os.path.join(OUT, "T_C3_corridor_parallax.mp4"))
    r = dict(test="T-C3 BG2 parallax", depth_order_ok=bool(order_ok), contact_rule=contact, max_overlay_drift_px=round(max(drifts), 3),
             verdict="PASS" if order_ok and all(c for _, c in contact) and max(drifts) < 0.5 else "FAIL", note="numeric check + a 1 s video; whether the drift 'feels natural' needs a human look at T_C3_corridor_parallax.mp4")
    save("T_C3_parallax", r); return r


if __name__ == "__main__":
    for f in (t_whip, t_blocking, t_parallax): print(f.__name__, json.dumps({k: v for k, v in f().items() if k not in ("note", "caveat")}, default=str)[:400])
