"""Stage 3C illustration helpers. Everything is authored in 1080p units and rasterised at 2x (3840x2160 master).
Style per ENVIRONMENT_BIBLE s2: one ink colour, contour 5 / interior 3 / detail 2 units (= 10/6/4 px at 4K), flat fills,
ONE hard-edged shadow tone per colour (~20% darker) cast to the lower right (light from upper left), no gradients/blur/glow."""
import os, subprocess, random, itertools
INK = "#1B1B1F"
SWC, SWI, SWD = 5, 3, 2
_n = itertools.count()


def _rgb(h): h = h.lstrip("#"); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
def _hex(c): return "#%02X%02X%02X" % tuple(max(0, min(255, round(v))) for v in c)
def shade(h, f=0.80): return _hex([v * f for v in _rgb(h)])
def light(h, k=0.14): return _hex([v + (255 - v) * k for v in _rgb(h)])
def lum(h):
    def lin(v): v /= 255; return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = [lin(v) for v in _rgb(h)]; return 0.2126 * r + 0.7152 * g + 0.0722 * b
def contrast(a, b): la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + 0.05) / (lb + 0.05)


def D(pts, close=True): return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + (" Z" if close else "")
def RD(x, y, w, h, r=0):
    if not r: return D([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])
    return (f"M{x+r} {y} H{x+w-r} Q{x+w} {y} {x+w} {y+r} V{y+h-r} Q{x+w} {y+h} {x+w-r} {y+h} H{x+r} Q{x} {y+h} {x} {y+h-r} V{y+r} Q{x} {y} {x+r} {y} Z")
def EL(cx, cy, rx, ry): return f"M{cx-rx} {cy} A{rx} {ry} 0 1 0 {cx+rx} {cy} A{rx} {ry} 0 1 0 {cx-rx} {cy} Z"


def flat(d, fill, sw=0, stroke=INK):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if sw else ""
    return f'<path d="{d}" fill="{fill}"{s}/>'


def ink(d, sw=SWI, col=INK, fill="none"):
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'


def cel(d, fill, sw=SWI, off=(7, 7), sh=None, shadow=True):
    """Outlined shape with ONE hard shadow tone along its lower-right edge (the base shape, shifted up-left, is clipped to the original)."""
    if not shadow: return flat(d, fill, sw)
    i = next(_n); sh = sh or shade(fill)
    return (f'<clipPath id="c{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{sh}"/>'
            f'<g clip-path="url(#c{i})"><path d="{d}" fill="{fill}" transform="translate({-off[0]} {-off[1]})"/></g>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')


def clip(d, inner):
    i = next(_n); return f'<clipPath id="c{i}"><path d="{d}"/></clipPath><g clip-path="url(#c{i})">{inner}</g>'


def line(x1, y1, x2, y2, sw=SWD, col=INK): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'
def lines(pts_list, sw=SWD, col=INK): return "".join(line(*p, sw=sw, col=col) for p in pts_list)


def scuffs(x, y, w, h, col, n, seed, ln=(10, 26), sw=2):
    r = random.Random(seed); o = ""
    for _ in range(n):
        a, b = x + r.random() * w, y + r.random() * h; L = r.uniform(*ln); o += line(a, b, a + L, b + r.uniform(-3, 3), sw, col)
    return o


def svg(w, h, body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'


def text(x, y, s, size, fill=INK, anchor="start", weight="800", font="Inter, DejaVu Sans, Arial, sans-serif"):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def export(outdir, layers, zoom=2):
    """layers: list of dict(name,svg,w,h,...). Writes SVG source + 2x PNG; returns the dicts with file names added."""
    os.makedirs(outdir, exist_ok=True)
    for L in layers:
        base = os.path.join(outdir, L["name"]); body = f'<g transform="translate({-L["ox"]} {-L["oy"]})">{L["svg"]}</g>' if L.get("plate_coords") else L["svg"]
        open(base + ".svg", "w").write(svg(L["w"], L["h"], body))
        subprocess.run(["rsvg-convert", "-z", str(zoom), "-o", base + ".png", base + ".svg"], check=True)
        L["png"] = L["name"] + ".png"; L["px"] = [L["w"] * zoom, L["h"] * zoom]
    return layers
