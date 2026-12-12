import os, json, subprocess, shutil, tempfile
from plates import *
OUTD = os.path.join(ROOT, "05_Visual_Assets", "tests", "parallax")
FPS = 24


def contact_drift(layers, cams):
    """Sliding / floating test: for every object layer declaring rests_on, the object's contact point and the
    surface's point at the same MG coordinate must keep a constant screen offset. Returns max drift in px."""
    by = {l.name: l for l in layers}
    res = {}
    for l in layers:
        if not l.rests_on:
            continue
        s = by[l.rests_on]
        pt = (l.ox + l.w / 2, l.oy + l.h)  # a contact point at the layer's base, MG alignment coords
        d0 = None; worst = 0.0
        for c in cams:
            a, b = screen_pos(l, pt, c), screen_pos(s, pt, c)
            d = (a[0] - b[0], a[1] - b[1])
            d0 = d0 or d
            worst = max(worst, abs(d[0] - d0[0]), abs(d[1] - d0[1]))
        res[f"{l.name} on {s.name}"] = round(worst, 2)
    return res


def layer_speeds(layers, cams):
    """max px/frame displacement per layer on screen (24 fps) for a fixed MG point."""
    out = {}
    for l in layers:
        pt = (l.ox + l.w / 2, l.oy + l.h / 2)
        pos = [screen_pos(l, pt, c) for c in cams]
        out[l.name] = round(max(math.hypot(pos[i + 1][0] - pos[i][0], pos[i + 1][1] - pos[i][1]) for i in range(len(pos) - 1)), 1)
    return out


def make_video(layers, cams, path, size=(1280, 720), overlay=None, win916=None):
    tmp = tempfile.mkdtemp()
    for i, c in enumerate(cams):
        fr = render(layers, c, (W, H))
        bg = Image.new("RGB", (W, H), (250, 247, 240)); bg.paste(fr, (0, 0), fr)
        if overlay:
            overlay(bg, i, c)
        bg.resize(size, Image.LANCZOS).save(os.path.join(tmp, f"{i:04d}.png"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "%04d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "24", path], check=True)
    # contact sheet: 6 evenly spaced frames
    ids = [int(k * (len(cams) - 1) / 5) for k in range(6)]
    sheet = Image.new("RGB", (3 * 640, 2 * 360), "white")
    for k, i in enumerate(ids):
        sheet.paste(Image.open(os.path.join(tmp, f"{i:04d}.png")).resize((640, 360)), ((k % 3) * 640, (k // 3) * 360))
    sheet.save(path.replace(".mp4", "_sheet.png"))
    shutil.rmtree(tmp)


def cams_from(xf, yf, dur, c0, zf=None, rf=None):
    n = int(round(dur * FPS)) + 1
    out = []
    for i in range(n):
        t = i / FPS
        out.append(dict(x=xf(t), y=yf(t), z=zf(t) if zf else 1.0, rot=rf(t) if rf else 0.0, c0=c0, t=t))
    return out


def extent_report(layers, cams):
    """Layer-run-out test: does every layer's drawn width cover the window it is asked to show on every frame?"""
    bad = []
    for l in layers:
        sx = l.speed[0]; c0x = cams[0]["c0"][0]
        lo = min(c0x + (c["x"] - c0x) * sx - W / 2 / (1 + (c.get("z", 1) - 1) * l.gain) for c in cams)
        hi = max(c0x + (c["x"] - c0x) * sx + W / 2 / (1 + (c.get("z", 1) - 1) * l.gain) for c in cams)
        short = max(0, l.ox - lo) + max(0, hi - (l.ox + l.w))
        if short > 0.5:
            bad.append((l.name, l.role, round(short)))
    return bad

