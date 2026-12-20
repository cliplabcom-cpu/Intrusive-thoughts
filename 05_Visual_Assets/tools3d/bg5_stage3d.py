"""Stage 3D BG5: (1) S42 dedicated 9:16 vertical pull-back (vector camera, native 1080x1920), (2) S52 dash aliasing: sharp(160) vs blurred vs revised period (480), (3) S55 rolling vs tracking side-by-side.
usage: bg5_stage3d.py <outdir>"""
import os, sys, json, math, re, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "tools3c"))
import t_road as TR, t_house as TH
from t_common import *
import cv2
OUTD = sys.argv[1]; os.makedirs(OUTD, exist_ok=True); res = {}
# ---------------------------------------------------------------- 1. S42 vertical
Hh = TH.Hh; order = TH.H_ORDER
man = {m["name"]: m for m in json.load(open(os.path.join(Hh, "manifest.json")))}
drive = Image.open(os.path.join(Hh, "ENV-05H_L4_drive.png")).convert("RGBA"); gcol = drive.getpixel((drive.width // 2, drive.height - 3))[:3]
GCOL = "#%02X%02X%02X" % gcol
def vframe(cam, size, ppu, out):
    cx, cy, z = cam["x"], cam["y"], cam["z"]; c0x, c0y = cam["c0"]; W_, H_ = size
    body = f'<rect x="{-500}" y="1079" width="4000" height="1500" fill="{GCOL}" transform="translate({W_/2} {H_/2}) scale({z*ppu}) translate({-cx} {-cy})"/>'      # ground below the 1080 plate edge, same colour as the drive's bottom row
    for n in order:
        m = man[n]; sx, sy = m["speed"]; gain = m.get("gain", 1.0); ze = (1 + (z - 1) * gain) * ppu
        lcx, lcy = c0x + (cx - c0x) * sx, c0y + (cy - c0y) * sy
        svg = open(os.path.join(Hh, n + ".svg")).read(); inner = svg[svg.index(">") + 1: svg.rindex("</svg>")]
        body += f'<g transform="translate({W_/2} {H_/2}) scale({ze}) translate({-lcx} {-lcy}) translate({m["ox"]} {m["oy"]})">{inner}</g>'
    f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}" viewBox="0 0 {W_} {H_}">{body}</svg>'); f.close()
    subprocess.run(["rsvg-convert", "-o", out, f.name], check=True); os.unlink(f.name); return Image.open(out).convert("RGB")
c0 = (1585, 767); zS, zE = 3.0, 0.80; cS, cE = (1585, 767), (1324, 540)   # vertical start is centred on the plant (the 16:9 start is centred 104 units left of it and the 607 window crops around the pot)
def vcam(f):
    t = f / 24; u = 0 if t < .4 else (ease((t - .4) / 1.4) if t < 1.8 else 1)
    z = math.exp(math.log(zS) + (math.log(zE) - math.log(zS)) * u)
    return dict(x=cS[0] + (cE[0] - cS[0]) * u, y=cS[1] + (cE[1] - cS[1]) * u, z=z, c0=c0)
PPU = 1080 / 607
tmp = os.path.join(OUTD, "_v.png"); vf = [vframe(vcam(f), (1080, 1920), PPU, tmp) for f in range(63)]
video(vf, os.path.join(OUTD, "BG5_S42_vertical_9x16_pullback.mp4"))
idx = [0, 9, 20, 32, 44, 62]; S = Image.new("RGB", (6 * 360, 640)); [S.paste(vf[i].resize((360, 640)), (k * 360, 0)) for k, i in enumerate(idx)]; S.save(os.path.join(OUTD, "BG5_S42_vertical_sheet.png"))
# containment: plant pot-to-top and bike inside window at the end; plant fits at the start
bike, plant = (964, 848, 1152, 962), (1486, 672, 1684, 882)
e = vcam(62); half = 607 / 2 / e["z"]; vis = (e["x"] - half, e["x"] + half)
start_plant_w = (plant[2] - plant[0]) * zS
res["S42_vertical"] = dict(status="ARTWORK (clip) / TESTED (geometry)", start_z=zS, end_z=zE, plant_width_px_in_607_window_at_start=round(start_plant_w), end_visible_plate_x=[round(v) for v in vis],
    bike_inside=bool(vis[0] <= bike[0] and bike[2] <= vis[1]), plant_inside=bool(vis[0] <= plant[0] and plant[2] <= vis[1]), ground_extension_colour=GCOL,
    note="16:9 start z=3.7 shows a 733 px plant, which a 607 px window clips (126 px lost); vertical starts at z=3.0. The S41 vertical counterpart must then end at z=%.2f (option A scale match) - PROPOSED, APPROVAL REQUIRED. Ground below y=1080 is a flat colour extension (no art). House reveal in 9:16: at z=0.80 the window shows 758 of the 1444-unit house (~52 percent) - the full facade cannot be shown vertically (APPROVAL REQUIRED: accept, or pan along the facade)." % (5.78 * zS / 3.7))
assert res["S42_vertical"]["bike_inside"] and res["S42_vertical"]["plant_inside"] and start_plant_w <= 607, res
# ---------------------------------------------------------------- 2. S52 dash variants
D = 3600; PER_NEW, DASH_NEW = 480, 300
def road_variant(Ls, new):
    out = []
    for L in Ls:
        if not L.name.endswith("_road") or not new: out.append(L); continue
        w = L.image.width; ox = 0
        sv = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="1080" viewBox="0 0 {w} 1080"><rect x="0" y="834" width="{w}" height="30" fill="#6A6670"/>' + "".join(
            f'<rect x="{x}" y="842" width="{DASH_NEW}" height="16" rx="4" fill="#EDE6D3" stroke="#1B1B1F" stroke-width="3"/>' for x in range(0, w, PER_NEW)) + "</svg>"
        f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(sv); f.close(); p = f.name[:-4] + ".png"; subprocess.run(["rsvg-convert", "-o", p, f.name], check=True)
        ov = Image.open(p).convert("RGBA"); im = L.image.copy(); im.alpha_composite(ov); os.unlink(f.name); os.unlink(p)
        out.append(Layer(L.name, L.w, L.h, L.ox, L.oy, L.speed, L.role, image=im))
    return out
