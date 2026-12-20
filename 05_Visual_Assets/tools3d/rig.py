"""Stage 3D: posed REV2 figures. Wraps the approved REV2 rig (03_Character_Design/REV2_VISUAL_SHEETS/source) unaltered.
fig(name, theta, x, feet_y, ppm, pose, ex) -> svg fragment at the BG2 scale (head height identical for teen and bully)."""
import os, sys, subprocess, tempfile
SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "03_Character_Design", "REV2_VISUAL_SHEETS", "source"))
sys.path.insert(0, SRC)
from sheetlib import *          # noqa  (CAST, figure, lib, STATE ...)
import poses as PZ              # noqa
UNITS = dict(teen16=88.8, bully=103.6)
KEY = dict(teen16="T", bully="BUL")
ADULT_M = 1.75
_E = {}
def expr(name):
    return _E.setdefault(name, lib(skew=-0.04 if name == "bully" else 0.03))
def hpx(name, ppm):                      # px per head height
    ch = CAST[KEY[name]](); return UNITS[name] / 100 * ADULT_M * ppm / ch["body"]["heads"]
def fig(name, theta, x, feet_y, ppm, pose=None, ex=None, gap=False, sil=False):
    ch = CAST[KEY[name]]()
    p = PZ.make(ch["body"], pose) if isinstance(pose, str) else (pose if pose is not None else dict(ch["body"].get("neutral_pose", {})))
    return figure(ch, theta, x, feet_y, hpx(name, ppm), pose=p, ex=ex or expr(name)["smile"], gap=gap, sil=sil)
def doc(w, h, body, bg=None):
    s = svg_doc(w, h, body, bg or "#00000000")
    return s if bg else s.replace('<rect width="%d" height="%d" fill="#00000000"/>' % (w, h), "")
def png(svg, path, scale=1.0):
    f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(svg); f.close()
    subprocess.run(["rsvg-convert", "-z", str(scale), "-o", path, f.name], check=True); os.unlink(f.name)

# ---- recording wrapper: captures hand centres/radii and head anchor of the last figure drawn (for contact checks)
import itfig, itbody
class RecFig(itbody.Fig):
    LAST = None
    def hand(s, wrist, fdir, skin, size, sleeve_dir=None):
        import numpy as np, math
        w = s.scr(*wrist); e = s.scr(wrist[0] + fdir[0], wrist[1] + fdir[1], wrist[2] + fdir[2])
        dx, dy = e[0] - w[0], e[1] - w[1]; ln = math.hypot(dx, dy) or 1; r = size * s.H
        RecFig.LAST.setdefault("hands", []).append((w[0] + dx / ln * r * 0.7, w[1] + dy / ln * r * 0.7, r * 0.8))
        return super().hand(wrist, fdir, skin, size, sleeve_dir)
    def draw(s, *a, **k):
        RecFig.LAST = {}
        o = super().draw(*a, **k); RecFig.LAST["head"] = s.head_anchor; RecFig.LAST["H"] = s.H; return o
itfig.Fig = RecFig
def fig2(name, theta, x, feet_y, ppm, pose=None, ex=None, nopack=False, sil=False, sil_col=None, gap=False):
    """like fig() but returns (svg, info) with info['hands'] = [(cx,cy,r)] (left side first, then right) and info['head']."""
    ch = CAST[KEY[name]]()
    if nopack: ch["body"]["deco_back"] = None; ch["body"]["deco_front"] = (lambda s: itchars.teen_front(s))
    p = PZ.make(ch["body"], pose) if isinstance(pose, str) else (pose if pose is not None else dict(ch["body"].get("neutral_pose", {})))
    s = figure(ch, theta, x, feet_y, hpx(name, ppm), pose=p, ex=ex or expr(name)["smile"], gap=gap, sil=sil, sil_col=sil_col)
    return s, dict(RecFig.LAST)
import itchars
