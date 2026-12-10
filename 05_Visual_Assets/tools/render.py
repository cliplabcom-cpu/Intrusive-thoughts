"""Render the Stage 3A concept boards: SVG -> PNG (rsvg-convert). Run: python3 -I render.py"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boards_a, boards_b

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "04_Environments_and_Props", "concepts")
BOARDS = {"BG1_Classroom": boards_a.bg1, "BG2_Corridor": boards_a.bg2, "BG3_Office": boards_a.bg3,
          "BG4A_Home_three_life_stages": boards_b.bg4a, "BG4B_Wealthy_house_strip": boards_b.bg4b,
          "BG5_Exterior_driveway_road": boards_b.bg5}
for name, fn in BOARDS.items():
    svg = os.path.join(OUT, f"{name}.svg")
    open(svg, "w", encoding="utf-8").write(fn())
    subprocess.run(["rsvg-convert", "-w", "1920", "-o", os.path.join(OUT, f"{name}.png"), svg], check=True)
    print("ok", name)
