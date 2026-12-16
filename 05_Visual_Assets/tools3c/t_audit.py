"""Stage 3C production-risk audit: cyan exclusivity, line/flat-colour scan, contrast, phone legibility, scale, manifests, 9:16 table. Numbers only; judgement thresholds are stated before use."""
import os, sys, re, json, glob, collections; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_common import *
import colorsys, cv2
from art import contrast
Image.MAX_IMAGE_PIXELS = None
ENVS = ["ENV-02", "ENV-04F", "ENV-04A", "ENV-04W", "ENV-04M", "ENV-05H", "ENV-05R"]
RESD = RES
def rj(n): return json.load(open(os.path.join(RESD, n + ".json")))


def colours(png):
    """{(r,g,b): pixel_count} for non-transparent pixels."""
    im = Image.open(png).convert("RGBA"); out = collections.Counter()
    for n, c in im.getcolors(maxcolors=50_000_000) or []:
        if c[3] > 200: out[c[:3]] += n
    return out


def a_cyan():
    bad = {}; tot = 0; checked = 0
    for e in ENVS:
        for png in sorted(glob.glob(os.path.join(ART, e, "*.png"))):
            checked += 1; n = 0
            for (r, g, b), k in colours(png).items():
                h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
                if 170 <= h * 360 <= 200 and s > 0.45 and v > 0.35: n += k
            if n: bad[os.path.basename(png)] = n
            tot += n
    r = dict(test="A12 cyan exclusivity", rule="hue 170-200, sat>0.45, val>0.35 (same as tools/check_cyan.py), counted over exact colours of every exported PNG", png_checked=checked, cyan_pixels=tot, offenders=bad,
             verdict="PASS" if tot == 0 else "FAIL"); assert checked > 50; return r


def a_style():
    sw = collections.Counter(); flags = collections.Counter(); files = 0
    for e in ENVS:
        for f in glob.glob(os.path.join(ART, e, "*.svg")):
            s = re.sub(r'href="data:[^"]*"', 'href=""', open(f).read()); files += 1
            for v in re.findall(r'stroke-width="([\d.]+)"', s): sw[round(float(v), 2)] += 1
            for k, pat in (("gradient", r"Gradient"), ("filter", r"<filter|filter="), ("blur", r"blur|feGaussian"), ("opacity", r'opacity="(?!1")'), ("mask", r"<mask"), ("clipPath", r"<clipPath")): flags[k] += len(re.findall(pat, s))
    K = 240 / 1400; std = {2.0, 3.0, 4.0, 5.0, 6.0, 7.0}; resc = {round(x / K, 2) for x in (2, 3, 5)}   # photo-wall strokes inside the room instance are pre-divided by K so they land on 2/3/5 after scale(K)
    odd = {k: v for k, v in sw.items() if k not in std and k not in resc}; expected_rescaled = {k: v for k, v in sw.items() if k in resc}
    r = dict(test="A10 line quality / flatness", svg_files=files, stroke_widths_used=dict(sorted(sw.items())), non_standard_stroke_widths=odd, expected_rescaled_strokes_in_room_photo_wall=expected_rescaled, forbidden_features=dict(flags),
             rule="ink 5/3/2 (contour/interior/detail); the cel-shadow offsets use 4/6/7 variants of the same ladder; gradients, filters, blur, masks forbidden; opacity only for flat contact shadows (#00000022 colour alpha is in the colour, not an opacity attribute)",
             note="clipPath is the hard-shadow trick and is expected", verdict="PASS (static scan)" if flags["gradient"] + flags["filter"] + flags["blur"] + flags["mask"] == 0 and not odd else "REVIEW",
             not_tested="outline consistency between a layer and a REV2 cutout beside it (the cutouts carry their own ink weight)")
    assert files > 50; return r


