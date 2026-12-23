# Stage 3E layer manifest: ENV-03 office (BG3)

Status: **ARTWORK, approval required.** Layout unchanged from Stage 3B (plate 3840 px, 250 px/m, cubicles x120-570 and x1500-1950, door x3300). Authored in 1080p units, exported at 2x. Source: `05_Visual_Assets/tools3e/bg3_art.py`.

| Layer / prop | Plate | Speed (x, y) | Role | Note |
|---|---|---|---|---|
| `ENV-03_L0_wall_windows` | 3840 x 1080 | (0.3, 1.0) | BG | wall, window bands, ceiling lights, baseboard, two clocks. Spans the whole plate because c0 = the shot's start camera (a shot starting at x=2850 still needs wall to 3840) |
| `ENV-03_L1_floor` | 3840 x 1080 | (1.0, 1.0) | BG | grey-green carpet, tile seams, scuffs |
| `ENV-03_L2a_far_back_chairs_monitors` | 3840 x 1080 | (0.6, 1.0) | MG | far-row chairs + monitor backs, always present (the 'empty office' state is this layer alone) |
| `ENV-03_L2b_far_people_down` | 3840 x 1080 | (0.6, 1.0) | MG | state 'down': 8 REV2 extras (BG-O1..O5, repeated, never named) behind the partition. S34-S36 heads down at their monitors |
| `ENV-03_L2b_far_people_frozen` | 3840 x 1080 | (0.6, 1.0) | MG | state 'frozen': 9 REV2 extras (BG-O1..O5, repeated, never named) behind the partition. S37 frozen, facing the camera, wide eyes |
| `ENV-03_L2b_far_people_watch` | 3840 x 1080 | (0.6, 1.0) | MG | state 'watch': 9 REV2 extras (BG-O1..O5, repeated, never named) behind the partition. S38 watching, smiling |
| `ENV-03_L2c_far_partition_front` | 3840 x 1080 | (0.6, 1.0) | MG | low partitions that hide the people's legs; drawn IN FRONT of the people layers |
| `ENV-03_L3_cubicles_door` | 3840 x 1080 | (1.0, 1.0) | MG | his cubicle x120, her cubicle x1500, door x3300 (3B layout). Desk top y595, panel 375, monitor 92, door 507. Props, plants and the chair are NOT baked in |
| `ENV-03_FG_plant_s30_s38_only` | 3840 x 1080 | (1.4, 1.0) | FG | ONLY for S30 and S38. Placed at x2320: with the S30 16:9 camera it slides in from the right edge and stops outside the 9:16 window around the walker; with the native 9:16 camera it never enters; in the S38 16:9 frame it sits left of the walk path (screen x about 430). REMOVE for S29/S31/S34-S37 (it would sit in the S31 window). The plant that stood in front of his desk in the 3B master is gone |
| `PRP-13a_tiny_plant_and_cup` | 140 x 124 | (1.0, 1.0) | PROP | S29-S33: tiny potted plant (3 leaf pairs) + paper cup. Base line y118 in the asset |
| `PRP-13b_small_plant` | 160 x 200 | (1.0, 1.0) | PROP | S34-S38 (desk, then box) and S39/S41: the SAME plant, grown. Base y196 |
| `PRP-29_framed_photo_frame_only` | 104 x 126 | (1.0, 1.0) | PROP | frame + mat; the portrait is composited from the REV2 WIFE bust (see bg3_props_photo.py) so she stays the approved design. Authored at 2x desk size |
| `PRP-14_report_CU` | 600 x 800 | (1.0, 1.0) | PROP | S34 report, vector, authored large for the snap-zoom (0.0875 on the desk = 52x70 px). Red circle on the error line, heavy 22-unit signature (the heaviest stroke), SIGNED tag. Red conflicts with the red-only-motorcycle rule: storyboard S34 calls for a red-circled error; APPROVAL REQUIRED |
| `PRP-18_chair_upright_profile` | 160 x 270 | (1.0, 1.0) | PROP | swivel chair, profile facing right, seat 112 px = 0.45 m. S29-S36; crashes back in S36 (rotate about the rear wheel) |
| `PRP-15_boss_mug` | 56 x 50 | (1.0, 1.0) | PROP | boss mug: cream with a red band, 35 px at plate scale. S34, S36 |
| `PRP-16_stapler_cutin_4x` | 160 x 66 | (1.0, 1.0) | PROP | stapler 0.15 m = 38 px at plate scale; this asset is the 4x CUT-IN version (S37 needs a cut-in in both formats). Scale 0.25 for the wide |
| `PRP-17_box_back_interior_flaps` | 142 x 34 | (1.0, 1.0) | PROP | S38 cardboard box: back flaps + interior line. The plant and photo sit between this and the _front layer |
| `PRP-17_box_front` | 142 x 96 | (1.0, 1.0) | PROP | S38 box front face with a tape strip; 130x92 px at plate scale (0.52 x 0.37 m: a little larger than the 0.40 m 3A note so the plant and photo fit; flagged) |

Measured parallax per layer: `05_Visual_Assets/tests/stage3e/bg3_tests.json` (`parallax`).

Exploded sheet: `05_Visual_Assets/generated/stage3e/BG3/BG3_layers_exploded_sheet.png`.