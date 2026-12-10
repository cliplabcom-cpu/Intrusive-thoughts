"""Flat-vector helpers for Stage 3A concept boards. Bold ink, flat fills, no gradients, no cyan.
These boards are LAYOUT CONCEPTS (composition, layers, crops), not final art and not final palette."""
INK, SW = "#1B1B1F", 6
FONT = "DejaVu Sans, Inter, Arial, sans-serif"
# layer tag colours (board annotation only, never used inside artwork)
LAYER = {"BG": "#6B4E9B", "MG": "#2E7D4F", "FG": "#B5382E", "OV": "#8A6D00", "FX": "#444444"}


def R(x, y, w, h, fill, sw=SW, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'


def P(pts, fill, sw=SW):
    p = " ".join(f"{x},{y}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'


def C(cx, cy, r, fill, sw=SW):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'


def L(x1, y1, x2, y2, sw=SW, col=INK, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"{d}/>'


def T(x, y, s, size=26, fill=INK, anchor="start", weight="700"):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def G(gid, *items):
    return f'<g id="{gid}">' + "".join(items) + "</g>"


def tag(x, y, kind, text):
    col = LAYER[kind]
    w = 18 * len(text) + 28
    return (f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="8" fill="{col}" stroke="#fff" stroke-width="3"/>'
            + T(x + 14, y + 29, text, 24, "#fff"))


def crop(x, y, w, h, label, col="#C2185B"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{col}" stroke-width="5" stroke-dasharray="22 12"/>'
            + f'<rect x="{x}" y="{y}" width="{18 * len(label) + 20}" height="34" fill="{col}"/>'
            + T(x + 10, y + 26, label, 22, "#fff"))


def safe916(x0, y0, w=1920, h=1080):
    sw = h * 9 / 16
    x = x0 + (w - sw) / 2
    return (f'<rect x="{x:.0f}" y="{y0}" width="{sw:.0f}" height="{h}" fill="none" stroke="#000" stroke-width="4" stroke-dasharray="4 10"/>'
            + T(x + 10, y0 + h - 14, "9:16 centre window", 20, "#000"))


def board(title, sub, w, body_bottom, body, legend):
    """legend: list of (kind, text), placed under the body. body_bottom = lowest y used by the body."""
    ly = body_bottom + 40
    h = ly + 36 * len(legend) + 20
    rows = "".join(tag(30, ly + 36 * i - 6, k, k) + T(30 + 18 * len(k) + 70, ly + 36 * i + 22, t, 24, INK, weight="500")
                   for i, (k, t) in enumerate(legend))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" fill="#FAF7F0"/>'
            + T(30, 44, title, 38) + T(30, 80, sub, 22, "#444", weight="500")
            + body + rows + "</svg>")
