# Stage 3D report: production preparation and execution (BG2, BG4, BG5, BG3)

Nothing here is marked approved. Labels: **ARTWORK** = created and exported, **TESTED** = executed with recorded evidence, **PROPOSED** = suggested, not implemented, **APPROVAL REQUIRED** = waiting for you. A geometric test pass is not visual approval. All Stage 3C and REV2 files are untouched; everything is new files.

## 1. BG2 corridor, S15 to S25: character action artwork

Method: the REV2 characters are posed through their own parametric rig (`03_Character_Design/REV2_VISUAL_SHEETS/source`, used unaltered) at 330 px/m inside the Stage 3C corridor layers. No static front-view cutouts. Every contact-critical hand is solved by IK to a screen target and the miss is recorded per frame.

| Deliverable | Label | File (`05_Visual_Assets/generated/stage3d/BG2_action/`) |
|---|---|---|
| Full S16 to S25 choreography, 12 fps drawn poses, 16:9 clean | ARTWORK | `BG2_S16-S25_16x9_clean_12fps.mp4` |
| Same with HUD and 9:16 window box (QC) | ARTWORK | `BG2_S16-S25_16x9_QC_9x16window_12fps.mp4` |
| 9:16 crop (608x1080) | ARTWORK | `BG2_S16-S25_9x16_crop_12fps.mp4` |
| S15 bench, SUSPENDED stamp, 2-pose swap (grin to "oh no") | ARTWORK | `BG2_S15_bench_stamp_12fps.mp4`, `BG2_S15_sheet.png` |
| Action-pose sheet, 20 key poses | ARTWORK | `BG2_action_pose_sheet_S16-S25.png` |
| Separate transparent character layers (teen, bully) + full frame for each of the 20 poses | ARTWORK | `layers/` |
| Before (3C static blocking) vs after | ARTWORK | `BG2_before_after_3C_vs_3D.png` |
| 360x640 phone-size strip | ARTWORK | `BG2_phone_size_strip_360x640.png` |
| Contact, staging, containment tests | TESTED | `05_Visual_Assets/tests/stage3d/BG2_contact_tests.json`, `BG2_frames_12fps.json` (per-frame hand/head/miss) |

Choreography solutions:
- **S17 backpack grab (the 0.33 m problem):** the teen turns to the locker (back to camera, pack on his back), so the bully reaches with lean plus a 0.11 m stride. The teen then hops forward 800 to 905 (grab misses, closest approach 115 px), the pack goes overhead, drops on his head, two pats (cheek is within arm reach, no step).
- **S19:** palms on chest (miss at most 4.1 px), bully slides back one 0.33 m step, cap pops off and lands.
- **S21:** wind-up in profile, fist hits the dent at (848,395) with 0.9 px miss, teen duck, pop-up and jab to the chin (30 px to the chin anchor at contact, then the jab releases).
- **S22 headlock:** bent-over headlock at the bully's belly, knuckles drilling, release with dizzy spirals.
- **S24:** finger flick (ECU), **S25:** teen plank fall with stars, bully turns, stoops to the cap, re-caps, swaggers off.
- 0.90 m staging at S16 start is asserted (0.900 m). Dented locker stays behind the teen at the impact frame (head x 840, locker frame x 740 to 860).

Test results (honest reading): contact frames pass at up to 9.9 px miss. Five transition frames exceed 10 px (12.67, 12.75 jab retract; 17.42 stoop; 17.92), listed in the JSON, not hidden. The "heads inside 9:16 window" check is informational and shows **5 frames where the bully's head leaves the window** (17.42 to 17.58 cap pickup, 18.33 to 18.42 exit, x up to 1344 vs window edge 1263).

## 2. BG4 home, S44 to S45

Key finding: the 4.7x line-weight mismatch is fixable. A vector camera with constant on-screen ink (`tools3d/svgcam_ink.py`) keeps every stroke at its authored 5/3/2 px at any zoom, mapping the macro-scaled strokes back to 2/5/3.

| Deliverable | Label | File (`generated/stage3d/BG4/`) |
|---|---|---|
| Constant-ink push-in end frame vs macro plate: ink ratio **0.972** (old 4.86), phase shift 0.02 px, low-pass difference 2.26/255 | TESTED | `BG4_S44-S45_alternatives_results.json`, `BG4_S44-S45_C_end_vs_macro.png`, `BG4_S44-S45_ink_old_vs_new.png` |
| Option A hard cut, B 6-frame cross-dissolve, C ink-matched push-in then invisible swap | ARTWORK | `BG4_S44-S45_A/B/C_*.mp4` and `_strip.png` |
| Option D macro plate standing in at room framing: not viable (difference 154.9/255, the plate has no hall furniture) | TESTED | `..._D_macro_stand_in_at_room_framing.png` |
| Photo wall v2, two life frames A/B (figures rise 5 units, baby shakes 4 units), toddler son stand-in | ARTWORK | `04_Environments_and_Props/art_stage3d/ENV-04M/` |
| S45 timing options, recommended clip (16:9 and 9:16), sheets | ARTWORK / TESTED | `BG4_S45_*` |
| Continuity: stroke inventory, landmark order, depth layers | TESTED | `tests/stage3d/BG4_continuity.json` |

