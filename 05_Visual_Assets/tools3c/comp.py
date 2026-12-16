"""Stage 3C compositing helpers: load exported layer PNGs as tools3b Layers (at 1080p or full 4K) and paste REV2 cutouts."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools3b"))
from core import Layer, render, figure, PPM, W, H
from PIL import Image


def load(outdir, ppu=1, only=None, speeds=None):
    """ppu = pixels per plate unit wanted (1 = 1080p tests, 2 = native 4K). Layer ox/oy are scaled to match, so cam coordinates must be scaled by ppu too (see rend)."""
    Ls = {}
    for m in json.load(open(os.path.join(outdir, "manifest.json"))):
        if only and m["name"] not in only: continue
        im = Image.open(os.path.join(outdir, m["png"])).convert("RGBA")
        tw, th = round(m["w"] * ppu), round(m["h"] * ppu)
        if im.size != (tw, th): im = im.resize((tw, th), Image.LANCZOS)
        sp = (speeds or {}).get(m["name"], tuple(m["speed"]))
        Ls[m["name"]] = Layer(m["name"], tw, th, m["ox"] * ppu, m["oy"] * ppu, speed=sp, role=m["role"], image=im)
    return Ls


def rend(layers, cam, ppu=1, size=None):
    """Render plate-unit camera `cam` (x,y,z,rot,c0 in plate units) at ppu pixels per unit."""
    c = dict(cam); c["x"] *= ppu; c["y"] *= ppu; c["c0"] = (cam["c0"][0] * ppu, cam["c0"][1] * ppu)
    return render(layers, c, size or (W * ppu, H * ppu))


def still(layers, cx, cy, z=1.0, size=(W, H), figs=()):
    """layers in draw order; figs = [(name, ppm, flip, x, feet_y)] in plate coords. Returns RGBA at `size` (1080p units unless size is 2x)."""
    cam = dict(x=cx, y=cy, z=z, rot=0, c0=(cx, cy))
    return render(layers, cam, size)
