# Environment-to-storyboard compatibility report (Stage 3B)

Scope: STORYBOARD_V2 (60 shots, 2:10.3) against the approved environment direction. **Recommendations only.** No shot order, duration, dialogue, story beat or character design is changed here. Every change below needs your approval before it goes into an environment document or the storyboard.

Evidence key: **T1-T7** = pilot tests in `PARALLAX_PILOT_REPORT.md`; **SC** = scale sheets (`SCALE_VALIDATION.md`); **V** = 9:16 analysis (`VERTICAL_CROP_GUIDE.md`); **A** = analytic reading of the storyboard and plate geometry (not rendered).

Priority: **P1** breaks the 16:9 master (animation or continuity problem); **P2** breaks only the 9:16 version; **P3** small adjustment. Minor decorative issues are not here: they are in `VISUAL_BACKLOG.md`.

## Totals

49 shots use an environment, 11 are FLAT (S02 S06 S08 S12 S18 S32 S33 S49 S53 S59 S60) and are independent of environments. Of the 49: **12 shots are P1**, 13 more are P2, 11 more are P3 only, and 13 need nothing (S04 S07 S10 S11 S20 S22 S23 S31 S35 S47 S48 S54 S58).

## P1: breaks the 16:9 master

| Shot | Env | Affected | Problem | Evidence | Recommended adjustment |
|---|---|---|---|---|---|
| S21 | Corridor | prop position, interaction | The bully's lunging fist reaches about x 735-800. The 3A dent locker (x 480-600) is on the far side of the teen and unreachable. | A, SC | Put the dent locker directly behind the teen and keep the figures 0.9 m (297 px) apart. |
| S29, S30 | Office | prop position, camera | Foreground plant (layer speed 1.4) stands in front of his cubicle and covers the protagonist in the first frames. | T1 contact sheet | Move foreground plants out of the character lane and key staging boxes. |
| S30 | Office | camera movement, interaction | In the 3A plate her desk is 3200 px from his: the character would have to run **5.8 m/s** to arrive in 1.8 s. | T1 A | Her cubicle 1500 px from his: 2.0 m/s measured. Needs your approval of the re-layout. |
| S36 | Office | scale, composition | A man standing on a desk is about 622 px tall at ppm 250 (desk 185 + man 437). The 3A crop (y 260-980) cuts his head. | SC | Crop about y 80-800, or lower the zoom. |
| S38 | Office | entrance/exit, camera | 3A reading = whole walk to a door 4080 px away: **12.6 m/s** in 1.3 s. | T2 A | The shot can only show the last ~2 m (1.5 m/s). Start the track near the door; the walk from his desk happens off-camera. |
| S41 -> S42 | Home -> Exterior | match cut | The 3A boards do not fix where the small plant (end of S41 tilt-down) and the huge plant (start of S42) sit in the frame, so the match cannot be set up. | A | Anchor positions per format (see guide). Needs your confirmation. |
| S42 | Exterior | camera movement, scale | The 3A foreground plant has extra zoom gain: it **slides 842 px** against the drive during the pull-back. The first frame is a 3.7x crop: 3.7x upscale at 1080p (1.85x at 4K): plant, door and bike need high-resolution detail layers. | T5 | Plant shares the drive's gain (0 px slide). Draw the S42 detail layers at 4K or more. |
| S44 | Wealthy hall | camera movement, prop position | The hook on a foreground layer **slides 172 px** against the wall during the track. 3A also drew the chandelier in a bay S44 does not show (S44 is bay B1 with the door off-frame). | T3 | Hook is wall-mounted (0 px). Hero trophy (>= 1/5 of the width) is a declared exaggeration. |
| S44 -> S45 | Wealthy hall | camera movement, match cut | S44 ends at about 1.22 bays; S45 starts at bay B2 (2.0 bays): a positional jump on a "track continues" cut. | A | Re-place the S45 start to the S44 end position, or accept a cut (a story-direction decision). |
| S45 | Wealthy hall | scale, composition, camera | (1) A 1340 px photo on the room plate is 5.6 m wide. (2) The 3A B3/B4 photos hang 420 px lower than B2's, so the camera would have to tilt back down. (3) At the start, the lower ~49% of the photo is already visible, so the tilt-up reveal is weak. (4) The 0.3 s moves between stops are **397 px/frame at 24 fps** (794 px per step at 12 fps): strobing. | T4, A | Macro plate ENV-04M (ppm 1400, photo 0.96 m), one common hang line, start the tilt lower, smear/motion blur on the moves. **ENV-04M is a new asset: needs your approval.** |
| S46 | Wealthy house | composition, interaction | The window behind the grandfather plus the armchair span about 3.0 m; the bike must stay visible through the glass. | A, V | Window pane <= 2.1 m wide; bike on the same side as in S48. |
| S52 | Exterior road | camera movement | 3A kerb posts at layer 1.4 stand on the 1.0 road: they **slide 1440 px**. | T6 | A near-kerb strip at 1.4 carries the posts (0 px). Needs about 3600 px of road for 1 s at 20 m/s. |
| S55 | Exterior road | camera movement | "The camera rolls with the bike": any roll exposes the sky and ground edges (gaps at every angle above 0 degrees). | T7 | Roll-safe plates cover the whole disc (0 gaps measured 0-90 degrees). **Question: do you mean a rotating camera, or only a camera that tracks with the bike?** |

