# INTRUSIVE THOUGHTS: Stage 2 Quality-Control Report
**Status:** DRAFT / FOR CREATIVE REVIEW. This report is **not an approval** of any design. The creative director is the final approver.
**Reviewed:** the four design documents in this folder, against the Stage 2 brief and the V2 Revision 2 documents (repo commit `066efdb`).

**Read this first:** every check below is on **written specifications**. **No character has been drawn, rigged, silhouetted or tested at phone size.** Where a check needs drawn art, this report says "NOT TESTED" and does not call it a pass.

---

## 1. What was and was not verified

### 1.1 Verified (by reading, and by a throwaway consistency script run on these files)

| Check | Result |
|---|---|
| Only new files created; no existing file changed | **Pass.** `git status` shows four untracked new files and no modified or deleted file. `03_Character_Design/README.md` is untouched. No V1/V2 script or storyboard file touched. |
| Every hex colour used anywhere is defined in the Bible palette | **Pass.** 65 distinct hex codes; none appears outside Bible section 4. |
| No character colour is cyan | **Pass.** No palette colour falls in the cyan hue band (165–205° with real saturation). The ice-pack blue `#3C6FD1` is a royal blue, not cyan. (A hue test says the colours differ; it cannot tell whether the finished art will *look* clearly different from the cyan thought-burst on screen.) |
| Every shot reference is a valid shot (S01–S60) | **Pass.** No shot ID outside S01–S60. |
| Shots with no character row | S42 (exterior, plant and bike), S56 (empty road), S57 (bike and helmet only). Correct: no character is on screen. |
| Expression and pose IDs used in the model sheets exist in the rig tables, with matching names | **Pass after one fix.** The script found that the wife's photo-bust IDs (`W-B01`–`W-B04`) were in the rig table but not listed in her sheet; they were added. Remaining name differences are descriptive trailing text in the sheets, not different expressions. |
| Height and heads-tall arithmetic | **Pass.** Computed from head counts and head heights; teen height 88.8 + one teen head (14.8) = bully 103.6, matching S17's "a head shorter". |
| Gap-tooth timeline appears correctly in the text | **Pass (text only).** Every mention of the gap for the teen and adult is a guard rule; the gap appears in the design only for the child (S01–S09) and the grandfather after the S59 tooth pop. |
| Characters named by role only | **Pass (by reading).** No name appears in any file. |

### 1.2 Found and fixed while drafting (so you know the first draft was wrong)
1. A garbled skin-table row in the Bible (wrong assignment note).
2. The grandfather's eyebrow colour was described but not defined in the palette; it now uses the SILVER shade `#9AA1AD`.
3. The Bible said "nobody else wears orange", which contradicted S33 panel 4 (the wife wears his hoodie), and also omitted the toddler and baby; corrected.
4. A garbled three-quarter-view row in the child's sheet; rewritten.
5. A teen-height line made an unsupported "6.3 heads" claim; removed.
6. The wife's outfit table was labelled "five" but had six rows.
7. The wife's photo-bust IDs missing from her sheet (the script find above).

### 1.3 NOT verified (cannot be, until art exists)
- Whether the four ages read as the same person.
- Whether any silhouette is distinct in black fill.
- Whether any expression reads at about 10% of frame height.
- Whether the rigs animate efficiently, or whether special artwork items are as costly as estimated.
- Whether the colours work together on screen, or against the unmade backgrounds.
- Any timing; no animatic exists.

---

## 2. The brief's quality-control questions

| # | Question | Answer | Status |
|---|---|---|---|
| 1 | Does the protagonist look like the same person at every age? | Seven constant features are specified for every age and tabulated side by side (Protagonist sheets 1.2–1.4; Bible 5.1–5.2), with a tooth timeline strip. Whether they *look* like one person is a visual judgement. | **NOT TESTED** |
| 2 | Are the proportions believable and consistent? | Heads-tall targets from the brief are met (4, 6, 7, 6.5); relationships computed on one scale (Bible 3.1). Grandfather shrinks about 7% from adult (stoop included), plausible. | **Pass on arithmetic; visual NOT TESTED** |
| 3 | Are the outfits consistent with the storyboard? | Checked against the storyboard text shot by shot: teen hoodie hand in pocket (S10), "same hoodie" (S26), delivery cap and bag (S40), orange jacket son (S43), cardigan (S46), open-face helmet with goggles (S51), "she wears his hoodie" (S33). Pass with notes: the V2 documents do not describe the wife's, bully's, teacher's, boss's or children's wardrobes beyond a few words, so those are `[SUGGESTION]`s. | **Pass with notes** |
| 4 | Does every character have a recognisable silhouette? | A silhouette hook is defined for each (Bible 5.3). Four collision risks are flagged (F-02, F-03, F-04 and the two caps, F-12). | **Design intent only; NOT TESTED** |
| 5 | Are expressions readable at small sizes? | Not tested. The riskiest are listed in section 3 (F-05, F-06 and the differences between `B-E05`, `B-E08`, `TC-E05`). | **NOT TESTED** |
| 6 | Are there accidental design changes between sheets? | Script and read-through found and fixed seven (section 1.2). Palette, scale, left/right and tooth rules are single-sourced in the Bible. A second visual read-across is needed once drawn. | **Pass on text** |
| 7 | Can the characters be animated efficiently in 2D? | Rig tiers, reuse map and special-artwork list are in the rig document. **Feasible but heavy** (see F-09): 248 ID rows (fewer distinct drawings), 58 head drawings, 18 special-artwork items, the bully is the largest rig. | **Unverified estimate** |
| 8 | Are any design decisions dependent on unapproved story choices? | Yes. See section 4. | **Yes: listed** |

