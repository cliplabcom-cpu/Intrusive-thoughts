# Stage 3E QC report

Evidence is in `05_Visual_Assets/tests/stage3e/`. A "pass" below means a measured number met the stated threshold. It is not visual approval.

| # | Test | Result | Evidence | Label |
|---|---|---|---|---|
| 1 | BG3 layer coverage, 50 camera positions, 16:9 and 9:16 | 0 uncovered px | `bg3_tests.json` coverage | TESTED |
| 2 | BG3 parallax per layer (phase correlation, 100 px camera move) | wall 29.96 of 30, far row 59.99 to 60.04 of 60, floor/cubicles 100.0 of 100, foreground 139.69 of 140 (response 0.27, low contrast layer) | `bg3_tests.json` parallax | TESTED |
| 3 | Foreground plant over characters, S30 (60 frames) and S38 (31 frames), both formats | 0 px overlap in all | `bg3_tests.json` fg_occlusion | TESTED |
| 4 | Hero inside the 9:16 window | 182 of 182 frames; items touching an edge in 10 S30 frames are the chair left behind | `bg3_tests.json` hero_only_containment | TESTED |
| 5 | Scale: hero bbox 449 px (1.80 m with the tuft) vs door 507 px (2.03 m) | ratio 0.886 | `bg3_tests.json` scale | TESTED |
| 6 | Walk speed S30 / S38 | mean 2.04 / 1.54 m/s; eased peak 3.07 / 2.31 m/s | `bg3_tests.json` walk_speed | TESTED, peak too fast, APPROVAL REQUIRED |
| 7 | BG3 stroke classes | env layers carry mostly thin strokes: 853 of 989 are 2.1 px or less, only 24 at 5 px and 87 at 3 px; where they come from (the REV2 far-row extras are likely) was not checked. Character native 0.8 to 2.2; ink-matched 2/3/5 | `bg3_tests.json` stroke_classes | TESTED (count only) |
| 8 | BG2 S25 bully head inside 700..1215 (9:16 wide), 16.7 to 18.4 s | 3D: 12 frames outside; 3E: 0 | `bg2_s25_containment_3d_vs_3e.json` | TESTED |
| 9 | BG2 S17 cry-mime fists to the eye point | near 3.9 px, far 24 px (threshold 35); 3D far fist 157 px | `bg2_s17_cry_mime.json` | TESTED, proxy point |
| 10 | BG2 contact tests, unmodified 3D script on both tracks | hard failures none; transition frames over 10 px: 11 (3D), 9 (3E); worst remaining 127 px at 17.375 s (S25 stoop) and 79 px at 12.75 s (S21); contact frames max 9.89 px | `bg2_contact_3d.txt`, `bg2_contact_3e.txt` | TESTED |
| 11 | BG2 line weight | native 1.2 to 6.6 px (17 distinct widths); ink-matched 2/3/5 | `bg2_lineweight_classes.json` | TESTED (count) |
| 12 | BG5 S42 vertical reveal options | facade visible 53 / 76 / 53 (82 over the pan) / 100% | `bg5_3e.json` | TESTED geometry |
| 13 | BG5 S41/S42 vertical plant size match | ratio 1.523, S41 end z 4.57 vs 3D 4.69 | `bg5_3e.json` | TESTED geometry, unresolved |
| 14 | Plant continuity S38 to S41 | 0.48 m vs 0.54 m wide (12%) | `plant_continuity_S38_S41.json` | TESTED |
| 15 | Integration scale table and line weights, BG4 and BG5 | adult px: 578 / 438 / 420 / 158; relative ink match gives 5/3/2 classes at every scale; absolute `inkmatch` gives all-5 px at 90 px/m | `integration_scale_and_weights.json` | TESTED |

## Weaknesses in the tests themselves

- The 3D script's "both heads inside 9:16 window" test always prints PASS (it only lists violations). Read the violation count (3E: 0).
- Test 9 uses the head anchor plus an offset, not the drawn eye position.
- Test 2's foreground-plant response is low because the plant is a small, flat shape; the measured shift is still within 0.31 px.

## Not tested

Phone-size playback; audio; the S18 states in sequence; the BG2 revision as a continuous clip; BG4 and BG5 in motion with characters; the S52 speed; any approval.
