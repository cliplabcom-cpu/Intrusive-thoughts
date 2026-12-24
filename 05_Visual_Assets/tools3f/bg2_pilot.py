"""Stage 4A pilot, BG2 S17-S25 (t=2.0..18.4 on the S16 clock). Fixes over 3E, all on deep-copied keys:
 S21 the hand stays in the dent until it can leave it; S25 no floor target until the body has finished bending;
 S17 cry-mime aimed at the DRAWN eyes; S18 thought-burst artwork. usage: python3 -I bg2_pilot.py [test]"""
import os, sys, copy, math, json, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from multiprocessing import Pool
import bg2_rev as V
import bg2_render as R, bg2_s18 as S18, rig as RG, ithead
C = V.C; Key, Track, bs, hd, BB = V.Key, V.Track, V.bs, V.hd, V.BB
# ---- record the drawn eye centres so the cry-mime targets real eyes, not a head-anchor guess
_eye = ithead.Head.eye
def _rec_eye(s, side, ex, skin):
    out = _eye(s, side, ex, skin)
    if out and RG.RecFig.LAST is not None:
        x, y, z, k = s.P(side * s.sp["eye"]["le"], s.sp["eye"]["y"] + ex.get("eye_dy", 0)); RG.RecFig.LAST.setdefault("eyes", []).append((x, y))
    return out
ithead.Head.eye = _rec_eye
keys = copy.deepcopy(V.keys)
def key(t): return [k for k in keys if abs(k.t - t) < 1e-6][0]
def insert(t, like, **kw):
    k = copy.deepcopy(key(like)); k.t = t
    for a, v in kw.items(): setattr(k, a, v)
    keys.append(k); keys.sort(key=lambda k: k.t)
# S17: aim both fists at the drawn eyes (measured with the mime pose applied)
_, info, _, _ = Track("bully", keys, 330, C.GY).draw(3.5)
EYES = sorted(info["eyes"]) if info.get("eyes") else [(info["head"][0] - 12, info["head"][1] - 44)]
for t in (3.5, 3.7, 3.9):
    k = key(t); j = 4 if t == 3.7 else 0
    k.abs = {"handL": (EYES[0][0] + j, EYES[0][1] + 3), "handR": (EYES[-1][0] + 6, EYES[-1][1] + 3 - j)}
# S21: hold the dent pose to 12.64, then leave with no screen target (the 3D blend kept the target while the body pulled away)
insert(12.64, 12.5)
for t in (12.7,):
    k = key(t); k.abs = {}; k.pose = bs(lean=6, footR=C.ft(0, .2, .9), footL=C.ft(0, 0, -.9), poleR=(0, -1, -.2), poleL=(0, -1, -.2),
                                        handR=hd(BB, (0, .1, 1), .85), handL=hd(BB, (0, -.3, .4), .8))
# S25: finish bending first, only then put the hand on the cap
insert(17.44, 17.5, abs={})
bully = Track("bully", keys, 330, C.GY); R.bully = bully
# ---- life: breathing, blinks, talking mouths (additive on the evaluated key state)
TALK = [(2.9, 4.0), (9.8, 10.9)]        # "Wah. Wah. Wah."  /  "...You pushed me?"
def alive(track, phase, talker=False):
    base = track.at
    def at(t):
        st = base(t); ex = dict(st["extra"].get("exo") or {})
        if (t + phase) % 2.7 < .09: ex["eye"] = .05
        if talker and any(a <= t < b for a, b in TALK): ex["mouth"] = dict(curve=-.012, skew=0, open=.015 + .075 * abs(math.sin(t * 11)), w=16)
        if ex: st["extra"] = dict(st["extra"], exo=ex)
        st["pose"] = dict(st["pose"], dy=st["pose"].get("dy", 0) + .018 * math.sin(2 * math.pi * (t + phase) / 2.2))
        return st
    track.at = at
# teen jab: retract the hand instead of chasing the bully's head as he pulls away (12.7)
tk = copy.deepcopy(C.teen.keys)
for k in tk:
    if abs(k.t - 12.7) < 1e-6: k.abs = {}; k.pose = dict(k.pose, handR=hd(C.TB, (0, .15, .8), .75))
for k in tk:      # headlock: at lean 72 the rig's torso separates from the hips; 45 stays connected
    if 13.6 < k.t < 14.55: k.pose = dict(k.pose, lean=45)
