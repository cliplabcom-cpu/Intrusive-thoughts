"""Stage 3E BG5: S42 vertical house-reveal options (facade visibility), S41/S42 vertical plant-match geometry, final S52/S55 boards (3D art re-labelled, not re-rendered).
Reads Stage 3C ENV-05H / ENV-04A art unchanged. usage: python3 -I bg5_3e.py"""
import os, sys, json, math, subprocess, tempfile, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
Hh = os.path.join(ROOT, "04_Environments_and_Props", "art_stage3c", "ENV-05H"); A4 = os.path.join(ROOT, "04_Environments_and_Props", "art_stage3c", "ENV-04A")
OUT = os.path.join(ROOT, "05_Visual_Assets", "generated", "stage3e", "BG5"); TST = os.path.join(ROOT, "05_Visual_Assets", "tests", "stage3e"); os.makedirs(OUT, exist_ok=True); os.makedirs(TST, exist_ok=True)
G3D = os.path.join(ROOT, "05_Visual_Assets", "generated", "stage3d", "BG5")
F = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", n)
ORDER = ['ENV-05H_L0_sky', 'ENV-05H_L1_far_trees', 'ENV-05H_L2_house', 'ENV-05H_L3_hedges_lamp', 'ENV-05H_L4_drive', 'PRP-27_motorcycle_gleaming', 'PRP-13b_plant_huge']
man = {m["name"]: m for m in json.load(open(os.path.join(Hh, "manifest.json")))}
SKY = "#D5E3E8"; drive = Image.open(os.path.join(Hh, "ENV-05H_L4_drive.png")).convert("RGBA"); gc = drive.getpixel((drive.width // 2, drive.height - 3))[:3]; GCOL = "#%02X%02X%02X" % gc
PPU = 1080 / 607; C0 = (1585, 767)
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def vframe(cam, out, size=(1080, 1920)):
    cx, cy, z = cam["x"], cam["y"], cam["z"]; c0x, c0y = C0; W_, H_ = size
    tf = f'translate({W_/2} {H_/2}) scale({z*PPU}) translate({-cx} {-cy})'
    body = f'<rect x="-1500" y="-3000" width="6000" height="4079" fill="{SKY}" transform="{tf}"/><rect x="-1500" y="1079" width="6000" height="3000" fill="{GCOL}" transform="{tf}"/>'
    for n in ORDER:
        m = man[n]; sx, sy = m["speed"]; gain = m.get("gain", 1.0); ze = (1 + (z - 1) * gain) * PPU
        lcx, lcy = c0x + (cx - c0x) * sx, c0y + (cy - c0y) * sy
        svg = open(os.path.join(Hh, n + ".svg")).read(); inner = svg[svg.index(">") + 1: svg.rindex("</svg>")]
        body += f'<g transform="translate({W_/2} {H_/2}) scale({ze}) translate({-lcx} {-lcy}) translate({m["ox"]} {m["oy"]})">{inner}</g>'
    f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}" viewBox="0 0 {W_} {H_}">{body}</svg>'); f.close()
    subprocess.run(["rsvg-convert", "-o", out, f.name], check=True); os.unlink(f.name); return Image.open(out).convert("RGB")
HOUSE = (518, 1962); BIKE = (964, 1152); PLANT = (1486, 1684)
zS = 3.0
def opt(name):
    """returns cam(t) for the 2.6 s S42 vertical move. Common 0-0.4 hold, 0.4-1.8 pull-back (log zoom, eased), then option-specific 1.8-2.6."""
    def base(t, zE, cE):
        u = 0 if t < .4 else ease((t - .4) / 1.4) if t < 1.8 else 1
        return dict(x=C0[0] + (cE[0] - C0[0]) * u, y=C0[1] + (cE[1] - C0[1]) * u, z=math.exp(math.log(zS) + (math.log(zE) - math.log(zS)) * u))
    if name == "A_current_3D": return lambda t: base(t, .80, (1324, 540))
    if name == "B_deeper_pullback_z055": return lambda t: base(t, .55, (1240, 540))
    if name == "C_current_plus_pan": 
        def c(t):
            o = base(t, .80, (1324, 540))
            if t > 1.8: o["x"] = 1324 + (898 - 1324) * ease((t - 1.8) / 0.8)           # pan left from the plant/bike end to the facade's left edge
            return o
        return c
    if name == "D_full_facade_z042": return lambda t: base(t, .42, (1240, 540))
names = ["A_current_3D", "B_deeper_pullback_z055", "C_current_plus_pan", "D_full_facade_z042"]
res = {"S42_vertical_options": {}}; tmp = "/tmp/_bg5.png"; sheet = Image.new("RGB", (4 * 360 * 1, 640 * 2 + 0), (20, 20, 24)); d = ImageDraw.Draw(sheet)
for k, n in enumerate(names):
    cam = opt(n); fr = [vframe(dict(cam(f / 24), z=cam(f / 24)["z"]), tmp) for f in range(63)] if n in ("A_current_3D", "C_current_plus_pan", "B_deeper_pullback_z055") else [vframe(cam(2.5), tmp)]
    e = cam(2.55); half = 607 / 2 / e["z"]; vis = (e["x"] - half, e["x"] + half)
    # union of facade visible over the final hold (for the pan option)
    xs = [cam(f / 24)["x"] for f in range(44, 63)]; zs = [cam(f / 24)["z"] for f in range(44, 63)]; lo = min(x - 607 / 2 / z for x, z in zip(xs, zs)); hi = max(x + 607 / 2 / z for x, z in zip(xs, zs))
    vis_end = max(0, min(vis[1], HOUSE[1]) - max(vis[0], HOUSE[0])) / (HOUSE[1] - HOUSE[0]); vis_union = max(0, min(hi, HOUSE[1]) - max(lo, HOUSE[0])) / (HOUSE[1] - HOUSE[0])
    bike_px = (BIKE[1] - BIKE[0]) * e["z"] * PPU
    res["S42_vertical_options"][n] = dict(end_z=round(e["z"], 3), end_window_plate_x=[round(v) for v in vis], facade_visible_at_end_pct=round(100 * vis_end), facade_visible_union_last_08s_pct=round(100 * vis_union),
        bike_inside_end=bool(vis[0] <= BIKE[0] and BIKE[1] <= vis[1]), plant_inside_end=bool(vis[0] <= PLANT[0] and PLANT[1] <= vis[1]), bike_width_px_in_1080_frame=round(bike_px), status="ARTWORK (frames) / TESTED (geometry) / PROPOSED (look): APPROVAL REQUIRED")
    last = fr[-1]; sheet.paste(last.resize((360, 640)), (k * 360, 0))
    if len(fr) > 1:
        mid = fr[44]; sheet.paste(mid.resize((360, 640)), (k * 360, 640))
        if n != "A_current_3D":
            p = f"{OUT}/BG5_S42_vertical_{n}.mp4"; td = tempfile.mkdtemp()
            for i, im in enumerate(fr): im.save(f"{td}/f{i:03d}.png")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-i", f"{td}/f%03d.png", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", p], check=True); shutil.rmtree(td)
    d.rectangle([k * 360, 0, k * 360 + 359, 34], fill=(0, 0, 0)); d.text((k * 360 + 6, 6), f"{n[:1]} end  vis {round(100*vis_end)}%", font=F(18), fill=(255, 255, 255))