Ls0 = TR.tiled("LOWSUN", D); Ls2 = road_variant(Ls0, True)
cams = [dict(x=TR.C0[0] + D * f / 24, y=540, z=1, rot=0, c0=TR.C0) for f in range(25)]; B = TR.bike_img(760, 930, 0, 1.0)
v0 = [over(rend(Ls0, c, 1), B, 0, 0) for c in cams[:24]]
v1 = [over(blur(lambda t: rend(Ls0, dict(cams[0], x=TR.C0[0] + D * t / 24), 1), f, n=5, shutter=0.5), B, 0, 0) for f in range(24)]
v2 = [over(rend(Ls2, c, 1), B, 0, 0) for c in cams[:24]]
for nme, fr in (("V0_current_period160_sharp", v0), ("V1_period160_motion_blur_5sub_0.5shutter", v1), ("V2_period480_dash300_sharp", v2)): video(fr, os.path.join(OUTD, f"BG5_S52_{nme}.mp4"))
def strip(frames, k=6): 
    return np.vstack([np.array(frames[i].convert("RGB"))[800:900, :] for i in range(k)])
Z = np.vstack([strip(v0), np.full((8, 1920, 3), 255, np.uint8), strip(v1), np.full((8, 1920, 3), 255, np.uint8), strip(v2)]); Image.fromarray(Z).resize((1920, Z.shape[0])).save(os.path.join(OUTD, "BG5_S52_road_dash_strips_V0_V1_V2.png"))
def apparent(frames):
    """apparent scroll (px/frame) of the dash row by brute-force lag search on columns clear of the bike; ties -> smallest |lag| (what the eye picks). +ve = world moves left (true direction)"""
    g = [np.array(f.convert("L"))[846:854, :].astype(np.float32).mean(axis=0) for f in frames[:8]]; out = []
    for i in range(5):
        a, b = g[i], g[i + 1]; sc = {s: float(np.abs(a[1100 + s:1600 + s] - b[1100:1600]).mean()) for s in range(-200, 201)}
        m = min(sc.values()); out.append(min((abs(s), s) for s, v in sc.items() if v <= m + 0.5)[1])
    return out
