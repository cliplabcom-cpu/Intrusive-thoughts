# INTRUSIVE THOUGHTS: Stage 2 Character Design Bible
**Status:** DRAFT / FOR CREATIVE REVIEW. **Not approved. Not production assets.** The creative director has not approved these designs, and the V2 storyboard they depend on is itself still unapproved.
**Reference:** `02_Script_and_Storyboard/` V2 Revision 2 (repo commit `066efdb`). Shot IDs (S01–S60) refer to `STORYBOARD_V2.md`.
**Companion files in this folder:** `PROTAGONIST_AGE_DESIGN_SHEETS_DRAFT.md` · `SUPPORTING_CHARACTER_DESIGNS_DRAFT.md` · `EXPRESSIONS_POSES_AND_RIG_BREAKDOWN_DRAFT.md` (also holds the production asset checklist) · `STAGE_2_QC_REPORT.md`

---

## 0. What this stage produced, and what it did not

| Item | Status |
|---|---|
| Written design specifications for every required character | **Created** (these five files) |
| Visual model sheets (drawn or generated images) | **NOT CREATED.** No image has been drawn, generated or exported in this stage. Every "sheet" in these files is a written specification of what the drawn sheet must contain. |
| Silhouette test on drawn art | **NOT PERFORMED** (nothing is drawn). Silhouette claims below are design intent. |
| Readability test at smartphone size | **NOT PERFORMED** |
| Rig test / animation test | **NOT PERFORMED** |
| Approval of any design | **None.** Every design decision is `[SUGGESTION]` until the creative director approves it. |

Nothing in `02_Script_and_Storyboard/` or any other existing file was modified. The existing `03_Character_Design/README.md` is untouched.

**Decisions made without instruction** are tagged `[SUGGESTION]` and collected in section 10. Where the V2 documents or the brief are silent or ambiguous, the document says so instead of choosing quietly.

---

## 1. Source rules this design obeys

From the Stage 2 brief and the V2 Revision 2 documents:

1. Characters are named **by role only**. No name appears in any design file, label or caption.
2. One protagonist who is recognisably the same person at ages 8, 16, 25–27 and 72.
3. Orange clothing accent at every protagonist age.
4. Gap tooth: child (S01–S09, strongest S04) → **full teeth** at 16 and adult → gap returns only at S59, held through S60. Never in between.
5. **Cyan halftone is reserved for thought-bursts.** No character, prop or effect on a character may use cyan. Reality is full colour; sepia is for photographs only.
6. 2D cutout, bold clean outlines, limited cel shading, limited halftone, simple palettes, readable at phone size. No 3D look, no gradients.
7. Design for reuse: separate parts, swappable heads, eyes, brows, mouths, hands, detachable accessories.
8. Do not rewrite the story. Do not start environments or animation.

---

## 2. Art direction summary

| Aspect | Direction |
|---|---|
| Style | 2D comic-book / cartoon. Expressive faces, readable silhouettes. Not a copy of any other channel's style (project README). |
| Outline | Three weights, relative to the character: **heavy** (outer silhouette), **medium** (interior form edges), **light** (detail: creases, stubble, laugh lines). Heavy ≈ 2× medium ≈ 4× light. Absolute pixel values are **TBD** because aspect ratio and delivery resolution are still undecided (open decision 8 in `V2_CREATIVE_CHANGES.md`). Outline colour is INK for everything except photographs (sepia-toned ink). |
| Shading | **One flat cel-shadow tone per fill**, on one consistent side (lower-right of the form; light from upper-left). No gradients, no soft shadows. |
| Halftone | Limited: (a) one halftone shadow patch on at most one area per character, (b) bruises (S26–S28 purple/green), (c) the red/white face tints. Never cyan. |
| Face | Large, mobile eyebrows; clear eye whites; simple mouth shapes. Faces must work as a single-glance read at about 10% of frame height. |
| Shape language | See section 5. |
| Hands | Four-finger cartoon hands (three fingers plus thumb), mitten-simple. Reduces redraws; hand sets in the rig document. |
| Clothing | Few large shapes. No fine patterns except the boss's tie (the joke) and the plaster/band-aids. |

