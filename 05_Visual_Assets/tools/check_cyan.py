"""Cyan-halftone rule check: environment art must contain no cyan. Usage: python3 -I check_cyan.py <png> [...]
Cyan = hue 170-200 deg, saturation > 0.45, value > 0.35. Exits non-zero if any pixel matches."""
import colorsys, sys
from PIL import Image
bad = 0
for path in sys.argv[1:]:
    im = Image.open(path).convert("RGB")
    n = 0
    for r, g, b in im.get_flattened_data():
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if 170 <= h * 360 <= 200 and s > 0.45 and v > 0.35:
            n += 1
    print(f"{path.split('/')[-1]}: {n} cyan pixels")
    bad += n
sys.exit(1 if bad else 0)