def contrast(frames): return round(float(np.mean([np.array(f.convert("L"))[842:858, 200:1700].std() for f in frames[:12]])), 2)
mv = D / 24
res["S52_dashes"] = dict(status="ARTWORK (3 clips + strips) / TESTED (phase tracking) / APPROVAL REQUIRED (look)", road_px_per_frame=mv,
    V0=dict(period=160, fraction_of_period_per_frame=round(mv / 160, 3), apparent_px_per_frame_analytic=round(mv - round(mv / 160) * 160, 1), measured_phase_shift_px=apparent(v0), dash_contrast_std=contrast(v0)),
    V1=dict(period=160, shutter=0.5, subframes=5, measured_phase_shift_px=apparent(v1), dash_contrast_std=contrast(v1), note="blur smears dashes into 75 px streaks; style rule says no blur in cel art - this is a compositing-only effect"),
    V2=dict(period=PER_NEW, dash=DASH_NEW, fraction_of_period_per_frame=round(mv / PER_NEW, 3), apparent_px_per_frame_analytic=round(mv - round(mv / PER_NEW) * PER_NEW, 1), measured_phase_shift_px=apparent(v2), dash_contrast_std=contrast(v2)),
    reading="V0 crawls backwards (-10 px/f); V2 moves forward at the true 150 px/f (0.31 of a period, below the 0.5 aliasing limit) with no blur; dashes are 3x longer, which reads as a faster, more open road")
assert abs(res["S52_dashes"]["V0"]["apparent_px_per_frame_analytic"]) < 20 and res["S52_dashes"]["V2"]["fraction_of_period_per_frame"] < 0.5, res
# ---------------------------------------------------------------- 3. S55 comparison board
A_ = Image.open(os.path.join(TR.OUT, "T_R3_S55_option1_sheet.png")).convert("RGB"); B_ = Image.open(os.path.join(TR.OUT, "T_R3_S55_option2_sheet.png")).convert("RGB")
w = 1900; A_ = A_.resize((w, int(A_.height * w / A_.width))); B_ = B_.resize((w, int(B_.height * w / B_.width)))
Zb = Image.new("RGB", (w, A_.height + B_.height + 100), (20, 20, 24)); d = ImageDraw.Draw(Zb)
d.text((10, 10), "S55 OPTION 1 - camera ROLLS with the bike (bike fixed on screen, world turns about the rear contact)  [user-preferred, PENDING]", font=font(26), fill=(120, 255, 120)); Zb.paste(A_, (0, 50))
d.text((10, A_.height + 60), "S55 OPTION 2 - TRACKING (world level, bike pitches; bike leaves the 9:16 window: x 609..1183 vs 656..1263)", font=font(26), fill=(255, 200, 120)); Zb.paste(B_, (0, A_.height + 100))
Zb.save(os.path.join(OUTD, "BG5_S55_rolling_vs_tracking_board.png"))
res["S55"] = dict(status="TESTED in 3C (re-presented here as one board) / APPROVAL REQUIRED", rolling="rear contact pinned 0.0 px, 0 coverage gaps 0-180 deg, peak roll 5.21 deg/frame", tracking="pitched bike extent x 609..1183 leaves the 9:16 window (656..1263)",
                  recommendation="rolling (matches storyboard wording and the user's stated preference); NOT locked")
json.dump(res, open(os.path.join(OUTD, "BG5_stage3d_results.json"), "w"), indent=1, default=str); os.unlink(tmp); print(json.dumps(res, indent=1, default=str))
