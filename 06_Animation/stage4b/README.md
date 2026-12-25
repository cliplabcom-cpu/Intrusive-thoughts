# Stage 4B: revised animation previews (v02), 2026-12-25
Silent previews, 24 fps, 16:9 and 9:16, each with a `_contact.png` (2 fps). v01 pilot files and approved art are unchanged.
**Nothing here is approved.** Source: `05_Visual_Assets/tools4b/` (run `python3 -I <file>.py`).

| Clip | Length | What changed |
|---|---|---|
| BG2_S17-S25 | 16.4 s | three-quarter fight angle; final hit is now a punch with wind-up, contact, recoil, follow-through; S18 burst smaller in 16:9; S20 full-colour over-shoulder; S25 kneel |
| CHILDHOOD_S01-S09 | 16.0 s | new full animation (REV2 child and teacher) |
| HOUSE_AND_RIDE_S42-S60 | 24.4 s | S42-S43 and S51-S60, new full animation with the existing bike, house and road art. S44-S50 are not in this clip |
| BG3_S29-S38 | 25.8 s | new S31 two-shot, S36/S37 staging, boss tie with flutter, line-weight rule; S32 and S33 drawn instead of the slate |

## Choices for the director (none is treated as approved)
| # | Question | What v02 does |
|---|---|---|
| A | S24 final hit: storyboard has a finger flick ("TINK!"), your revision note describes a fist | punch ("WHAM!"); v01 keeps the flick |
| B | Line-weight rule: contour = 0.07 x head height, clamped 2.5-5 px | applied to characters in all four v02 clips; backgrounds unchanged |
| C | BG1 classroom: no finished art existed | built from the concept board |
| D | S33 comic panels: no panel art existed | four new panels from the storyboard text; hoodie is a simplified collar shape |
| E | S31 staging | side two-shot, both faces visible |
| F | Family photo, toddler and baby designs | not touched; still open in `../stage4a_pilot/DIRECTOR_DECISION_SHEET.md` |
| G | S43 bike moved right on the drive so the walk to the door is a walk | applied |

## Tested
- Every frame of all 8 videos decoded and compared (`QC_fullrate_v02.json`). Two flagged frames (moto 9:16 7.0 s, BG3 9:16 16.875 s) fall on intentional engine-jolt and desk-slam shakes. Black frames: only the S60 ending.
- BG2 punch: fist lands 3.7 px from the eye target; no heads outside the 9:16 frame.
- Contact sheets and stills checked by eye.

## Not done / limitations
- No audio. Not watched on a real phone. Not reviewed in real-time playback by a person.
- BG2: a few bully hand targets miss by up to 37 px (frames around 12.1-12.7 s and 17.5-17.9 s).
- S03 face-plant: the head reaches the cake edge more than it goes into it.
- S33 panels and S52-S57 use simple poses; S56 flip reads small in the locked wide shot.
- Foot sliding was not measured on the new S43 and S09 walks (eye check only).
- S44-S50 (BG4) and the rest of the film are not animated.