## P2: only the 9:16 version breaks

| Shot | Verdict (V) | What is needed |
|---|---|---|
| S01 | CONSTRAINT | Stage the teacher within 1.0 m of the cake desk. |
| S05 | RECOMPOSE | Vertical cut-in on the child with the smear; teacher/board as a separate beat. |
| S09 | RECOMPOSE | Vertical composition on the frozen class; corner anchor for S10. |
| S13 | CONSTRAINT | Keep the arm-swing shadow and head snap inside 1.9 m. |
| S14 | RECOMPOSE | Two vertical cut-ins (pencil, glasses). |
| S16, S17 | CONSTRAINT | Teen and bully 0.9 m apart (3A: 450 px = 1.9 m span). |
| S19 | CONSTRAINT | Same rule; waist-up framing at zoom 1.4 or lower. |
| S25 | PAN | Teen lies flat (1.55 m) while the bully picks up his cap: one 0.9 s pan or a cut-in. |
| S30, S38 | TRACK | Window path follows the character (needs the P1 re-layout). |
| S34 | PAN | Desk/photo, then the boss entering. |
| S37 | RECOMPOSE | Stapler cut-in (the stapler is about 37 px at the 16:9 wide as well: also in the backlog). |
| S40 | RECOMPOSE | Horizontal split with the jar on the divider; A1-A3 re-staged tall. |
| S42 | RECOMPOSE | Vertical crane-up reveal; the 18 m house cannot fit a 6.7 m window. |
| S44 | TRACK | The window travels about 860 px (2x). |
| S45 | EXTEND | Wall plate extended to 3403 px tall. |
| S50 | PAN | Hook to door, about 4.8 m. |

## P3: small adjustments

| Shot | Adjustment |
|---|---|
| S03 | Keep the flame/cake gap <= 0.35 m for the 8% punch-in. |
| S15 | GFX-STAMP needs a 9:16 version; the whip-pan to S16 is not rendered (NOT TESTED). |
| S24 | Impact ring authored vertical-safe. |
| S26-S28 | Family sofa to the norm 2.0 x 0.85 m (3A: 3.3 x 1.2 m). Calendar-flip wipe direction in 9:16. |
| S39 | Sofa 2.0 m with two seated adults: check at the seated REV2 poses (not yet drawn). |
| S43 | Characters are about 150 px tall in the wide plate: 4K detail. Backlog: "gravel footsteps" SFX on a paved drive. |
| S51 | Door and bike are about 600 px apart: S51 low medium shows the bike, not the door. |
| S57 | Helmet must stop within 0.7 m of the bike. |
| S56 | The distant bird stays inside the central window. |

## Entrance / exit and screen-direction continuity (analytic, not rendered)

| Move | Result |
|---|---|
| S43: children turn toward the house, door on the right of the drive plate | Consistent |
| S43 -> S44: hall door at the left of bay A ("the door closes behind us"), track continues right | Consistent |
| S44 -> S46: one continuous rightward track | Consistent, with the S44/S45 positional jump above |
| S50: he exits screen-left to the door at the far left of the hall | Consistent with the hall plate |
| S50 -> S51: he comes out of the right-hand door and walks left toward the bike | Consistent (leftward in both) |
| S39: she enters from the frame-left edge (apartment door is two bays away) | OK; stage the entrance at the edge |
| S11: teacher enters from the right, slams the paper beside the teen's head | OK |
| S16: bully's shadow slides in from the right; teen left, bully right, camera never crosses | OK |
| S46, S48: window view reuses the BG5 driveway with the bike on the same side | Needs one shared bike position |

## Match cuts and transitions

| Cut | Status |
|---|---|
| S09 -> S10 held corner frame | OK in 16:9; 9:16 anchor proposed |
| S15 -> S16 whip-pan right | Analytic OK; **NOT TESTED**; the bench is only about 60 px from the plate edge |
| S25 -> S26 smash cut to the sofa | No environment issue |
| S28 -> S29 calendar flip into the office | No environment issue |
| S38 -> S39 cut to home | No environment issue |
| S41 -> S42 plant match cut | **P1**, see above |
| S44 -> S45 -> S46 track | **P1**, see above |

## Decisions I need from you

1. Re-layout the office so her cubicle is about 1500 px from his (S30) and S38 starts near the door.
2. Approve the proposed new asset ENV-04M (macro photo wall). It changes the asset count (100 -> 101); I have not rebuilt the register.
3. Move the corridor dent locker behind the teen and adopt the 0.9 m staging rule for S16-S25.
4. S55: rotating camera, or tracking only?
5. S44 -> S45: close the positional jump, or leave it as a cut.
6. Accept the declared hero-prop exaggeration rule (trophy, magazine, plant) and the norm sofa/desk/door sizes.
7. S40, S42 and S05/S09/S14 in 9:16: confirm the dedicated vertical compositions (extra art).
8. Confirm the proposed match-cut anchors.


## Stage 3C amendment
Actual artwork, tests and corrections for this environment are in `STAGE3C_QC_REPORT.md`, `STAGE3C_LAYOUT_AND_CROP_AMENDMENTS.md` and `STAGE3C_LAYER_MANIFEST.md` (status: delivered for review, not approved). Nothing above was removed or changed.
