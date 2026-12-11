# INTRUSIVE THOUGHTS: Stage 3A QC Report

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
