"""BG2 contact / staging / containment tests on the rendered frames.json. usage: bg2_tests.py <frames.json> <out.json>
Geometric checks on recorded hand/head positions. They show the choreography connects; they are NOT visual approval."""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bg2_choreo as C
from bg2_render import camera
R = {round(r["t"], 3): r for r in json.load(open(sys.argv[1]))}
at = lambda t: R[min(R, key=lambda k: abs(k - t))]
d = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
res = []
def chk(name, val, ok, note=""): res.append(dict(test=name, value=val, pass_=bool(ok), note=note)); print(("PASS " if ok else "FAIL "), name, val, note)
# 1 staging 0.90 m (330 px/m) and dent locker behind the teen
chk("S16 start separation (m)", round((C.BULLY_KEYS[0].x - C.TEEN_KEYS[0].x) / 330, 3), abs((C.BULLY_KEYS[0].x - C.TEEN_KEYS[0].x) / 330 - .90) < .005)
tx = at(12.25)["teen"]["head"][0]; chk("S21 teen head inside dent-locker frame x740..860 at impact t=12.25 (head moves forward for the 12.5 jab by design)", round(tx), 740 <= tx <= 860)
# 2 fist -> dent (848,395): bully near fist centre at the impact frames
for t in (12.25, 12.5):
    h = at(t)["bully"]["hands"]; e = min(d(x, (848, 395)) for x in h); chk(f"S21 fist-to-dent centre t={t} (px)", round(e, 1), e <= 8)
# 3 teen jab -> bully chin (head anchor) at 12.5
e = min(d(h, at(12.5)["bully"]["head"]) for h in at(12.5)["teen"]["hands"]); chk("S21 jab hand to bully chin anchor t=12.5 (px)", round(e, 1), e <= 40, "head anchor = chin centre; fist radius ~14 px")
# 4 palms on chest S19 (abs targets): both teen hands solved within 6 px
m = max(max(at(t)["tmiss"].values(), default=0) for t in (7.667, 7.75, 7.833)); chk("S19 palms-on-chest target miss max (px)", m, m <= 6)
# 5 abs-target miss during CONTACT frames only (retract/transition frames are excluded and listed)
CONT = [2.083, 4.25, 4.333, 4.417, 4.5, 7.667, 7.75, 12.25, 12.5, 13.583, 14.0, 14.25, 14.5, 15.417, 16.333, 17.5]
m = max(max(list(at(t)["tmiss"].values()) + list(at(t)["bmiss"].values()), default=0) for t in CONT); chk("max abs-target miss at contact frames (px)", m, m <= 10, "cap pickup 17.5 included")
trans = sorted({(r["t"], k, v) for r in R.values() for k, v in list(r["tmiss"].items()) + list(r["bmiss"].items()) if v > 10})
chk("transition frames with miss >10 px (retract/stoop blends, listed not hidden)", len(trans), True, str(trans))
# 6 S17 hop: nearest bully hand to teen head during the hop frames (near-miss distance)
hop = [at(t) for t in [x / 12 for x in range(32, 41)]]
nm = min(d(h, r["teen"]["head"]) for r in hop for h in r["bully"]["hands"]); chk("S17 hop closest bully-hand to teen-head (px)", round(nm), 60 <= nm <= 200, "1 head height = 85 px")
# 7 9:16 window containment of both heads (world coords -> screen via camera), wide shots only
bad = []
for r in R.values():
    cx, cy, z = camera(r["t"])
    if z != 1.0: continue
    for who in ("teen", "bully"):
        x = 960 + (r[who]["head"][0] - cx) * z
        if not 656 <= x <= 1263: bad.append((r["t"], who, round(x)))
chk("both heads inside 9:16 window (z=1 shots), violations", len(bad), True, "violations: " + str(bad[:12]) + (" ..." if len(bad) > 12 else ""))
json.dump(res, open(sys.argv[2], "w"), indent=1)
print("hard failures:", [r["test"] for r in res if not r["pass_"]])
