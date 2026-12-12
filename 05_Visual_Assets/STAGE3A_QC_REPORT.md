# INTRUSIVE THOUGHTS: Stage 3A QC Report (updated for Stage 3B at the end)

**Scope:** planning documents and six layout boards. No production art exists, so no art has been QC'd.
**Legend:** TESTED = a script or a viewed render confirmed it. CHECKED BY READING = I compared documents by eye. NOT VERIFIED = could not be done, or is my estimate.

## Part 5 checklist

| Check | Result | Basis |
|---|---|---|
| Every environment matches the V2 storyboard | **TESTED (data)** | Background tags per shot match Appendix A: BG1 10, BG2 10, BG3 8, BG4 12, BG5 9, FLAT 11. The shot map was transcribed by me, so it matches what I read, not independently |
| All 60 shots considered | **TESTED** | S01-S60 in order, each with assets; 11 scenes cover every shot once; modes 33 STILL, 22 CUT, 5 FX; total 2:10.3 |
| Reusable environments identified | **TESTED (data)** | Every BG shot has an ENV asset; every catalog asset is used; reuse map in `ASSET_PLAN.md` |
| Props consistent across scenes | **CHECKED BY READING** | Plant sizes, motorcycle finishes, helmet chain, jar and bully staging follow V2 5.5. No prop art exists yet to compare |
| Environmental storytelling preserved | **CHECKED BY READING** | The V2 section 6 table is mapped in the environment files; BG4 has a wealthy-house checklist |
| Layer separation suitable for animation | **NOT VERIFIED** | Layer stack and parallax speeds are a plan. Nothing has been cut or moved |
| No conflict with approved character designs | **PARTLY CHECKED** | 3 of 13 REV2 sheets opened. Two colour clashes found (teacher vs chalkboard, fixed; orange vs wood desks, open). Nothing in the plan changes a character. See `OPEN_DECISIONS.md` item 1 |
| Fight-injury decision documented, not solved | **DONE** | `OPEN_DECISIONS.md` item 2 |
| 2:10.3 runtime documented, not solved | **DONE** | `OPEN_DECISIONS.md` item 4; the planned total is re-computed by the script |

## Script results (this run)
- `tools/build.py`: all PASS, 0 failures. Output saved in `generated/checks.txt`.
- Asset counts: 100 unique IDs (ENV 13, PRP 30, SCN 8, THT 10, FXO 17, GFX 22). Priority split P1 29, P2 55, P3 16.
- Thought-bursts: THT-01..09 each used in exactly one shot; THT-00 in the same 9 shots.
- `tools/check_cyan.py` on the six boards: 0 cyan pixels on each.

## What I fixed during QC
- My own teal annotation colour was tripping the cyan check; changed to blue and purple.
- Several board sizes broke my own phone-size rules (trophy, magazine headline, house width); redrawn.
- BG1 chalkboard recoloured after the REV2 check (teacher vanished against green); boards re-rendered, 0 cyan pixels.
- Wrong counts in `ASSET_PLAN.md` (SCN, GFX, plant shots, priority split); corrected from data.
- Legend and label overlaps on the boards.

## What was NOT verified
1. **REV2 character sheets**: only sheets 03 and 12 and the README opened; 10 sheets unread. Contrast comes from printed hex values, not sampled pixels. Door and desk scale on the boards were not measured against REV2 heights.
2. **Phone readability**: the size rules are rules of thumb. No board or plate was viewed on a phone.
3. **9:16 flags** (OK 20, PAN 16, RECOMPOSE 24): my estimates from staging width, not measured.
4. **Effort points** and **parallax speeds**: my guesses.
5. **Outline weight and gradients**: no script. Only the cyan rule is scripted.
6. **AI-assisted workflow**: proposed, not run. No plate, prop or effect has been generated, and no animatic exists.
7. **GitHub**: Stage 3A pushed to `main` (2b1c044); the cross-check edits are in a follow-up commit.

## Not touched
Character sheets, the script and the storyboard were not modified. No animation started. No final environment art was generated. Existing project files were left intact; all new work is in `04_Environments_and_Props/` and `05_Visual_Assets/`.

---

# STAGE 3B UPDATE: technical validation (2026-12-13)

**Legend:** PASS / FAIL / NOT TESTED. PASS means a script or a viewed render confirmed it **on proxy art** (flat blocks), not on final art. "As drawn" means the 3A plan.

## Requirement checklist

