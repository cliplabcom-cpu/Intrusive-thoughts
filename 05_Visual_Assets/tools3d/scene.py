"""Stage 3D: BG2 scene compositor (ENV-02 layers from Stage 3C + posed REV2 figures + props/FX), with a generic camera."""
import os, sys, math, json, tempfile, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "tools3c")); sys.path.insert(0, os.path.join(HERE, "..", "tools3b"))
from PIL import Image, ImageDraw, ImageFont
from anim import *
import fx
from comp import load, rend
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ART = os.path.join(ROOT, "04_Environments_and_Props", "art_stage3c", "ENV-02")
W, H = 1920, 1080; PLATE0 = 1200      # frame x = plate x - 1200 (S16 settled camera 2160)
_L = None
def layers():
    global _L
    if _L is None:
        _L = load(ART, 1)
        for n in ("ENV-02_L0_wall_lockers", "ENV-02_L2_floor"): _L[n].role = "cover"
    return _L
def bg(cx=960, cy=540, z=1.0, crowd="swivel", lock=None, bench=False):
    L = layers(); o = [L["ENV-02_L0_wall_lockers"]]
    if lock: o.append(L[f"ENV-02D_{lock}"])
    if crowd: o.append(L[f"ENV-02_L1_crowd_{crowd}"])
    o.append(L["ENV-02_L2_floor"])
    if bench: o.append(L["ENV-02_L3_bench"])
    X = cx + PLATE0
    return rend(o, dict(x=X, y=cy, z=z, rot=0, c0=(X, cy)), 1)
def svg_png(body, path_png, cx=960, cy=540, z=1.0, w=W, h=H):
    g = f'<g transform="translate({w/2},{h/2}) scale({z}) translate({-cx},{-cy})">{body}</g>'
    svg = doc(w, h, g)
    f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(svg); f.close()
    subprocess.run(["rsvg-convert", "-o", path_png, f.name], check=True); os.unlink(f.name)
    return Image.open(path_png).convert("RGBA")
def compose(bgim, body, cam=(960, 540, 1.0), tmp="/tmp/_fig.png"):
    STATE["defs"] = STATE["defs"]
    fg = svg_png(body, tmp, *cam); out = bgim.copy(); out.alpha_composite(fg); return out