sheet.save(f"{OUT}/BG5_S42_vertical_house_reveal_options_sheet.png")
# ---- S41/S42 vertical plant match (geometry from the actual art bboxes)
def bbox(path):
    a = np.array(Image.open(path).convert("RGBA"))[:, :, 3] > 20; ys, xs = np.where(a); return xs.min(), ys.min(), xs.max(), ys.max()
hb = bbox(os.path.join(Hh, "PRP-13b_plant_huge.png")); sx = Image.open(os.path.join(Hh, "PRP-13b_plant_huge.png")).width / man["PRP-13b_plant_huge"]["w"]
hm = man["PRP-13b_plant_huge"]; hw = (hb[2] - hb[0]) / sx; hcx = hm["ox"] + (hb[0] + hb[2]) / 2 / sx
am = {m["name"]: m for m in json.load(open(os.path.join(A4, "manifest.json")))}; sm = am["PRP-13_plant_small_HIRES"]
sb = bbox(os.path.join(A4, "PRP-13_plant_small_HIRES.png")); ssx = Image.open(os.path.join(A4, "PRP-13_plant_small_HIRES.png")).width / sm["w"]; sw = (sb[2] - sb[0]) / ssx
ratio = hw / sw; zE41 = zS * ratio
res["S41_S42_vertical_plant_match"] = dict(plant_huge_width_units=round(hw, 1), plant_small_width_units=round(sw, 1), scale_ratio=round(ratio, 3), S42_vertical_start_z=zS, S41_vertical_end_z_for_size_match=round(zE41, 2),
    stage3d_proposed_z=4.69, apparent_width_px_S42=round(hw * zS * PPU), apparent_width_px_S41_at_zE=round(sw * zE41 * PPU), status="TESTED (geometry from alpha bboxes of the two plant assets); full-frame S41 vertical end render NOT made; APPROVAL REQUIRED (changes S41 camera language, option A)")
json.dump(res, open(f"{TST}/bg5_3e.json", "w"), indent=1); print(json.dumps(res, indent=1))
# ---- S52 / S55 final boards (re-labelled 3D art)
def labelled(src, dst, title, sub):
    im = Image.open(src).convert("RGB"); B = Image.new("RGB", (im.width, im.height + 90), (20, 20, 24)); dd = ImageDraw.Draw(B); dd.text((12, 8), title, font=F(28), fill=(255, 255, 255)); dd.text((12, 48), sub, font=F(20), fill=(255, 210, 120)); B.paste(im, (0, 90)); B.save(dst)
labelled(f"{G3D}/BG5_S52_road_dash_strips_V0_V1_V2.png", f"{OUT}/BG5_S52_final_road_dashes_V2_kept.png", "S52 road dashes: V2 (period 480, dash 300) KEPT from Stage 3D; V0/V1 shown for comparison", "V2 moves forward at 150 px/frame (3D measurement, not re-run in 3E). Speed 20 m/s is still a 3B assumption.")
labelled(f"{G3D}/BG5_S55_rolling_vs_tracking_board.png", f"{OUT}/BG5_S55_final_rolling_vs_tracking_NOT_LOCKED.png", "S55 rolling vs tracking: final comparison, NOT LOCKED (director decides)", "Rolling pins rear contact 0.0 px; tracking leaves the 9:16 window (x 609..1183 vs 656..1263). From 3C/3D tests.")