---

## 3. Findings (ranked)

Severity: **High** = could force a redesign or cause a misread in the film; **Medium** = needs a decision or a test; **Low** = noted.

| ID | Sev | Finding | Where | Recommendation |
|---|---|---|---|---|
| F-01 | **High** | **Unexplained facial injuries.** S26–S28 show two black eyes, swollen lip, nose plaster, a band-aid X on one cheek and a bruise on the other. S16–S25 never shows a blow to those areas (shoves into lockers, a backpack drop, headlock and noogie, a forehead flick, a plank fall with no stated facing). This design does **not** invent an explanation. | Bible 7.3; Protagonist sheet 3.6 | Creative director chooses A–E in Bible 7.3 (D1). Injuries are separate layers `I-01`–`I-07`, so any choice is cheap on the art side. |
| F-02 | **High** | **The son can read as the protagonist.** After the AGE 72 caption (S42), an orange-clad man with a cowlick walks to the bike (S43); viewers may think it is the protagonist. | Supporting sheet 5.2 | Beard, two-tone jacket, broader build, different haircut (designed). **Test in the animatic.** |
| F-03 | Medium | **Teen and bully both wear hoodies** in the same frame for ten consecutive shots (S16–S25). | Supporting sheet 2.6 | Colour (orange vs violet-grey), size (shoulders 2.0 vs 3.2 heads), cap brim, different hood shape (designed). Test at phone size. |
| F-04 | Medium | **Two ties in one shot (S36).** The protagonist's orange tie and the boss's loud tie are both on screen; the gag is the boss's. | Bible 7.4, Boss sheet | Boss tie is yellow with magenta zigzag, never orange (designed). Test contrast. |
| F-05 | Medium | **The swollen lip could read as the missing tooth** during the painful grin (S28), breaking the gap timeline. | Protagonist sheet 3.6 | The grin shows full teeth; the swelling is on the character's left lip (designed). Test `T-E26` at phone size. |
| F-06 | Medium | **Goggles may hide the grandfather's eyes in S53**, where the brief says his eyes must remain visible. | Protagonist sheet 5.6 | Clear lenses, thin frame, no glare shape (designed). Special artwork `G-E09`. |
| F-07 | Medium | **S33 panel 2: both riders wear helmets**, which would hide the tuft and the bob. The panel is also cropped as the S47 sepia photo. | Bible 7.4 | Open-face helmets, tuft through a top vent, bob and earring visible (designed). D8. |
| F-08 | Medium | **Left/right is ambiguous in the V2 documents.** Identity features read like viewer's side; S26 "his left eye" reads like the character's side. | Bible 3.2 | Convention adopted (D3); please confirm. |
| F-09 | Medium | **V2 schedule vs character scope.** The V2 schedule puts all characters, sheets and the fight rig on Day 1. The counts here (248 expression, pose, bust and state IDs; 58 head drawings; 18 special-artwork items) make that unrealistic for full libraries. | Rig doc sections 4, 6, 7 | Build only the states the animatic shows (the V2 guide already says reuse over completeness). Re-plan Day 1. |
| F-10 | Medium | **Aspect ratio is still undecided.** Outline weights, safe areas and photo-bust cropping depend on it. | Bible 2 | Decide before drawing (D14). |
| F-11 | Low | The V2 guide estimates the bully at "about 14 poses"; itemising anticipation and impact variants gives **18**, many of them the same body with swapped arms. | Supporting sheet 2, rig doc 3.6 | No action; the estimate was a guess. |
| F-12 | Low | **Two caps in the film:** the bully's off-white snapback (S16–S25) and the adult's charcoal delivery cap (S40). | Protagonist sheet 4.5 | Different shapes and colours (designed). |
| F-13 | Low | **The teacher is the same person eight years apart** (S01–S09 age 8; S11–S14 age 16). The V2 guide says one design reused on purpose. No older variant is designed. | Supporting sheet 3.9 | D9. |
| F-14 | Low | **The "3 laugh lines" for the grandfather** (V2 guide) does not say per side or total. | Protagonist sheet 5.2 | Three light strokes per side `[SUGGESTION]`; very light weight so the eyes stay clear. Confirm or change. |
| F-15 | Low | **When the wife's silver streak starts** is undated for the café photo and the magazine cover. | Supporting sheet 1.7 | Streak only on the family photo (D12). |
| F-16 | Low | **The wife is voice-only at 72** (S48, S55), already a V2 risk. | Supporting sheet 1.8 | No design needed unless you add a live shot. |
| F-17 | Low | **Crowd needs two scales** (eight-year-old classmates in S01–S09; teens in S14 and S16–S25). | Supporting sheet 6.1 | Scaled copies, not new art. |
| F-18 | Low | **The teen's backpack is absent in S10–S14** (corner and classroom), appears at his feet in S15, is used in S17 and S19, and is at his feet in S26. The V2 guide lists it as part of the outfit without saying when. | Rig doc 4.7 | Treated as a detachable prop. |
| F-19 | Info | **Skin tone, hair colour and ethnicity are unspecified** in all V2 documents. Placeholders used; the bully was deliberately not given the darkest tone. | Bible 4.2 | D2. |
| F-20 | Info | **The child's outfit is ambiguous:** the V2 guide says "school shirt, orange tee"; the brief says "school clothing with an orange accent". Drawn as an open school shirt over an orange tee. | Protagonist sheet 2 | D5. |
| F-21 | Info | **The V2 storyboard's own runtime is 2:10.3**, over the 2:00 ceiling. This is a V2 issue, not a character-design issue; nothing in this stage changes runtime. | — | Noted only. |

