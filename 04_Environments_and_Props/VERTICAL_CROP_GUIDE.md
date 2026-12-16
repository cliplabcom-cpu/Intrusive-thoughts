# 9:16 vertical crop guide (Stage 3B)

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

SIMPLE 13 | REFRAME 14 | CONSTRAINT 8 | PAN 3 | TRACK 4 | EXTEND 1 | RECOMPOSE 6

Only 13 of 49 shots work as a straight same-zoom crop. 7 need dedicated vertical work, and 8 depend on staging rules you have not yet approved.

## Per-shot table

| Shot | Env | Assumed 16:9 zoom | Key content (m) | 9:16 window at same zoom (m) | Verdict | Note |
|---|---|---|---|---|---|---|
| S01 | BG1 | 1.0 | 5.5 -> 2.2 with rule | 2.53 | **CONSTRAINT** | Teacher stands 'at the edge' of the wide: cropped out of a vertical. Rule: teacher within 1.0 m of the cake desk. |
| S03 | BG1 | 1.8 | 1.5 | 1.41 | **REFRAME** | Low profile child+cake. 8% punch-in at impact narrows the window further: keep flame/cake gap <= 0.35 m. |
| S04 | BG1 | 2.6 | 1.6 | 0.97 | **REFRAME** | MCU frosted face is fine; teacher laughing behind plates is secondary. Pull-back ECU->MCU: use the same z-range in 9:16. |
| S05 | BG1 | 1.0 | 5.5 | 2.53 | **RECOMPOSE** | Child's frosting smear + exam rows + teacher back turned cannot share a 2.5 m window. Smear is ~10 px at wide in BOTH formats (backlog). |
| S07 | BG1 | 2.6 | 0.8 | 0.97 | **SIMPLE** | MCU child + desk edge. Handheld jitter is applied to the 9:16 window, not baked into the plate. |
| S09 | BG1 | 1.0 | 6.5 | 2.53 | **RECOMPOSE** | Frozen class + chalk snap + papers mid-air + child in corner. Match-cut anchor to S10 must be the corner (see guide). |
| S10 | BG1 | 1.0 | 1.2 | 2.53 | **SIMPLE** | Corner frame is narrow: SIMPLE. Anchor shared with S09 end frame. |
| S11 | BG1 | 1.6 | 1.9 | 1.58 | **REFRAME** | Teen at left, teacher enters from right, paper slam beside head. Fits when 9:16 framing is wider than the 16:9 (z<=1.0). |
| S13 | BG1 | 1.2 | 2.5 -> 1.9 with rule | 2.11 | **CONSTRAINT** | Whip: arm-swing shadow + teacher head snap + glasses. Keep the arc inside 1.9 m. |
| S14 | BG1 | 1.0 | 6.0 | 2.53 | **RECOMPOSE** | Two gags (pencil off desk, glasses on board ledge) are ~5 m apart. Needs two vertical cut-ins. |
| S15 | BG2 | 1.4 | 1.0 | 1.31 | **SIMPLE** | Stamp is a graphic: GFX-STAMP needs a 9:16 version. Whip-pan to S16 is a plate move: re-check per format. |
| S16 | BG2 | 1.0 | 1.9 -> 1.4 with rule | 1.84 | **CONSTRAINT** | Teen and bully 450 px apart in the 3A layout (1.9 m span). Rule: centres <= 0.9 m apart. |
| S17 | BG2 | 1.0 | 1.9 -> 1.5 with rule | 1.84 | **CONSTRAINT** | Same staging; backpack raised overhead needs 2.3 m of height: fits (3.27 m tall window). |
| S19 | BG2 | 1.6 | 1.9 -> 1.2 with rule | 1.15 | **CONSTRAINT** | Waist-up two-shot at contact. Fits at z<=1.4 once the staging rule holds. |
| S20 | BG2 | 2.6 | 1.0 | 0.71 | **REFRAME** | MCU bully; teen's raised hands at the left edge. Fit at z<=1.8. |
| S21 | BG2 | 1.0 | 2.2 -> 1.6 with rule | 1.84 | **CONSTRAINT** | Haymaker + duck + locker dent. 3A dent locker (x 480-600) is unreachable: put the dent locker directly behind the teen. |
| S22 | BG2 | 1.0 | 1.3 | 1.84 | **SIMPLE** | Headlock/noogie, +-4 px shake applied to figures. |
| S23 | BG2 | 1.0 | 1.5 | 1.84 | **SIMPLE** | Boxer stance + finger curl. |
| S24 | BG2 | 4.0 | 0.7 | 0.46 | **REFRAME** | ECU: fits at z<=2.3 (smaller than 16:9). Impact ring is a GFX: author vertical-safe. |
| S25 | BG2 | 1.0 | 2.8 | 1.84 | **PAN** | Teen falls flat (1.55 m plank) while bully picks up cap: two beats ~2.8 m apart. One 0.9 s pan from body to bully, or a cut-in. |
| S26 | BG4 | 1.5 | 1.2 | 1.69 | **SIMPLE** | Dead-centre sofa shot: SIMPLE. Injuries on the face read better in portrait. |
| S27 | BG4 | 1.5 | 1.2 | 1.69 | **SIMPLE** | Push-in to MCU: SIMPLE. |
| S28 | BG4 | 2.6 | 0.8 | 0.97 | **SIMPLE** | MCU juice box: SIMPLE. Calendar-flip wipe needs a vertical direction (up) in 9:16. |
| S29 | BG3 | 1.6 | 2.0 | 1.52 | **REFRAME** | Desk + plant + cup + crush walking past: fits at z<=1.0 framing. |
| S30 | BG3 | 1.6 | 3.7 | 1.52 | **TRACK** | Track follows the character in a 607 px window: her desk enters in the last ~0.4 s. Dedicated camera path. |
| S31 | BG3 | 2.0 | 1.6 | 1.21 | **REFRAME** | Two-shot over shoulder at her desk; fits at z<=1.4. |
| S34 | BG3 | 1.6 | 2.6 | 1.52 | **PAN** | Photo+plant on desk, boss storms in from the side: window starts on the desk, pans to the boss entrance, then snap-zoom. |
| S35 | BG3 | 3.0 | 1.1 | 0.81 | **REFRAME** | CU: protagonist + finger at frame edge + soft photo: fits at z<=1.8. |
| S36 | BG3 | 1.6 | 1.8 | 1.52 | **REFRAME** | Man on desk is ~622 px tall (desk 185 + man 437): 16:9 crop must be about y 80-800 (3A C1 crop y 260-980 cuts the head). Portrait window shows it whole. |
| S37 | BG3 | 1.0 | 4.5 | 2.43 | **RECOMPOSE** | Frozen office silhouettes + a stapler (0.15 m = ~37 px) drop: stapler needs a cut-in in both formats. |
| S38 | BG3 | 1.2 | 2.0 | 2.02 | **TRACK** | Exit walk with box: only the last ~2 m of walk is possible in 1.3 s (1.5 m/s). |
| S39 | BG4 | 1.6 | 1.8 | 1.58 | **REFRAME** | Sofa two-shot, box on lap: fits at z<=1.5. Seated REV2 poses are NOT drawn yet. |
| S40 | BG4 | 1.0 | 5.5 | 2.53 | **RECOMPOSE** | Vertical split with a jar on the divider: needs a horizontal split and a re-stack of A1-A3 (see guide). |
| S41 | BG4 | 1.6 | 2.2 | 1.58 | **REFRAME** | Table, jar, plant, two mugs, her entrance. Tilt-down to the small plant is the S42 match-cut anchor. |
| S42 | BG5 | 1.0 | 18.0 | 6.74 | **RECOMPOSE** | House is ~18 m wide: a 6.7 m portrait window cannot show it. Use a vertical crane-up reveal instead of a lateral pull-back. |
| S43 | BG5 | 2.5 | 3.0 | 2.7 | **REFRAME** | Son+daughter+bike 3 m: fits at z<=2.0 (needs 4K plate detail). |
| S44 | BG4 | 1.0 | 5.5 | 2.53 | **TRACK** | Cabinet (left third) to hook (right third) are ~860 px apart: window travels ~2x the 16:9 track. |
| S45 | BG4 | 1.0 | 0.96 | 0.43 | **EXTEND** | Each photo must read at 70% of the delivered width: the 9:16 window must be ~1914 plate px wide = 3403 px tall. Wall plate needs vertical extension. |
| S46 | BG4 | 1.0 | 3.0 -> 2.1 with rule | 2.53 | **CONSTRAINT** | Armchair + floor-to-ceiling window with the bike visible. Rule: window pane <= 2.1 m wide. |
| S47 | BG4 | 5.0 | 0.4 | 0.51 | **SIMPLE** | ECU of framed sepia photo: SIMPLE if the S33 panel art is cropped portrait. |
| S48 | BG4 | 1.6 | 1.2 | 1.58 | **SIMPLE** | Vertical window + sill photo: SIMPLE, better in portrait. |
| S50 | BG4 | 1.0 | 4.8 | 2.53 | **PAN** | Hook -> door is ~4.8 m: window follows him left to the door. |
| S51 | BG5 | 2.0 | 2.1 | 1.69 | **REFRAME** | Low medium on bike mounting: SIMPLE. |
| S52 | BG5 | 1.0 | 2.1 | 3.37 | **TRACK** | Bike-locked window; parallax identical, just narrower. Bike is 62% of the window width. |
| S54 | BG5 | 1.0 | 2.5 | 3.37 | **SIMPLE** | Low-angle wide: SIMPLE. |
| S55 | BG5 | 1.0 | 2.1 | 3.37 | **SIMPLE** | Wheelie rotating past vertical suits portrait. Needs the roll-safe plate. |
| S56 | BG5 | 1.0 | 3.0 | 3.37 | **SIMPLE** | Bike flips out of frame; keep the distant bird inside the central window. |
| S57 | BG5 | 1.0 | 3.6 -> 2.8 with rule | 3.37 | **CONSTRAINT** | Upside-down bike + rolling helmet: helmet must stop within 0.7 m of the bike. |
| S58 | BG5 | 2.0 | 1.6 | 1.69 | **REFRAME** | Medium -> ECU of the grandfather on the grass: SIMPLE. |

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


## Stage 3C amendment
Actual artwork, tests and corrections for this environment are in `STAGE3C_QC_REPORT.md`, `STAGE3C_LAYOUT_AND_CROP_AMENDMENTS.md` and `STAGE3C_LAYER_MANIFEST.md` (status: delivered for review, not approved). Nothing above was removed or changed.
