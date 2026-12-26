"""Stage 4B shared: imports 4A helpers, applies the project line-weight rule, renders both formats.
Rev 2 copy of tools4b. LINE-WEIGHT RULE (PROPOSED): character contour = clamp(0.07 x head-height px, 2.5, 5) before camera zoom,
so it matches the environment's 5 (contour) / 3 (interior) at near scale and thins with distance. Approved source untouched."""
import os, sys, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools3f"))
from common import *
from multiprocessing import Pool
import itbody
OUT = os.path.join(ROOT, "06_Animation", "stage4b_r2")
FPS = 24
def clw(H): return max(2.5, min(5.0, H * .07))
assert clw(80) == 5.0 and clw(20) == 2.5
_init = itbody.Fig.__init__
def _fig_init(s, *a, **k):
    _init(s, *a, **k); s.lw = clw(s.H)
itbody.Fig.__init__ = _fig_init
# Rev 2: the silhouette keeps clw(); each facial feature has its own, finer weight (x head height, floor 0.9 px).
import ithead
FACE_LW = dict(eye=.017, brow=.018, nose=.022, mouth=.024, ear=.024)
def _fine(name, k):
    orig = getattr(ithead.Head, name)
    def wrapped(h, *a, **kw):
        keep = h.lw; h.lw = max(.9, h.H * k)
        try: return orig(h, *a, **kw)
        finally: h.lw = keep
    setattr(ithead.Head, name, wrapped)
for _n, _k in FACE_LW.items(): _fine(_n, _k)
FACE_CONTOUR = .75                                # head/hair outline relative to the body silhouette
_hinit = ithead.Head.__init__
def _head_init(h, *a, **k):
    _hinit(h, *a, **k); h.lw *= FACE_CONTOUR
ithead.Head.__init__ = _head_init

def _one(a):
    fn, i, t, tmp = a
    wide, tall = fn(t)
    wide.save(f"{tmp}/a{i:05d}.png"); tall.save(f"{tmp}/b{i:05d}.png")

def render(name, fn, t0, t1, test=None):
    """fn(t) -> (1920x1080, 608x1080). test=[times] writes a still sheet to /tmp/v/<name>.png instead of video."""
    os.makedirs(OUT, exist_ok=True); tmp = f"/tmp/p_{name}"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    ts = test or [t0 + i / FPS for i in range(int(round((t1 - t0) * FPS)))]
    with Pool(2) as p: p.map(_one, [(fn, i, t, tmp) for i, t in enumerate(ts)], chunksize=1)
    if test:
        from PIL import Image
        rows = (len(ts) + 2) // 3
        S = Image.new("RGB", (1920 + 640, 360 * rows), "#000")
        for i in range(len(ts)):
            S.paste(Image.open(f"{tmp}/a{i:05d}.png").resize((640, 360)), (i % 3 * 640, i // 3 * 360))
            S.paste(Image.open(f"{tmp}/b{i:05d}.png").resize((203, 360)), (1920 + i % 3 * 212, i // 3 * 360))
        S.save(f"/tmp/v/{name}.png"); return
    for pre, tag in (("a", "16x9"), ("b", "9x16")):
        out = os.path.join(OUT, f"{name}_{tag}_v03.mp4")
        encode(f"{tmp}/{pre}%05d.png", out)
        sheet(out, os.path.join(OUT, f"{name}_{tag}_v03_contact.png"), t1 - t0, tag)
    shutil.rmtree(tmp)

def sheet(video, out, dur, tag):
    cols = 6 if tag == "16x9" else 10; n = int(dur * 2) or 1; rows = -(-n // cols)
    size = "320:180" if tag == "16x9" else "162:288"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-vf", f"fps=2,scale={size},tile={cols}x{rows}", "-frames:v", "1", out], check=True)
import itchars2
_glasses = itchars2.glasses
def _fine_glasses(h, ex):
    keep = h.lw; h.lw = max(.9, h.H * .022)
    try: return _glasses(h, ex)
    finally: h.lw = keep
itchars2.glasses = _fine_glasses