---

## 3. Global conventions

### 3.1 Scale
Heights are on a **common scale where the adult protagonist (age 25–27) = 100 units**. Heads-tall counts are the brief's targets; head heights are tuned so the numbers work out. Approximate and `[SUGGESTION]`.

| Code | Character | Heads | Head (units) | Height (units) |
|---|---|---|---|---|
| BAB | Baby daughter (photo only) | 2.5 | 15.0 | 37.5 |
| TOD | Toddler son (photo only) | 3 | 17.0 | 51.0 |
| CHD | Protagonist, child (8) | 4 | 18.0 | 72.0 |
| TEN | Protagonist, teen (16) | 6 | 14.8 | 88.8 |
| BOS | Boss | 6 | 15.0 | 90.0 |
| GRF | Protagonist, grandfather (72) | 6.5 | 14.29 | 92.9 (about 88 stooped) |
| WIF | Partner / wife | 6.8 | 13.8 | 93.8 |
| DAU | Daughter (adult) | 6.8 | 13.8 | 93.8 |
| ADT | Protagonist, adult (25–27) | 7 | 14.29 | 100.0 |
| BUL | Bully | 7 | 14.8 | 103.6 |
| SON | Son (adult) | 7.1 | 14.29 | 101.5 |
| TCH | Teacher | 7.5 | 14.0 | 105.0 |

Why these relationships: S17 says the teen is "a head shorter" than the bully: 88.8 + one teen head (14.8) = 103.6, the bully's height. The teacher is the tallest figure so the child looks small beside them in S01 and S09. The boss is shorter than the protagonist, which makes the desk-top rant in S36 read as him towering over a round, fuming boss. Heights are shown to scale (each █ column = 5 units):

```
 105 |                                ███ ███ ███ ███
 100 |                                ███ ███ ███ ███
  95 |                    ███ ███ ███ ███ ███ ███ ███
  90 |            ███ ███ ███ ███ ███ ███ ███ ███ ███
  85 |            ███ ███ ███ ███ ███ ███ ███ ███ ███
  80 |            ███ ███ ███ ███ ███ ███ ███ ███ ███
  75 |        ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  70 |        ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  65 |        ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  60 |        ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  55 |    ███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  50 |    ███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  45 |    ███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  40 |███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  35 |███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  30 |███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  25 |███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  20 |███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  15 |███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
  10 |███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
   5 |███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███ ███
     +------------------------------------------------
      BAB TOD CHD TEN BOS GRF WIF DAU ADT BUL SON TCH
```
*(Text chart, not an image. It shows relative height only.)*

### 3.2 Left and right
The V2 documents use "left" and "right" two ways (identity features read as viewer's side; the injury text in S26 reads as the character's own side). To keep every sheet unambiguous:

