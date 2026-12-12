# Parallax and layer-separation pilot report (Stage 3B)

Status: **pilots run, results recorded.** Mass environment generation is still **blocked** until the FAIL items below are accepted or fixed (see "Gate").

## What was tested, and what that does and does not prove

- Each pilot is a real layered composite rendered frame by frame at 24 fps (`05_Visual_Assets/tools3b/`), with the unaltered REV2 adult cut-out where a character is needed. Every run has an mp4, a six-frame contact sheet and numbers in `05_Visual_Assets/tests/parallax/results.json`.
- The art is **proxy art** (flat blocks in the 3A style). The tests prove layer structure, coverage, motion and scale. They do **not** prove final art quality, phone readability or any AI-generation workflow.
- The renderer was checked against the analytic position maths with a marker test (`render_vs_analytic.json`): worst error 0.28 px over five zoom/gain/rotation cases. That check found one bug in my own analytic helper (rotation sign); it only affects rotation, and no sliding test used rotation.
- The video overlays show a 9:16 window as dashed lines on the 16:9 frame.

## Checks (all automatic, per pilot)

| Check | How |
|---|---|
| Gap / exposed empty area | Composite only the layers marked "cover" on every frame; any pixel with alpha < 250 is a gap. |
| Layer run-out | Does each layer's drawn width cover the window it is asked to show on every frame? |
| Sliding / floating | For every object that "rests on" a surface, the screen offset between object and surface must stay constant. Any drift is sliding. |
| Speed | Per-layer px per frame at 24 fps. |
| Walk speed | Implied character speed in m/s (walk about 1.4, hurried stride 3.3 limit is my criterion, not a project value). |

## Results

| # | Shot | Variant | Gaps | Sliding | Other | Result |
|---|---|---|---|---|---|---|
| T1 | S30 office track (0.7 s still + 1.8 s track) | A: 3A layout (her desk 3200 px away) | 0 | 0 | Character must cover 10.5 m in 1.8 s = **5.8 m/s** (sprint). Camera travel 2240 px. | **FAIL** (not walkable) |
| T1 | S30 | B: her desk 1500 px away, layers sized by the width rule | 0 | 0 | 3.7 m in 1.8 s = **2.0 m/s**. Camera travel 540 px. Max px/frame: wall 9.6, far row 19.2, mid/floor/props 31.9, foreground plant 44.7. | **PASS** |
| T2 | S38 exit (1.3 s) | A: whole walk to the 3A door | n/a | n/a | 16.3 m in 1.3 s = **12.6 m/s**. Analytic only (not renderable as a walk). | **FAIL** |
| T2 | S38 | B: last 2.0 m to the door | 0 | 0 | 1.5 m/s | **PASS** |
| T3 | S44 hall track | A: hook on the foreground layer (3A) | 0 | **hook slides 172 px against the wall** | | **FAIL** |
| T3 | S44 | B: hook mounted on the wall layer | 0 | 0.0 | | **PASS** |
| T4 | S45 photo wall (tilt-up + two 0.3 s moves) | A: room-scale strip (3A) | 0 | 0 | One photo is **5.6 m wide** at room scale (a photo is about 1 m). | **FAIL** (scale) |
| T4 | S45 | B: macro plate, ppm 1400 (proposed ENV-04M) | 0 | 0 | Photo 0.96 m. The 0.3 s move is **397 px/frame at 24 fps** (794 px per step at 12 fps): needs motion smear. | **PASS** structure / **RISK** motion |
| T5 | S42 pull-back (zoom 3.7 to 1 plus crane) | A: foreground plant with extra zoom gain 1.6 (3A) | 0 | **plant slides 842 px off its pot position on the drive** | | **FAIL** |
| T5 | S42 | B: plant shares the drive's gain | 0 | 0.0 | Needs 3.7x upscale at 1080p, 1.85x at 4K for the first frame. | **PASS** |
| T6 | S52 road track at 20 m/s | A: kerb posts at 1.4 on the 1.0 road (3A) | 0 | **posts slide 1440 px** | | **FAIL** |
| T6 | S52 | B: near-kerb strip carries the posts at 1.4 | 0 | 0.0 | Road 150 px/frame, verge 105, hills 15, kerb 210. | **PASS** |
| T7 | S55 camera roll 0 to 90 degrees | as drawn (sky/ground plates frame-sized) | **gaps at every angle above 0** (230k px at 15 degrees, 907k px at 90) | | | **FAIL** |
| T7 | S55 | roll-safe plates (sky +800 px wide and +1200 px up, ground +1200 px down) | **0 at 0, 15, 30, 45, 60, 75, 90** | | | **PASS** |

Per-layer speeds are recorded in `results.json` (`px_per_frame_24fps`).

### One thing the S30 contact sheet shows that the numbers do not

The foreground plant (speed 1.4) stands in front of **his cubicle in the first frames of S30**, covering the protagonist. The test is geometrically correct, the layout is not: foreground plants must be placed outside the character lane. Recorded as a layout rule below.

## Findings that change the specs

1. **Layer width rule.** A layer of speed s needs width >= frame + s x camera travel + 2 x 40 px. The 3A rule "every layer is the full plate width" passes coverage but wastes width, and at speed 1.4 would need about 5136 px, more than the 4800 plate.
2. **Contact rule.** Anything that stands on or hangs on a surface moves at that surface's speed and zoom gain. No object gets its own faster layer unless it is a separate nearer surface that carries its own contact objects (kerb strip, not just posts).
3. **Placement rule.** Foreground layers must stay out of the character lane and out of any shot's key staging box.
4. **Roll rule.** Any shot with camera roll needs plates covering a disc of radius half the frame diagonal (about 1101 px at 1080p) around the roll centre, not a rectangle.
5. **Walk rule.** Walk shots are specified in metres and seconds before the plate is drawn: layout distance <= 3.3 m/s x shot time (prefer <= 2.5).
6. **S45.** The macro plate and the 3A wide strip cannot be the same asset. This is a proposed new asset (ENV-04M), awaiting your approval.

## Not tested

- Perspective consistency and distorted furniture: all plates are flat side-on orthographic. No perspective plates exist to test.
- Tile/loop seams: the road and floors were tested as long strips, not as tiling textures. S52 needs about 3600 px of road for 1 s at 20 m/s.
- S15 to S16 whip-pan (analytically fine: both windows lie inside one 1920-wide plate range, but the bench is about 60 px from the plate edge) and the 6% punch-in overscan: **not rendered**.
- Final art, line weight under motion, halftone shimmer during parallax.
- Any human review of the videos: a person has not yet watched them.

## Gate (what must be true before mass environment generation)

| Gate item | State |
|---|---|
| Layer-structure pilots pass for B variants | PASS (proxy art) |
| 3A layouts for S30, S38, S44, S45, S42, S52 | **FAIL** as drawn; B variants proposed |
| User approves the B variants and ENV-04M | **PENDING** |
| Human review of the pilot videos | **PENDING** |
