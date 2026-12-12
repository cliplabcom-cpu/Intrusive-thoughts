"""Stage 3B: scale-validation sheets, v2 layout masters and 9:16 crop-guide overlays (PIL, flat proxy art).
Figures are the unaltered REV2 cut-outs from tests/ref/. Furniture is drawn from the NORM table at the environment's px-per-metre.
This validates SCALE and STAGING GEOMETRY only. It is not final art."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
from core import *
from shotdata import ROWS, classify, WIN

OUT = os.path.join(ROOT, "05_Visual_Assets", "tests", "scale")
MAS = os.path.join(ROOT, "05_Visual_Assets", "masters_v2")
os.makedirs(OUT, exist_ok=True); os.makedirs(MAS, exist_ok=True)
FT = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", s)
FB = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)
INKC = (27, 27, 31)
COL = dict(wall=(226, 222, 206), floor=(176, 168, 150), door=(140, 107, 67), desk=(176, 122, 74), sofa=(118, 140, 160),
           moto=(192, 57, 43), locker=(128, 150, 170), panel=(143, 155, 168), board=(43, 51, 64), cab=(196, 160, 60), chair=(90, 90, 100))


def box(d, x0, y0, x1, y1, fill, w=4):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=INKC, width=w)


def cutout(name, ppm):
    """REV2 figure at plate scale, cropped to its alpha bbox; returns (img, measured px height)."""
    im = figure(name, ppm)
    bb = im.getchannel("A").point(lambda a: 255 if a > 40 else 0).getbbox()
    im = im.crop(bb)
    return im, im.height


def draw_obj(d, kind, x, gy, ppm):
    """Draw a reference object with its base on ground line gy, left edge x. Returns (width_px, height_px, label)."""
    m = lambda v: round(v * ppm)
    if kind == "door":
        w, h = m(NORM["door_w"]), m(NORM["door"]); box(d, x, gy - h, x + w, gy, COL["door"]); d.ellipse([x + w - 24, gy - h // 2 - 7, x + w - 10, gy - h // 2 + 7], fill=(230, 224, 208), outline=INKC, width=3)
        return w, h, f"door {NORM['door']} m"
    if kind == "door_w":  # wealthy double-height entrance (2.4 m, within the documented hero-exaggeration rule)
        w, h = m(1.1), m(2.4); box(d, x, gy - h, x + w, gy, COL["door"]); return w, h, "wealthy door 2.4 m"
    if kind == "desk":
        w, h = m(1.4), m(NORM["desk_h"]); box(d, x, gy - h, x + w, gy - h + max(8, m(0.04)), COL["desk"]); box(d, x + 8, gy - h + 8, x + 22, gy, COL["desk"], 3); box(d, x + w - 22, gy - h + 8, x + w - 8, gy, COL["desk"], 3)
        s = m(NORM["chair_seat"]); box(d, x + w + 20, gy - s, x + w + 20 + m(0.45), gy - s + 10, COL["chair"], 3); box(d, x + w + 20, gy - s - m(0.4), x + w + 30, gy - s, COL["chair"], 3)
        return w + 20 + m(0.45), h, f"desk {NORM['desk_h']} m + chair {NORM['chair_seat']} m"
    if kind == "sofa":
        w, h = m(NORM["sofa_len"]), m(NORM["sofa_back"]); box(d, x, gy - h, x + w, gy, COL["sofa"]); box(d, x + m(0.15), gy - m(NORM["sofa_seat"]), x + w - m(0.15), gy, (150, 170, 190), 3)
        return w, h, f"sofa {NORM['sofa_len']} x {NORM['sofa_back']} m (seat {NORM['sofa_seat']})"
    if kind == "moto":
        w, h = m(NORM["moto_len"]), m(NORM["moto_seat"]); r = m(NORM["moto_wheel"]) // 2
        for cx in (x + r, x + w - r): d.ellipse([cx - r, gy - 2 * r, cx + r, gy], fill=(40, 40, 44), outline=INKC, width=4)
        box(d, x + r, gy - h, x + w - r, gy - h + m(0.25), COL["moto"]); return w, h, f"motorcycle {NORM['moto_len']} m long, seat {NORM['moto_seat']} m"
    if kind == "locker":
        w, h = m(0.3), m(NORM["locker_h"]); box(d, x, gy - h, x + w, gy, COL["locker"]); return w, h, f"locker {NORM['locker_h']} m"
    if kind == "panel":
        w, h = m(1.6), m(NORM["panel_h"]); box(d, x, gy - h, x + w, gy, COL["panel"]); return w, h, f"cubicle panel {NORM['panel_h']} m"
    if kind == "cabinet":
        w, h = m(2.0), m(2.0); box(d, x, gy - h, x + w, gy, COL["cab"]); return w, h, "trophy cabinet 2.0 m"
    if kind == "armchair":
        w, h = m(0.9), m(0.85); box(d, x, gy - h, x + w, gy, COL["sofa"]); return w, h, "armchair 0.85 m"
    if kind == "table":
        w, h = m(1.2), m(NORM["desk_h"]); box(d, x, gy - h, x + w, gy - h + 10, COL["desk"]); box(d, x + 8, gy - h + 10, x + 20, gy, COL["desk"], 3); return w, h, "table 0.74 m"
    if kind == "board":
        w, h = m(3.0), m(1.2); box(d, x, gy - m(0.9) - h, x + w, gy - m(0.9), COL["board"]); return w, h, "chalkboard 3.0 x 1.2 m, sill 0.9 m"
    raise KeyError(kind)


def sheet(fname, title, ppm, items, note="", width=2400, ground=800, height=980):
    """items: list of ("fig", name) or ("obj", kind). Returns measurement rows."""
    im = Image.new("RGB", (width, height), COL["wall"]); d = ImageDraw.Draw(im)
    d.rectangle([0, ground, width, height], fill=COL["floor"]); d.line([0, ground, width, ground], fill=INKC, width=4)
    d.text((30, 20), title, fill=INKC, font=FB(34)); d.text((30, 66), f"px per metre = {ppm}  (1080p master; 4K production x2).  {note}", fill=INKC, font=FT(20))
    # metre ruler
    for k in range(0, 4):
        y = ground - round(k * ppm)
        if y < 110: break
        d.line([14, y, 44, y], fill=INKC, width=3); d.text((50, y - 12), f"{k} m", fill=INKC, font=FT(20))
    rows, x = [], 120
    adult_h = None
    for kind, name in items:
        if kind == "fig":
            fim, mh = cutout(name, ppm)
            im.paste(fim, (x, ground - fim.height), fim)
            exp = UNITS[name] / 100 * ADULT_M
            feet_ok = bool(np.array(fim.getchannel("A"))[-1].max() > 40)  # bottom row has paint: feet reach the floor line
            rows.append(dict(item=name, kind="figure", m=round(exp, 3), px_measured=mh, px_expected=round(exp * ppm), dev_pct=round(100 * (mh - exp * ppm) / (exp * ppm), 1), floor_contact=feet_ok))
            d.text((x, ground + 14), f"{name}", fill=INKC, font=FB(20)); d.text((x, ground + 40), f"{exp:.2f} m = {mh}px", fill=INKC, font=FT(18))
            x += fim.width + 50
        else:
            w, h, lab = draw_obj(d, name, x, ground, ppm)
            rows.append(dict(item=name, kind="object", m=round(h / ppm, 2), px_measured=h, px_expected=h, dev_pct=0.0, floor_contact=True))
            d.text((x, ground + 14), lab, fill=INKC, font=FT(18)); x += w + 60
        if x > width - 100:
            raise ValueError(f"{fname}: items overflow the sheet ({x}px)")
    im.save(os.path.join(OUT, fname)); return rows


def run_scale():
    R_ = {}
    R_["master"] = sheet("SCALE_00_master_reference.png", "Master scale reference: protagonist at four ages + door, desk, sofa, motorcycle", 200,
        [("fig", "child8"), ("fig", "teen16"), ("fig", "adult"), ("fig", "grandpa72"), ("obj", "door"), ("obj", "desk"), ("obj", "sofa"), ("obj", "moto")], "Reference norm: adult = 1.75 m (assumption).", width=2800)
    R_["BG1"] = sheet("SCALE_01_classroom.png", "BG1 classroom: child (8), teen (16), teacher, door, desk, chalkboard", PPM["BG1"],
        [("fig", "child8"), ("fig", "teen16"), ("fig", "teacher"), ("obj", "door"), ("obj", "desk"), ("obj", "board")], "Child desk is drawn at the adult norm 0.74 m (a smaller primary desk is not specified in the project).")
    R_["BG2"] = sheet("SCALE_02_corridor.png", "BG2 corridor: teen, bully, teacher, lockers, door", PPM["BG2"],
        [("fig", "teen16"), ("fig", "bully"), ("fig", "teacher"), ("obj", "locker"), ("obj", "locker"), ("obj", "door")], "Lockers 1.85 m = 610 px.", width=2000)
    R_["BG3"] = sheet("SCALE_03_office.png", "BG3 office: adult, boss, cubicle panel, desk, door", PPM["BG3"],
        [("fig", "adult"), ("fig", "boss"), ("obj", "panel"), ("obj", "desk"), ("obj", "door")], "Desk top 0.74 m = 185 px (3A drew it ~70 px).")
    R_["BG4"] = sheet("SCALE_04_home.png", "BG4 home / apartment / wealthy house: all ages + family, sofa, armchair, table, cabinet, door", PPM["BG4"],
        [("fig", "teen16"), ("fig", "adult"), ("fig", "wife"), ("fig", "grandpa72"), ("fig", "son"), ("fig", "daughter"), ("obj", "sofa"), ("obj", "armchair"), ("obj", "table"), ("obj", "cabinet"), ("obj", "door_w")],
        "Sofa 2.0 x 0.85 m (3A drew 3.3 x 1.2 m).", width=3400)
    R_["BG5H"] = sheet("SCALE_05a_exterior_house.png", "BG5 house wide (ppm 90): grandfather, son, daughter, motorcycle, entrance door", PPM["BG5H"],
        [("fig", "grandpa72"), ("fig", "son"), ("fig", "daughter"), ("obj", "moto"), ("obj", "door_w")], "At this scale the people are ~157 px tall: C3/C4 crops need 4K detail.", width=1500, height=700, ground=520)
    R_["BG5R"] = sheet("SCALE_05b_exterior_road.png", "BG5 road (ppm 180): grandfather, motorcycle", PPM["BG5R"],
        [("fig", "grandpa72"), ("obj", "moto")], "Rider on the bike is not drawn here (seated REV2 pose does not exist).", width=1300, height=700, ground=520)
    json.dump(R_, open(os.path.join(OUT, "scale_results.json"), "w"), indent=1)
    return R_


if __name__ == "__main__":
    r = run_scale()
    bad = [(k, x["item"], x["dev_pct"]) for k, v in r.items() for x in v if x["kind"] == "figure" and abs(x["dev_pct"]) > 3]
    nofeet = [(k, x["item"]) for k, v in r.items() for x in v if not x["floor_contact"]]
    print("figure deviations > 3%:", bad); print("no floor contact:", nofeet)
    print({k: [(x["item"], x["px_measured"]) for x in v] for k, v in r.items()})
