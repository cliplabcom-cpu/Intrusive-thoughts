"""Stage 3E BG2 REV3E: additive corrections on top of the Stage 3D choreography (tools3d untouched; keys are deep-copied).
 - S17 cry-mime: BOTH fists at the eyes, pack tucked under the arm (3.45-3.9 s), pack then lifts to the hand for the 4.0 s drop.
 - S25 cap pickup: squat instead of a deep forward bend so the head stays inside the 9:16 window; exit shortened so the head is
   still inside the window at the shot end (18.4). The original exit (head crosses x=1263 at ~18.3) is kept in the 3D files.
usage: python3 -I bg2_rev.py   -> frames.json + stills + contact tests in generated/stage3e/BG2 and tests/stage3e"""
import os, sys, copy, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "tools3d"))
import bg2_choreo as C, bg2_render as R3
from bg2_choreo import Key, Track, BB, hd, bs, hpx
OUT = os.path.abspath(os.path.join(HERE, "..", "generated", "stage3e", "BG2")); TST = os.path.abspath(os.path.join(HERE, "..", "tests", "stage3e"))
os.makedirs(OUT, exist_ok=True); os.makedirs(TST, exist_ok=True)
keys = copy.deepcopy(C.BULLY_KEYS)
def setk(t, **kw):
    k = [k for k in keys if abs(k.t - t) < 1e-6][0]
    for a, v in kw.items(): setattr(k, a, v)
    return k
# ---- S17: both fists to the eyes. Head anchor at x=1100 is (1110,347), head 85 px tall: eyes ~ (1098,303) near fist, (1122,299) far fist
for t in (3.5, 3.7, 3.9):
    k = setk(t); k.pose = bs(lean=-4, hip_dx=.1, poleL=(0, .2, 1), poleR=(0, .2, 1)); k.abs = {"handL": (1098 + (4 if t == 3.7 else 0), 303), "handR": (1122, 299 + (3 if t == 3.7 else 0))}
# ---- S25: squat pick-up. original keys 17.5 / 17.8 / 18.0 / 18.4
k = setk(17.5); k.x = 1000; k.pose = bs(lean=56, dy=-1.4, hip_dy=-.98, hip_dx=-.3, knee_pole=(0, 0, 1), handR=hd(BB, (0, -1, .9), 1.0), poleR=(0, 0, -1)); k.abs = {"handR": (1140, 850)}
k = setk(17.25); k.x = 1050   # shortcut: 0.14 m slide during the turn (no stride cycle), add a step if approved
k = setk(17.8); k.x = 1060
k = setk(18.0); k.x = 1090
k = setk(18.4); k.x = 1180
bully = Track("bully", keys, 330, C.GY)
_orig_pack = R3.pack_prop
def pack_prop(t, bi, ti, st_t):
    if 3.45 <= t < 4.0:
        hx, hy = bi["head"]; tuck = (hx + 52, hy + 70)           # strap hooked on the far elbow, pack hanging at his side (clear of the teen's head)
        if t < 3.9: return R3.fx.pack(tuck[0], tuck[1], -6, 0.8, strap=False)
        h = bi["hands"][0]; u = R3.ease(R3.U(t, 3.9, 4.0)); a = R3.lerpp(tuck, (h[0], h[1]), u)
        return R3.fx.pack(a[0], a[1], -6 + 96 * u, 0.8 + .2 * u, strap=False)
    return _orig_pack(t, bi, ti, st_t)
R3.pack_prop = pack_prop; R3.bully = bully
def head_in(t):
    _, bi, _, _ = bully.draw(t); return bi["head"]
if __name__ == "__main__":
    from PIL import Image
    ts = [3.3, 3.5, 3.7, 3.95, 4.3, 17.25, 17.5, 17.65, 17.8, 18.0, 18.2, 18.4]
    ims = []; rec = []
    for t in ts:
        im, inf = R3.frame(t, hud=True); ims.append(im)
        im.save(f"{OUT}/S17S25_rev_{t:05.2f}_16x9.png"); im.crop((656, 0, 1264, 1080)).save(f"{OUT}/S17S25_rev_{t:05.2f}_9x16.png")
        rec.append(dict(t=t, bully_head=[round(v) for v in inf["bully"]["head"]], bmiss={k: round(v, 1) for k, v in inf["bmiss"].items()}, hands=[[round(a) for a in h] for h in inf["bully"]["hands"]]))
        print(rec[-1])
    S = Image.new("RGB", (480 * 4, 270 * 3))
    for i, im in enumerate(ims): S.paste(im.resize((480, 270)), ((i % 4) * 480, (i // 4) * 270))
    S.save("/tmp/v/bg2rev.png")
