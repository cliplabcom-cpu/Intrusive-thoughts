# BG4 character requirements (Stage 3E)

Status: **APPROVAL REQUIRED.** No toddler or baby design exists. Nothing here is approved; the art in the photo wall is a labelled stand-in.

## 1. What the repo has today

| Item | In the S45 family photo now | Label |
|---|---|---|
| Toddler son | REV2 `child8` (the protagonist at age 8) scaled down: white shirt, orange tie, protagonist face. | **PLACEHOLDER, wrong character** |
| Baby daughter | A cream blob with an open mouth and a tuft (Stage 3D placeholder). | **PLACEHOLDER** |
| S08 scream pose for the baby (`BAB-E01`) | Not made. | **MISSING** |

The child8 stand-in is wrong for two reasons: the spec says the toddler must not copy the protagonist's signature features (lopsided grin, thick mobile brows), and it must not wear the white-shirt/orange-tie look that belongs to the adult protagonist and reads as him.

## 2. Designs required (from `SUPPORTING_CHARACTER_DESIGNS_DRAFT.md` §5.4, `STAGE_2_CHARACTER_DESIGN_BIBLE_DRAFT.md` §3.1)

| Code | Character | Height | Views | Look | Poses / expressions |
|---|---|---|---|---|---|
| `TOD` | Toddler son (photo only) | 3 heads, 51 units (adult protagonist = 100) | front, three-quarter | Small curl of tuft, viewer's left of centre; orange dungarees `#FF7A1A`/`#D95A00` over a cream top; family cowlick, not the protagonist's grin or brows | `TOD-E01` laughing wave (2-frame wiggle), `TOD-B01` photo figure |
| `BAB` | Baby daughter (photo only) | 2.5 heads, 37.5 units | front, three-quarter | Single wisp of tuft, same side; cream onesie `#F4EEDF`, orange booties | `BAB-E01` scream (see below), `BAB-B01` photo figure |
| `BAB-E01` | Baby scream | 2.5 heads | front | Same pose as the child's S08 scream `C-E09` at baby proportions: open mouth, hair blown back, eyes shut, cheeks vibrating (2-frame wiggle) | Special artwork, listed ★ in the rig breakdown |

Sizes in the photo: each at roughly the scale ratio in the table relative to the parents (adults 93.8 to 100 units). The family photo is the third stop of S45 (1.6 s hold), so the two children must read at phone size in about 1 s.

## 3. Blocked until approved

- Replacing the stand-ins in `ENV-04M` photo wall (frames A and B). The composition (three frames, jar shelf, lamp, panelling) stays as built in Stage 3D.
- S45 baby scream callback to S08. S08 scream pose `C-E09` exists as an expression in the REV2 rig breakdown; the baby copy does not.
- Consistency check that the toddler and baby are distinguishable from the protagonist at phone size (the same risk the spec flags for the adult son, decision D7).

## 4. Decisions needed from the director

1. Commission `TOD` and `BAB` design sheets as specified above (recommended), or accept a simpler photo-only treatment.
2. If accepted as specified: approve the sheets, then the photo wall is updated in a new revision (additive).
3. Until then every BG4 preview carries the placeholder label (`BG4_photowall_placeholders_labelled_A_B.png`).

## 5. Camera and timing: presented, not implemented

`generated/stage3e/BG4/BG4_review_board_S44-S45_and_S45_timing_PROPOSED.png` shows the S44 to S45 transition options A (hard cut), B (6-frame cross-dissolve), C (ink-matched push-in, invisible swap) and the S45 timing options O1, O2, O3, O2m side by side, built from the Stage 3D renders and measurements (`BG4_S44-S45_alternatives_results.json`, `BG4_S45_timing_results.json`). No choice is applied to any Stage 3E preview.
