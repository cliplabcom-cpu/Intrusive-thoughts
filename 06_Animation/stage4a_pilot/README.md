# Stage 3F fixes and Stage 4A animation pilot (awaiting review)

Full-film animation has NOT started. Nothing here is approved.

## Files
- PILOT_BG2_S17-S25_{16x9,9x16}_v01.mp4: 16.4 s, 24 fps
- PILOT_BG3_S29-S38_{16x9,9x16}_v01.mp4: S32 and S33 are a slate (flat panels, not office shots)
- BG2_tests.json, BG3_tests.json, DIRECTOR_DECISION_SHEET.md
- Source (editable): 05_Visual_Assets/tools3f/ (run with `python3 -I`); approved REV2 rig patched at runtime only
- BG4: 05_Visual_Assets/generated/stage4a/BG4/, 04_Environments_and_Props/art_stage4a/
- BG5: 05_Visual_Assets/generated/stage4a/BG5/

## Issues fixed
| Scene | Fix | Status |
|---|---|---|
| S21 retract, S25 stoop and cap contact | re-keyed; hand-target misses over 10 px: 9 frames to 0 | TESTED |
| S17 cry-mime | fists aimed at drawn eyes, 2.8 px (profile, one eye drawn) | TESTED |
| S18 | hero-fling thought-burst drawn; 9:16 rectangle seam removed | PROPOSED art |
| S25 | 9:16 containment kept (0 heads outside, wide shots) | TESTED |
| S31 | placeholder replaced with over-shoulder two-shot | PROPOSED staging |
| S36, S37 | new stand-on-desk and point-to-door staging | PROPOSED staging |
| S30, S38 walk | peak 3.07 to 1.80 m/s, 2.31 to 1.54 m/s | TESTED |
| BG4 | toddler, baby, scream pose, child8 stand-in replaced in family photo | PROPOSED |
| S41/S42 | 9:16 plant width 1059 = 1059 px, height 1096 vs 1123 px | TESTED |
| S52 | 150 px/frame on all 7 frame pairs | TESTED |
| S55 | rolling demo, both formats | PROPOSED |

## Issues remaining
- Line weight not settled: characters are thinner than environments.
- BG2 S20 teen is still a flat foreground silhouette; S25 deep squat looks odd.
- S36 boss tie flutter not drawn.
- No audio (burned-in captions are a preview aid), no real-phone check.
- S55 demo has no rider art.

## Readiness
Ready for director review of both pilot sequences. Not ready for full-film animation: needs your decisions, line-weight rule and audio/animatic.

## Test results
- Contact and framing: BG2_tests.json, BG3_tests.json (misses 0, lead outside 9:16 0, foot slide 0.0 by construction).
- Footage checked as 2 fps contact sheets of both pilots in both formats. Not watched at full frame rate.
