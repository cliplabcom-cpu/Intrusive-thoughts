"""Shared bits for the Stage 3C animation tests. Every test writes a dict into tests/stage3c/results/<name>.json with PASS / FAIL / NOT TESTED and its numbers."""
import os, sys, json, subprocess, tempfile, math, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "tools3b"))
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from comp import load, rend
from core import Layer, render, figure, screen_pos, ease, W, H
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ART = os.path.join(ROOT, "04_Environments_and_Props", "art_stage3c")
OUT = os.path.join(ROOT, "05_Visual_Assets", "tests", "stage3c"); RES = os.path.join(OUT, "results")
for d in (OUT, RES): os.makedirs(d, exist_ok=True)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(n): return ImageFont.truetype(FONT, n) if os.path.exists(FONT) else ImageFont.load_default()
WIN = (656, 1263)   # 9:16 centre window in a 1920 frame


def save(name, d): json.dump(d, open(os.path.join(RES, name + ".json"), "w"), indent=1, default=str)


def video(frames, path, fps=24):
    tmp = tempfile.mkdtemp()
    for i, f in enumerate(frames): f.convert("RGB").save(os.path.join(tmp, f"{i:04d}.png"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "%04d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", path], check=True)
    shutil.rmtree(tmp)


def blur(fn, t, n=4, shutter=0.5, fps=24):
    """Average n sub-frames across a `shutter`-frame exposure centred on t (frame index). fn(t)->RGBA."""
    acc = None
    for k in range(n):
        im = np.array(fn(t + (k / (n - 1) - 0.5) * shutter if n > 1 else t).convert("RGBA"), dtype=np.float32)
        acc = im if acc is None else acc + im
    return Image.fromarray((acc / n).astype(np.uint8), "RGBA")


def sheet(imgs, labels, cols, path, w=640, pad=8, win916=False):
    h = round(w * 9 / 16); rows = math.ceil(len(imgs) / cols)
    S = Image.new("RGB", (cols * (w + pad) + pad, rows * (h + 34 + pad) + pad), (30, 30, 34)); d = ImageDraw.Draw(S)
    for i, (im, lb) in enumerate(zip(imgs, labels)):
        x, y = pad + (i % cols) * (w + pad), pad + (i // cols) * (h + 34 + pad)
        im = im.convert("RGB").resize((w, h)); S.paste(im, (x, y + 30))
        if win916:
            k = w / 1920; d.rectangle([x + WIN[0] * k, y + 30, x + WIN[1] * k, y + 30 + h - 1], outline=(255, 255, 0), width=2)
        d.text((x + 4, y + 4), lb, font=font(18), fill=(255, 255, 255))
    S.save(path)


def over(base, im, x, y):
    base = base.copy(); base.alpha_composite(im, (round(x), round(y))); return base


def coverage_gaps(layers, cams, size=(W, H)):
    from core import coverage
    return coverage(layers, cams, size)
