# Stage 3C QC report — actual artwork pilot (BG2, BG4, BG5)

Status of everything below: **delivered for review. Nothing is approved.** Three labels are used throughout: **ARTWORK** (drawn and exported), **TESTED** (a script or render was run and the result recorded in `05_Visual_Assets/tests/stage3c/results/*.json`), **PROPOSED** (an idea or fix that has not been built or has not been tested). Where a test could not say anything, it says NOT TESTED.

## 1. What is actually here

**Honest description of the art.** It is original vector illustration authored in code (SVG written by Python, rasterised with `rsvg-convert`). It follows the ENVIRONMENT_BIBLE style (one ink colour, 5/3/2 line weights, flat fills, one hard shadow tone, no gradients). It is **not hand-painted**, and nobody has judged it by eye except me; the user's look is the real review. The characters in every test are the **unaltered REV2 front-view cutouts**; there are no seated, profile or action poses, so no character animation exists. The "animation tests" are camera, layer and blocking tests, not performances.

| Environment | ARTWORK delivered (`04_Environments_and_Props/art_stage3c/`) | Layers |
|---|---|---|
| BG2 corridor `ENV-02` | 3500 x 1080 plate: lockers, classroom door, bulletin bay, crowd in 4 pose states, floor, removable bench, dent-locker overlays (open / fist / dented), foreground floor edge | 11 |
| BG4 `ENV-04F / A / W / M` | family home; apartment with home-office nook (+ jar, small plant, mugs, 12 px/unit detail copies); wealthy hall to living room (trophy cabinet, magazine, hook, console, chandelier, photo wall, window, sofa); macro photo wall `ENV-04M` | 3 + 8 + 6 + 1 |
| BG5 `ENV-05H / R` | house + driveway (glass wing, timber entry, hedges, lamp, drive), gleaming motorcycle, huge plant, 8 px/unit detail crops; road set in DAY / LOWSUN / SUNSET | 10 + 21 |

Full depth order and parallax speeds: `STAGE3C_LAYER_MANIFEST.md`. Layout and crop corrections: `STAGE3C_LAYOUT_AND_CROP_AMENDMENTS.md`.

## 2. Continuity problems and what was done

| # | Problem | Before | After | Status |
|---|---|---|---|---|
| A | Bully fight: dent locker was on the far side of the teen, the punch could not reach it | teen x 700, bully x 1150 (1.36 m), dent locker x 480-600 | teen 800, bully 1097 (**0.90 m**), dent locker 740-860 directly behind the teen; fist ends inside it (`BEFORE_AFTER_corridor_staging.png`, `BG2_staging_contact_sheet.png`) | **TESTED** (geometry, 8/8 checks; T-C2 blocking animatic). Not tested: pose art |
| B | Plant match cut S41 to S42 | 3B: plant slid 842 px between shots, extra zoom gain, no shared anchor (3B figures; not re-measurable) | Pot centre measured at (1344.5, 824.5) in S42 frame 0; S41 camera solved onto it: **0.0 / -0.25 px error** in 16:9 and pot at **window x 0.500** in 9:16 | **TESTED** position. Scale match needs S41 to end at z = 5.78 (option A); at the storyboard camera (option B, z = 1.25) the plant is 22% of S42's size. **Decision needed** |
| C | S44 to S45 continuity | no landmark, 3B proposal only | at S44's end the jar is 64 px off the right edge (shelf starts x 1834). A push-in inside the 0.5 s jar hold lands on the macro framing within 0.06 px, jar moves monotonically | **TESTED** geometry. **FAILS on line weight** (see 4). **Decision needed** |
| D | S45 photo wall | 5.6 m photos at room scale | `ENV-04M` macro plate, one source group used at scale 1 (macro) and scaled by K = 240/1400 (room). Café photo above the jar shelf, then wedding, family; photo = 70% of the 16:9 frame | **ARTWORK + TESTED** (stops land on anchors, 0 coverage gaps in 16:9 and 9:16). Toddler/baby are labelled placeholders |
| E | S55 camera | open | proposal: camera rolls with the bike (literal storyboard wording). Rolling plates, rear tyre contact pinned to 0.0 px, **0 gaps 0-180 degrees** | **TESTED**. Not confirmed by the user |

