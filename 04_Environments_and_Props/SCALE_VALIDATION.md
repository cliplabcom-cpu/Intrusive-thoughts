# Scale validation (Stage 3B)

Sheets: `05_Visual_Assets/tests/scale/SCALE_00 ... SCALE_05b*.png`, numbers in `scale_results.json`. Characters are the **unaltered REV2 cut-outs** (cut from sheet 12 by background removal only; no redraw, no resize other than uniform scaling).

## Method and limits

- Reference norm: adult protagonist = 100 height units = **1.75 m**. This is my assumption; the project does not define a real-world height. The other heights follow the REV2 units (child 72, teen 88.8, grandfather 92.9, ...).
- Reference object sizes (door 2.03 m, desk 0.74 m, sofa 2.0 x 0.85 m with a 0.45 m seat, motorcycle 2.1 m long with a 0.8 m seat, locker 1.85 m, cubicle panel 1.5 m) are general ergonomic norms, tolerance +-15%. Hero props may be exaggerated up to about 3x for readability if used consistently.
- Pixels per metre at the 1080p master: classroom 240, corridor 330, office 250, home 240, house wide 90, road 180, macro photo wall 1400. These are my choices from the shot framings.
- **What the sheets check:** that the REV2 figures land at the published heights at each plate scale (worst deviation 2.9%, the boss), and that the proposed furniture sizes sit correctly against them.
- **What they do not check:** seated, profile and action poses (the REV2 sheets only provide standing front views, so sofa, desk-chair and motorcycle-seat contact is **NOT TESTED**); perspective (everything is flat side-on); floor contact beyond "the figure's lowest painted row sits on the ground line", which is true by construction of the sheet and is not an independent test.

## Figure heights at plate scale (px)

| Figure | Units | m | Classroom 240 | Corridor 330 | Office 250 | Home 240 |
|---|---|---|---|---|---|---|
| child (8) | 72 | 1.26 | 302 | | | |
| teen (16) | 88.8 | 1.55 | 373 | 513 | | 373 |
| adult | 100 | 1.75 | | | 438 | 420 |
| grandfather (72) | 92.9 | 1.63 | | | | 390 |
| bully | 103.6 | 1.81 | | 598 | | |
| teacher | 105 | 1.84 | 441 | 606 | | |
| boss | 90 | 1.58 | | | 394 | |
| wife | 93.8 | 1.64 | | | | 394 |
| son / daughter | 101.5 / 93.8 | 1.78 / 1.64 | | | | 426 / 394 |

All figures measured within 3% of the published units (list in `scale_results.json`).

## 3A concept boards against the norms (FAIL)

The 3A boards declared no scale. These ratios are read from the board geometry against the adult figure/px-per-metre now proposed, so treat them as approximate.

| Element on the 3A board | 3A size | Norm | Verdict |
|---|---|---|---|
| Family sofa (BG4) | about 3.3 x 1.2 m | 2.0 x 0.85 m | **FAIL: about 45% too big** |
| BG3 desks | slabs about 0.3 m tall | 0.74 m (185 px at ppm 250) | **FAIL: the protagonist could not stand on or behind them convincingly** |
| BG3 monitor | about 0.6 m | 0.37 m | **FAIL** |
| BG5 entrance door | about 3.4 m | 2.1-2.4 m | **FAIL** |
| BG5 motorcycle | about 3.4 m long | 2.1 m | **FAIL** |
| BG5 plant | about 3.4 m | hero prop, up to 3x allowed | acceptable if declared |
| Photo on the S45 strip | 5.6 m wide | about 1 m | **FAIL** (resolved by ENV-04M proposal) |

The fixes are in the Stage 3B amendments at the end of each environment document.

## Per-environment findings

| Environment | Finding | Status |
|---|---|---|
| Classroom | Child (1.26 m) at an adult-norm 0.74 m desk: only the upper 40% of the child (0.52 of 1.26 m) shows above the desk when he stands behind it. A primary-size desk is not defined in the project. | Open question (backlog) |
| Classroom | Chalkboard bottom at 0.9 m, 3.0 x 1.2 m: the teacher (1.84 m) reaches the top easily; the child does not. Fine for the story (teacher writes). | PASS |
| Corridor | Lockers 1.85 m = 610 px, teacher 606 px: the teacher and the locker tops are level. Bully's cap (head top) stays inside the locker band; verified in the master. | PASS |
| Corridor | 3A staging (teen at 700, bully at 1150) puts the bully's lunging fist at about x 735-800, so it cannot reach the 3A dent locker (x 480-600), which sits on the far side of the teen. | **FAIL**, fix proposed (locker behind the teen) |
| Office | Panel 1.5 m = 375 px vs adult 438 px: the adult is taller than the cubicle, as in a real open office. A man standing on a desk is about 622 px tall (desk 185 + man 437): the 3A crop for S36 (y 260-980) cuts his head. | **FAIL** as cropped; crop must be about y 80-800 |
| Wealthy house | Entrance door 2.4 m (576 px at 240) is 18% above the norm range: allowed as an exaggerated premium entrance. Cabinet 2.0 m, trophy at least 1/5 of the 16:9 width is a hero exaggeration; the hero-prop rule must be declared. | PASS with a declared exception |
| Wealthy house | Magazine cover at room scale would be about 2.4 m; photos 5.6 m. Cannot satisfy "photo at 70% of the frame" and "room scale" together. | **FAIL**, ENV-04M proposed |
| Exterior | At ppm 90 the people are about 150 px tall; C3 (driveway) and C4 crops need 4K detail. Bike 189 px long. | PASS with a resolution requirement |

## Verdict

| Requirement | Result |
|---|---|
| Sheet with child, teen, adult, grandfather + door, desk, sofa, motorcycle | **PASS** |
| Character height, furniture proportions | **PASS** for the proposed budget, **FAIL** for the 3A boards as drawn |
| Floor contact | PASS by construction only (not an independent test) |
| Perspective | **NOT TESTED** (flat side-on plates only) |
| Seated / profile / action poses against furniture | **NOT TESTED** |
| Approved characters unmodified | **PASS** |
