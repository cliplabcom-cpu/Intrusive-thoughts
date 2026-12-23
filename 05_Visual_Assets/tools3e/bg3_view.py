"""quick BG3 composite via the 3D constant-ink vector camera. usage: bg3_view.py out.png cx [z] [state] [fg]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "tools3d"))
import svgcam_ink as SC
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
D = os.path.join(ROOT, "04_Environments_and_Props", "art_stage3e", "ENV-03")
def order(state="empty", fg=False):
    o = ["ENV-03_L0_wall_windows", "ENV-03_L2a_far_back_chairs_monitors"]
    if state != "empty": o.append(f"ENV-03_L2b_far_people_{state}")
    o += ["ENV-03_L2c_far_partition_front", "ENV-03_L1_floor", "ENV-03_L3_cubicles_door"]
    if fg: o.append("ENV-03_FG_plant_s30_s38_only")
    return o
def view(out, cx, z=1.0, state="empty", fg=False, c0x=None, cy=540, size=(1920, 1080), ppu=1):
    return SC.frame(D, order(state, fg), dict(x=cx, y=cy, z=z, c0=(c0x if c0x is not None else cx, cy)), size=size, ppu=ppu, out=out)
if __name__ == "__main__":
    out, cx = sys.argv[1], float(sys.argv[2]); z = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    st = sys.argv[4] if len(sys.argv) > 4 else "empty"; fg = len(sys.argv) > 5 and sys.argv[5] == "fg"
    view(out, cx, z, st, fg)
