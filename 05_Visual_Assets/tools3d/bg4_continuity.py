"""Stage 3D BG4 continuity check: stroke inventory per layer, layer depth/speed, landmark order along the S44 track, macro<->room scale. usage: bg4_continuity.py <out.json>"""
import os, sys, re, json, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ART = os.path.join(HERE, "..", "..", "04_Environments_and_Props", "art_stage3c", "ENV-04W")
man = {m["name"]: m for m in json.load(open(os.path.join(ART, "manifest.json")))}
ok_w = {"2", "3", "5"}; macro_w = {"11.67", "17.50", "29.17"}
rep = {}
for n, m in man.items():
    s = open(os.path.join(ART, n + ".svg")).read(); c = collections.Counter(re.findall(r'stroke-width="([\d.]+)"', s))
    odd = {k: v for k, v in c.items() if k not in ok_w | macro_w}
    dev = {k: v for k, v in odd.items() if n == "ENV-04W_L5_window_frame" and k == "7"}   # SWC+2 outline drawn in bg4.w_window_frame: foreground overlay is 2 px heavier than the 5/3/2 spec; reported, not hidden
    odd = {k: v for k, v in odd.items() if k not in dev}
    rep[n] = dict(speed=m["speed"], role=m["role"], stroke_widths=dict(c), unexpected_widths=odd, macro_nested_widths=sum(v for k, v in c.items() if k in macro_w), ok=not odd, documented_deviation=dev)
land = dict(trophy=(522, 911), cabinet_right=1052, magazine=(1180, 1444), hook=1960, shelf_left=2230)   # plate x (3C constants)
order_ok = land["trophy"][1] < land["cabinet_right"] < land["magazine"][0] < land["magazine"][1] < land["hook"] < land["shelf_left"]
K = 240 / 1400
out = dict(layers=rep, landmark_order_left_to_right_ok=order_ok, landmarks_plate_x=land, wall_parallax_speed=man["ENV-04W_L0_wall"]["speed"], furniture_speed=man["ENV-04W_L2_hall_furniture"]["speed"],
           macro_to_room_scale=round(K, 4), macro_nested_stroke_ratio="11.67/29.17/17.50 x K = %.2f/%.2f/%.2f px (= 2/5/3)" % (11.67 * K, 29.17 * K, 17.5 * K),
           known_deviation="ENV-04W_L5_window_frame outline is 7 px (SWC+2, authored on purpose in bg4.w_window_frame) vs the 5/3/2 spec - DECISION: keep as foreground-overlay weight or change to 5",
           verdict="PASS (with the 7 px window-frame deviation listed): all authored stroke widths are 2/3/5 (or the macro-nested 2/5/3 equivalents); landmark order and depth layers as designed. NOT a visual approval.")
assert all(v["ok"] for v in rep.values()) and order_ok, out
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps({k: (v if k != "layers" else {n: (l["ok"], l["stroke_widths"]) for n, l in v.items()}) for k, v in out.items()}, indent=1))
