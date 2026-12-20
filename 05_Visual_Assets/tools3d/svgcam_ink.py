"""Vector camera with CONSTANT on-screen ink (stage 3D, additive to tools3c/svgcam.py): every stroke renders at its authored 5/3/2 px
whatever the zoom (vector-effect non-scaling-stroke). Macro-scaled strokes authored inside the 1/5.833 groups (11.67/29.17/17.50) are mapped back to 2/5/3."""
import os, re, json, subprocess, tempfile
MAP = {"11.67": "2", "29.17": "5", "17.50": "3", "11.7": "2", "29.2": "5", "17.5": "3"}
def inkfix(inner):
    inner = re.sub(r'stroke-width="([\d.]+)"', lambda m: f'vector-effect="non-scaling-stroke" stroke-width="{MAP.get(m.group(1), m.group(1))}"', inner)
    return inner
def frame(dirpath, order, cam, size=(1920, 1080), ppu=1, out=None, ink=True, extra=""):
    man = {m["name"]: m for m in json.load(open(os.path.join(dirpath, "manifest.json")))}
    cx, cy, z = cam["x"], cam["y"], cam.get("z", 1.0); c0x, c0y = cam["c0"]; W, H = size; body = ""
    for n in order:
        m = man[n]; sx, sy = m["speed"]; gain = m.get("gain", 1.0); ze = (1 + (z - 1) * gain) * ppu
        lcx, lcy = c0x + (cx - c0x) * sx, c0y + (cy - c0y) * sy
        svg = open(os.path.join(dirpath, n + ".svg")).read(); inner = svg[svg.index(">") + 1: svg.rindex("</svg>")]
        if ink: inner = inkfix(inner)
        body += f'<g transform="translate({W/2} {H/2}) scale({ze}) translate({-lcx} {-lcy}) translate({m["ox"]} {m["oy"]})">{inner}</g>'
    doc = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{extra}{body}</svg>'
    f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(doc); f.close()
    png = out or f.name[:-4] + ".png"; subprocess.run(["rsvg-convert", "-o", png, f.name], check=True); os.unlink(f.name)
    return png