teen = Track("teen16", tk, 330, C.GY); C.teen = R.teen = teen
alive(teen, .9); alive(bully, 0, True)
# ---------------------------------------------------------------- S18 (flat ECU, 4.6..7.2)
def hero():
    """teen as a muscle-bound hero flinging the bully through a bully-shaped hole. Drawn in colour, then cyan-halftoned."""
    st = lambda w=7: f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
    brick = "".join(f'<rect x="{960 + c * 120 + (60 if r % 2 else 0)}" y="{60 + r * 62}" width="120" height="62" fill="#C9C9C9" {st(4)}/>' for r in range(11) for c in range(6))
    hole = f'<polygon points="1190,230 1260,170 1330,215 1420,190 1415,300 1490,360 1400,420 1430,520 1310,490 1230,540 1220,420 1130,380 1210,330" fill="#3A3A3A" {st(10)}/>'
    limb = lambda d, w: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 14}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#E8E8E8" stroke-width="{w}" stroke-linecap="round"/>'
    body = (limb("M640,470 L590,640 L560,780", 70) + limb("M720,470 L810,620 L850,780", 70)
            + f'<path d="M520,250 Q680,190 830,260 L730,490 L630,490 Z" fill="#8A8A8A" {st(9)}/>'
            + limb("M545,285 Q430,370 500,430", 80) + limb("M800,270 Q930,330 1000,210", 80)
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E8E8E8" {st()}/>' for x, y, r in ((470, 355, 62), (900, 292, 66), (1010, 205, 42), (505, 435, 38)))
            + f'<circle cx="675" cy="165" r="82" fill="#F0F0F0" {st(9)}/>'
            + f'<path d="M598,140 Q610,70 690,82 Q700,40 735,52 Q720,75 752,110 Q720,100 700,118 Q650,100 598,140 Z" fill="#555" {st()}/>'
            + f'<path d="M642,150 l34,12 M735,150 l-34,12" fill="none" {st(10)}/><circle cx="662" cy="176" r="9"/><circle cx="714" cy="176" r="9"/><path d="M646,212 Q690,240 730,206 L726,220 Q690,252 650,224 Z" fill="#fff" {st()}/>')
    fly = (limb("M1270,330 L1190,420 L1120,400", 44) + limb("M1300,300 L1380,400 L1350,460", 44) + limb("M1260,290 L1190,230", 36) + limb("M1330,280 L1400,200", 36)
           + f'<ellipse cx="1295" cy="312" rx="66" ry="86" transform="rotate(38 1295 312)" fill="#777" {st(9)}/><circle cx="1350" cy="230" r="52" fill="#F0F0F0" {st()}/>'
           + f'<path d="M1372,190 q60,-30 74,20 l-66,8 Z" fill="#fff" {st()}/><path d="M1328,222 l18,18 m0,-18 l-18,18 M1360,226 l18,18 m0,-18 l-18,18" fill="none" {st(6)}/><ellipse cx="1350" cy="262" rx="13" ry="17" fill="{INK}"/>')
    lines = "".join(f'<path d="M{1020 + i * 14},{255 + i * 46} l120,-4" fill="none" {st(8)}/>' for i in range(4))
    return brick + hole + body + fly + lines
