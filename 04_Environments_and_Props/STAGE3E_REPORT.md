# Stage 3E report: environment completion and production integration

Labels used throughout: **ARTWORK** (made, looked at), **TESTED** (measured, evidence file named), **PROPOSED** (an option for you), **APPROVAL REQUIRED** (your call). Nothing here is marked approved. Stage 3C and 3D files were not modified or removed; every Stage 3E file is new.

## 1. Where things are

| Area | Path |
|---|---|
| BG3 layered art (18 layers/props, SVG + 2x PNG + manifest) | `04_Environments_and_Props/art_stage3e/ENV-03/` |
| BG3 manifest doc | `04_Environments_and_Props/STAGE3E_LAYER_MANIFEST.md` |
| Previews (BG2, BG3, BG4, BG5, integration) | `05_Visual_Assets/generated/stage3e/` |
| Test evidence (JSON, TXT) | `05_Visual_Assets/tests/stage3e/` |
| Scripts (run with `python3 -I`) | `05_Visual_Assets/tools3e/` |
| Asset register | `05_Visual_Assets/ASSET_REGISTER_STAGE3E_ADDENDUM.csv` |
| QC report | `04_Environments_and_Props/STAGE3E_QC_REPORT.md` |
| BG4 character requirements | `04_Environments_and_Props/BG4_CHARACTER_REQUIREMENTS_STAGE3E.md` |

## 2. BG3 office (ARTWORK, TESTED)

Built on the approved 3B layout (plate 3840, 250 px/m, cubicles, door), no redesign.
- **Placeholder plants and silhouettes replaced.** Real plant props (`PRP-13a` tiny plant and cup, `PRP-13b` small plant, the huge foreground plant) and eight to nine coworkers per state drawn with the approved REV2 extras (BG-O1 to O5, repeated, never named). Three coworker states as separate layers: heads down, frozen, watching.
- **Plant obstructing the vertical window:** the foreground plant is its own layer (`ENV-03_FG_plant_s30_s38_only`, speed 1.4), placed so it stays outside the 9:16 window. Measured: in the S30 and S38 clips it covers **0 px of any character in 16:9 and 9:16** (182 frames). In 9:16 it never enters S30 and appears in only 5 of 31 S38 frames (759 px at most), so the foreground depth cue exists mainly in 16:9. Remove the layer for S29, S31 and S34 to S37 (it is built for S30 and S38 only).
- **S30 and S38 moving camera:** clips at 24 fps in both formats (`BG3_S30_*`, `BG3_S38_*`). Mean walk speeds 2.04 m/s (S30) and 1.54 m/s (S38) match the 3D measurements; **the eased start and stop makes the peak 3.07 and 2.31 m/s, which is a jog, not a walk. PROPOSED: a gentler ease or a longer shot.** The hero stays inside the 9:16 window in all 182 clip frames.
- **Foreground, middle, background separation:** wall/windows 0.3, far row 0.6, middle 1.0, foreground 1.4. Per-layer parallax measured by phase correlation matches the authored speed within 0.31 px of 140 (all layers).
- **Coverage:** 0 uncovered pixels in 50 camera positions (16:9 and 9:16).
- **Shot previews:** S29, S31, S34, S35, S36, S37 stills and the exploded layer sheet.
- Known staging problems (not hidden): S31 is a stand-in two-shot; S36 and S37 use a stock arm-out pose for the stand-on-desk beat and the fallen chair sits close to the boss; hands on the desk in S29 overlap the plant. These are animation-stage fixes but nobody has approved the staging.
- **APPROVAL REQUIRED:** foreground plant per-shot use; box size 130 x 92 (bigger than the 0.40 m 3A note); red-circled error on the S34 report (conflicts with the red-only-motorcycle rule); coworker state assignments.

## 3. BG2 corrections (ARTWORK, TESTED, additive)

Original 3D choreography and the 20 poses are untouched. The revision is `tools3e/bg2_rev.py` (deep copy of the bully keys). Contact tests are the unmodified 3D script run on both tracks.
- **S17 cry-mime:** both fists now go to the eyes (near fist within 3.9 px and far fist within 24 px of the eye point; the original far fist was 157 px away). The pack hangs at his side from the far elbow, then lifts for the 4.0 s drop. The eye point is a proxy from the head anchor, not the drawn eye.
- **S18 face states (ARTWORK, PROPOSED):** sag, narrow, vein, daydream (eyes up) and nod, from the REV2 teen bust (`S18_*.png`, 16:9 and 9:16 crops). **The cyan halftone hero-fling drawing was not made.** The vein mark is a crude ink shape.
- **S25 head leaving the 9:16 window:** the cap pick-up is now a deep squat. Bully head x outside 700..1215 in the 9:16 wide shots: **12 frames before, 0 after.** The cap is reached within 5 px.
- **Exit timing:** the bully now ends the shot at x 1180 (head 1204) instead of walking out at x 1260 (head 1284). He no longer leaves frame inside S25. **APPROVAL REQUIRED**: the original exit read is lost.
- **Slide shortcut:** the bully moves 0.14 m during the turn before the squat with no stride cycle.
- **Line weight:** the 3D characters use strokes 1.2 to 6.6 px against env 5/3/2. `inkmatch` maps them to the env classes (A/B image `BG2_lineweight_AB_native_vs_inkmatch.png`). It is a render-time option, not adopted.
- **Failed contact tests, not hidden:** transition frames with a hand more than 10 px off target: 11 in 3D, 9 in 3E. The S21 retract frames (12.625 to 12.75 s, up to 79 px) were not touched. The S25 stoop frames at 17.375 to 17.458 s are still 25 to 127 px off because the hand leaves its target while the body bends. Contact frames max miss 9.89 px (threshold 10).

