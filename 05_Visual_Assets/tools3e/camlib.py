"""Stage 3E vector camera with injected scene items (characters, props) between environment layers.
Same parallax rule as tools3c/svgcam.py and tools3d/svgcam_ink.py: layer centre = c0 + (cam - c0) * speed, zoom = 1 + (z-1)*gain.
Environment strokes stay at their authored 5/3/2 px (constant ink, the 3D finding); items scale with the camera unless ink=True.
order: list of layer names (str) or ("item", svg_fragment[, name]) tuples drawn in plate coordinates at speed 1.0."""
import os, re, json, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ENV3 = os.path.join(ROOT, "04_Environments_and_Props", "art_stage3e", "ENV-03")
_MAN = {}
def manifest(dirpath=ENV3):
    if dirpath not in _MAN: _MAN[dirpath] = {m["name"]: m for m in json.load(open(os.path.join(dirpath, "manifest.json")))}
    return _MAN[dirpath]
def _inkfix(inner): return re.sub(r'stroke-width="([\d.]+)"', lambda m: f'vector-effect="non-scaling-stroke" stroke-width="{m.group(1)}"', inner)
_SVG = {}
def layer_inner(dirpath, n):
    k = (dirpath, n)
    if k not in _SVG:
        svg = open(os.path.join(dirpath, n + ".svg")).read(); _SVG[k] = svg[svg.index(">") + 1: svg.rindex("</svg>")]
    return _SVG[k]
def svg_doc(order, cam, size=(1920, 1080), ppu=1, dirpath=ENV3, env_ink=True, bg=None):
    man = manifest(dirpath); cx, cy, z = cam["x"], cam["y"], cam.get("z", 1.0); c0x, c0y = cam["c0"]; W, H = size; body = ""
    if bg: body += f'<rect width="{W}" height="{H}" fill="{bg}"/>'
    for o in order:
        if isinstance(o, tuple):
            frag = o[1]; ze = z * ppu
            body += f'<g transform="translate({W/2} {H/2}) scale({ze}) translate({-cx} {-cy})">{frag}</g>'; continue
        m = man[o]; sx, sy = m["speed"]; gain = m.get("gain", 1.0); ze = (1 + (z - 1) * gain) * ppu
        lcx, lcy = c0x + (cx - c0x) * sx, c0y + (cy - c0y) * sy
        inner = layer_inner(dirpath, o)
        if env_ink: inner = _inkfix(inner)
        body += f'<g transform="translate({W/2} {H/2}) scale({ze}) translate({-lcx} {-lcy}) translate({m["ox"]} {m["oy"]})">{inner}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg>'
def frame(order, cam, out, size=(1920, 1080), ppu=1, **kw):
    doc = svg_doc(order, cam, size, ppu, **kw)
    f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(doc); f.close()
    subprocess.run(["rsvg-convert", "-o", out, f.name], check=True); os.unlink(f.name)
    return out
def prop(name, x, y, s=1.0, rot=0, pivot=(0, 0), dirpath=ENV3, flip=False):
    """prop asset placed with its top-left at plate (x,y) (the asset's own origin), scaled s about that corner."""
    inner = layer_inner(dirpath, name)
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s}) rotate({rot} {pivot[0]} {pivot[1]})">{inner}</g>'