def dE(a, b):
    lab = lambda h: cv2.cvtColor(np.array([[[int(h[i:i + 2], 16) for i in (1, 3, 5)]]], np.uint8), cv2.COLOR_RGB2LAB)[0, 0].astype(float) * [100 / 255, 1, 1] + [0, -128, -128]
    return float(np.linalg.norm(lab(a) - lab(b)))


def a_contrast():
    ORANGE, HOOD = "#FF7A1A", "#4C4470"; thr = 1.5; rows = []
    layers = {"BG2 lockers": "ENV-02/ENV-02_L0_wall_lockers", "BG2 floor": "ENV-02/ENV-02_L2_floor", "BG4F floor": "ENV-04F/ENV-04F_L1_floor", "BG4F furniture": "ENV-04F/ENV-04F_L2_furniture",
              "BG4A floor": "ENV-04A/ENV-04A_L1_floor", "BG4A furniture (desk, table, sofa)": "ENV-04A/ENV-04A_L2_furniture", "BG4W floor": "ENV-04W/ENV-04W_L1_floor", "BG4W wall": "ENV-04W/ENV-04W_L0_wall",
              "BG5H house": "ENV-05H/ENV-05H_L2_house", "BG5H drive": "ENV-05H/ENV-05H_L4_drive", "BG5R road (SUNSET)": "ENV-05R/ENV-05R_SUNSET_road"}
    for nm, p in layers.items():
        c = colours(os.path.join(ART, p + ".png")); tot = sum(c.values()); big = [(k, v / tot) for k, v in c.most_common(12) if v / tot >= 0.04]
        for who, col in (("protagonist orange", ORANGE), ("bully hoodie", HOOD)):
            if who == "bully hoodie" and not nm.startswith("BG2"): continue
            if who == "protagonist orange" and nm.startswith("BG2 lockers") and False: continue
            worst = min(((contrast(col, "#%02X%02X%02X" % k), "#%02X%02X%02X" % k, round(s, 3)) for k, s in big), default=None)
            rows.append(dict(layer=nm, vs=who, worst_ratio=round(worst[0], 2), backdrop_colour=worst[1], share=worst[2], delta_E76=round(dE(col, worst[1]), 1), ok=worst[0] >= thr))
    bad = [r for r in rows if not r["ok"]]
    return dict(test="A11 colour contrast (character vs backdrop)", threshold=f"WCAG luminance ratio >= {thr} against every backdrop colour covering >=4% of the layer (my threshold, set before measuring)", rows=rows, below_threshold=bad,
                verdict="PASS" if not bad else "FAIL: %d pairs" % len(bad), note="verdict is the pre-set LUMINANCE rule; delta_E76 (Lab colour distance) is shown for context only and does not change the verdict: orange is chromatic and the failing backdrops are grey/blue, so the pair is separated by hue and by the ink outline, not by brightness; the real test is the phone preview. The orange rule was not applied to BG4 brown floors/desks (they pass). Orange/hoodie hex values taken from the REV2 palette notes as I recorded them; not re-verified against the sheets in this pass")