---

## 4. Design decisions that depend on unapproved story choices

| Design | Depends on |
|---|---|
| Bruised variant and every injury layer | The injuries not matching the fight (D1) |
| Son and daughter as grown adults, toddler and baby in the photo | V2 decision 7: described there as "my reading" of "two children outside near the motorcycle" |
| Café, BEST COFFEE trophy, business-related photos (café opening, magazine cover) | V2 decision 4: business type |
| Gap-toothed grandfather and the S60 dissolve into `C-E04` | V2 decision 6: the tooth-pop ending |
| The wife's voice-only role at 72; her streak | V2 decision 5 and the risk list |
| Outline weights, photo-bust crops | V2 decision 8: aspect ratio |
| Child and teen designs generally | V2 decision 1: order and location of the childhood scenes; and the whole bully sequence, which you asked to refine and have not approved |
| Protagonist speaks first at 25 (adult voice design) | V2 decision 3 |

If the storyboard changes, the designs most likely to change are the bruised variant, the children, and any photo bust.

---

## 5. Decisions needing creative approval (from the Bible, section 10)

D1 facial-injury treatment · D2 skin, hair, ethnicity · D3 left/right convention · D4 gap tooth side · D5 child outfit · D6 wife's colours and parting · D7 son's separation from the protagonist · D8 S33 panel 2 helmets · D9 same teacher eight years apart · D10 teacher and boss gender · D11 grandfather facial hair · D12 wife's silver streak · D13 wedding outfit and stubble · D14 aspect ratio · D15 whether to draw visual sheets before the storyboard is approved.

**No design in this folder is approved.**

---

## 6. Completion report

### Created
Inside `03_Character_Design/` only (four new files, plus this report):
1. `STAGE_2_CHARACTER_DESIGN_BIBLE_DRAFT.md`: scope, art direction, conventions, scale, master palette, design DNA, appearance map, continuity guide, decision register.
2. `PROTAGONIST_AGE_DESIGN_SHEETS_DRAFT.md`: four-age comparison sheet spec; child, teen (including provisional bruised variant), adult (including delivery), grandfather model-sheet specs.
3. `SUPPORTING_CHARACTER_DESIGNS_DRAFT.md`: wife, bully, teacher, boss, son and daughter (with toddler and baby), crowd and coworker silhouettes.
4. `EXPRESSIONS_POSES_AND_RIG_BREAKDOWN_DRAFT.md`: every expression and pose with IDs and shots, rig breakdown, special-artwork list, production asset checklist, spec for the supporting-character expression and pose sheet.
5. `STAGE_2_QC_REPORT.md` (this file).

The suggested-filenames list had five names; the **continuity guide** is Bible section 7 and the **production asset checklist** is rig document section 7.

### Incomplete / not created
- **Visual model sheets: none created.** All ten required sheets exist only as written specifications (no image, SVG or drawing).
- No silhouette, readability, identity or rig test has been run.
- Backgrounds, props not tied to a character, effects and audio are out of scope for this stage.

### Boundaries respected
No script or storyboard file modified; no existing file overwritten; no environment design started; no animation started; no scenes generated; no design labelled approved.

### Not done on purpose
Nothing has been committed or pushed to GitHub; the files exist only in the working copy of the repo.
