"""Stage 4A shared helpers. Additive: imports the 3D/3E tools and the approved REV2 rig without editing them."""
import os, sys, math, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ("tools3d", "tools3e"): sys.path.insert(0, os.path.join(HERE, "..", d))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PIL_OUT = os.path.join(ROOT, "06_Animation", "stage4a_pilot")
INK = "#1B1B1F"; CYAN = ("#0B6E8A", "#35B6D6", "#BFEFFA")
def clamp(u, a=0.0, b=1.0): return max(a, min(b, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def U(t, a, b): return clamp((t - a) / (b - a))
def svg_img(doc):
    from PIL import Image
    f = tempfile.NamedTemporaryFile(suffix=".svg", delete=False, mode="w"); f.write(doc); f.close()
    p = f.name[:-4] + ".png"; subprocess.run(["rsvg-convert", "-o", p, f.name], check=True)
    im = Image.open(p).convert("RGBA"); im.load(); os.unlink(f.name); os.unlink(p); return im
def doc(body, w=1920, h=1080): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
def jagged(cx, cy, rx, ry, n=18, fill="#FFFDF5", sw=8):
    pts = []
    for i in range(2 * n):
        a = i / (2 * n) * 2 * math.pi; k = 1 if i % 2 == 0 else .86
        pts.append(f"{cx + rx * k * math.cos(a):.1f},{cy + ry * k * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def halftone(im):
    """RGBA drawing -> flat cyan 3-tone + dot screen (project rule: cyan halftone only inside thought bursts)."""
    import numpy as np
    from PIL import Image
    a = np.array(im).astype(float); lum = a[..., :3] @ [.3, .59, .11]
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    dots = ((xx + yy) % 14 - 7) ** 2 + ((xx - yy) % 14 - 7) ** 2 < 12
    rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
    out = np.where((lum < 70)[..., None], rgb(CYAN[0]), np.where((lum < 170)[..., None], rgb(CYAN[1]), rgb(CYAN[2])))
    out = np.where((dots & (lum >= 70))[..., None], out * .78, out)
    return Image.fromarray(np.dstack([out, a[..., 3]]).astype("uint8"), "RGBA")
def thought(base, drawing_body, scale, cx=960, cy=380, rx=620, ry=330):
    """paste a jagged burst at `scale` (pop anim) holding `drawing_body` (authored in full-frame coords, centred on cx,cy)."""
    from PIL import Image, ImageDraw, ImageChops
    if scale <= 0: return Image.new("RGBA", (1920, 1080)) if base is None else base
    lay = svg_img(doc(jagged(cx, cy, rx, ry)))
    art = halftone(svg_img(doc(drawing_body)))
    m = Image.new("L", art.size, 0); ImageDraw.Draw(m).ellipse([cx - rx * .8, cy - ry * .8, cx + rx * .8, cy + ry * .8], fill=255)
    art.putalpha(ImageChops.multiply(art.getchannel("A"), m)); lay.alpha_composite(art)
    if scale != 1:
        w, h = int(1920 * scale), int(1080 * scale); s = lay.resize((w, h))
        lay = Image.new("RGBA", (1920, 1080)); lay.paste(s, (int(cx - cx * scale), int(cy - cy * scale)))
    if base is None: return lay
    out = base.convert("RGBA"); out.alpha_composite(lay); return out.convert("RGB")
def caption(im, text, y=None):
    """preview-only dialogue subtitle (the pilot has no audio)."""
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(im); w, h = im.size; size = 40 if w > 1000 else 28
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    tw = d.textlength(text, font=f)
    while tw > w - 40: size -= 2; f = f.font_variant(size=size); tw = d.textlength(text, font=f)
    d.text(((w - tw) / 2, y or h - 110), text, font=f, fill="#FFFFFF", stroke_width=5, stroke_fill=INK)
    return im
def encode(pattern, out, fps=24):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", pattern, "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", out], check=True)

def fix_lifted_shoes():
    """rig draws shoes at ground height even when the ankle is lifted; shift the shoe with the ankle (approved source untouched)."""
    sys.path.insert(0, os.path.join(ROOT, "03_Character_Design", "REV2_VISUAL_SHEETS", "source"))
    import itbody
    orig = itbody.Fig.shoe
    if getattr(orig, "_lift_fix", False): return
    def shoe(s, ankle, toe, B):
        svg, z = orig(s, ankle, toe, B)
        X, Y, Z = ankle; y0 = B["shoe"]["h"] * .55 + B["shoe"].get("lift", 0)
        dy = s.scr(X, Y, Z)[1] - s.scr(X, y0, Z)[1]
        return (f'<g transform="translate(0 {dy:.1f})">{svg}</g>', z) if abs(dy) > .5 else (svg, z)
    shoe._lift_fix = True; itbody.Fig.shoe = shoe
fix_lifted_shoes()
