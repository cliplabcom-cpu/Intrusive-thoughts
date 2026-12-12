"""Cuts the ten front-view figures out of the approved REV2 cast lineup (sheet 12) WITHOUT altering them
(background removal only) and measures their true relative heights. Used as scale reference only."""
import os, sys, numpy as np, cv2
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SHEET = os.path.join(ROOT, "03_Character_Design", "REV2_VISUAL_SHEETS", "12_CAST_lineup_silhouettes_palette_REV2.png")
OUT = os.path.join(ROOT, "05_Visual_Assets", "tests", "ref")
NAMES = ["child8", "teen16", "adult", "grandpa72", "bully", "wife", "teacher", "boss", "son", "daughter"]
UNITS = dict(child8=72, teen16=88.8, adult=100, grandpa72=92.9, bully=103.6, wife=93.8, teacher=105, boss=90, son=101.5, daughter=93.8)
BG = None

def cut():
    im = cv2.imread(SHEET)
    H, W = im.shape[:2]
    bg = im[300, 40].astype(int)  # cream panel colour
    out = {}
    cx0, step = 150, 272.5
    for i, n in enumerate(NAMES):
        c = int(cx0 + i * step)
        x0, x1, y0, y1 = (c - 95 if i == 0 else c - 134), c + 134, 150, 697
        crop = im[y0:y1, x0:x1].copy()
        d = np.abs(crop.astype(int) - bg).max(axis=2)
        # guide dashes: light grey, low saturation, thin rows near the 100/105 lines
        grey = (crop.min(axis=2) > 170) & ((crop.max(axis=2).astype(int) - crop.min(axis=2)) < 14) & (d > 6)
        rows = grey.sum(axis=1) > 40
        for y in np.where(rows)[0]:
            crop[max(0, y - 2):y + 3][(grey[max(0, y - 2):y + 3])] = bg
        d = np.abs(crop.astype(int) - bg).max(axis=2)
        fg = (d > 14).astype(np.uint8)
        # fill from the border: everything connected to the border and bg-like is background
        mask = np.zeros((fg.shape[0] + 2, fg.shape[1] + 2), np.uint8)
        flood = (1 - fg).copy()
        n_lab, lab = cv2.connectedComponents(flood, connectivity=4)
        border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
        bgmask = np.isin(lab, [b for b in border if flood[lab == b][0] == 1])
        alpha = np.where(bgmask, 0, 255).astype(np.uint8)
        alpha = cv2.morphologyEx(alpha, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        ys, xs = np.where(alpha > 0)
        # drop the small floating text-label blobs under the feet (label sits below y~ 690-150)
        keep = ys < (685 - y0)
        ys, xs = ys[keep], xs[keep]
        bb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
        rgba = np.dstack([crop, alpha])[bb[1]:bb[3], bb[0]:bb[2]]
        rgba[:, :, 3][(rgba.shape[0] - 1) * 0:0] = 0
        out[n] = rgba
    return out

if __name__ == "__main__":
    figs = cut()
    os.makedirs(OUT, exist_ok=True)
    ah = figs["adult"].shape[0]
    print("name        px_h  measured_units  published  diff%")
    worst = 0
    for n in NAMES:
        f = figs[n]
        u = f.shape[0] / ah * 100
        worst = max(worst, abs(u - UNITS[n]) / UNITS[n] * 100)
        print(f"{n:10s} {f.shape[0]:5d} {u:10.1f} {UNITS[n]:12.1f} {100*(u-UNITS[n])/UNITS[n]:7.1f}  w/h={f.shape[1]/f.shape[0]:.2f}")
        cv2.imwrite(os.path.join(OUT, f"{n}.png"), f)
    print("worst deviation %.1f%%" % worst)
