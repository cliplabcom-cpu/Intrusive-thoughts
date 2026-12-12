"""Stage 3B: v2 layout masters (16:9) with 9:16 windows drawn on them, plus the per-shot crop-guide CSV.
Proxy art. Windows are the analytic ones from shotdata.py (607 px of a 1080p master at full height)."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layouts import *
import plates

V = {"SIMPLE": (46, 125, 79), "REFRAME": (46, 125, 79), "CONSTRAINT": (200, 140, 0), "PAN": (200, 140, 0), "TRACK": (200, 140, 0), "RECOMPOSE": (181, 56, 46), "EXTEND": (181, 56, 46)}


def win(d, x0, label, color=(142, 36, 170), w=WIN, ytop=0, h=H):
    ov = Image.new("RGBA", d._image.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle([x0, ytop, x0 + w, ytop + h], fill=color + (34,), outline=color + (255,), width=6)
    d._image.paste(Image.alpha_composite(d._image.convert("RGBA"), ov).convert("RGB"))
    d.text((x0 + 8, ytop + 8), label, fill=color, font=FB(24))


def bar(d, x0, x1, y, label, color=(181, 56, 46)):
    d.line([x0, y, x1, y], fill=color, width=8); d.line([x0, y - 14, x0, y + 14], fill=color, width=6); d.line([x1, y - 14, x1, y + 14], fill=color, width=6)
    d.text((x0, y + 12), label, fill=color, font=FB(22))


def person(im, name, x, gy, ppm, flip=False):
    f, _ = cutout(name, ppm)
    if flip: f = f.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(f, (round(x - f.width / 2), gy - f.height), f)


def master_bg1():
    ppm = PPM["BG1"]; gy = 880
    im = Image.new("RGB", (W, H), COL["wall"]); d = ImageDraw.Draw(im); d._image = im
    d.rectangle([0, gy - 60, W, H], fill=COL["floor"]); d.line([0, gy - 60, W, gy - 60], fill=INKC, width=4)
    draw_obj(d, "door", 1740, gy - 60, ppm)
    bx = 260; draw_obj(d, "board", bx, gy - 60, ppm)
    for i, x in enumerate((130, 330, 530, 730, 1330, 1530)):  # student desks (background rows)
        box(d, x, gy - 60 - 150, x + 150, gy - 60 - 140, COL["desk"], 3)
    box(d, 880, gy - 60 - 178, 1230, gy - 60 - 168, COL["desk"], 4)  # teacher's desk 1.4 m
    box(d, 900, gy - 60 - 178 - 40, 960, gy - 60 - 178, (240, 200, 210), 3)  # cake
    for lx in (890, 1210): box(d, lx, gy - 60 - 168, lx + 14, gy - 60, COL["desk"], 3)
    person(im, "child8", 1040, gy - 60 - 6, ppm); person(im, "teacher", 1200, gy - 60 + 8, ppm)
    win(d, 740, "S01 / S10 (9:16)")
    bar(d, 880, 1270, 150, "S01: teacher within 1.0 m of cake")
    bar(d, 160, 1720, 210, "S05 / S09 / S14: key content 5.5-6.5 m = 1320-1560 px vs 607 px window -> RECOMPOSE")
    d.text((30, 20), "BG1 classroom, v2 layout master, 16:9, ppm 240 (proxy art)", fill=INKC, font=FB(34))
    im.save(os.path.join(MAS, "BG1_classroom_16x9_v2_with_9x16.png"))


def master_bg2():
    ppm = PPM["BG2"]; gy = 860
    im = Image.new("RGB", (W, H), COL["wall"]); d = ImageDraw.Draw(im); d._image = im
    d.rectangle([0, 700, W, H], fill=COL["floor"]); d.line([0, 700, W, 700], fill=INKC, width=4)
    for x in range(0, W, 100):
        box(d, x, 90, x + 100, 700, COL["locker"], 3)
    box(d, 750, 90, 850, 700, (110, 130, 150), 3); d.arc([775, 360, 825, 410], 0, 360, fill=INKC, width=4)  # dent locker behind teen
    for x in (300, 420, 1500, 1650, 1780): d.ellipse([x - 28, 420, x + 28, 476], fill=(60, 60, 70)); d.rectangle([x - 40, 476, x + 40, 700], fill=(60, 60, 70))
    person(im, "teen16", 800, gy, ppm); person(im, "bully", 1097, gy, ppm, flip=True)
    for x in (700, 1150): d.line([x - 40, gy, x + 40, gy], fill=(150, 150, 150), width=3)  # ghost: 3A positions
    win(d, 645, "S16-S23 (9:16)")
    bar(d, 700 - 80, 1150 + 90, 40, "3A staging: 450 px apart = 620 px span > 607 px window", (181, 56, 46))
    bar(d, 800 - 80, 1097 + 90, 100, "v2 staging: centres 297 px (0.9 m) apart = 467 px span", (46, 125, 79))
    bar(d, 800 - 520, 1097 + 90, 960, "S25: teen flat (1.55 m) + bully = 2.8 m -> PAN", (200, 140, 0))
    d.text((30, 1000), "BG2 corridor, v2 layout master, 16:9, ppm 330. Lockers 610 px; dent locker directly behind the teen (3A x 480-600 was unreachable).", fill=INKC, font=FT(24))
    im.save(os.path.join(MAS, "BG2_corridor_16x9_v2_with_9x16.png"))


def frames(layers, xs, c0, name, wins, title):
    out = Image.new("RGB", (W, H * len(xs) // 2 if False else H), (250, 247, 240))
    tiles = []
    for x in xs:
        fr = render(layers, dict(x=x, y=540, z=1.0, rot=0, c0=c0, t=0)); bg = Image.new("RGB", (W, H), (250, 247, 240)); bg.paste(fr, (0, 0), fr)
        tiles.append(bg)
    sheet = Image.new("RGB", (W, H * len(tiles) // 1), "white")
    for i, t in enumerate(tiles):
        dd = ImageDraw.Draw(t); dd._image = t
        for k, (x0, lab, col) in enumerate(wins.get(i, [])): win(dd, x0, lab, col)
        dd.text((30, 20), f"{title} | camera x = {xs[i]}", fill=INKC, font=FB(30))
        sheet.paste(t, (0, i * H))
    sheet.resize((W // 2, sheet.height // 2), Image.LANCZOS).save(os.path.join(MAS, name))


def masters_plates():
    ly, meta = plates.bg3("B", 960, 2880, 960)
    c = (142, 36, 170)
    frames(ly, (960, 1920, 2880), (960, 540), "BG3_office_16x9_v2_with_9x16.png",
           {0: [(110, "S29/S34-S36 (9:16) on his desk", c)], 1: [(480, "S31 her desk (9:16)", c)], 2: [(1180, "S38 exit at the door (9:16)", c)]},
           "BG3 office v2 (her cubicle at 1500, door at 3300), ppm 250")
    ly, meta = plates.bg4_hall("B", 960, 2880, 960)
    frames(ly, (960, 1920), (960, 540), "BG4_wealthy_hall_16x9_v2_with_9x16.png", {0: [(660, "S44 start", c), (1280, "S44 end: window must travel ~2x", c)], 1: [(660, "S50", c)]}, "BG4 wealthy hall v2 (hook wall-mounted)")
    ly, meta = plates.bg4_macro("B", 960, 4800, 960)
    frames(ly, (960,), (960, 540), "BG4_photo_wall_macro_16x9_v2_with_9x16.png", {0: [(656, "S45 9:16 window covers 45% of the photo", c)]}, "ENV-04M macro photo wall (proposed), ppm 1400")
    ly = plates.bg5_house("B")
    frames(ly, (960,), (960, 540), "BG5_house_16x9_v2_with_9x16.png", {0: [(1130, "S42 end frame in 9:16 (door+plant only)", c), (600, "S43 / S51 window", c)]}, "BG5 house wide v2, ppm 90")
    ly = plates.bg5_road("B", 960, 960, 960)
    frames(ly, (960,), (960, 540), "BG5_road_16x9_v2_with_9x16.png", {0: [(656, "S52-S56 (9:16)", c)]}, "BG5 road v2, ppm 180")


def csv_out():
    rows = []
    for r in ROWS:
        v, w916 = classify(r)
        rows.append(dict(shot=r[0], bg=r[1], ppm=r[2], zoom_16x9_assumed=r[3], key_span_m=r[4], key_span_after_rule_m=r[5] or "", window_9x16_m_at_same_zoom=w916,
                         verdict=v, note=r[7]))
    p = os.path.join(ROOT, "05_Visual_Assets", "tests", "VERTICAL_CROP_TABLE.csv")
    with open(p, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    return rows


if __name__ == "__main__":
    master_bg1(); master_bg2(); masters_plates(); rows = csv_out()
    from collections import Counter
    print(Counter(r["verdict"] for r in rows), len(rows))
