"""Stage 3D: BG2 action poses (S15-S25) for the approved REV2 teen and bully, built on the REV2 rig (no redesign).
Hand targets are shoulder-relative (outward, up, forward) in HEADS; forward = the way the figure faces.
POSE tables: name -> dict(theta, pose, ex, ...extras). Keyframe tracks interpolate pose params numerically."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *
TB = CAST["T"]()["body"]; BB = CAST["BUL"]()["body"]
def _n(v):
    l = math.sqrt(sum(a * a for a in v)) or 1; return tuple(a / l for a in v)
def hd(B, d, reach=1.0):   # hand target as a direction + fraction of arm length (arm length = up+lo, in heads)
    L = (B["arm"]["up"] + B["arm"]["lo"]) * reach; n = _n(d); return (n[0] * L, n[1] * L, n[2] * L)
def ft(dx=0.0, lift=0.0, dz=0.0): return (dx, lift, dz)
E_ = lambda n: expr(n)

def tp(**k):   # teen pose with neutral defaults
    d = dict(TB["neutral_pose"]); d.update(k); return d
def bp(**k):
    d = dict(BB["neutral_pose"]); d.update(k); return d

# ----------------------------------------------------------------------------------------------- TEEN
def T_exp(n, **o):
    e = dict(E_("teen16")[n]); e.update(o); return e
TEEN = {
 # S15 seated on the bench (hips 0.45 m seat)
 "T01_sit_smug":   dict(theta=90, pose=tp(dy=-0.62, hip_dy=-0.62, lean=2, footL=ft(0, 0, 1.55), footR=ft(0, 0, 1.35), knee_pole=(0, 0, 1),
                        handL=(-0.4, -0.9, 0.55), handR=(-0.4, -0.9, 0.55), poleL=(0, -1, 0.2), poleR=(0, -1, 0.2)), ex="smug"),
 "T02_sit_sag":    dict(theta=90, pose=tp(dy=-0.62, hip_dy=-0.62, lean=22, footL=ft(0, 0, 1.45), footR=ft(0, 0, 1.25), knee_pole=(0, 0, 1),
                        handL=(-0.3, -1.1, 0.6), handR=(-0.3, -1.1, 0.6), poleL=(0, -1, 0.2), poleR=(0, -1, 0.2), head_yaw=0, tilt=8), ex="worried"),
 # S16 locker stacking (back to camera, facing the locker wall)
 "T03_stack":      dict(theta=165, pose=tp(lean=4, handL=hd(TB, (0.2, 0.2, 0.9), .8), handR=hd(TB, (0.2, 0.5, 0.9), .85), poleL=(0, -1, -0.2), poleR=(0, -1, -0.2)), ex="neutral"),
 "T04_shove1":     dict(theta=140, pose=tp(lean=-14, hip_dz=-0.1, handL=hd(TB, (0.9, 0.5, 0.2), 1.0), handR=hd(TB, (-0.9, 0.2, 0.2), 0.9), poleL=(0, -1, 0), poleR=(0, -1, 0),
                        footL=ft(0, 0, -0.5), footR=ft(0, 0.1, 0.1)), ex="shock"),
 "T05_square":     dict(theta=165, pose=tp(lean=6, handL=hd(TB, (0.1, 0.0, 0.9), .55), handR=hd(TB, (0.1, 0.0, 0.9), .55), poleL=(0, -1, -.2), poleR=(0, -1, -.2)), ex="neutral"),
 "T06_shove2":     dict(theta=130, pose=tp(lean=-24, hip_dz=-0.2, handL=hd(TB, (1.0, 0.6, -0.1), 1.0), handR=hd(TB, (-0.9, 0.7, 0.1), 1.0), poleL=(0, -1, 0), poleR=(0, -1, 0),
                        footL=ft(0, 0.3, -0.7), footR=ft(0, 0.0, 0.1)), ex="shock"),
 "T07_tired":      dict(theta=150, pose=tp(lean=14, handL=hd(TB, (0, -1, 0.3), .95), handR=hd(TB, (0, -1, 0.3), .95), head_yaw=0), ex="blank"),
}
# ----------------------------------------------------------------------------------------------- BULLY
BULLY = {
 "B01_idle":       dict(theta=-90, pose=bp(), ex=dict(E_("bully")["smile"], **dict(lid=0.4))),
 "B02_shove_ant":  dict(theta=-90, pose=bp(lean=4, handR=hd(BB, (0, 0.1, 0.5), .5), poleR=(0, -1, -0.6), handL=hd(BB, (-0.2, -0.7, 0.3), .5)), ex=E_("bully")["smile"]),
 "B03_shove":      dict(theta=-90, pose=bp(lean=16, hip_dz=0.15, handR=hd(BB, (0, 0.08, 1), 1.0), poleR=(0, -1, -0.1), footR=ft(0, 0, 0.5), footL=ft(0, 0, -0.35)), ex=E_("bully")["laugh"]),
 "B04_haymaker_ant": dict(theta=-125, pose=bp(lean=-6, dy=-0.35, hip_dy=-0.2, handR=hd(BB, (0.0, 0.55, -0.7), .6), poleR=(0, 0.2, 1), handL=hd(BB, (0.1, 0.1, 0.9), .55), footL=ft(0, 0, 0.5), footR=ft(0, 0, -0.5), head_yaw=35), ex=E_("bully")["angry"]),
}
def lab_scene(items, W=2400, H=1000, ppm=330, name="lab.png", scale=0.8, gy=900):
    STATE["defs"] = []
    b = ""; infos = []
    for (who, key, x, ov) in items:
        T = TEEN if who == "T" else BULLY
        d = dict(T[key]); d.update(ov or {})
        s, i = fig2("teen16" if who == "T" else "bully", d["theta"], x, gy, ppm, d["pose"], ex=d["ex"] if isinstance(d["ex"], dict) else E_("teen16" if who == "T" else "bully")[d["ex"]], nopack=d.get("nopack", False))
        b += s; infos.append(i)
        b += f'<text x="{x}" y="{gy+30}" font-size="18" text-anchor="middle" fill="#333">{key}</text>'
    b += f'<line x1="0" x2="{W}" y1="{gy}" y2="{gy}" stroke="#999"/>'
    png(doc(W, H, b, "#F6F3EA"), name, scale); return infos
if __name__ == "__main__":
    lab_scene([("T", k, 160 + 260 * i, None) for i, k in enumerate(TEEN)] + [], name="/home/claude/w/lab_t.png", W=2000, gy=900, scale=0.7)
    lab_scene([("B", k, 200 + 300 * i, None) for i, k in enumerate(BULLY)], name="/home/claude/w/lab_b.png", W=1500, gy=900, scale=0.9)