def s18(t, burst=True):
    u = t - 4.6
    name = "S18_0_sag" if u < .6 else "S18_1_narrow" if u < 1.1 else "S18_2_vein" if u < 1.5 else "S18_3_daydream" if u < 2.3 else "S18_4_nod"
    im = svg_img(S18.face(name)).convert("RGB")
    z = 1 + .04 * u / 2.6; nod = 26 * math.sin(math.pi * U(u, 2.3, 2.55)); w, h = int(1920 * z), int(1080 * z)
    im = im.resize((w, h)).crop(((w - 1920) // 2, int((h - 1080) / 2 - nod), (w - 1920) // 2 + 1920, int((h - 1080) / 2 - nod) + 1080))
    if burst and 1.5 <= u < 2.3: im = s18_burst(im, u)
    return im
def s18_burst(base, u):
    sc = U(u, 1.5, 1.62) * (1 + .08 * math.sin(math.pi * U(u, 1.62, 1.75)))
    return thought(base, f'<g transform="translate(960 430) scale(.66) translate(-1040 -430)">{hero()}</g>', sc, 960, 420, 760, 440)
def frame916_s18(t):
    """native vertical framing for S18: face centred; the burst is rescaled to fit the 608 px window."""
    from PIL import Image
    u = t - 4.6
    base = s18(t, False).crop((656, 0, 1264, 1080))
    if not 1.5 <= u < 2.3: return base
    lay = s18_burst(None, u).crop((180, 0, 1740, 880)).resize((600, 338))  # burst layer only, so no rectangle seam
    out = base.convert("RGBA"); out.alpha_composite(lay, (4, 16)); return out.convert("RGB")
def one(args):
    i, t, tmp = args
    if 4.6 <= t < 7.2: a = s18(t); b = frame916_s18(t)
    else:
        _T[0] = t; a, _ = R.frame(t); b = a.crop((656, 0, 1264, 1080))
    line = "Wah. Wah. Wah." if 2.9 <= t < 4.0 else "...You pushed me?" if 9.8 <= t < 10.9 else None
    if line: caption(a, line); caption(b, line)
    a.save(f"{tmp}/a{i:04d}.png"); b.save(f"{tmp}/b{i:04d}.png")
# the floor backpack is drawn onto the background so it can never cover a body
_bg, _fp = R.bg, R.floor_pack
def _bg_pack(cx=960, cy=540, z=1.0, *a, **k):
    im = _bg(cx, cy, z, *a, **k)
    if _T[0] >= 7.2: im = R.compose(im, _fp(_T[0]), (cx, cy, z), tmp=f"/tmp/_pk{os.getpid()}.png")
    return im
_T = [0]; R.bg = _bg_pack; R.floor_pack = lambda t: ""
_cp = R.compose
R.compose = lambda im, body, cam=(960, 540, 1.0), tmp=None: _cp(im, body, cam, tmp or f"/tmp/_fig{os.getpid()}.png")
# ---------------------------------------------------------------- tests
def measure():
    miss = []; eyes = []; out = []
    for f in range(int(2.0 * 24), int(18.4 * 24)):
        t = f / 24
        if 4.6 <= t < 7.2: continue
        _, ti0, _, _ = C.teen.draw(t); _, bi0, _, _ = bully.draw(t)
        _, ti, tm, _ = C.teen.draw(t, link={"head": bi0["head"]}); _, bi, bm, _ = bully.draw(t, link={"head": ti0["head"]})
        for who, m in (("teen", tm), ("bully", bm)):
            for h, v in m.items():
                if v > 10: miss.append((round(t, 3), who, h, round(v, 1)))
        if 3.5 <= t <= 3.9 and len(bi.get("eyes", [])):
            eyes.append(max(min(math.hypot(h[0] - e[0], h[1] - e[1]) for h in bi["hands"]) for e in bi["eyes"]))
        cx, cy, z = R.camera(t)
        if z == 1.0:
            for who, inf in (("teen", ti), ("bully", bi)):
                x = 960 + inf["head"][0] - cx
                if not 656 <= x <= 1263: out.append((round(t, 3), who, round(x)))
    return dict(frames_with_hand_target_miss_over_10px=miss, cry_mime_worst_eye_to_nearest_fist_px=round(max(eyes), 1) if eyes else None,
                eyes_recorded=len(info.get("eyes", [])), heads_outside_9x16_wide_shots=out[:20], n_heads_outside=len(out))
if __name__ == "__main__":
    os.makedirs(PIL_OUT, exist_ok=True)
    r = measure(); print(r); json.dump(r, open(os.path.join(PIL_OUT, "BG2_tests.json"), "w"), indent=1)
    tmp = "/tmp/p_bg2"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    ts = [2.0 + i / 24 for i in range(int(round(16.4 * 24)))]
    if "test" in sys.argv:
        ts = [3.6, 4.1, 5.0, 6.4, 12.3, 12.66, 14.0, 17.44, 17.65]
    with Pool(2) as p: p.map(one, [(i, t, tmp) for i, t in enumerate(ts)])
    if "test" not in sys.argv:
        encode(tmp + "/a%04d.png", os.path.join(PIL_OUT, "PILOT_BG2_S17-S25_16x9_v01.mp4")); encode(tmp + "/b%04d.png", os.path.join(PIL_OUT, "PILOT_BG2_S17-S25_9x16_v01.mp4"))
    else:
        from PIL import Image
        S = Image.new("RGB", (640 * 3, 360 * 3))
        for i in range(len(ts)): S.paste(Image.open(f"{tmp}/a{i:04d}.png").resize((640, 360)), (i % 3 * 640, i // 3 * 360))
        S.save("/tmp/v/bg2.png")
