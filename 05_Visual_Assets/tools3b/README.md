# tools3b: Stage 3B validation tooling

Run from this folder with `python3 -I <script>.py` (no installs needed: PIL, numpy, ffmpeg, rsvg-convert).

| Script | Output |
|---|---|
| `refcast.py` | cuts the 10 REV2 figures from sheet 12 into `../tests/ref/` (background removal only) |
| `run_all.py` | the 7 parallax pilots: `../tests/parallax/` (mp4, contact sheet, `results.json`) |
| `verify_render.py` | render vs analytic marker test: `../tests/parallax/render_vs_analytic.json` |
| `layouts.py` | scale-validation sheets: `../tests/scale/` |
| `guides.py` | v2 layout masters with 9:16 windows: `../masters_v2/`, plus `../tests/VERTICAL_CROP_TABLE.csv` |
| `gen_docs.py` | regenerates `04_Environments_and_Props/VERTICAL_CROP_GUIDE.md` from `shotdata.py` |

All art is proxy art (flat blocks). `shotdata.py` holds estimates, not measurements.
