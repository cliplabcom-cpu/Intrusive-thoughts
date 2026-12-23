"""Stage 3E: posed REV2 characters for the office (adult, boss, wife) + the REV2 office extras, via the unaltered REV2 rig."""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.abspath(os.path.join(HERE, "..", "..", "03_Character_Design", "REV2_VISUAL_SHEETS", "source"))
sys.path.insert(0, SRC)
from sheetlib import CAST, figure, lib, STATE   # noqa
import poses as PZ                              # noqa
UNITS = dict(A=100, BOS=90, WIFE=93.8, SON=101.5, DAU=93.8, G=92.9)          # tools3b/core.py UNITS (adult = 100 = 1.75 m)
_E = lib(skew=0.03)
STATE["uid"] = max(STATE["uid"], 500000)     # keep rig clip ids clear of the environment SVG ids (art.py uses c0..cN) and of the far-people layers
def hpx(key, ppm): return UNITS[key] / 100 * 1.75 * ppm / CAST[key]()["body"]["heads"]
def body(key): return CAST[key]()["body"]
def hd(key, d, reach=1.0): return PZ.hand(body(key), d, reach)
def fig(key, theta, x, feet_y, ppm, pose=None, ex="neutral", gap=False, sil=False):
    """returns an svg fragment (with its own <defs>) for character `key` ('A','BOS','WIFE')."""
    ch = CAST[key](); B = ch["body"]
    p = PZ.make(B, pose) if isinstance(pose, str) else (dict(B.get("neutral_pose", {}), **(pose or {})))
    n0 = len(STATE["defs"])                      # defs accumulate; each fragment carries only its own
    s = figure(ch, theta, x, feet_y, hpx(key, ppm), pose=p, ex=_E[ex] if isinstance(ex, str) else ex, gap=gap, sil=sil)
    return "<defs>" + "".join(STATE["defs"][n0:]) + "</defs>" + s
def stroke_widths(svg):
    return [float(v) for v in re.findall(r'stroke-width="([\d.]+)"', svg)]
