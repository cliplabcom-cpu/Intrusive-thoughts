# Stage 3C layout and crop amendments (additive)

These amend, and do not replace, `BG2_Corridor.md`, `BG4_Home.md`, `BG5_Exterior.md`, `VERTICAL_CROP_GUIDE.md` and `ENV_STORYBOARD_COMPATIBILITY.md`. Coordinates are plate units (1080p master units; 3840 x 2160 export = 2 px/unit). Status: **proposed corrections delivered with artwork; not approved.** Evidence for every number is in `STAGE3C_QC_REPORT.md` and `05_Visual_Assets/tests/stage3c/results/`.

## BG2 corridor (S15-S25)

| Item | Amended value |
|---|---|
| Scale | 330 px/m. Lockers 610 px (1.85 m), y 90..700 (wall base y 700, feet line y 860) |
| Locker grid | boundaries at x = 20 + 120 k |
| Fight staging (S16 frame = plate x 1200..3120, so plate x = 1200 + frame x) | teen at frame x 800, bully at 1097: **297 px = 0.90 m** |
| Dent locker | k = 16, frame x 740..860 (plate 1940..2060), **directly behind the teen**. Dent centre frame (825, 395). Overlays `ENV-02D_open / fist / dented`, origin (x - 40, 82), speed 0.94 |
| Reach and contact | S21 fist x 810..858 over the 0.40-0.48 x bully height window, so it lands inside the dent locker (lean <= 0.10 m). S19 palms reach the bully's chest without a step. S24 flick reaches the forehead with a 0.04 m lean. S22 headlock needs one visible bully step of 0.10 m. S17 backpack grab is **not** solved (needs a step of about 0.33 m or a teen turn) |
| S15 / S16 frames | S15 = plate 200..2120, S16 = 1200..3120, whip between; margin to the plate edge 200 (rule 100) |
| Layer speeds | wall 0.94, floor / crowd / bench 1.0, foreground floor edge 1.2. Crowd stays outside the 9:16 window |
| 9:16 | window x 656..1263 of the 1920 frame holds both figures |

## BG4 home (S26-S28, S39-S41, S44-S50)

| Item | Amended value |
|---|---|
| Scale | room 240 px/m (wall base y 930, feet y 1000, ceiling y 120); macro photo wall 1400 px/m; K = 240/1400 |
| Photo wall | one source group. In `ENV-04M` at scale 1 (macro units); in `ENV-04W` at translate(2158, 450.35) scale(K), strokes divided by K so they read 5/3/2 at room scale. Photos 1344 x 1008 units (0.96 m), hang-line centre at plate y 558 (1.55 m above the floor), order café -> wedding -> family, café photo directly above the jar shelf |
| ENV-04M anchors (macro units) | shelf/jar (1295, 1240); café photo (1295, 628); wedding (3129, 628); family (4963, 628). Plate y -1000..2600 so a 9:16 camera at z 0.429 stays covered |
| S44 camera | cam x 960 -> 1390 in 2.8 s, smoothstep: **8.0% of frame width per second average, 12.0% peak**. End frame: cabinet right edge x 622 (left third), hook x 1564 (right third), shelf starts x 1834, jar x 1984 (64 px off the right edge) |
| S45 camera (macro units, 1920 x 1080 frame at z 1) | 0-0.5 s hold on the jar; 0.5-0.7 s tilt up 612 units (my 0.2 s, see decision 4); hold to 1.5 s; 1.5-1.8 s move 1834 units (**255 px/frame average, 379 peak**); hold to 3.1 s; 3.1-3.4 s move; hold to 5.0 s. Photo = 70% of the 16:9 frame |
| S45 in 9:16 | z 0.429: photo = 95% of the 607 window; neighbouring photos are not visible; macro plate covered |
| S44 to S45 | options and test results in the QC report; none is applied |
| Hero props | trophy 389 px = 20.3% of the frame (3x exaggeration, declared); entrance door 2.4 m (declared); magazine at room scale |
| Legibility fixes | trophy plate text 31, masthead 31, OPEN 50 (units); all >= 7 px at 640 px wide and at 360 px |

## BG5 exterior and road (S42-S43, S51-S58)

| Item | Amended value |
|---|---|
| House scale | 90 px/m. House bbox x 518..1962 (75% of the 1920 frame at the S42 wide). Bike rear contact (995, 960), 187 px long = 2.08 m. Plant pot base (1585, 880) |
| S42 frame 0 | cam (1481, 767), z 3.7. Measured pot centre **(1344.5, 824.5)** = 0.5 px right and 17.9 px above the nominal 0.70 W / 0.78 H anchor; 9:16 window x 1041..1648 puts it at 0.500 |
| S41 end | option A cam (1433.5, 741.8) z 5.78 (apparent size matches, camera language changes); option B cam (1192.2, 563.2) z 1.25 (position only) |
| S42 move | 0-0.4 s hold z 3.7; 0.4-1.8 s eased pull-back with crane-up to cam (1440, 540) z 1.0; hold to 2.6 s. Render from the vector camera (`svgcam.py`) or enlarge the HIRES crops; the 8 px/unit crops only cover z >= about 3.2 |
| S42 in 9:16 | bike + plant span 720 units; window 607: needs its own vertical framing (not built) |
| Road | 180 px/m, tile 1920, three palettes. Speeds: sky 0.05, sun 0.05, hills 0.1, verge 0.7 (y 1.0), road 1.0, kerb posts and ground strip 1.4 (the posts stand on the strip). Sky spans y -900..1900 |
| Plate-width rule for road shots | plates from c0 - 1481 to c0 + 1481 + speed x travel (S52: 3600 units at 20 m/s, an assumption) |
| S55 | proposal: camera rolls with the bike, world rotates about the rear tyre contact, bike stays at screen (870, 800), rate in the test sweep 5.2 degrees/frame peak (a test sweep, not approved choreography). Rolling shot needs the roll-safe plates above |

## 9:16 crop table (what the test sheets showed)

| Shot | Result |
|---|---|
| S15-S25 | both figures inside the window |
| S41 / S42 match cut | pot at window x 0.500 in both |
| S42 wide end | does not fit (720 > 607) |
| S44 | trophy and magazine fit individually; cabinet and hook are 1580 units apart, so the window must follow the action |
| S45 | fits at z 0.429 |
| S52 | bike x 699..1073 inside 656..1263 |
| S55 | option 1 fits; option 2 does not |

## Asset register additions (appended to `ASSET_REGISTER.md` and `asset_register.csv`)

`ENV-04M` (macro photo wall for S45), count 100 -> 101, **proposed, awaiting your approval**. The Stage 3C layers inside ENV-02, ENV-04 and ENV-05 are listed in `STAGE3C_LAYER_MANIFEST.md`; they do not add asset IDs.