## 4. BG4 (ARTWORK, PROPOSED, APPROVAL REQUIRED)

- **No toddler or baby design is approved.** The photo-wall toddler is the REV2 age-8 protagonist scaled down (wrong character); the baby is a blob. Required designs, sizes, palettes and poses are in `BG4_CHARACTER_REQUIREMENTS_STAGE3E.md`. The S08 scream pose for the baby (`BAB-E01`) does not exist.
- The photo-wall composition is unchanged; previews are labelled placeholder (`BG4_photowall_placeholders_labelled_A_B.png`).
- **Camera and timing are presented, not implemented:** one board with S44 to S45 options A, B, C and S45 timing options O1, O2, O3, O2m (`BG4_review_board_S44-S45_and_S45_timing_PROPOSED.png`).

## 5. BG5 (ARTWORK, TESTED geometry, PROPOSED look)

- **S42 vertical reveal:** the 3D vertical pull-back shows 53% of the 1444-unit facade. Alternatives measured: B (end z 0.55) 76%, C (3D move plus a 0.8 s pan left) 53% at the end and 82% over the last 0.8 s but the plant leaves the frame, D (z 0.42) 100% with a 140 px bike. Sheet and clips in `generated/stage3e/BG5/`.
- **S41/S42 plant match (vertical):** the S42 vertical start is z 3.0. The two plant assets give a size ratio of 1.523, so S41 must end at **z 4.57**. The 3D proposal was 4.69 (from the 3C 5.78 / 3.7 ratio). **The 2.6% disagreement is not resolved**; a full-frame S41 vertical end render was not made.
- **S52:** V2 road dashes (period 480, dash 300) kept. The 3D forward-motion measurement was not re-run in 3E. The 20 m/s speed is still the 3B assumption.
- **S55:** one final board, rolling vs tracking, not locked. Rolling pins the rear contact; tracking leaves the 9:16 window (3C/3D tests).

## 6. Integration previews (ARTWORK, TESTED where stated)

`generated/stage3e/integration/`: BG4 S39 apartment and BG5 S43 drive with approved REV2 characters at each environment's scale, 16:9 and 9:16, native vs ink-matched, plus a transitions board (S38 to S39, S42, S44 to S45).
- Adult 1.75 m = 578 / 438 / 420 / 158 px at BG2 / BG3 / BG4 / BG5.
- **Line-weight finding:** the first `inkmatch` (absolute px) turns every stroke into the 5 px class at 90 px/m, which drowns the figures. A relative version (`inkmatch_rel`) gives 5/3/2 classes at every scale. Rig strokes do not scale with px/m, so the rule needs one of the two to be fixed per scale. APPROVAL REQUIRED.
- **S39 staging unfinished:** both figures sit on the sofa at the right scale but the arms are crossed awkwardly.
- **Plant continuity:** the S38 box plant is 0.48 m wide, the BG4 plant 0.54 m (12%).

## 7. Open decisions from Stage 3D that are still open

S44 to S45 option; S45 timing; constant-ink camera as a house rule; toddler stand-in; window-frame 7 px vs 5; S41/S42 option A vs B; S52 look; S55 rolling vs tracking; the other items in `STAGE3D_REPORT.md` section 5 (1 to 12).

## 8. Production-readiness assessment

**Not ready to start full-film animation.** Ready for a director review pass, and for a limited pilot of BG3 (S29 to S38) once you approve it.

Blockers:
1. Nothing in Stage 3E is approved. BG3 art, BG2 revisions, the S18 face states and the camera options all need your decision.
2. No approved toddler and baby designs (and no baby scream pose): BG4 S45 cannot be finished.
3. The S18 hero-fling thought-burst drawing does not exist.
4. Line-weight rule and the constant-ink camera are not adopted house rules; characters and environments disagree in stroke weight until one is chosen.
5. Hand contact at the S21 retract and S25 stoop transition frames is still off target by up to 79 and 127 px.
6. S34 red mark conflicts with the red-only-motorcycle rule; S52 speed is an assumption; S55, S44 to S45 and S45 timing are undecided; the S41 vertical match is unresolved by 2.6%.
7. No test on a real phone, no audio, no animatic.

Not checked: the S18 states in sequence, the S30 and S38 clips beyond sampled frames, the BG2 revision as a continuous clip (stills and numbers only), BG4 apartment and BG5 shots in motion.

## 9. Correction noted during verification

BG3 environment layers are **not** mostly 5/3/2 ink: 853 of 989 strokes are 2.1 px or less (most likely the REV2 far-row extras and fine detail; the source was not isolated). A line-weight pass on the BG3 layers themselves is not done. APPROVAL REQUIRED on whether the far row should be ink-matched.
