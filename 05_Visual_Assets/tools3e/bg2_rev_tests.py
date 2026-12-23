"""Records per-frame hand/head/miss data for the ORIGINAL (3D) and REV (3E) bully tracks at 24 fps and runs the unmodified 3D contact test script on both.
usage: python3 -I bg2_rev_tests.py"""
import os, sys, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bg2_rev as V
C = V.C; TST = V.TST
def rec(bully, path):
    out = []
    for f in range(int(18.4 * 24) + 1):
        t = round(f / 24, 4)
        _, ti0, _, _ = C.teen.draw(t); _, bi0, _, _ = bully.draw(t)
        _, ti, tm, tst = C.teen.draw(t, link={"head": bi0["head"]}); _, bi, bm, bst = bully.draw(t, link={"head": ti0["head"]})
        out.append(dict(t=t, teen=dict(head=ti["head"], hands=ti["hands"]), bully=dict(head=bi["head"], hands=bi["hands"]), tmiss=tm, bmiss=bm))
    json.dump(out, open(path, "w")); return out
o = rec(C.bully, "/tmp/frames_3d.json"); n = rec(V.bully, "/tmp/frames_3e.json")
for tag in ("3d", "3e"):
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "..", "tools3d", "bg2_tests.py"), f"/tmp/frames_{tag}.json", f"{TST}/bg2_contact_{tag}.json"], capture_output=True, text=True, cwd=os.path.join(HERE, "..", "tools3d"))
    open(f"{TST}/bg2_contact_{tag}.txt", "w").write(r.stdout + r.stderr); print(tag); print(r.stdout[-1800:], r.stderr[-300:])
# S17 cry-mime: distance of both bully hands to his own eye point; S25 head containment
def eyes(fr):
    d = []
    for r in fr:
        if 3.5 <= r["t"] <= 3.9:
            h = r["bully"]["head"]; e = (h[0] - 12, h[1] - 44)
            d.append(min(((x[0] - e[0]) ** 2 + (x[1] - e[1]) ** 2) ** .5 for x in r["bully"]["hands"]))
    return d
def cont(fr): return [(r["t"], round(r["bully"]["head"][0])) for r in fr if 16.7 <= r["t"] <= 18.4 and not 700 <= r["bully"]["head"][0] <= 1215]
summ = dict(S25_bully_head_out_of_window_3d=cont(o)[:40], S25_bully_head_out_of_window_3e=cont(n), n3d=len(cont(o)), n3e=len(cont(n)))
json.dump(summ, open(f"{TST}/bg2_s25_containment_3d_vs_3e.json", "w"), indent=1); print(summ["n3d"], summ["n3e"], summ["S25_bully_head_out_of_window_3e"])