## 3. Defects the tests found in my own work, and fixes

| Defect | Found by | Before | After |
|---|---|---|---|
| Road sky drawn from y 0 down instead of y -900..1000, so any roll showed an empty top | T-R4 | **454,809** gap px in S55 | 0 |
| Road sky and ground strip had different parallax with a seam between them (wedge gap when rolling about the tyre) | T-R4 | 16,606 gap px | sky now spans -900..1900 under the strip: 0 |
| Macro photo wall plate had no wall above or below the photos, so the 9:16 camera (z 0.43, 2547 units tall) showed blank | T-I3 | **164,497** gap px in the 9:16 window | plate y -1000..2600, 0 |
| OPEN sign too small at phone size | T-I3 / A8 | cap 6.4 px at 360 px (limit 7) | 9.2 px |
| Trophy plate and magazine masthead below 7 px at 640 px wide | A8 | plate 6.3, masthead 6.8 px | plate 7.5, masthead 7.5 px (headline 8.3) |
| Cabinet glare band covered the BEST COFFEE plate | my eye on the S44 sheet | plate half hidden | glare ends above the plate |
| Push-in path let the jar leave the frame before arriving | T-I2 | non-monotonic, 320 px/frame | monotonic, 127 px/frame max |
| Test harness: road plates centred on the start camera so travel ran off the right edge | T-R2 | 97,920 gap px | 0 (a harness error, not an art defect, but the same plate-width rule applies to production) |

## 4. Test results (nothing here is claimed beyond what was run)