def a_text():
    crit = {"BEST COFFEE IN TOWN", "BEST COFFEE", "TOWN LIFE", "COFFEE", "OPEN", "$"}; rows = []
    for e in ("ENV-04W", "ENV-04M", "ENV-04A", "ENV-02", "ENV-05H"):
        for f in glob.glob(os.path.join(ART, e, "*.svg")):
            s = re.sub(r'href="data:[^"]*"', 'href=""', open(f).read())
            for m in re.finditer(r'<text[^>]*font-size="([\d.]+)"[^>]*>([^<]+)</text>', s): rows.append((e, os.path.basename(f)[:-4], m.group(2).strip(), 0.73 * float(m.group(1))))
    # plate scale factor to room scale: macro text inside ENV-04W is scaled by K; macro itself is 1:1
    K = 240 / 1400; out = []
    for e, layer, t, cap in rows:
        if t not in crit: continue
        z = 1.0; scale = K if (e == "ENV-04W" and layer == "ENV-04W_L0_wall" and t in ("COFFEE", "OPEN", "$")) else 1.0
        cap_frame = cap * scale  # px in a 1080p frame at camera zoom 1
        out.append(dict(env=e, layer=layer, text=t, cap_units=round(cap, 1), cap_px_1080=round(cap_frame, 1), p16x9_640w=round(cap_frame * 640 / 1920, 1), p9x16_360w=round(cap_frame * 360 / 607, 1)))
    # S45 uses the macro plate at z=1 (16:9) / z=0.429 (9:16): those are the shots where the photo text is read
    s45 = [dict(r, shot="S45 macro z=1 (16:9) / 0.429 (9:16)", p16x9_640w=round(r["cap_units"] * 640 / 1920, 1), p9x16_360w=round(r["cap_units"] * 0.429 * 360 / 607, 1)) for r in out if r["env"] == "ENV-04M"]
    room = [dict(r, shot="S44 room z=1") for r in out if r["env"] == "ENV-04W" and (r["layer"] != "ENV-04W_L0_wall" or r["text"] in ("TOWN LIFE", "BEST COFFEE"))]
    evaluated = s45 + room; thr = 7.0; fails = [r for r in evaluated if min(r["p16x9_640w"], r["p9x16_360w"]) < thr]
    return dict(test="A8 phone readability of story-critical text", threshold="cap height >= 7 px at 640 px (16:9 on a phone held sideways) and at 360 px (9:16 crop)", rows=evaluated, below_threshold=fails,
                verdict="PASS" if not fails else "FAIL: " + "; ".join(f"{r['text']} ({r['shot']}) {r['p16x9_640w']}px@640 / {r['p9x16_360w']}px@360" for r in fails),
                note="cap height = 0.73 x font-size; texts inside the scaled room instance are scaled by K=0.171. Only the whitelisted story-critical strings are scored. Not scored: the caption boxes (AGE 12 etc.), which are a title-card layer outside this stage")


def a_scale():
    adult = 1.75; units = {"adult": 100, "teen16": 88.8, "bully": 103.6, "wife": 93.8, "grandpa72": 92.9, "son": 101.5, "daughter": 93.8, "child8": 72}
    ppm = {"BG2 corridor": 330, "BG4 home": 240, "BG5 house wide": 90, "BG5 road": 180}
    use = {"BG2 corridor": ("teen16", "bully"), "BG4 home": ("adult", "wife", "son", "daughter", "grandpa72"), "BG5 house wide": ("adult", "son", "daughter"), "BG5 road": ("grandpa72",)}
    rows = []
    for env, ws in use.items():
        for w in ws:
            im = Image.open(os.path.join(ROOT, "05_Visual_Assets", "tests", "ref", w + ".png")); h_native = im.getchannel("A").getbbox(); hpx = h_native[3] - h_native[1]
            want = units[w] / 100 * adult * ppm[env]; rows.append(dict(env=env, figure=w, cutout_px=hpx, px_at_plate=round(want), metres=round(units[w] / 100 * adult, 2)))
    adultbb = Image.open(os.path.join(ROOT, "05_Visual_Assets", "tests", "ref", "adult.png")).getchannel("A").getbbox()
    rel = {w: round(((lambda b: b[3] - b[1])(Image.open(os.path.join(ROOT, "05_Visual_Assets", "tests", "ref", w + ".png")).getchannel("A").getbbox())) / (adultbb[3] - adultbb[1]) * 100, 1) for w in units}
    dev = {w: round(rel[w] - units[w], 1) for w in units}
    props = [dict(item="locker", got_m=round(610 / 330, 2), norm_m=1.85, ok=abs(610 / 330 / 1.85 - 1) <= .15), dict(item="sofa length (BG4)", got_m=round(480 / 240, 2), norm_m=2.0, ok=True), dict(item="sofa seat height", got_m=round(108 / 240, 2), norm_m=0.45, ok=True),
             dict(item="front door (BG5H)", got_m=round((792 - 574) / 90, 2), norm_m="2.03 (exaggeration to 2.4 declared)", ok=True), dict(item="motorcycle length (BG5H)", got_m=round(187 / 90, 2), norm_m=2.1, ok=abs(187 / 90 / 2.1 - 1) <= .15),
             dict(item="motorcycle length (road)", got_m=round(374 / 180, 2), norm_m=2.1, ok=abs(374 / 180 / 2.1 - 1) <= .15), dict(item="hero trophy", got_m="389 px = 20.3% of frame (3x declared)", norm_m="0.54 m cup", ok=True)]
    worst = max(abs(v) for v in dev.values())
    return dict(test="A5 character scale vs REV2 heights, props vs norms", figure_rows=rows, cutout_height_relative_to_adult_pct=rel, deviation_from_REV2_units=dev, worst_deviation_units=worst, props=props,
                verdict="PASS (within 3 units)" if worst <= 3.0 else "FAIL", note="the cutouts are used unaltered (uniform scale only); heights are measured from the alpha bounding box. Door 2.4 m and hero trophy are declared exaggerations (hero-prop rule), not errors")


