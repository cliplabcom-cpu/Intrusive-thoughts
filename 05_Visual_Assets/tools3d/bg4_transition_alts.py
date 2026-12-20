"""Stage 3D BG4: S44->S45 transition alternatives, each rendered as a 24 fps clip + a strip, with measured numbers.
A hard cut | B 6-frame cross-dissolve | C constant-ink vector push-in (12 f) then invisible swap to the macro plate | D macro plate stand-in at room framing (coverage check only)
usage: bg4_transition_alts.py <outdir>"""
import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "tools3c"))
import t_interior as T
from t_common import *
import svgcam_ink as S, cv2
OUTD = sys.argv[1]; os.makedirs(OUTD, exist_ok=True); T.OUT = OUTD
SKY = T.SKY; c0 = (960, 540); jx, jy = T.m2r(T.JAR_M)
Ls = T.load(T.DW, 1); lay = [T.backdrop()] + [Ls[n] for n in T.W_ORDER]
def room(cam): return rend(lay, cam, 1).convert("RGB")
cams44 = [dict(x=960 + 430 * ease(f / 67.2), y=540, z=1, rot=0, c0=c0) for f in range(68)]
tail = [room(c) for c in cams44[56:68]]; s44_end = tail[-1]
M = load(os.path.join(ART, "..", "art_stage3d", "ENV-04M"), 1)
mac_plate = M["ENV-04M_macro_photo_wall_v2_A"]
mac = rend([mac_plate], dict(x=T.JAR_M[0], y=T.JAR_M[1], z=1, rot=0, c0=T.JAR_M), 1).convert("RGB")
hold = [mac] * 14
# A hard cut
A = tail + hold
# B cross-dissolve 6 frames
B = tail + [Image.blend(s44_end, mac, (i + 1) / 7) for i in range(6)] + hold
# C constant-ink push-in
z1 = T.Z_MACRO; dx0, dy0 = 1984 - 960, jy - 540
def camC(u):
    z = math.exp(math.log(z1) * u); lcx, lcy = jx - dx0 * (1 - u) / z, jy - dy0 * (1 - u) / z
    return dict(x=c0[0] + (lcx - c0[0]) / 0.92, y=lcy, z=z, c0=c0)
def vec(cam, ink=True, size=(1920, 1080), ppu=1):
    p = S.frame(T.DW, T.W_ORDER, cam, size, ppu, os.path.join(OUTD, "_v.png"), ink=ink)
    return Image.alpha_composite(Image.new("RGBA", size, SKY), Image.open(p).convert("RGBA")).convert("RGB")
n = 12; camsC = [camC(ease(i / n)) for i in range(n + 1)]
pushC = [vec(c) for c in camsC]; pushOld = [vec(c, ink=False) for c in (camsC[0], camsC[6], camsC[12])]
C = tail[:-1] + pushC + hold
# metrics
g = lambda im: cv2.GaussianBlur(cv2.cvtColor(np.array(im.resize((1920, 1080))), cv2.COLOR_RGB2GRAY).astype(np.float32), (0, 0), 2)
end4k = vec(camsC[-1], True, (3840, 2160), 2); M2 = load(os.path.join(ART, "..", "art_stage3d", "ENV-04M"), 2); mac4k = rend([M2["ENV-04M_macro_photo_wall_v2_A"]], dict(x=T.JAR_M[0], y=T.JAR_M[1], z=1, rot=0, c0=T.JAR_M), 2).convert("RGB")
shift, _ = cv2.phaseCorrelate(g(end4k), g(mac4k)); mad = float(np.abs(g(end4k) - g(mac4k)).mean())
ink = lambda im: T.ink_frac(np.array(im)); ratio = ink(pushC[-1]) / ink(mac)
start_diff = float(np.abs(np.array(pushC[0]).astype(int) - np.array(room(cams44[-1])).astype(int)).mean())
wid = lambda im: ink(im)
inkseries = [round(ink(f) / ink(mac), 2) for f in pushC]; inkold = [round(ink(f) / ink(mac), 2) for f in pushOld]
# D macro plate standing in at room framing (z=K): coverage of the S44 end frame's content
D_cam = dict(x=T.JAR_M[0] + (960 - 0) * 0 , y=T.JAR_M[1], z=T.K * 1.0, rot=0, c0=T.JAR_M)
macK = rend([mac_plate], dict(x=T.JAR_M[0] - (1984 - 960) / T.K, y=jy / 1 * 0 + T.JAR_M[1] - (jy - 540) / T.K * 0, z=T.K, rot=0, c0=T.JAR_M), 1).convert("RGB")
Dmad = float(np.abs(g(macK) - g(s44_end)).mean())
for name, fr in (("A_hard_cut", A), ("B_cross_dissolve_6f", B), ("C_ink_matched_pushin_12f", C)): video(fr, os.path.join(OUTD, f"BG4_S44-S45_{name}.mp4"))
def strip(frames, idx, labels, path):
    w = 480; h = 270; Z = Image.new("RGB", (len(idx) * (w + 6), h + 30), (24, 24, 28)); d = ImageDraw.Draw(Z)
    for k, (i, l) in enumerate(zip(idx, labels)): Z.paste(frames[i].resize((w, h)), (k * (w + 6), 30)); d.text((k * (w + 6) + 4, 5), l, font=font(16), fill=(255, 255, 255))
    Z.save(path)
