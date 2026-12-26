# Stage 4B Revision 2: Director's report

**Status: awaiting your approval. Nothing here is marked approved.** v02 is untouched in `06_Animation/stage4b/`.

## Previews (16:9 · 9:16 · contact sheet)

| Sequence | 16:9 | 9:16 | Contact sheets |
|---|---|---|---|
| Fight S17–S25 (16.4 s) | [video](BG2_S17-S25_16x9_v03.mp4) | [video](BG2_S17-S25_9x16_v03.mp4) | [16:9](BG2_S17-S25_16x9_v03_contact.png) · [9:16](BG2_S17-S25_9x16_v03_contact.png) |
| Childhood S01–S09 (16.0 s) | [video](CHILDHOOD_S01-S09_16x9_v03.mp4) | [video](CHILDHOOD_S01-S09_9x16_v03.mp4) | [16:9](CHILDHOOD_S01-S09_16x9_v03_contact.png) · [9:16](CHILDHOOD_S01-S09_9x16_v03_contact.png) |
| Office S29–S38 (25.8 s) | [video](BG3_S29-S38_16x9_v03.mp4) | [video](BG3_S29-S38_9x16_v03.mp4) | [16:9](BG3_S29-S38_16x9_v03_contact.png) · [9:16](BG3_S29-S38_9x16_v03_contact.png) |
| House and ride S42–S60 (41.1 s) | [video](HOUSE_AND_RIDE_S42-S60_16x9_v03.mp4) | [video](HOUSE_AND_RIDE_S42-S60_9x16_v03.mp4) | [16:9](HOUSE_AND_RIDE_S42-S60_16x9_v03_contact.png) · [9:16](HOUSE_AND_RIDE_S42-S60_9x16_v03_contact.png) |

Close-ups: [fight](closeups/fight_impact.png) · [office faces](closeups/office_faces.png) · [motorcycle](closeups/motorcycle_scale.png) · [tooth](closeups/tooth.png) · [cake](closeups/cake_impact.png) · [walk](closeups/walking.png) · [house transitions](closeups/house_transitions.png)

## Summary

| Item | What changed | Result (from frames, not real-time viewing) |
|---|---|---|
| Fight | Motion no longer stops dead at every key pose; torso and head lag the hit; feet stay planted except on real steps. Choreography and camera unchanged. | Cause of the stiffness fixed; whether it now *feels* fluid needs your eye. |
| Office eyes | Face lines had doubled in v02. Eyes, brows, nose, mouth, ears and face contour now have separate, thinner weights. | Pupils read in close and medium shots. |
| Motorcycle | Design and size relative to rider and house kept (it was already to scale). Ride shots framed closer. | Larger on screen; S42 still ends wide because it is the house reveal. |
| Tooth | Sits in the rig's own gap, wiggles, pops, falls under gravity with rotation; gap stays. | Connected to the mouth. Small on a phone while attached. |
| Cake | Child topples from planted feet into the cake; front rim over the face; squash, flying candles and cream. | Face is inside the cake. |
| Walk | Longer stride, fewer steps, stance foot matched to travel. | No sliding by calculation. It is still a brisk scurry because the distance and shot length are fixed. |
| House S44–S50 | All seven animated on the existing house plates and inserted between S43 and S51. | S42–S60 is complete. |

## Fixed
- Eye and face line weight.
- S03 face-cake contact and cake deformation.
- S59 tooth.
- S44–S50 missing.
- Living-room window: the existing plate painted its dado rail across the glass; removed at composite time (asset file not edited).
- S57 9:16 cropped the upturned bike.
- S33 date panel poses and the hoodie (now built from her own torso and sleeves).

## Partially fixed
- **Fight:** no new clothing animation (drawstrings, folds). In the reaction after the last punch, the smaller boy's flailing hand overlaps the bully's chin.
- **Fight:** some of the bully's hand poses still fall short of their targets by up to 33 px (at 12.7 s and 17.5–17.9 s on the script clock).
- **S45:** the "2-frame figure wiggle" moves the whole picture inside the frame, not the figures alone.
- **S44:** father and daughter walk briskly from the door to the hook to fit 2.8 s.
- **S33:** the panels are better but still simple poses.

## Unresolved / not checked
- I reviewed still frames and contact sheets. I could not watch the videos in real time, so timing and smoothness are unjudged.
- No audio exists, so sync was not tested.
- S36–S37 staging and the boss's tie were reviewed and left as they were.
- S03 ends with the face still in the cake, as the storyboard says (0.6 s hold); the clean-up is the cut to S04, where the teacher already laughs. A visible get-up inside S03 would change the storyboard, so it needs your approval.

## Deliberately preserved
Character designs, motorcycle and helmet designs, crash landing, fight choreography, S31 two-shot, three-quarter fight camera, all v02 files and approved assets.

## Needs your decision
1. Family photo, toddler and baby designs (S45 uses proposed option A).
2. S24: flick or punch.
3. The new per-feature line weights.
4. Classroom background built from concept art; S33 panel art; S31 staging.
5. S43: motorcycle moved along the drive (carried over from v02).
6. Whether S03 should show the child lifting his head.

## Automated QC (`QC_fullrate_v03.json`, every frame of all 8 videos)
These are numeric checks only and say nothing about art quality.

| Test | Result |
|---|---|
| Size, 24 fps, equal frame counts across ratios | Pass |
| Black frames | Only the closing iris/black hold at 40.2 s onward (storyboarded) |
| One-frame flicker | Flags in childhood 9:16 (13.7–13.9 s, scream shake) and house 9:16 (23.6–23.8 s, engine shake); both are intended shakes |
| Large frame-to-frame changes | Listed in the JSON; cuts, camera moves and impacts, not each inspected |
| Audio | None present |

Deformation, contact errors, cropping and foot sliding were judged from frames only, not measured (except fight hand targets above; punch contact error 3.8 px, no heads outside 9:16).

Sources: `05_Visual_Assets/tools4c/`.