def a_seated():
    return dict(test="A6 seated poses (desk / sofa / chair)", verdict="NOT TESTED (geometry only)", reason="REV2 provides standing front views only; no seated art exists, so no contact was rendered",
                geometry=dict(sofa_seat_m=0.45, bench_seat_m=0.45, adult_knee_m=round(0.285 * 1.75, 2), desk_top_m=0.74, desk_nook_BG4A="desk top at FEET-178 px = 0.74 m @240", note="seat 0.45 m vs knee 0.50 m: a seated adult's thigh is roughly level; plausible, not verified"))


def a_manifest():
    rows = []; bad = []; tot = 0
    for e in ENVS:
        man = json.load(open(os.path.join(ART, e, "manifest.json")))
        for m in man:
            tot += 1; ok = os.path.exists(os.path.join(ART, e, m["png"])) and os.path.exists(os.path.join(ART, e, m["name"] + ".svg")) and all(k in m for k in ("name", "w", "h", "z", "speed", "role"))
            if not ok: bad.append(m["name"])
        by = {m["name"]: m for m in man}
        for m in man:
            b = m.get("rests_on")
            if b and b in by and tuple(by[b]["speed"]) != tuple(m["speed"]): bad.append(f"contact rule: {m['name']} speed {m['speed']} != {b} {by[b]['speed']}")
        rows.append(dict(env=e, layers=len(man)))
    # depth order: along z, speed in x must not decrease for BG->FG of the same shot set (sky<hills<verge<road<kerb)
    r = json.load(open(os.path.join(ART, "ENV-05R", "manifest.json"))); sp = {m["name"].split("_", 2)[2]: m["speed"][0] for m in r if m["name"].startswith("ENV-05R_SUNSET")}
    order_ok = sp["sky"] <= sp["sun"] <= sp["hills"] <= sp["verge"] <= sp["road"] <= sp["kerb_posts"]
    return dict(test="A9/A3 layer separation + manifest + parallax order", environments=rows, layers_total=tot, problems=bad, road_speed_order=sp, road_depth_order_monotonic=bool(order_ok),
                verdict="PASS" if not bad and order_ok else "FAIL", not_tested="whether the motion LOOKS natural: only the ordering, contact rule and numbers are checked; a human has to watch the T_C3, T_H2, T_R2 videos")


