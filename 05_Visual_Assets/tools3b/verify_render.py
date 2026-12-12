"""Independent check: does render() put a marker where screen_pos() says it is? (the sliding test relies on screen_pos)."""
import sys, json, os; sys.path.insert(0, ".")
from core import *
res = []
for sp, gain, z, rot, cam_x in [((1, 1), 1, 1, 0, 1500), ((0.6, 1), 1, 1.5, 0, 1800), ((1.4, 1), 1.6, 1.8, 0, 1700), ((0.3, 1), 0.3, 2.0, 12, 2000), ((1, 1), 1, 1.0, 35, 1300)]:
    img = Image.new("RGBA", (4000, 1200), (0, 0, 0, 0)); img.paste((255, 0, 0, 255), (1700, 500, 1740, 540))
    ly = Layer("m", 4000, 1200, 0, 0, sp, "object", image=img, gain=gain)
    cam = dict(x=cam_x, y=560, z=z, rot=rot, c0=(1500, 540), t=0)
    out = np.array(render([ly], cam, resample=Image.BICUBIC)); m = (out[..., 0] > 200) & (out[..., 3] > 200) & (out[..., 1] < 60)
    if m.sum() == 0: res.append(dict(speed=sp, found=False)); continue
    ys, xs = np.nonzero(m); got = (xs.mean() + 0.5, ys.mean() + 0.5); exp = screen_pos(ly, (1720, 520), cam)
    res.append(dict(speed=sp, gain=gain, zoom=z, rot=rot, rendered=[round(v, 2) for v in got], analytic=[round(v, 2) for v in exp], err_px=round(float(np.hypot(got[0] - exp[0], got[1] - exp[1])), 2)))
for r in res: print(r)
json.dump(res, open(os.path.join(ROOT, "05_Visual_Assets", "tests", "parallax", "render_vs_analytic.json"), "w"), indent=1)
