"""Generates the table-heavy parts of the Stage 3B docs from shotdata.py so docs and CSV cannot drift apart."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shotdata import ROWS, classify
from collections import Counter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "04_Environments_and_Props")
rows = [(r, *classify(r)) for r in ROWS]
cnt = Counter(v for _, v, _ in rows)

ENVNAME = {"BG1": "Classroom", "BG2": "Corridor", "BG3": "Office", "BG4": "Home / wealthy house", "BG5": "Exterior"}
t = ["| Shot | Env | Assumed 16:9 zoom | Key content (m) | 9:16 window at same zoom (m) | Verdict | Note |", "|---|---|---|---|---|---|---|"]
for r, v, w in rows:
    span = f"{r[4]}" + (f" -> {r[5]} with rule" if r[5] else "")
    t.append(f"| {r[0]} | {r[1]} | {r[3]} | {span} | {w} | **{v}** | {r[7]} |")
table = "\n".join(t)

guide = f"""# 9:16 vertical crop guide (Stage 3B)

**Decision (yours, 2026-12-11):** 16:9 is the master. 9:16 is delivered from guides. This closes open decision 3.

## How to read this guide

- Master frame 1920 x 1080 (production 2x). A 9:16 window of full height is **607 px wide, 31.6% of the master width**.
- Visible width in metres = 607 / zoom / px-per-metre. Key content must fit with 10% margin.
- **Every number is an estimate** from the STORYBOARD_V2 wording and the Stage 3B scale budget. Zoom per shot is assumed from the framing words ("medium", "MCU"...). Nothing has been measured on final art. The seven overlay masters in `05_Visual_Assets/masters_v2/` show the windows on proxy layouts.
- The shot list and its order, durations, dialogue and story are **unchanged**.

## Verdict key

| Verdict | Meaning | Extra art? |
|---|---|---|
| SIMPLE | A same-zoom crop holds all key content. | No |
| REFRAME | Fits only if the 9:16 shot is framed wider (lower zoom, never below the full plate height). Subject is smaller than in 16:9. | No, camera setting only |
| CONSTRAINT | Does not fit as staged; fits after a **staging rule** on the master (listed in the note). The rule also helps 16:9 continuity. | No new art if the rule is adopted |
| PAN | One motivated pan of the 9:16 window. | No |
| TRACK | Moving shot: the 9:16 window needs its own camera path. | No |
| EXTEND | Needs the plate extended vertically (flat wall only). | Plate extension |
| RECOMPOSE | A dedicated vertical composition or cut-ins are needed; a crop cannot hold the key content. | **Yes** |

## Totals (49 environment shots; the 11 FLAT shots are not environment-dependent)

SIMPLE {cnt['SIMPLE']} | REFRAME {cnt['REFRAME']} | CONSTRAINT {cnt['CONSTRAINT']} | PAN {cnt['PAN']} | TRACK {cnt['TRACK']} | EXTEND {cnt['EXTEND']} | RECOMPOSE {cnt['RECOMPOSE']}

Only {cnt['SIMPLE']} of 49 shots work as a straight same-zoom crop. {cnt['RECOMPOSE'] + cnt['EXTEND']} need dedicated vertical work, and {cnt['CONSTRAINT']} depend on staging rules you have not yet approved.

## Per-shot table

{table}

Same table as CSV: `05_Visual_Assets/tests/VERTICAL_CROP_TABLE.csv`.

## Moving-camera shots: actual safe boundaries

| Shot | 16:9 move | 9:16 window path | Boundary to respect |
|---|---|---|---|
| S30 | Static 0.7 s, then track about 540 px of camera (variant B layout) | Window stays on the character; her desk enters only in the last ~0.4 s | Her desk must be inside the window by the end: cubicle at 1500 px from his, not 3200 |
| S38 | Track about 500 px over 1.3 s | Window leads the character toward the door | Door must be inside the window at the end (3300 px in the v2 plate) |
| S44 | Track +0.224 frame (about 430 px) over 2.8 s; cabinet in the left third, hook in the right third (about 860 px apart) | Window must travel about 860 px (2x the 16:9 distance) | Trophy (hero, >= 1/5 of the 16:9 width) and the hook are never in the same 607 px window |
| S45 | One wall, three stops, 0.3 s moves of 1920 px | Window 1914 px wide on the macro plate (3403 px tall) so each photo is 70% of the width | Wall plate needs vertical extension (flat wall) |
| S52 | Bike-locked track at 20 m/s | Bike at window centre (bike = 62% of width) | Verge, road and kerb layers carry the parallax; no change |
| S55 | Camera rolls with the bike | Same, but portrait suits a wheelie past vertical | Roll-safe plates (see PARALLAX_PILOT_REPORT.md) |

## Match-cut and transition anchors (proposed, need your confirmation)

| Cut | Rule | 16:9 anchor | 9:16 anchor |
|---|---|---|---|
| S41 to S42 (small plant to huge plant) | The pot centre sits at the same screen position in both shots | x 0.70, y 0.78 of the frame | x 0.50, y 0.78 of the window |
| S09 to S10 (held corner frame) | Child/teen head and corner at the same position | as 3A | corner inside the window, head at x 0.45, y 0.50 |
| S44 to S45 to S46 | One continuous rightward track; the cut-on-motion must not jump position | S44 ends at about 1.22 bays; S45 starts at bay B2 (2.0 bays): **positional jump, see compatibility report** | same |
| S40 divider dissolve | Vertical divider in 16:9 | | Horizontal divider; jar on the divider centre |

## Rules for the master layouts

1. Key staging boxes are drawn so a 607 px window holds them at the shot's zoom, **or** the shot is on the RECOMPOSE list.
2. Overscan 106% (60 px per side at 1080p) on every plate used with shake, punch-in or whip.
3. Props that carry a joke (stapler, smear, jar, hook, helmet) are checked at 9:16 size: they are not allowed to be smaller than 1.5% of the frame height at the shot's zoom.
4. GFX (stamp, impact ring, captions, lower thirds) get a 9:16 variant.
"""
open(os.path.join(D, "VERTICAL_CROP_GUIDE.md"), "w").write(guide)
print(cnt)