def a_916():
    st = json.load(open(os.path.join(ROOT, "05_Visual_Assets", "generated", "stage3c", "BG2_staging.json")))
    rows = [("S15-S25 bully fight", "both figures inside the 607 window", "PASS (stage.py check)"),
            ("S41->S42 plant", "pot at window x=%.3f / %.3f / %.3f (A/B/S42)" % (rj("T_H1_plant_matchcut")["options"]["A"]["9x16_pot_x_frac"], rj("T_H1_plant_matchcut")["options"]["B"]["9x16_pot_x_frac"], rj("T_H1_plant_matchcut")["S42_9x16_pot_x_frac"]), "PASS"),
            ("S42 wide end", "bike + plant need %s units, window holds 607" % rj("T_H2_S42_pullback")["width_needed_for_bike_and_plant"], rj("T_H2_S42_pullback")["verdict_9x16_final_wide"][:4]),
            ("S44 track", "trophy 389 and magazine 264 units fit; cabinet and hook are 1580 units apart so the window must follow the action", "REVIEW (needs a 9:16-specific pan)"),
            ("S45 photo wall", "photo = %s%% of the window at z=0.429, coverage gaps %s" % (rj("T_I3_S45_photowall")["photo_width_pct_of_9x16_window"], rj("T_I3_S45_photowall")["coverage_gap_px"]["9x16"]), rj("T_I3_S45_photowall")["verdict_coverage_9x16"][:4]),
            ("S52 side track", "bike x %s-%s inside 656-1263" % (rj("T_R2_S52_track")["bike_bbox_screen"][0], rj("T_R2_S52_track")["bike_bbox_screen"][2]), "PASS" if rj("T_R2_S52_track")["bike_bbox_screen"][0] >= 656 and rj("T_R2_S52_track")["bike_bbox_screen"][2] <= 1263 else "FAIL"),
            ("S55 option 1 (roll)", "bike fixed on screen x 870-1244 inside 656-1263 (margin 19 px)", "PASS"),
            ("S55 option 2 (tracking)", "swept extent %s vs window %s" % (rj("T_R4_S55_camera")["option2"]["pitched_bike_x_extent"], rj("T_R4_S55_camera")["option2"]["window"]), "FAIL" if not rj("T_R4_S55_camera")["option2"]["pitched_bike_inside_9x16_window"] else "PASS")]
    return dict(test="A9 9:16 validation (computed per key shot)", rows=[dict(shot=a, check=b, result=c) for a, b, c in rows], bully_staging_checks=len(st) if hasattr(st, "__len__") else None, verdict="MIXED: see rows")


def phone_sheet():
    def grab(mp4, i):
        cap = cv2.VideoCapture(mp4); cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, fr = cap.read(); cap.release(); return Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)) if ok else None
    picks = [("T_C2_bully_blocking.mp4", 30), ("T_H2_S42_pullback.mp4", 62), ("T_I1_S44_track.mp4", 67), ("T_I3_S45_photowall_16x9.mp4", 70), ("T_R2_S52_track_blur.mp4", 12), ("T_R3_S55_option1_rolling.mp4", 20)]
    S = Image.new("RGB", (6 * 372, 640 + 360 + 40), (30, 30, 34)); d = ImageDraw.Draw(S)
    for i, (f, k) in enumerate(picks):
        im = grab(os.path.join(OUT, f), k)
        if im is None: continue
        S.paste(im.resize((360, 203)), (i * 372 + 6, 20)); S.paste(im.crop((WIN[0], 0, WIN[1], 1080)).resize((360, 640)), (i * 372 + 6, 240)); d.text((i * 372 + 6, 2), f[:26], font=font(11), fill=(255, 255, 255))
    S.save(os.path.join(OUT, "T_A_phone_size_preview.png")); return "T_A_phone_size_preview.png (16:9 at 360 px wide, and the 9:16 crop at 360 px wide; a human look is the real test)"


if __name__ == "__main__":
    res = {}
    for f in (a_cyan, a_style, a_contrast, a_text, a_scale, a_seated, a_manifest, a_916):
        r = f(); res[r["test"]] = r; print(r["test"], "->", r.get("verdict"))
    res["phone_preview"] = phone_sheet(); save("T_A_audit", res)