- **Identity features** (cowlick, higher eyebrow, higher side of the grin, tooth gap, wife's parting) are defined on the **front view, viewer's left/right**.
- **S26–S28 injury and prop sides** follow the storyboard's wording, which is the **character's own** left/right (ice pack on "his left eye", black eye on "his right"). On a front view the character's left is the viewer's right.
- Every other left/right in these files says "viewer's" or "character's".

`[SUGGESTION]` Confirm this convention. The V2 text does not say which convention the identity features use.

### 3.3 Never mirror a head
The protagonist's identity rests on asymmetric features (cowlick position, brow height, grin height, tooth gap). A mirrored head moves them to the wrong side. **Bodies and props may be flipped; heads may not.** The bully scene stages the teen screen-left facing right and the bully screen-right facing left, and the teen also faces left elsewhere, so the rig needs a **left-facing and a right-facing head set**, drawn separately (see the rig document).

### 3.4 Naming and IDs
- Roles only. Character codes: `PRO-C`, `PRO-T`, `PRO-T-BRZ` (bruised variant), `PRO-A`, `PRO-A-DEL` (delivery), `PRO-G`, `WIFE`, `BUL`, `TCH`, `BOS`, `SON`, `DAU`, `TOD`, `BAB`, `CRD` (crowd), `CWK` (coworkers).
- Expression IDs `C-E01`, `T-E01`, `A-E01`, `G-E01`, `W-E01`, `B-E01`, `TC-E01`, `BO-E01` etc.; pose IDs `C-P01`…; photo busts `…-B01`. Full tables are in `EXPRESSIONS_POSES_AND_RIG_BREAKDOWN_DRAFT.md`.

---

## 4. Master colour palette (single source of truth)

All other files copy hex values from this section. Each fill has a **base** and one **shade** (cel shadow). Colours are `[SUGGESTION]` and sit in the project's bold-comic direction. **No hex below is cyan.**

### 4.1 Core and shared

| Name | Base | Shade | Use |
|---|---|---|---|
| INK | `#1A1A24` | — | Outlines, pupils, dark details |
| WHITE | `#FFFFFF` | `#DCE0E8` | Eye whites, adult shirt, teeth (see TEETH), mug |
| CREAM | `#F4EEDF` | `#D6CDB8` | School shirt, grandfather's shirt, teacher's shirt, onesie |
| ORANGE (signature accent) | `#FF7A1A` | `#D95A00` | The protagonist's accent at every age; also the family's accent |
| CHARCOAL | `#3A3F4B` | `#282C36` | Teen's backpack, adult trousers, son's sleeves, crowd silhouettes |
| SLATE | `#6B6F7C` | `#4E5260` | Grandfather's trousers, secondary crowd silhouettes |
| IRIS | `#4A2E1F` | — | Iris of the family (small, so eyes stay mostly white and pupils readable) |
| TEETH | `#FFFDF5` | — | Teeth, one tone, no shade |
| MOUTH-IN | `#8E2F3A` | — | Mouth interior |
| TONGUE | `#E56B73` | — | Tongue |
| BLUSH | `#F08A7E` | — | Cheek, ear and nose-tip blush (overlay at about 30%) |

### 4.2 Skin (provisional)
The brief and V2 documents specify **no skin tone, hair colour or ethnicity**. These are placeholders so the sheets are specifiable; the creative director should set them.

| Name | Base | Shade | Assigned to (placeholder) |
|---|---|---|---|
| SKIN-1 | `#F6CFA6` | `#DDA77C` | Bully |
| SKIN-2 | `#E8A878` | `#C9825A` | Protagonist (all ages), wife, son, daughter, toddler, baby, boss |
| SKIN-3 | `#A9714B` | `#82522F` | Teacher |

`[SUGGESTION]` The family shares SKIN-2 to cut asset count. The bully is **not** assigned the darkest tone on purpose. Reassign freely.

### 4.3 Hair

| Name | Base | Shade | Use |
|---|---|---|---|
| HAIR-DK | `#3B2A22` | `#261A15` | Protagonist (child, teen, adult), son, daughter, toddler, baby |
| SILVER | `#C9CED6` | `#9AA1AD` | Protagonist at 72 (hair uses the base; the **grey eyebrows use the shade**, so they read against the hair), wife's streak, temples in the family photo |
| WIFE-HAIR | `#1F1A26` | `#120F18` | Wife's bob |
| BULLY-HAIR | `#6E4B2A` | `#4F3320` | Bully |
| TEACHER-HAIR | `#7A3B2E` | `#552619` | Teacher (auburn) |
| BOSS-HAIR | `#1F1F24` | `#12121A` | Boss |

### 4.4 Costume colours

| Character | Item | Base | Shade |
|---|---|---|---|
| Child | School shirt (open, over orange tee) | CREAM `#F4EEDF` | `#D6CDB8` |
| Child | Orange tee | `#FF7A1A` | `#D95A00` |
| Child | School trousers | `#2F3E66` | `#212C49` |
| Teen | Hoodie | `#FF7A1A` | `#D95A00` |
| Teen | Jeans | `#343A52` | `#252A3D` |
| Teen | Backpack | `#3A3F4B` | `#282C36` |
| Adult | Shirt | `#FFFFFF` | `#DCE0E8` |
| Adult | Tie | `#FF7A1A` | `#D95A00` |
| Adult | Trousers | `#3A3F4B` | `#282C36` |
| Adult (delivery) | Cap, jacket | `#3A3F4B` | `#282C36` (orange band and piping) |
| Grandfather | Cardigan | `#FF7A1A` | `#D95A00` |
| Grandfather | Shirt | `#F4EEDF` | `#D6CDB8` |
| Grandfather | Trousers | `#6B6F7C` | `#4E5260` |
| Wife | Top (office, home) | `#7A2E5C` | `#571E41` |
| Wife | Dawn robe | `#D98FA8` | `#B26D87` |
| Wife | Earrings | `#E8B93C` | `#B88A1F` |
| Bully | Oversized hoodie | `#4C4470` | `#352F52` |
| Bully | Cap | `#EDE6D3` | `#CFC6AE` (brim `#2A2A33`) |
| Bully | Trousers | `#2B2D38` | `#1D1F28` |
| Teacher | Long cardigan | `#2E5E4E` | `#1F4236` |
| Teacher | Shirt | CREAM `#F4EEDF` | `#D6CDB8` |
| Boss | Jacket | `#6B2A3A` | `#4A1C28` |
| Boss | Shirt | CREAM `#F4EEDF` | `#D6CDB8` |
| Boss | Loud tie | `#F2D12E` | `#C9A81A`, with magenta pattern `#D6307A` |
| Boss | Mug coffee | `#5A3A24` | — |
| Son | Jacket body | `#FF7A1A` | `#D95A00` (sleeves CHARCOAL) |
| Daughter | Sweater | `#7A2E5C` | `#571E41` (orange scarf) |

### 4.5 State colours (overlays, not costumes)

| Name | Base | Use |
|---|---|---|
| FLUSH-RED | `#E5484D` | Face tint overlay: child strain (S07), boss rage (S37) |
| BLANCH | CREAM `#F4EEDF` | Face tint overlay: boss goes white (S37) |
| BRUISE-PURPLE | `#6E3A7A` | Halftone bruise (S26–S28) |
| BRUISE-YELLOW-GREEN | `#8FA13A` | Halftone bruise edge (S27 "purple and green") |
| PLASTER | `#E9C9A0` | Nose plaster, band-aids (S26–S28) |
| ICE-PACK-BLUE | `#3C6FD1` | The blue gel ice pack. A saturated royal blue, **deliberately not cyan**. |
| JUICE-BOX | `#E8546B` | Juice box (S28) |

### 4.6 Reserved

**Cyan halftone is reserved for thought-burst content.** It is not defined here because no character art may use it. Hue check on this palette is in the QC report.

---

## 5. Design DNA and shape language

### 5.1 The protagonist's face DNA (constant at every age)
1. **Head:** a rounded square. The proportions change with age; the rounded-square read does not.
2. **Cowlick:** one upward, comma-shaped tuft, **left of centre** on the front view (viewer's left), standing clear of the skull outline so it survives in a black silhouette.
3. **Eyebrows:** thick, mobile, drawn as two heavy commas. **The viewer's-right brow sits slightly higher** at rest. The pair does most of the acting.
4. **Nose:** small and upturned (a tiny comma with the nostril hinted, not drawn, at small sizes).
5. **Ears:** slightly large, like handles. They read in the silhouette.
6. **Grin:** lopsided, **the viewer's-right side higher**. Appears at every age. It is the character's signature.
7. **Orange:** a large clothing accent at every age.
8. **Tooth gap (S01–S09, S59–S60 only):** one **upper front tooth** missing, on the **viewer's-right of the mouth centre, on the high side of the grin**, so the gap shows even in three-quarter view and in the lopsided smile. `[SUGGESTION]` (the V2 text says "a front tooth" without side).

### 5.2 What changes with age

| | Child (8) | Teen (16) | Adult (25–27) | Grandfather (72) |
|---|---|---|---|---|
| Overall shape | Circle and ball | Long, angular, slouched S-curve | Solid rectangle, upright | Pear, soft, forward-leaning |
| Head | Wide and short, large cranium | Longer, **sharper jaw** | Squarer, defined chin, **light stubble** | Softer jaw, fuller cheek, **three laugh lines** |
| Eyes | Large and round, big pupils | Narrower, heavier lids, under heavy brows | Medium, alert | A little smaller, crow's feet, **never hidden** |
| Brows | Thick, black-brown | Thick, **longest and most mobile** | Thick | **Grey, bushy, sit above the eye line** |
| Hair | Small cowlick | **Longer, spikier** cowlick | **Gelled** back with the familiar cowlick breaking free | **Silver** cowlick wisp |
| Posture | Bouncy, abrupt | Slouch | Upright, then loose | Slight stoop |
| Orange | Tee under open school shirt | Hoodie | Tie | Cardigan |

### 5.3 Silhouette hooks (what the black shape must say)

| Character | Hook |
|---|---|
| Protagonist, child | Round head, tiny upward tuft, ears, short legs, open shirt flares at the hip |
| Protagonist, teen | Lanky, S-curve slouch, hood bunched at the neck, backpack hump, spiky tuft |
| Protagonist, adult | Upright rectangle, tie flap, gelled hair with the single tuft |
| Protagonist, grandfather | Forward stoop, bell-shaped cardigan hem, silver tuft, head forward of shoulders |
| Wife | Chin-length bob with a clean side parting (a swinging "bell"), round earrings at the jaw |
| Bully | Broadest shape in the film: huge hood and shoulders, cap brim, short legs |
| Teacher | Tallest and thinnest: long vertical line, long cardigan, round glasses |
| Boss | Roundest shape: egg torso, short legs, flapping tie |
| Son | Broad shoulders, jacket with two-tone sleeves, tuft |
| Daughter | Slim, high ponytail with a tuft at the hairline, scarf |
| Toddler / baby | Pure ball shapes with a tiny tuft |

The one thing that must be common to the whole **family** silhouette is the **tuft**. The protagonist, son, daughter, toddler and baby all have it, each in a different position-and-size pairing (see supporting sheet).

---

## 6. Cast and appearance map

Which design appears where. "Photo" means the character is drawn as a bust inside a framed photograph (sepia-washed).

| Design | Shots |
|---|---|
| PRO-C child | S01–S09 · S60 (S04 art reused) |
| PRO-T teen | S10–S25 (clean) · S26–S28 (bruised, `PRO-T-BRZ`) |
| PRO-A adult | S29–S38 (office; S29–S32 age 25, S33 25–26, S34–S38 27) · S39–S41 (home, 27–28; S40 delivery variant `PRO-A-DEL`) · photos: S44, S45, S47 |
| PRO-G grandfather | S46–S59 · S60 (dissolve) |
| WIFE | S29–S33 · S34–S35, S38 (framed photo) · S39–S41 · photos S44, S45, S47 · voice only S48, S55 |
| BUL | S16–S25 |
| TCH | S01, S04, S05, S09, S11, S13, S14 (silhouette thought drawing in S12 is cyan and not a character design) |
| BOS | S34–S37 |
| SON | S43, S44 · photo S48 · toddler in photo S45 |
| DAU | S43, S44 · baby in photo S45 |
| CRD | S01, S04, S05, S09, S14, S16–S18, S20, S25 |
| CWK | S37, S38 |

---

## 7. Continuity guide

### 7.1 Rules that must not break (carried from `V2_PRODUCTION_GUIDE.md` §5, extended)
1. Cowlick, higher right brow, lopsided grin, small upturned nose, slightly large ears, orange accent: **every protagonist age.**
2. **Tooth gap timeline:** present S01–S09 (clearest S04) → absent S10–S58 → present S59–S60. See the risk in 7.3 (S28 swollen lip).
3. **No glasses on the grandfather.** His eyes must stay readable in every shot, including the S53 goggles (see 7.4).
4. **Orange is the protagonist's signal.** The only other characters allowed orange: the son, daughter, toddler and baby (the family accent), plus **one deliberate exception**: the wife wears the protagonist's orange hoodie in S33 panel 4 ("she wears his hoodie"). Nobody else wears orange. Check S36: the protagonist's orange tie and the boss's yellow-magenta tie must never be confusable.
5. The teen's **backpack** is a detachable prop on the floor from S19 and reappears at his feet in S26 (and S15, S17).
6. The **cap**: the bully's cap flies off in S19, lies on the floor S21–S24, is picked up in S25. The adult's **delivery cap** (S40) is a different object, see 7.4.
7. The **plant**: tiny (S29–S33), small (S34–S41), huge (S42 onward). Not a character, but it is in many character shots.
8. The **red motorcycle** is the same model in S33 (old, scuffed), S47 (photo) and S42 onward (son's, gleaming). The **helmet** (open-face, goggles): S43 lifted by the son, S44 hung, S50 taken by the grandfather, S57 rolls on the verge.
9. Photos are sepia-washed and framed; live characters are never sepia.
10. The wife's **round earrings** and **parting** are the same in every appearance. Her **silver streak** appears **only from the family photograph onward** (see 7.5).
11. **The family tuft:** every child of the protagonist has one.
12. **Never mirror heads** (section 3.3).

### 7.2 Protagonist appearance matrix

| Shots | Age | Version | Outfit | Notes |
|---|---|---|---|---|
| S01–S04 | 8 | Child | School shirt over orange tee | S04: face fully frosted; gap clearest |
| S05–S09 | 8 | Child | same | S05: dried frosting smear on cheek (next day) |
| S10–S15 | 16 | Teen, clean | Orange hoodie, jeans, backpack from S15 | S10 match-frame with S09; S15 sits on bench |
| S16–S25 | 16 | Teen, clean | same | Staging: teen screen-left, bully screen-right |
| S26–S28 | 16 | **Teen, bruised (provisional)** | same hoodie; cowlick flattened | See 7.3 |
| S29–S33 | 25 | Adult | White shirt, orange tie, stubble | S33: comic page (see supporting sheet) |
| S34–S38 | 27 | Adult | same | S36: tie loosened, on the desk |
| S39–S41 | 27–28 | Adult | same shirt at S39; casual at home; delivery outfit S40 | |
| S44, S45, S47 | 25–35 (photos) | Adult busts | See protagonist sheet | Little grey at temples in the family photo only |
| S46–S59 | 72 | Grandfather | Orange cardigan | S53 goggles; S58 eyes closed; S59 gap returns |
| S60 | 72 → 8 | Dissolve | | Reuses S04 child art |

### 7.3 Bruised teen (S26–S28): flagged unresolved issue

**The V2 storyboard shows the teen with: a black right eye (S26), a second black eye revealed in S27, a swollen lip, a plaster across the nose, an X of band-aids on one cheek and a purple bruise on the other.**

**What the fight choreography (S16–S25) actually shows landing on his face or head:**

| Shot | What happens to the teen |
|---|---|
| S16 | Shoved sideways into a locker door, twice (body and shoulder, bounce) |
| S17 | Backpack dropped on his head; two light pats on the cheek |
| S19 | He shoves the bully (he is the one who makes contact) |
| S21 | Duck: the bully's fist **misses** and dents a locker; the teen's weak jab taps the bully's chin; no hit on the teen |
| S22 | Headlock and noogie: knuckles drill the **top of his head**; cheeks squish; hair stands up. Released, dizzy |
| S23 | Nothing lands |
| S24 | A one-finger flick on the **forehead** |
| S25 | Rigid, tips over "like a plank", lands flat (the text does not say face-down or face-up) |

**No shot shows or explains a blow to the eyes, the lip, the nose or either cheek.** The injuries in S26–S28 are far larger than anything the choreography shows. The storyboard itself says the bruises "communicate the outcome with no explanation" (S26), so this may be a deliberate cartoon exaggeration, but it is not stated as one, and the narrator calls it "beaten up pretty badly".

**This design does not invent a definitive explanation.** The options below are for the creative director to choose between; the design works with any of them:

| Option | What it would mean for the story/storyboard | Impact on this design |
|---|---|---|
| A. Accept as deliberate cartoon exaggeration (the injury is the joke, not a record of the fight) | No change | None |
| B. Specify in S25 that the plank fall is face-down | One-line storyboard note; explains nose, lip and eyes at once, not necessarily the cheeks | Bruise layers unchanged |
| C. Add one more hit to the fight (a beat in S22 or S25) | Storyboard change; runtime impact | Bruise layers unchanged |
| D. Reduce the injuries to match what is shown (for example forehead mark, one eye, a bump) | Storyboard change in S26–S28 | Use level B1 below |
| E. Something else the creative director prefers | | |

**How the design stays flexible.** Every injury is a **separate toggleable layer** on a clean teen head, so the creative director can move up or down the scale without redrawing:

| Level | Layers on | Maps to |
|---|---|---|
| B0 | None | Clean teen (S10–S25) |
| B1 (minimal) | Forehead mark (matches the S24 flick), flattened cowlick, one band-aid | A reading consistent with only what the fight shows. **Needs a storyboard change** to S26–S28. |
| B2 (as written in V2 Rev 2, **default for this draft**) | Black eye on character's **right** (S26); black eye on character's **left** revealed on 'Pretty badly.' (S27); swollen lip; nose plaster; band-aid X on one cheek; purple bruise on the other; flattened cowlick | Exactly what the storyboard text describes |

`[SUGGESTION]` Provisional sides: band-aid X on the character's **right** cheek (the same side as the first black eye); purple bruise on the character's **left** cheek, partly under the ice pack until S27. The storyboard says only "one cheek" and "the other".

**Layer list (bruised variant):** `I-01` black eye (character's right) · `I-02` black eye (character's left) · `I-03` swollen lip · `I-04` nose plaster · `I-05` cheek band-aid X · `I-06` cheek bruise · `I-07` flattened cowlick (head variant) · props: ice pack (held to character's left eye), juice box with crooked straw. Full detail in the protagonist sheets.

**Related continuity risk:** the swollen lip can be misread as the missing-tooth gap during the S28 grin. Rule: the grin shows the full, gap-free teeth; the swelling is on the **character's left** lip (the lower side of the lopsided grin) so the high right side shows clean teeth. This keeps the gap timeline intact.

### 7.4 Other flagged continuity problems (full list with severity in the QC report)

1. **Two ties in one shot (S36).** The protagonist loosens his **orange** tie and points at the boss's tie. The boss's tie is therefore yellow with a magenta pattern, and the two must be unmistakably different at phone size.
2. **Two hooded or capped figures in the fight (S16–S25).** Teen hoodie (orange, slim, lanky) vs bully hoodie (violet-grey, oversized) plus the cap. Distinguished by colour, size and the cap; never use the same hood silhouette.
3. **Two caps (S19–S25 vs S40).** The bully's off-white cap and the adult's charcoal delivery cap are different shapes (see supporting and protagonist sheets).
4. **The son can read as the protagonist (S42–S44).** After the AGE 72 caption an orange-clad man with a cowlick and a helmet could be mistaken for the protagonist. The son's design uses a two-tone jacket, a different haircut and a broader build to separate them. This is a real risk to test in the animatic.
5. **S53 goggles vs "his eyes must remain visible".** Clear lenses, thin frame, no glare ellipse over the pupils.
6. **S33 panel 2 helmets (and the S47 sepia photo cropped from it).** Both riders are in helmets, which would hide the cowlick and the bob. Design: open-face helmets, cowlick poking through a top vent, bob and earring visible.
7. **S35: the wife "winks" from a framed photo.** The photo bust needs a two-frame wink variant.
8. **Crowd scale.** The S01/S04/S05/S09 crowd are 8-year-olds; S14 and S16–S25 are teens. Two scales of the same silhouette set (scaled copies, not new art).
9. **Teacher is the same person eight years apart (S01–S09 vs S11–S14).** The V2 guide says one design, reused on purpose. Optional "older" variant not designed. See decisions.
10. **The wife is voice-only at 72 (S48, S55).** No live design for her as an older woman exists in the storyboard; see 7.5.

### 7.5 The wife's silver streak
The brief: "silver hair streak from the later family photographs onward". The only later family image in the storyboard is the **family photo (S45)**. The **magazine cover (S44)** and **café photo (S45)** are business images whose date relative to the children is not stated. **Default:** streak **only** on the family photo (and on any future older-wife art). If the creative director wants a live older wife (the V2 risk list already suggests a hand or silhouette in the kitchen), her design is the streak design.

### 7.6 Photo-bust conventions
Photos are cropped from the same character rigs (heads and upper bodies), toned sepia, framed, and wiggle for two frames (S45). Photo busts needed: café opening (couple, giant scissors, signs), wedding (couple), family photo (couple, toddler, baby), desk portrait of the wife with a wink (S34–S35), magazine cover (couple outside the café; reuse the café art), and the sepia bike photo (S33 panel 2 art cropped for S47).

---

## 8. Design quality bar (what "done" would mean for a drawn sheet)
- Black-fill silhouette of each character is distinguishable from every other at about 10% of frame height.
- The four protagonist ages are recognisable as the same person in a silhouette line-up and in a face-only line-up.
- Eyebrow position and tuft read at the smallest expected size (a crowd-sized figure aside).
- No accidental asymmetry changes between sheets (checklist in `STAGE_2_QC_REPORT.md`).
These are tests to run on drawn art. None has been run.

---

## 9. Document map

| File | Contents |
|---|---|
| This file | Scope, conventions, palette, DNA, appearance map, continuity guide, decisions |
| `PROTAGONIST_AGE_DESIGN_SHEETS_DRAFT.md` | Four-age comparison; child, teen (including provisional bruised variant), adult (including delivery), grandfather model sheet specifications |
| `SUPPORTING_CHARACTER_DESIGNS_DRAFT.md` | Wife, bully, teacher, boss, son and daughter, toddler and baby, crowd and coworker silhouettes |
| `EXPRESSIONS_POSES_AND_RIG_BREAKDOWN_DRAFT.md` | Every expression and pose with IDs and shots, rig parts, head/eye/brow/mouth/hand libraries, accessories, special artwork, production asset checklist |
| `STAGE_2_QC_REPORT.md` | Quality-control results against the brief's checklist, verified vs not verified, open issues, approval list |

---

## 10. Design decisions that need the creative director

Every item is a `[SUGGESTION]` in this draft.

| # | Decision | Draft default |
|---|---|---|
| D1 | **How to treat the unexplained facial injuries** (section 7.3) | B2 as written, flexible layers |
| D2 | Skin tones, hair colours, ethnicity: none specified | Placeholders in section 4 |
| D3 | Left/right convention (3.2) | Viewer's side for identity, character's side for S26–S28 injuries |
| D4 | Side and tooth of the gap | Upper front tooth, viewer's right (high side of the grin) |
| D5 | Child's outfit: orange tee under an open school shirt | As stated |
| D6 | Wife's colour scheme (plum) and parting side | Plum; parting on the viewer's left |
| D7 | Son's separation from the protagonist (two-tone jacket, broader build, different haircut) | As in the supporting sheet |
| D8 | Whether the S33 panel 2 helmets are open-face with the cowlick through a vent | Yes |
| D9 | Same teacher eight years apart: keep identical, or add an older variant | Identical |
| D10 | Teacher's and boss's gender: V2 leaves the teacher open; the boss is not specified | Gender-neutral drawing (auburn swept-back hair for the teacher) |
| D11 | Grandfather facial hair: none specified | Clean-shaven |
| D12 | Wife's streak only on the family photo | Yes |
| D13 | Wedding: stubble and outfit | Suit with an orange tie; stubble kept for consistency |
| D14 | Aspect ratio (still open since V1): affects outline weights and crop-safe design | Unresolved; 9:16 assumed only for readability rules |
| D15 | Whether to draw the visual sheets now or after the storyboard is approved | Not drawn |

**These designs are provisional concepts. They are not approved.**
