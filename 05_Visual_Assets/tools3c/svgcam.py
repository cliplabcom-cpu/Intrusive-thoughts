"""Vector camera: composes the layers' SVG sources (any zoom stays crisp) with the same parallax/gain rule as tools3b.render. Used for key stills at 4K."""
import os, re, json, subprocess, tempfile


def frame(dirpath, order, cam, size=(1920, 1080), ppu=1, out=None, hires=None):
    man = {m["name"]: m for m in json.load(open(os.path.join(dirpath, "manifest.json")))}
    cx, cy, z = cam["x"], cam["y"], cam.get("z", 1.0); c0x, c0y = cam["c0"]; W, H = size; body = ""
    for n in order:
        m = man[n]; sx, sy = m["speed"]; gain = m.get("gain", 1.0); ze = (1 + (z - 1) * gain) * ppu
        lcx, lcy = c0x + (cx - c0x) * sx, c0y + (cy - c0y) * sy
        svg = open(os.path.join(dirpath, n + ".svg")).read(); inner = svg[svg.index(">") + 1: svg.rindex("</svg>")]
        body += f'<g transform="translate({W/2} {H/2}) scale({ze}) translate({-lcx} {-lcy}) translate({m["ox"]} {m["oy"]})">{inner}</g>'
    doc = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg>'
    f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(doc); f.close()
    png = out or f.name[:-4] + ".png"; subprocess.run(["rsvg-convert", "-o", png, f.name], check=True); os.unlink(f.name)
    return png
