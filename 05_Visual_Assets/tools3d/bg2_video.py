"""BG2 S16-S25 render driver: drawn-pose frames at 12 fps -> clean PNGs + per-frame JSON (hands/head/miss) for the contact tests.
usage: python3 -I bg2_video.py <outdir>"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
from bg2_render import frame, shot
FPS, END = 12, 18.4
OUT = ""
N = int(round(END * FPS)) + 1
def _init(o):
    global OUT; OUT = o
def one(n):
    t = n / FPS
    im, inf = frame(t, hud=False)
    im.save(f"{OUT}/clean_{n:04d}.png")
    j = lambda i: dict(head=[round(v, 1) for v in i["head"]], hands=[[round(v, 1) for v in h] for h in i["hands"]])
    return dict(n=n, t=round(t, 3), shot=shot(t), teen=j(inf["teen"]), bully=j(inf["bully"]),
                tmiss={k: round(v, 1) for k, v in inf["tmiss"].items()}, bmiss={k: round(v, 1) for k, v in inf["bmiss"].items()})
if __name__ == "__main__":
    OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
    with Pool(2, initializer=_init, initargs=(OUT,)) as p: rows = p.map(one, range(N))
    json.dump(rows, open(f"{OUT}/frames.json", "w"))
    assert len(rows) == N and all(os.path.getsize(f"{OUT}/clean_{r['n']:04d}.png") > 5000 for r in rows)
    print("frames", N)
