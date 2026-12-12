import sys; sys.path.insert(0, ".")
from pilots import *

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

# S44: x = B1 centre -> +0.22 frame over 2.8 s, eased at both ends
for var in ("A", "B"):
    x0 = 1920 + 960; x1 = x0 + 0.224 * W
    xf = lambda t: x0 + (x1 - x0) * ease(t / 2.8)
    cams = cams_from(xf, lambda t: 540, 2.8, (x0, 540))
    lo = min(c["x"] for c in cams); hi = max(c["x"] for c in cams)
    layers, meta = bg4_hall(var, lo, hi, x0)
    print("S44", var, "gaps", coverage(layers, cams)[0], "| contact drift px", contact_drift(layers, cams), "| run-out", extent_report(layers, cams))
