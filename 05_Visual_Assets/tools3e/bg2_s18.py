"""Stage 3E BG2: S18 ECU face states for the approved REV2 teen (head-on bust via the unaltered rig). Output: generated/stage3e/BG2/S18_*.png
States follow STORYBOARD_V2 S18: sag 0-0.6, narrow 0.6-1.1, vein 1.1-1.5, (thought-burst 1.5-2.3: eyes-up daydream face only; the cyan fantasy drawing is NOT made), nod 2.3-2.6."""
import os, sys, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "tools3d"))
import rig as RG, bg2_poses as BP
OUT = os.path.abspath(os.path.join(HERE, "..", "generated", "stage3e", "BG2")); os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
E = BP.E_("teen16")
def ex(**k): return dict(E["neutral"], **k)
BR = lambda y, c=.2: (-.03, y, c)
STATES = {
 "S18_0_sag":    dict(ex=ex(eye=.85, lid=.35, browL=BR(-.8), browR=BR(-.8), mouth=dict(curve=-.012, skew=0, w=14)), dy=40, rot=0),
 "S18_1_narrow": dict(ex=ex(eye=.75, lid=.42, browL=(.0, .9, 0), browR=(.0, .9, 0), mouth=dict(curve=-.004, skew=0, w=13)), dy=20, rot=0),
 "S18_2_vein":   dict(ex=ex(eye=.62, lid=.5, browL=(.03, 1.4, 0), browR=(-.01, -.2, .1), mouth=dict(curve=-.016, skew=0, open=.02, w=15)), dy=10, rot=0, vein=True),
 "S18_3_daydream": dict(ex=ex(eye=.95, look=(0, -1), browL=BR(-.5), browR=BR(-.5), mouth=dict(curve=.01, skew=.02, w=14)), dy=0, rot=-2),
 "S18_4_nod":    dict(ex=ex(eye=.9, lid=.3, browL=(.01, .5, 0), browR=(.01, .5, 0), mouth=dict(curve=-.004, skew=0, w=14)), dy=75, rot=0),
}
def vein(x, y, s=1.0):
    d = "M0,0 q-18,-14 -34,0 M0,0 q18,-14 34,0 M0,0 q-14,16 0,34 M0,0 q14,16 0,34"
    o = f'<path d="{d}" fill="none" stroke="#1B1B1F" stroke-width="{9*s}" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'
def face(name, cx=960, top=150, Hh=700, size=(W, H)):
    s = STATES[name]; ch = RG.CAST["T"](); RG.STATE["defs"] = []
    svg = RG.bust(ch, 0, cx, top + s["dy"], Hh, ex=s["ex"], clipbox=(0, 0, W, H))
    body = f'<g transform="rotate({s["rot"]} {cx} {H})">{svg}</g>'
    if s.get("vein"): body += vein(cx + 190, top + 135 + s["dy"], 2.2)
    doc = RG.svg_doc(W, H, body, "#EADFC5")
    return doc
def png(doc, path, crop=None):
    f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(doc); f.close()
    subprocess.run(["rsvg-convert", "-o", path, f.name], check=True); os.unlink(f.name)
    if crop:
        from PIL import Image; Image.open(path).crop(crop).save(path.replace(".png", "_9x16.png"))
if __name__ == "__main__":
    for n in STATES:
        png(face(n), f"{OUT}/{n}_16x9.png", crop=(656, 0, 1264, 1080)); print(n)
