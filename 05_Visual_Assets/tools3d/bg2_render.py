"""Stage 3D BG2: frame renderer for the S16-S25 choreography (props, FX, camera, crowd/locker states)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bg2_choreo import *
SHADOW = "#4F6180"
def lerpp(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
def U(t, a, b): return max(0.0, min(1.0, (t - a) / (b - a)))
def lock_state(t):
    if t < 0.5: return "open"
    if 11.8 <= t < 12.7: return "fist"
    if t >= 12.7: return "dented"
    return None
def crowd_state(t):
    if t < 1.5: return "swivel"
    if t < 7.7: return "laugh"
    if t < 9.0: return "freeze"
    if t < 9.9: return "ohhh"
    if t < 13.2: return "swivel"
    if t < 14.8: return "laugh"
    if t < 16.0: return "swivel"
    if t < 16.7: return "freeze"
    return "ohhh" if t >= 17.1 else "freeze"
def camera(t):
    """(cx, cy, z) in frame coordinates. S17 3% push over the last 0.6 s; S19 4% then 6% punch-in; S20 MCU; S24 ECU."""
    if 3.99 <= t < 4.6: return (960 - 20 * U(t, 3.99, 4.6), 540, 1 + .03 * U(t, 3.99, 4.6))
    if 7.2 <= t < 9.0: return (960, 540, 1 + .04 * U(t, 7.2, 7.7) + (.06 * U(t, 7.7, 7.75) if t >= 7.7 else 0) - (0 if t < 7.7 else .04 * 0))
    if 9.0 <= t < 11.2: return (957, 430, 2.2 + .07 * U(t, 9.0, 11.2))
    if 16.0 <= t < 16.7: return (955, 420, 3.0)
    return (960, 540, 1.0)
def cap_pos(t, bi, ti):
    if t < 8.0: return None
    if t < 8.6:
        u = U(t, 8.0, 8.6); x = 1080 + 70 * u; y = 300 + (-0.0) * u
        yy = 300 - 560 * u * (1 - u) * 4 * .35 + 552 * u * u * (1 if u > 0 else 0)
        yy = 300 + (852 - 300) * u * u - 280 * 4 * u * (1 - u) * (1 - u)
        return (x, yy, 330 * u * 2.2 + 20, 100)
    if t < 17.5: return (1140, 852, 20, 100)
    if t < 17.9: h = bi["hands"][1]; return (h[0], h[1] + 4, 20 + 10 * (t - 17.5), 100)
    return None
def pack_prop(t, bi, ti, st_t):
    if t < 2.2: return ""
    if t < 4.0:
        h = bi["hands"][1 if t < 3.45 else 0]
        if t < 2.4: a = lerpp((770, 500), (h[0], h[1]), ease(U(t, 2.2, 2.4)))
        else: a = (h[0], h[1])
        sw = 14 * math.sin(t * 9) if t >= 2.4 else 10
        return fx.pack(a[0], a[1] - 4, -18 + sw * .4 - (0 if t > 2.6 else 0))
    hx, hy = ti["head"]
    if t < 4.6:
        hand = bi["hands"][0]; tgt = (hx + 85, hy - 100)
        a = lerpp((hand[0], hand[1]), tgt, ease(U(t, 4.0, 4.2)))
        o = fx.pack(a[0], a[1], 90 if t >= 4.2 else 90 * U(t, 4.0, 4.2) * 0 + 40 * (1 - U(t, 4.0, 4.2)) + 90 * U(t, 4.0, 4.2), strap=False)
        if t >= 4.2:   # straps hang over the face (eyes stay visible between them); pack lies across his head
            for dx in (24, 52): o += f'<path d="M{hx+dx:.1f},{hy-98:.1f} q4,34 -2,64" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M{hx+dx:.1f},{hy-98:.1f} q4,34 -2,64" fill="none" stroke="{C["CHARCOAL"][0]}" stroke-width="4.5" stroke-linecap="round"/>'
        return o
    return ""
def floor_pack(t): return fx.pack(800, 846, 90) if t >= 7.2 else ""
def frame(t, hud=False, shadow=True):
    """returns (PIL RGB frame, dict(infos...))"""
    STATE["defs"] = []
    sh = shot(t); cx, cy, z = camera(t)
    # teen at S20 becomes a flat foreground silhouette at the left edge (placeholder pending an out-of-focus decision: blur is not allowed in the style)
    _, ti0, _, _ = teen.draw(t); _, bi0, _, _ = bully.draw(t)      # pre-pass: head anchors for head-relative targets
    ts_svg, ti, tmiss, tst = teen.draw(t, link={"head": bi0["head"]})
    bs_svg, bi, bmiss, bst = bully.draw(t, link={"head": ti0["head"]})
    body = ""
    if sh == "S20":
        sv, _ = fig2("teen16", 90, 520, GY, 330, tst["pose"], sil=True, sil_col="#3E4C69", nopack=True)
        ts_svg = f'<g transform="translate(0,0)">{sv}</g>'
    if shadow and t < 0.5:
        shx = 1480 - 260 * ease(U(t, 0.0, 0.5))
        sv, _ = fig2("bully", -90, shx, 700, 330, None, sil=True, sil_col=SHADOW); body += sv
    order_bt = 7.4 <= t < 9.0 or 13.6 <= t < 14.6        # teen in front of the bully only when his hands/head overlap the bully
    body += (bs_svg + ts_svg) if order_bt else (ts_svg + bs_svg)
    body += pack_prop(t, bi, ti, tst) + floor_pack(t)
    cp = cap_pos(t, bi, ti)
    if cp: body += fx.cap(cp[0], cp[1], cp[2], cp[3])
    # --- FX
    if 0.5 <= t < 0.7: body += fx.burst(838, 440, 52, 9, 10) + fx.sfx_text(835, 440, "BANG!", 30, -8)
    if 1.4 <= t < 1.65: body += fx.burst(820, 440, 70, 11, -6) + fx.sfx_text(815, 445, "BANG!", 38, 6)
    if 2.55 <= t < 2.65 or 3.15 <= t < 3.25: body += fx.speed(1000, 560, 940, 560, 2)
    if 4.0 <= t < 4.3: body += fx.burst(ti["head"][0] + 40, ti["head"][1] - 150, 34, 8, 0)
    if 4.45 <= t < 4.55: body += ''.join(f'<line x1="{ti["head"][0]+38+dx:.1f}" y1="{ti["head"][1]-58+dy:.1f}" x2="{ti["head"][0]+38+dx*1.8:.1f}" y2="{ti["head"][1]-58+dy*1.8:.1f}" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>' for dx, dy in ((10, -8), (14, 0), (10, 8)))
    if 7.7 <= t < 8.0: body += fx.burst(1028, 466, 64, 10, 8) + fx.sfx_text(1030, 470, "SHOVE!", 24, -6)
    if 11.5 <= t < 11.8: body += fx.speed(1040, 372, 905, 394, 3)
    if 11.8 <= t < 12.0: body += fx.sfx_text(790, 330, "DONK!", 44, -8)
    if 14.0 <= t < 14.5:
        k = int((t - 14.0) * 24) % 3; body += fx.spiral(bi["hands"][0][0] + 4 * k, bi["hands"][0][1] - 20 + 3 * k, 28, 2.2, 40 * k)
    if 14.55 <= t < 14.8:
        hx, hy = ti["head"]; body += fx.spiral(hx - 30, hy - 120, 26, 2.2, (t * 700) % 360) + fx.spiral(hx + 20, hy - 140, 22, 2.2, (t * 700 + 180) % 360)
    if 15.5 <= t < 16.7 or 16.0 <= t < 16.7:
        h = bi["hands"][1]; body += fx.finger(h[0] - 10, h[1] - 6, 180, 1.4)
    if 16.3 <= t < 16.45:
        body += f'<ellipse cx="845" cy="394" rx="{20+60*(t-16.3):.1f}" ry="{12+40*(t-16.3):.1f}" fill="none" stroke="{INK}" stroke-width="4"/>' + fx.sfx_text(1000, 330, "TINK!", 40, -4)
    if t >= 17.1 and t < 18.4:
        px, py = 800 - 25, GY; hx, hy = ti["head"]
        # head after the -90 deg fall about (775, 860): (hx,hy) rotated by tst rot
        a = math.radians(tst["rot"]); dx, dy = hx - px, hy - py
        hxr, hyr = px + dx * math.cos(a) - dy * math.sin(a), py + dx * math.sin(a) + dy * math.cos(a)
        if t >= 17.5:
            for i in range(4):
                ang = (t * 6 + i * math.pi / 2); body += fx.star(hxr - 40 + 60 * math.cos(ang), hyr - 60 + 20 * math.sin(ang) - 40, 14, ang * 20)
    im = bg(cx, cy, z, crowd_state(t), lock_state(t))
    out = compose(im, body, (cx, cy, z)).convert("RGB")
    if hud:
        d = ImageDraw.Draw(out); d.rectangle([656, 0, 1263, H - 1], outline=(255, 230, 0), width=3)
        d.rectangle([0, 0, 560, 40], fill=(0, 0, 0)); d.text((10, 8), f"{sh}  t={t:5.2f}s  (S16 start = 0:27.0)", font=font(22), fill=(255, 255, 255))
    return out, dict(teen=ti, bully=bi, tmiss=tmiss, bmiss=bmiss, tst=tst, bst=bst)
def font(n): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", n)
if __name__ == "__main__":
    ts_ = [float(a) for a in sys.argv[2:]]
    ims = []
    for t in ts_:
        im, inf = frame(t, hud=True); ims.append(im); print(t, "bully miss", {k: round(v, 1) for k, v in inf["bmiss"].items()}, "teen miss", {k: round(v, 1) for k, v in inf["tmiss"].items()})
    cols = 2; w = 960; h = 540
    S = Image.new("RGB", (cols * w, ((len(ims) + 1) // cols) * h))
    for i, im in enumerate(ims): S.paste(im.resize((w, h)), ((i % cols) * w, (i // cols) * h))
    S.save(sys.argv[1])
