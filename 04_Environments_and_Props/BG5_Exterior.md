# BG5 Exterior: house front, driveway, road and verge (ENV-05H / ENV-05R / ENV-05V)

**Shots (9):** S42, S43, S51, S52, S54, S55, S56, S57, S58. Also feeds the window view in S46 and S48 (BG4). Board: `concepts/BG5_Exterior_driveway_road.png`. **Draft, not approved.**

## 1. Main concept
Two places that share one sky. **The house:** a premium modern home of glass, stone and timber with lit windows, trimmed hedges, a paved drive with a stone border and a lamp post. It must read as *very* expensive in about one second. **The road:** a quiet country road with a verge, hills and low sun. The house is calm and ordered; the road is freedom, and then the crash site. The house is kept desaturated so the red motorcycle is the first read.

## 2. Wide establishing view
- **House (crop C2, S42):** a 1.4 s eased pull-back with a crane-up from the plant and door to a locked wide. **The house spans at least two thirds of the frame width** (the board plate is about 71%).
- **Road (crop R):** side-on, locked or tracking, with a sunset sky, far hills, a verge, the road and kerb posts. S56 is a locked wide of an *empty* road with a distant bird.

## 3. Camera angles and reusable crops
| Crop | Framing | Shots |
|---|---|---|
| C1 | Tight on the huge plant beside the front door (match-cut start) | S42 (0.0-0.4 s) |
| C2 | Pull-back wide with a crane-up, then locked wide on the bike | S42 |
| C3 | Locked wide on the driveway, house behind | S43 |
| C4 | Low medium at the bike | S51 |
| R | Road, side tracking / low-angle wide / locked wide | S52, S54, S55, S56 |
| V | Grass verge, medium-wide then ECU of the face | S57, S58 (ENV-05V is a crop of the near-verge layer with a leaf and grass detail layer) |
| Window view | Driveway layers seen from inside | S46, S48 |

## 4. Foreground / middle / background separation
**House plate (ENV-05H):** L0 sky · L1 far trees · L2 house (glass, stone, timber, lit windows) · L3 hedges + lamp post · L4 paved drive · L5 motorcycle (separate layer, repositionable) · L6 foreground huge plant in a stone pot.
**Road set (ENV-05R):** sky · sun · far hills (0.1x) · verge (0.7x) · road (1.0x) · kerb posts (1.4x) · one bird layer (S56).

The plant in L6 is the **match-cut anchor**: in S42 it sits in the *same frame position* as the small plant at the end of S41. The pull-back is the camera moving away from it.

## 5. Lighting and colour variations
| Set | Shots | Notes |
|---|---|---|
| P-DAY | S42, S43, S51 | Bright, warm lit windows. The house stays muted |
| P-LOWSUN | S52 | Sky swap, long flat shadow shapes under the posts |
| P-SUNSET | S54, S55, S56, S57, S58 | Warmer sky, sun low behind the rider in S54 (hills as a silhouette band) |

Variants are palette swaps with two switched layers, not repaints.

## 6. Removable, scene-specific elements
- **Motorcycle** (PRP-27): own layer. In S42 it glints (FXO-09 glint star at 2.0 s); in S43 two children stand beside it; in S51 the grandfather mounts it; later it leaves frame in S56 and lies upside down in S57.
- **Helmet** (PRP-28): on the seat (S43, lifted by the son), then on his head from S51.
- **Caption box** (GFX-CAP AGE 72): S42, placed in the sky clear of the house and the bike.
- **The two children** are character art; the plate leaves a clear flat strip beside the bike for them.
- **Bird, leaf:** small FXO layers in S56, S58.

## 7. Continuity requirements
1. **Plant match-cut:** same frame position in S41 (small) and S42 (huge).
2. **One bike model:** same shape and colour as S33 and the S47 photograph. S33's finish is old and scuffed; the house bike is clean and gleaming.
3. **The bike is parked in the same spot on the drive in S42, S43 and the window views**; in the window views it appears smaller and from inside, so the driveway layers are re-framed (L3-L5 scaled, façade not used) rather than repainted.
4. **Door:** the exterior front door is at the right of the house; the children walk to it at the right edge of frame in S43 and the door opens; the next shot is the hall from inside (BG4 bay A).
5. **Time of day moves forward:** day at the house, low sun at S52, sunset from S54; do not go back.
6. The crash is **off-screen** in S56 (empty road, then a delayed sound); the verge in S57 shows only the aftermath.

## 8. Reusable components
House front (glass volume, stone base, timber cladding, flat roof), front door, stone pot with plant, hedge tile, lamp post, paved drive tile with stone border, road tile (line, kerb posts), hills band, verge tile, sky swaps, bird, leaf.

## Risks
- S42 asks for three reads in 2.6 s (caption, a very expensive house, a red bike). The house must be bold and simple; resist detail.
- The road needs a tiling parallax set; the verge crop must not look like a different place from the road in S56.
- Vertical (9:16) delivery would put the house at about a third of the frame width. S42, S43, S54 and S56 would need their own vertical compositions (`OPEN_DECISIONS.md`, item 3).

## Stage 3B amendments
- Scale: house wide ppm 90 (people about 150 px: C3/C4 crops need 4K detail), road ppm 180. Entrance door 2.4 m, motorcycle 2.1 m (3A about 3.4 m for both).
- S42: the foreground plant shares the drive's zoom gain (3A gain 1.6 slid 842 px). First frame is a 3.7x crop: detail layers drawn at 4K or more. In 9:16, a vertical crane-up reveal replaces the lateral pull-back (the house is about 18 m wide; a 9:16 window shows 6.7 m).
- S52: kerb posts ride a near-kerb strip at 1.4 (3A: posts on the 1.0 road slid 1440 px). About 3600 px of road for 1 s at 20 m/s; tiling not tested.
- S55: roll-safe plates (sky +800 px wide / +1200 px up, ground +1200 px down) measured 0 gaps from 0 to 90 degrees. Open question: rotating camera or tracking only (decision 13d).
- Layout masters: `masters_v2/BG5_house_*`, `BG5_road_*`; pilots T5, T6, T7.


## Stage 3C amendment
Actual artwork, tests and corrections for this environment are in `STAGE3C_QC_REPORT.md`, `STAGE3C_LAYOUT_AND_CROP_AMENDMENTS.md` and `STAGE3C_LAYER_MANIFEST.md` (status: delivered for review, not approved). Nothing above was removed or changed.