| # | Requirement | Result | Evidence |
|---|---|---|---|
| A1 | 16:9 stays the master | PASS | masters_v2/, all plates 1920x1080 (2x for production) |
| A2 | 9:16 guide for every relevant environment and shot | PASS (analytic) | VERTICAL_CROP_GUIDE.md covers 49 shots; 7 overlay masters. BG4 family room and apartment have no overlay image (table only). |
| A3 | Identify simple crop vs reposition vs dedicated vertical | PASS | 13 SIMPLE, 14 REFRAME, 8 CONSTRAINT, 3 PAN, 4 TRACK, 1 EXTEND, 6 RECOMPOSE. Estimates, not measured on final art. |
| A4 | Characters, props and story detail visible in both formats | **FAIL as drawn** | 7 shots need dedicated vertical work (6 RECOMPOSE + 1 EXTEND) and 8 need approved staging rules |
| A5 | Not a plain centre crop | PASS | windows follow staging, tracks, pans |
| A6 | Actual safe boundaries for major camera moves | PASS | S30, S38, S44, S45, S52, S55 in the guide and the pilot videos |
| P1 | Foreground / midground / background / interaction objects / shadows separated | PASS (BG3 has all five; BG4 hall, BG5 house and road have the layers listed in the report, no separate shadow layer) |
| P2 | At least one real camera movement | PASS | 7 videos |
| P3 | No gaps between layers | PASS for the proposed (B) plates; **FAIL** S55 as drawn (gaps at every angle above 0) | results.json |
| P4 | No unwanted sliding or floating | **FAIL as drawn**: S44 hook 172 px, S42 plant 842 px, S52 kerb posts 1440 px. PASS (0 px) for the B variants | results.json |
| P5 | No perspective inconsistency, no distorted furniture or architecture | **NOT TESTED** for perspective (flat side-on plates only); **FAIL** for furniture proportions on the 3A boards | SCALE_VALIDATION.md |
| P6 | No exposed empty areas during movement | PASS for B variants and the S55 roll-safe plate | results.json |
| P7 | Parallax speeds tested, not estimated | PASS for measured px/frame and render-vs-analytic (0.28 px worst); **NOT TESTED** by a human watching the videos | results.json, render_vs_analytic.json |
| P8 | Walkable shot timing | **FAIL as drawn**: S30 5.8 m/s, S38 12.6 m/s. PASS for B (2.0, 1.5 m/s) | results.json |
| S1 | Scale sheet: child, teen, adult, grandfather + door, desk, sofa, motorcycle | PASS | SCALE_00 |
| S2 | Character height, furniture proportions | PASS for the proposed budget; **FAIL** for the 3A boards (sofa about 45% too big, desks, door, bike) | SCALE_VALIDATION.md |
| S3 | Floor contact | PASS by construction only | not an independent test |
| S4 | Perspective | **NOT TESTED** | |
| S5 | Classroom, corridor, office, wealthy house attention | PASS | SCALE_01-05 |
| S6 | Approved characters not modified | PASS | cut-outs by background removal; heights within 2.9% of published |
| S7 | Seated / profile / action poses vs furniture | **NOT TESTED** | only standing front views exist |
| C1 | Every shot affected by the revisions identified | PASS | ENV_STORYBOARD_COMPATIBILITY.md: 12 P1, 13 P2, 11 P3, 13 none; 11 FLAT shots independent |
| C2 | No silent change to story, dialogue, characters, order | PASS | recommendations only |
| C3 | Minor issues in a separate backlog | PASS | VISUAL_BACKLOG.md |
| D1 | Updated environment specs | PASS | Stage 3B amendments appended to ENVIRONMENT_BIBLE.md and BG1-BG5 docs |
| D2 | Tiling / loop seams | **NOT TESTED** | long strips only |
| D3 | S15 -> S16 whip-pan, 6% overscan punch | **NOT TESTED** | analytic only |
| D4 | Final-art readability on a phone | **NOT TESTED** | no final art exists |

## Gate for mass environment generation

**Not yet open.** The layer-structure pilots pass for the B variants, but the 3A layouts for S21, S30, S38, S42, S44, S45, S52 and S55 fail as drawn, the fixes need your approval (OPEN_DECISIONS item 13), and nobody has watched the pilot videos yet. Once you approve, the B variants become the production layouts and the package goes to final environment production.

## Bug found and fixed during Stage 3B (in my own tooling)

`screen_pos()` had the rotation sign inverted relative to `render()`. Found by the marker test; fixed. Sliding tests ran without rotation, so their results did not change.
