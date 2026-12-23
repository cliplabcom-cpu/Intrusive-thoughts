"""Stage 3E BG3 integration previews: stills + S30/S38 clips in 16:9 and native 9:16, plus measured tests. usage: python3 -I bg3_run.py
Everything here is geometry + render evidence; none of it is visual approval."""
import os, sys, json, math, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import bg3_scene as S, camlib as CL
ROOT = S.CL.ROOT
OUT = os.path.join(ROOT, "05_Visual_Assets", "generated", "stage3e", "BG3"); TST = os.path.join(ROOT, "05_Visual_Assets", "tests", "stage3e")
TMP = "/tmp/bg3run"; os.makedirs(OUT, exist_ok=True); os.makedirs(TST, exist_ok=True); os.makedirs(TMP, exist_ok=True)
F16, F9 = (1920, 1080), (608, 1080)
def clamp(v, a, b): return max(a, min(b, v))
def ease(u): u = clamp(u, 0, 1); return u * u * (3 - 2 * u)
def cams(shot, t):
    """returns (cam16, cam9) in plate coordinates; c0 = the shot's START camera (per tools3b convention)."""
    if shot == "S29": z = 1.6 + .1 * ease((t - 1.4) / 1.6); return dict(x=600, y=540, z=z), dict(x=415, y=540, z=1.0)
    if shot == "S31": z = 1.5 + .1 * ease(t / 3.2); return dict(x=1700, y=520, z=z), dict(x=1700, y=540, z=1.3)
    if shot == "S34": return dict(x=600, y=540, z=1.6), dict(x=415, y=540, z=1.0)
    if shot == "S35": return dict(x=400, y=470, z=3.0), dict(x=410, y=470, z=2.0)
    if shot == "S36": return dict(x=640, y=440, z=1.5 + .09 * t / 3.3), dict(x=415, y=540, z=1.0)
    if shot == "S37": return dict(x=960, y=540, z=1.0), dict(x=500, y=540, z=1.0)
    if shot == "S30":
        u = ease((t - 0.7) / 1.8); x = 420 + 920 * u if t >= .7 else 420
        return dict(x=clamp(x + 160, 960, 2880), y=540, z=1.0), dict(x=clamp(x + 60, 304, 3536), y=540, z=1.0)
    if shot == "S38":
        x = 2750 + 500 * ease(t / 1.3); return dict(x=clamp(x + 100, 960, 2880), y=540, z=1.0), dict(x=clamp(x + 50, 304, 3536), y=540, z=1.0)
START = {"S30": (0.0,), "S38": (0.0,)}
def render_frame(args):
    shot, t, t0, out16, out9, ink = args
    st, fg, it, fr = S.shot_items(shot, t)
    if ink: it = [S.inkmatch(i, S.PPM) if isinstance(i, str) and "<defs>" in i[:8] else i for i in it]
    c16, c9 = cams(shot, t); s16, s9 = cams(shot, t0)
    order = S.order(st, fg, it, fr)
    if out16: CL.frame(order, dict(c16, c0=(s16["x"], s16["y"])), out16, F16)
    if out9: CL.frame(order, dict(c9, c0=(s9["x"], s9["y"])), out9, F9)
    return 1
def encode(pat, out, fps=24):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", pat, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], check=True)
if __name__ == "__main__":
    STILLS = [("S29", 1.7), ("S31", 2.0), ("S34", 1.3), ("S35", 0.5), ("S36", 1.5), ("S37", 0.6)]
    jobs = []
    for sh, t in STILLS: jobs.append((sh, t, 0.0, f"{TMP}/{sh}_16.png", f"{TMP}/{sh}_9.png", False))
    for sh, T in (("S30", 2.5), ("S38", 1.3)):
        n = int(round(T * 24)); os.makedirs(f"{TMP}/{sh}", exist_ok=True)
        for f in range(n): jobs.append((sh, f / 24, 0.0, f"{TMP}/{sh}/a{f:03d}.png", f"{TMP}/{sh}/b{f:03d}.png", False))
    with Pool(3) as p: p.map(render_frame, jobs)
    for sh, _ in STILLS:
        shutil.copy(f"{TMP}/{sh}_16.png", f"{OUT}/BG3_{sh}_16x9_still.png"); shutil.copy(f"{TMP}/{sh}_9.png", f"{OUT}/BG3_{sh}_9x16_still.png")
    for sh in ("S30", "S38"):
        encode(f"{TMP}/{sh}/a%03d.png", f"{OUT}/BG3_{sh}_16x9_track_24fps.mp4"); encode(f"{TMP}/{sh}/b%03d.png", f"{OUT}/BG3_{sh}_9x16_track_24fps.mp4")
    print("rendered", len(jobs))
