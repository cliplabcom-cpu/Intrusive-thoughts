# INTRUSIVE THOUGHTS: Visual Asset Production Plan (Stage 3A)

**Status:** DRAFT FOR CREATIVE REVIEW. **Nothing in this plan has been produced.** No final environment, prop or effect image exists; the six concept boards are layout drawings, not production art.

## 1. What is in this folder

| File | What it is |
|---|---|
| `ASSET_PLAN.md` (this file) | How assets are organised, named, layered and produced |
| `generated/ASSET_REGISTER.md`, `generated/asset_register.csv` | **All 100 assets**, six categories, each with a unique ID, priority, effort and the shots that need it |
| `generated/SHOT_COVERAGE_MATRIX.md` | All 60 shots: window, mode, background, crop, 9:16 flag, asset list |
| `generated/PROP_TABLE.md` | Prop subset (also in `04_Environments_and_Props/PROP_INVENTORY.md`) |
| `generated/checks.txt` | Output of the last QC run |
| `PRODUCTION_SCHEDULE.md` | Gates, order of work, effort |
| `OPEN_DECISIONS.md` | What needs you, including the fight-injury decision and the 2:10.3 runtime |
| `STAGE3A_QC_REPORT.md` | The Part 5 checks, with what was and was not verified |
| `tools/` | The scripts that produce the generated files and the boards |

The register and matrix are **generated from one data file** (`tools/catalog.py` for assets, `tools/shots.py` for the shot map). To change an asset or a shot's needs, change the data and re-run `python3 -I build.py`; the tables and the checks update together.

## 2. The six asset categories

| Category | ID prefix | Count | What it is |
|---|---|---|---|
| Environment illustrations | `ENV-` | 13 | Master plates, dressings, overlays |
| Props | `PRP-` | 30 | Objects reused across shots, with states |
| Scene-specific illustrations | `SCN-` | 8 | Art that exists once: comic page, photographs, magazine cover |
| Thought-burst illustrations | `THT-` | 10 | The bubble frame (THT-00) and nine cyan halftone drawings |
| Comic effects and overlays | `FXO-` | 17 | Impact, speed lines, stars, sweat, calendar, split screen, iris |
| Reusable graphic elements | `GFX-` | 22 | Captions, chips, lettering, stamp, colour fields, palette sets, halftone tiles, style card |

## 3. Reuse map (how duplicate assets are avoided)

| One asset | Serves |
|---|---|
| ENV-02 corridor plate | 10 shots (S15-S25), four crops, no second background |
| ENV-01 classroom plate | 10 shots across two ages |
| ENV-04 skeleton | 12 shots across three dressings (family, apartment, wealthy) |
| ENV-04W strip | 6 shots, one continuous track |
| PRP-13 plant (3 sizes) | 13 shots across the whole life |
| PRP-27 motorcycle (2 finishes) | 11 shots; also the source for THT-09 and the S47 photo |
| SCN-01 panel 2 | the comic page, the sepia photo SCN-PH4, and the source for THT-08 |
| SCN-PH1 café photo | the photograph, the magazine cover SCN-MAG, and the linework for THT-07 |
| GFX-LT03 WHAP! | S11 and S34, the same file |
| THT-00 bubble | 9 bursts |
| S04 grin art (character, not an environment asset) | S60 |
| S08 scream pose (character) | the baby in SCN-PH3 |

The register reports every asset's shot count; props used in a single shot are listed in `PROP_INVENTORY.md` with the reason they exist.

## 4. Technical specification (all assets)

| Item | Specification |
|---|---|
| Master size | 3840 x 2160 (16:9). Long plates are 3840 px per bay wide, same height (wealthy strip 1.39x taller). Aspect ratio of the final film is **not decided** (`OPEN_DECISIONS.md`). |
| Format | Layered PNG-32 (one PNG per layer, transparent) plus a small JSON manifest listing layer order, parallax speed and palette set. Layered PSD/ORA is acceptable if the pipeline prefers it. |
| Line | One ink colour `#1B1B1F`. Contour 10 px, interior 6 px, detail 4 px at 3840 wide. No variable-width brush noise. |
| Colour | Flat fills, one shadow tone 18-22% darker, hard edge. **No gradients, blur, glow or texture.** |
| Cyan | Allowed **only** inside `THT-xx`. Checked by script (`tools/check_cyan.py`). |
| Halftone | Cyan tile only inside THT; neutral tile for colour fields and the S08 shockwave. |
| Layers | L0 sky/far, L1 back wall, L2 mid background, L3 stage plane, L4 foreground, OV overlays, LT lighting (`ENVIRONMENT_BIBLE.md` section 4). Characters sit between L3 and L4. |
| Safe areas | Captions in the sky or a clear wall area; key subjects away from the extreme 6% edge so a punch-in never crops them. |
| Phone size | Rules in `ENVIRONMENT_BIBLE.md` section 6. Every pilot plate is reviewed at phone width before the next plate is made. |

### Naming
`<ID>__<layer>__<variant>.png`, for example `ENV-02__L1_lockers__clean.png`, `ENV-02D__OV_dent__fist.png`, `PRP-13__plant__small.png`, `THT-04__burst__hero.png`. IDs are never reused. Character files keep their existing REV2 names.

### Folder layout (proposed; nothing created beyond the generated files)
```
05_Visual_Assets/
  environments/  ENV-xx/  layers/  variants/  crops/
  props/         PRP-xx/
  scene/         SCN-xx/
  thought_bursts/ THT-xx/
  effects/       FXO-xx/
  graphics/      GFX-xx/
  _qc/           contact sheets and check logs
```

## 5. Production workflow (a proposal; none of it has been tried)

Designed for an AI-assisted pipeline without 3D or expensive methods:

1. **Block-in (done for the environments):** the concept boards are the structural reference for each plate, with layer order and crop windows.
2. **Pilot plates (gate G1):** one plate each from BG2, BG4 (B1 and B2 bays) and BG5, at final line quality, using the REV2 sheets as style reference. The pilot is where I find out whether AI generation can hold *bold, consistent outlines* and flat cel shading on a plate. If it cannot, the fallback is to generate colour blocks with AI and trace the line art as vectors, so outlines come out uniform.
3. **Layer separation:** each pilot is cut into the standard layers using the board's layer map. If an AI-generated plate cannot be separated cleanly, the plate is rebuilt in layers, not forced.
4. **Style lock:** the approved pilots become the reference set for all remaining plates and props.
5. **Mass generation (gate G2):** by priority, with a contact-sheet review per category.
6. **Checks (every batch):** cyan check, gradient check, outline-weight check, phone-width review, continuity review against the matrix.

Risks I expect, not yet seen: line-weight drift between plates, small objects (trophies, photographs) losing readability, window glass and halftone creeping into cyan, and generated plates that cannot be separated into layers.

## 6. Priorities
Priority 1 (29 assets) is the critical path: the environment masters and their anchors (ENV-01, 02, 02D, 03, 04, 04A, 04W, 05H, 05R), the cake, student desk, backpack, cap, ice pack, plant, report, jar, sofa, motorcycle, helmet and trophies, the café and family photographs, the thought-burst frame, impact bursts, caption box, and the palette, halftone and ink cards. Priority 2 (55) is normal work; priority 3 (16) is only if time allows (stapler, laptop, blanket, delivery cap, chalk, newspaper, confetti and similar). Full list and the ordering are in `PRODUCTION_SCHEDULE.md`.
