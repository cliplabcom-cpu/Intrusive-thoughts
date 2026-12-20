"""Stage 3D BG4: S45 photo-wall camera timing options + 2-frame life. usage: bg4_photowall_move.py <outdir>
Schedules (s): P = storyboard-faithful holds (jar .5, cafe 1.0) with NO tilt time -> impossible; O1 = 3C (tilt .5-.7, cafe .8); O2 = tilt inside both holds (jar .4, tilt .2, cafe .9); O3 = adds 0.2 s to the shot.
Moves: M1 0.3 s (3C) vs M2 0.5 s (holds shortened)."""
import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "tools3c"))
import t_interior as T
from t_common import *
OUTD = sys.argv[1]; os.makedirs(OUTD, exist_ok=True)
J, C_, Wd, Fm = T.JAR_M, T.CAFE_M, T.WED_M, T.FAM_M
def sched(jar, tilt, cafe, mv1, wed, mv2, fam): 
    t = [0, jar, jar + tilt, jar + tilt + cafe, jar + tilt + cafe + mv1, jar + tilt + cafe + mv1 + wed, jar + tilt + cafe + mv1 + wed + mv2, jar + tilt + cafe + mv1 + wed + mv2 + fam]
    return [(t[0], t[1], J, J), (t[1], t[2], J, C_), (t[2], t[3], C_, C_), (t[3], t[4], C_, Wd), (t[4], t[5], Wd, Wd), (t[5], t[6], Wd, Fm), (t[6], t[7], Fm, Fm)]
OPT = {"O1_3C_tilt_after_jar_cafe_0.8": sched(.5, .2, .8, .3, 1.3, .3, 1.6),
       "O2_tilt_shared_jar_0.4_cafe_0.9": sched(.4, .2, .9, .3, 1.3, .3, 1.6),
       "O3_storyboard_holds_shot_+0.2s": sched(.5, .2, 1.0, .3, 1.3, .3, 1.6),
       "O2m_O2_with_0.5s_moves": sched(.4, .2, .9, .5, 1.15, .5, 1.35)}
def pos(S, t):
    for a, b, p, q in S:
        if a <= t <= b: u = ease((t - a) / (b - a)) if b > a else 1; return (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)
    return Fm
res = {}
for k, S in OPT.items():
    n = int(round(S[-1][1] * 24)); xs = [pos(S, f / 24)[0] for f in range(n + 1)]; v = np.abs(np.diff(xs))
    res[k] = dict(total_s=round(S[-1][1], 2), frames=n, peak_px_per_frame=round(float(v.max())), peak_pct_frame_width_per_frame=round(float(v.max()) / 1920 * 100, 1),
                  frames_over_100px=int((v > 100).sum()), cafe_hold_s=round(S[2][1] - S[2][0], 2), jar_hold_s=round(S[0][1] - S[0][0], 2))
M = load(os.path.join(ART, "..", "art_stage3d", "ENV-04M"), 1); A, B = M["ENV-04M_macro_photo_wall_v2_A"], M["ENV-04M_macro_photo_wall_v2_B"]
def render(S, f):
    p = pos(S, f / 24); return rend([B if (f // 3) % 2 else A], dict(x=p[0], y=p[1], z=1, rot=0, c0=J), 1).convert("RGB")     # 2-frame life on 3s (4 Hz toggle)
S = OPT["O2_tilt_shared_jar_0.4_cafe_0.9"]; n = int(round(S[-1][1] * 24)); fr = [render(S, f) for f in range(n + 1)]
video(fr, os.path.join(OUTD, "BG4_S45_photowall_recommended_O2_16x9.mp4"))
z9 = 607 / 1344 * .95; vid9 = [rend([B if (f // 3) % 2 else A], dict(x=pos(S, f / 24)[0], y=pos(S, f / 24)[1], z=z9, rot=0, c0=J), 1).convert("RGB").crop((656, 0, 1264, 1080)) for f in range(n + 1)]
video(vid9, os.path.join(OUTD, "BG4_S45_photowall_recommended_O2_9x16.mp4"))
# stills at holds + mid-move comparison of M1 vs M2 (same frame fraction)
Sm = OPT["O2m_O2_with_0.5s_moves"]
mid1 = render(S, int(round((S[3][0] + S[3][1]) / 2 * 24))); mid2 = render(Sm, int(round((Sm[3][0] + Sm[3][1]) / 2 * 24)))
holds = [fr[int(S[i][0] * 24 + 1)] for i in (0, 2, 4, 6)]
sheet(holds + [mid1, mid2], ["jar hold", "cafe hold", "wedding hold", "family hold", "mid move 0.3 s (peak %d px/f)" % res["O2_tilt_shared_jar_0.4_cafe_0.9"]["peak_px_per_frame"], "mid move 0.5 s (peak %d px/f)" % res["O2m_O2_with_0.5s_moves"]["peak_px_per_frame"]], 3, os.path.join(OUTD, "BG4_S45_photowall_holds_and_moves_sheet.png"), win916=True)
# timing chart
Z = Image.new("RGB", (1500, 60 + 70 * len(OPT)), (24, 24, 28)); d = ImageDraw.Draw(Z); cols = [(90, 120, 200), (230, 190, 70), (110, 200, 120), (200, 110, 170), (220, 120, 90), (120, 200, 200), (180, 180, 180)]
for i, (k, Sx) in enumerate(OPT.items()):
    y = 40 + i * 70; d.text((10, y - 22), f"{k}   total {res[k]['total_s']} s, peak {res[k]['peak_px_per_frame']} px/frame, frames>100px/f: {res[k]['frames_over_100px']}", font=font(18), fill=(255, 255, 255))
    for j, (a, b, _, _) in enumerate(Sx): d.rectangle([20 + a * 250, y, 20 + b * 250, y + 30], fill=cols[j], outline=(0, 0, 0)); d.text((24 + a * 250, y + 6), ["jar", "tilt", "cafe", "mv", "wed", "mv", "fam"][j], font=font(14), fill=(0, 0, 0))
Z.save(os.path.join(OUTD, "BG4_S45_timing_options.png"))
json.dump(res, open(os.path.join(OUTD, "BG4_S45_timing_results.json"), "w"), indent=1); print(json.dumps(res, indent=1))
