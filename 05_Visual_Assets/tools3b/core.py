"""Stage 3B core: scale budget, layer model, compositor, checks. Master frame = 1920x1080 per frame at 1080p
(production masters are 2x this). Everything here is geometry + proxy art built from flat blocks: it tests
LAYER STRUCTURE, COVERAGE and MOTION, not final art quality."""
import os, sys, math, subprocess, tempfile, hashlib
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from boards_common import R, P, C, L, T, G, INK  # same flat-vector helpers as the 3A boards

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
REF = os.path.join(ROOT, "05_Visual_Assets", "tests", "ref")
W, H = 1920, 1080
ADULT_M = 1.75  # reference norm: adult protagonist = 100 height units = 1.75 m (assumption, not from the project)
UNITS = dict(child8=72, teen16=88.8, adult=100, grandpa72=92.9, bully=103.6, wife=93.8, teacher=105, boss=90, son=101.5, daughter=93.8)
# px per metre at the 1080p master, per environment (chosen from shot framing, see SCALE_VALIDATION.md)
PPM = dict(BG1=240, BG2=330, BG3=250, BG4=240, BG4M=1400, BG5H=90, BG5R=180)
# real-world reference sizes in metres (general ergonomic norms; used as reference, tolerance +-15%)
NORM = dict(door=2.03, door_w=0.9, desk_h=0.74, chair_seat=0.45, sofa_seat=0.45, sofa_back=0.85, sofa_len=2.0,
            moto_seat=0.80, moto_len=2.1, moto_wheel=0.65, locker_h=1.85, panel_h=1.5, window_sill=0.9, ceiling=2.8)


def fig_px(name, ppm):
    return UNITS[name] / 100 * ADULT_M * ppm


def figure(name, ppm, flip=False):
    im = Image.open(os.path.join(REF, name + ".png")).convert("RGBA")
    h = round(fig_px(name, ppm))
    w = round(im.width * h / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


class Layer:
    def __init__(s, name, w, h, ox, oy, speed=(1.0, 1.0), role="object", svg="", rests_on=None, gain=1.0, image=None, mover=None):
        s.name, s.w, s.h, s.ox, s.oy, s.speed, s.role, s.svg, s.rests_on, s.gain = name, int(w), int(h), ox, oy, speed, role, svg, rests_on, gain
        s.image, s.mover = image, mover  # mover(t)->(dx,dy) extra motion in MG coordinates (characters)
        s._img = None

    def img(s):
        if s.image is not None:
            return s.image
        if s._img is None:
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}">{s.svg}</svg>'
            f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(svg); f.close()
            png = f.name[:-4] + ".png"
            subprocess.run(["rsvg-convert", "-o", png, f.name], check=True)
            s._img = Image.open(png).convert("RGBA"); s._img.load(); os.unlink(f.name); os.unlink(png)
        return s._img


def render(layers, cam, size=(W, H), only=None, resample=Image.BILINEAR):
    """cam = dict(x,y,z,rot,c0=(x0,y0)): camera view centre in MG coords, zoom z, rotation (deg).
    Returns RGBA composite. A layer with speed s shows the window centred at c0 + (c-c0)*s."""
    out = Image.new("RGBA", size, (0, 0, 0, 0))
    cx, cy, z, rot = cam["x"], cam["y"], cam.get("z", 1.0), cam.get("rot", 0.0)
    c0x, c0y = cam["c0"]
    th = math.radians(rot)
    for ly in layers:
        if only and ly.role not in only:
            continue
        sx, sy = ly.speed
        lcx = c0x + (cx - c0x) * sx
        lcy = c0y + (cy - c0y) * sy
        ze = 1 + (z - 1) * ly.gain
        ex, ey = ly.mover(cam.get("t", 0)) if ly.mover else (0, 0)
        # output pixel (u,v) -> layer pixel: layer coords = MG coords - (ox,oy) - mover
        a, b = math.cos(th) / ze, -math.sin(th) / ze
        d, e = math.sin(th) / ze, math.cos(th) / ze
        # centre of output maps to (lcx,lcy) in MG coords
        u0, v0 = size[0] / 2, size[1] / 2
        c = lcx - ly.ox - ex - a * u0 - b * v0
        f = lcy - ly.oy - ey - d * u0 - e * v0
        im = ly.img().transform(size, Image.AFFINE, (a, b, c, d, e, f), resample=resample)
        out = Image.alpha_composite(out, im)
    return out


def screen_pos(layer, mgpt, cam, size=(W, H)):
    """Where the layer's point (given in MG alignment coords) appears on screen (analytic, same math as render)."""
    cx, cy, z, rot = cam["x"], cam["y"], cam.get("z", 1.0), cam.get("rot", 0.0)
    c0x, c0y = cam["c0"]
    sx, sy = layer.speed
    ze = 1 + (z - 1) * layer.gain
    ex, ey = layer.mover(cam.get("t", 0)) if layer.mover else (0, 0)
    lcx, lcy = c0x + (cx - c0x) * sx, c0y + (cy - c0y) * sy
    dx, dy = (mgpt[0] + ex - lcx) * ze, (mgpt[1] + ey - lcy) * ze
    th = math.radians(rot)
    return size[0] / 2 + dx * math.cos(th) + dy * math.sin(th), size[1] / 2 - dx * math.sin(th) + dy * math.cos(th)  # inverse of render()'s transform


def ease(t):  # smoothstep
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def coverage(layers, cams, size=(W, H)):
    """Exposed-empty-area test: composite ONLY the 'cover' layers for every camera sample; any pixel with alpha<250 is a gap."""
    worst, first, bbox = 0, None, None
    for i, cam in enumerate(cams):
        a = np.array(render(layers, cam, size, only={"cover"}).getchannel("A"))
        gap = a < 250
        n = int(gap.sum())
        if n > worst:
            worst = n
            ys, xs = np.where(gap)
            bbox = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
        if n and first is None:
            first = i
    return worst, first, bbox
