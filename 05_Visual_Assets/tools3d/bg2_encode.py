"""Encode BG2 videos from clean frames: 16:9 clean, QC (HUD + 9:16 window), 9:16 crop. usage: bg2_encode.py <framesdir> <outdir>"""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from bg2_render import font
F, O = sys.argv[1], sys.argv[2]; os.makedirs(O, exist_ok=True)
rows = json.load(open(f"{F}/frames.json"))
os.makedirs(f"{F}/qc", exist_ok=True); os.makedirs(f"{F}/v", exist_ok=True)
for r in rows:
    im = Image.open(f"{F}/clean_{r['n']:04d}.png").convert("RGB")
    im.crop((656, 0, 1264, 1080)).save(f"{F}/v/{r['n']:04d}.png")          # 608x1080 (9:16 within 0.1 %)
    d = ImageDraw.Draw(im); d.rectangle([656, 0, 1263, 1079], outline=(255, 230, 0), width=3)
    d.rectangle([0, 0, 560, 40], fill=(0, 0, 0)); d.text((10, 8), f"{r['shot']}  t={r['t']:5.2f}s", font=font(22), fill=(255, 255, 255))
    im.save(f"{F}/qc/{r['n']:04d}.png")
def enc(pat, out): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "12", "-i", pat, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], check=True)
enc(f"{F}/clean_%04d.png", f"{O}/BG2_S16-S25_16x9_clean_12fps.mp4")
enc(f"{F}/qc/%04d.png", f"{O}/BG2_S16-S25_16x9_QC_9x16window_12fps.mp4")
enc(f"{F}/v/%04d.png", f"{O}/BG2_S16-S25_9x16_crop_12fps.mp4")
print(sorted(os.listdir(O)))