| Test | Result |
|---|---|
| T-C1 whip-pan S15-S16 (56 frames, 6% punch-in) | **PASS**: 0 gap px, plate-edge margin 200 (needs 100), peak 241 px/frame (blurred in video) |
| T-C2 bully blocking | **PASS** on scripted checks (positions within 0.15 m, 3.7 px/frame max, fist inside dent locker, S22 step 0.10 m). Static cutouts, no pose art |
| T-C3 BG2 parallax | **PASS** numbers (depth order, contact rule, 0.0 px overlay drift). Feel not judged |
| T-H1 plant match cut | position **PASS**; scale **PASS only for option A** |
| T-H2 S42 pull-back | 16:9 **PASS** (0 gaps, plant/bike drift 0.0, house = 75% of frame width). **FAIL** 9:16 wide end (bike + plant need 720 units, window holds 607). **FAIL** raster density: 29 of 63 frames would come from plates below the density needed |
| T-H3 S42 at 3.7x, 4K | default raster path **FAIL** (sharpness 0.08 of vector); HIRES stack **PASS** (1.23, 100% coverage, mean difference 0.35/255) |
| T-I1 S44 track | **PASS** (camera geometry): 8.0% frame width/s average, peak 12.0%; trophy, magazine in frame; hook in right third; cabinet in left third at end. Not modelled: children, door |
| T-I2 S44 to S45 | geometry **PASS**; line weight **FAIL**: room instance scaled to the macro framing carries 4.7x the ink of the macro plate, so a swap pops |
| T-I3 S45 photo wall | camera **PASS**; coverage 16:9 and 9:16 **PASS**; avg 255, **peak 379 px/frame** for the 0.3 s move (3B's 397 is within 5% of my peak, so 3B most likely quoted a peak). About 20% of the frame width per frame: needs blur or smear |
| T-R1 road seams | **PASS**: 18 tiling layers, seam difference below the interior 99.5th percentile |
| T-R2 S52 side track (assumed 20 m/s = 150 px/frame) | coverage **PASS**, contact **PASS**; aliasing **FAIL**: dashes (160 px period) crawl -10 px/frame |
| T-R4 S55 camera | option 1 **PASS** (0 gaps, tyre pinned). Option 2 **FAIL** in 9:16 (swept bike 609-1183 vs window 656-1263) |
| T-R5 bike | **PASS**: road bike is 2.0x the driveway bike (180 vs 90 px/m); faces right in both |
| A5 scale | **PASS**: REV2 figures within 3 units of published heights; props inside +-15% or declared (door 2.4 m, hero trophy) |
| A8 phone legibility | **PASS** (>= 7 px at 640 px and at 360 px) for COFFEE, OPEN, $, TOWN LIFE, BEST COFFEE |
| A9 / A3 layers and parallax order | **PASS** (manifest, contact rule, road speed order) |
| A10 line quality | **PASS** (static scan: no gradients, filters, blur, masks, opacity) |
| A11 contrast (luminance, my threshold 1.5) | **FAIL**, 5 pairs: orange vs BG2 floor (1.01), BG2 lockers (1.23), BG4A sofa (1.39), house paving (1.01), drive (1.15). Orange is separated by hue and ink outline, not brightness (Lab difference 76-98); bully hoodie vs lockers passes. Not changed; see decisions |
| A12 cyan | **PASS**: 0 cyan pixels in every exported PNG |
| A6 seated poses | **NOT TESTED** (no seated art). Geometry only: seats 0.45 m, desk 0.74 m |
| A9 9:16 table | mixed: see `T_A_audit.json`. Bully fight, S45, S52, S55-option-1 fit; S42 wide end and S44 need 9:16-specific framing |

## 5. Decisions that are yours (I did not take them)

1. **S55 camera.** Rolling with the bike (my proposal; it is what the storyboard says, keeps the bike art unrotated, passes the gap and 9:16 tests) or tracking only (renders, but the swinging bike leaves the 9:16 window at this scale).
2. **S41 end frame.** A: push in to z 5.78 so the plants match in size (changes S41's camera language). B: keep the storyboard camera, matched position only.
3. **S44 to S45.** Hard cut (jar jumps from the edge to the centre and 5.8x), push-in inside the 0.5 s jar hold (continuous, but the jar is read while moving and the line weight pops), or a cross-dissolve at the end of the push-in (strip rendered, not judged).
4. **S45 stop 1 timing.** Storyboard gives jar 0.5 s + photo 1.0 s = 1.5 s and no time for the tilt. I used a 0.2 s tilt, so the café photo is settled for 0.8 s, not 1.0 s.
5. **S42 in 9:16** needs its own wide-end framing (vertical crane-up). **S42 rendering**: use the vector camera or enlarge the detail crops to the whole move.
6. **S52 dash aliasing**: motion blur, or change the dash period. Speed 20 m/s is 3B's assumption, not the storyboard's.
7. **Orange vs grey floors** (luminance): accept hue and ink separation, or darken the BG2 floor and the house paving. Look at `T_A_phone_size_preview.png` first.
8. **Placeholders** in the family photo (toddler son, baby daughter): REV2 has no child versions and the S08 baby pose is not in the repo.

Untouched by design: the fight-injury explanation and the 2:10.3 runtime. BG3 office was not one of the three pilot environments.

## 6. Remaining issues and limits

- Character poses (seated, action) do not exist, so seated contact, the S17 backpack grab (needs a bully step of about 0.33 m or a teen turn; not modelled) and the S44 foreground children are untested.
- The A9 rows for the bully fight, S44 and S55 option 1 come from constants and earlier checks, not from a new pixel test.
- The macro plate PNG is 12158 x 7200 px (87.5 M pixels), just under PIL's decompression-bomb limit of 89.5 M.
- Motion "feel" (parallax, whip-pan, aliasing fix) needs a human watching the videos.

## 7. Readiness

- **BG2 corridor: ready for your review.** All its checks pass; open items are pose art and the luminance flag.
- **BG4: ready for review**, with decisions 2-4 and 8 open before S44/S45 animation is locked.
- **BG5: ready for review**, with decisions 1, 2, 5 and 6 open.
- **Stage 3D:** safe to start for BG2. For BG4 and BG5, start only after those decisions; the plates themselves will not change for them except S42's vertical 9:16 framing.

## 8. Files

`05_Visual_Assets/tests/stage3c/` videos, sheets and `results/*.json` (BEFORE_* files keep the failing runs). `05_Visual_Assets/generated/stage3c/` staging sheet, staging JSON, before/after diagram. Code: `05_Visual_Assets/tools3c/` (`stage.py`, `bg2.py`, `bg4.py`, `bg5.py`, `svgcam.py`, `t_*.py`). Re-run: `python3 -I tools3c/bg2.py <outdir>` (same for bg4, bg5) and `python3 -I tools3c/t_*.py`.