- **0.2 s tilt:** the storyboard holds (jar 0.5 s + café 1.0 s) leave no time for the 0.2 s tilt inside 1.5 s. Options charted in `BG4_S45_timing_options.png`: O1 (3C: café 0.8), **O2 recommended: jar 0.4, tilt 0.2, café 0.9**, O3 (storyboard holds, shot 5.2 s), O2m (0.5 s moves).
- **Readability in movement:** at 0.3 s moves the wall travels up to 379 px/frame (19.8% of frame width), so photos cannot be read mid-move; at 0.5 s it is 229 px/frame, still a whip. Photos are readable on the holds only. Blur is not allowed in the style.
- **Toddler/baby:** no approved toddler or baby design exists in the repo. The toddler is the REV2 child8 cutout scaled as a **stand-in**. The baby is still the old placeholder. **Missing source designs: toddler son, baby daughter, and the S08 baby scream pose (BAB-E01).**
- **Continuity:** all authored strokes are 2/3/5 (or the macro-nested 2/5/3) except the window-frame overlay at **7 px**; landmark order cabinet, magazine, hook, shelf is as designed. Visual continuity of scale and position was not re-judged by eye beyond the strips.

## 3. BG5 exterior

`generated/stage3d/BG5/`, results in `BG5_stage3d_results.json`.
- **S42 vertical (ARTWORK, TESTED):** `BG5_S42_vertical_9x16_pullback.mp4` at native 1080x1920 from the vector camera (no raster density issue). Starts z=3.0 (plant 594 px, fits 607) and ends z=0.80 (bike and plant both inside, 720 units in a 758-unit view). Below y=1080 the ground is a flat-colour extension. **The 9:16 house reveal shows only about 52% of the 1444-unit facade.**
- **S41/S42 plant match:** the 3C measurements stand (position matches within 3 px for both options; option A also matches scale, needs S41 to end on a z=5.78 push-in). For the vertical S42 start (z=3.0) the matching S41 end would be z=4.69 (PROPOSED).
- **S52 dashes (ARTWORK, TESTED):** V0 current period 160 crawls backwards at 10 px/frame (measured). V1 blur does not fix it (still 10 px/frame backwards, and the render is stippled). **V2 period 480, dash 300 moves forward at the true 150 px/frame**, no blur. Speed 20 m/s is still the 3B assumption, not from the storyboard.
- **S55 rolling vs tracking:** one board, `BG5_S55_rolling_vs_tracking_board.png`. Rolling pins the rear contact at 0.0 px; tracking sends the bike outside the 9:16 window (x 609 to 1183 vs 656 to 1263). Recommendation: rolling. Not locked.

## 4. BG3 office: inspection only

What exists: `BG3_Office.md`, the 3A concept board, and the 3B flat layout master (`05_Visual_Assets/masters_v2/BG3_office_16x9_v2_with_9x16.png`). There are **no layered ENV-03 files** (nothing like the 3C art folders).
- Scale is coherent on paper: ppm 250, man 437 px, desk 185, panel 375, door 507.
- The master uses placeholder shapes: triangle-on-post plants, rectangle coworker silhouettes. A plant stand-in sits in front of his desk inside the S29/S34 9:16 window, the lane the 3B amendment said to clear.
- S30 and S38 need a moving 9:16 window. Speeds (S30 2.0 m/s, S38 1.5 m/s) come from 3B and were not re-derived.
- **Verdict: NOT production-ready.** I did not invent a new office; the approved layout is workable. PROPOSED next stage: build ENV-03 layers from the 3B layout, then run the 3C test suite. APPROVAL REQUIRED: the pending 3B re-layout.

## 5. Open decisions (all yours)

1. BG2 S15 to S25 visual approval or revision notes.
2. BG2 S25: the bully's head leaves the 9:16 window at 17.4 to 17.6 and 18.3+. Moving window, or relocate the cap?
3. BG2 S20: bully x resets 1206 to 1097 across the MCU cut; the teen is a flat foreground silhouette standing in for blur. Accept?
4. BG2 S17: one hand keeps the pack during the cry-mime (storyboard says fists at eyes). S21 foot brace simplified to a lunge. S25 exit speed: he does not clear the frame in 0.6 s at swagger pace.
5. BG2 S15: arms "crossed" approximated by both fists at the chest; red stamp vs the red-only-motorcycle rule; smug vs "oh no" difference is subtle at this scale.
6. BG2 S18 ECU face states (sag, narrow, vein, nod): not made (flat still, needs bust art). Crowd-state assignments are mine.
7. REV2 character stroke (about 2.6 px at 1080p) vs environment 5/3/2: match them?
8. BG4 S44 to S45: A, B or C (recommend C). Adopt constant-ink camera as a house rule for all zooms?
9. BG4 S45 timing: O1, O2 (recommended), O3 or O2m.
10. BG4 toddler: accept the child8 stand-in or commission toddler and baby designs. Window-frame 7 px: keep or set to 5.
11. BG5: S41/S42 option A or B; vertical house reveal (52%); S52 V0, V1 or V2; S55 rolling or tracking.
12. BG3: approve the 3B re-layout and authorize layered art.

## 6. Not checked

No A/B comparison on a real phone, no audio, no rider art on the road bike. BG3 has no art to test. The S45 photo wall was not rebuilt for the two-frame life beyond the stand-in. Tools: `05_Visual_Assets/tools3d/` (run with `python3 -I`).