strip(A, [10, 11, 12, 13], ["A  last S44", "A  last S44", "A  first S45 (CUT)", "A  S45 hold"], os.path.join(OUTD, "BG4_S44-S45_A_strip.png"))
strip(B, [11, 12, 14, 16, 18, 20], ["B f0", "B d1/7", "B d3/7", "B d5/7", "B d6/6", "B macro"], os.path.join(OUTD, "BG4_S44-S45_B_strip.png"))
strip(C, [11, 12, 14, 16, 20, 23, 24], ["C S44 end", "C z=%.2f" % camsC[1]["z"], "C z=%.2f" % camsC[3]["z"], "C z=%.2f" % camsC[5]["z"], "C z=%.2f" % camsC[9]["z"], "C z=%.2f (end)" % camsC[12]["z"], "C macro plate (swap)"], os.path.join(OUTD, "BG4_S44-S45_C_strip.png"))
# ink compare picture: old scaled-ink push-in vs constant-ink at 3 stages, plus macro
Z = Image.new("RGB", (3 * 640 + 20, 2 * 360 + 40 + 360), (24, 24, 28)); d = ImageDraw.Draw(Z)
for k, (a, b) in enumerate(zip(pushOld, [pushC[0], pushC[6], pushC[12]])):
    Z.paste(a.resize((640, 360)), (k * 650, 30)); Z.paste(b.resize((640, 360)), (k * 650, 430)); d.text((k * 650 + 4, 5), f"OLD scaled-ink  stage {k}", font=font(18), fill=(255, 160, 160)); d.text((k * 650 + 4, 405), f"NEW constant-ink  stage {k}", font=font(18), fill=(160, 255, 160))
Z.save(os.path.join(OUTD, "BG4_S44-S45_ink_old_vs_new.png"))
Image.fromarray(np.hstack([np.array(end4k.resize((960, 540))), np.array(mac4k.resize((960, 540)))])).save(os.path.join(OUTD, "BG4_S44-S45_C_end_vs_macro.png"))
macK.save(os.path.join(OUTD, "BG4_S44-S45_D_macro_stand_in_at_room_framing.png"))
r = dict(test="BG4 S44-S45 alternatives (Stage 3D)", status="TESTED (geometry + pixels). Visual choice = APPROVAL REQUIRED",
         C_end_frame_vs_macro_plate=dict(phase_shift_px_1080p=[round(float(shift[0]), 2), round(float(shift[1]), 2)], lowpass_mean_abs_diff_0_255=round(mad, 2), ink_ratio_end_over_macro=round(ratio, 3)),
         C_ink_ratio_vs_macro_by_frame_constant_ink=inkseries, ink_ratio_old_scaled_ink_frames_0_6_12=inkold, C_first_frame_vs_normal_S44_end_mean_abs_diff=round(start_diff, 3),
         D_macro_plate_stand_in_mean_abs_diff_vs_S44_end=round(Dmad, 2), clips=dict(A="hard cut", B="6-frame cross-dissolve (0.25 s)", C="12-frame constant-ink push-in + swap at the matching frame"))
assert ratio < 1.25 and math.hypot(*shift) <= 1.0, r
json.dump(r, open(os.path.join(OUTD, "BG4_S44-S45_alternatives_results.json"), "w"), indent=1, default=str); print(json.dumps(r, indent=1, default=str))
