# INTRUSIVE THOUGHTS: Environment Design Bible (Stage 3A)

**Status:** DRAFT FOR CREATIVE REVIEW. Nothing here is approved and no final environment art exists.
**Basis:** STORYBOARD_V2 (V2 Revision 2) and V2_PRODUCTION_GUIDE. The REV2 character sheets are approved. They were first unreachable; later in the session I opened the cast lineup (sheet 12), the protagonist four-age sheet (03) and the REV2 README and checked palette and heights (`05_Visual_Assets/OPEN_DECISIONS.md`, item 1). The other sheets (01, 02, 04-11, 13) were **not opened**. The colour numbers are measured from the sheet's printed hex values, not from the pixels.
**Companions:** `BG1_Classroom.md`, `BG2_Corridor.md`, `BG3_Office.md`, `BG4_Home.md`, `BG5_Exterior.md`, `PROP_INVENTORY.md`, concept boards in `concepts/`.

---

## 1. What the environments have to do

1. **Stay out of the characters' way.** Orange belongs to the protagonist and his family (REV2: the son wears a large orange vest, the daughter an orange scarf). Environments never use saturated orange, so they read in silhouette. The red motorcycle must stay clearly red beside the son's orange (G1 check, BG5).
2. **Be reusable.** 60 shots, 5 backgrounds. Every shot is a crop of a master plate plus removable overlays. Nothing is painted twice.
3. **Tell the story by objects.** The wealthy house (BG4, BG5) carries the whole success story with no narration: trophies, magazine, jar, three photographs, the motorcycle, the helmet on its hook.
4. **Survive a phone.** Anything the audience must read is large, high contrast and bold (section 6).

## 2. Style rules (apply to every plate)

| Rule | Specification |
|---|---|
| Medium | 2D comic-style. Flat colour shapes plus bold ink. No 3D, no photo textures, no noise. |
| Outlines | Bold and consistent. At the 3840 x 2160 master: contour 10 px, interior 6 px, small detail 4 px. One ink colour (`#1B1B1F`), never coloured lines. |
| Shading | Limited cel shading: ONE shadow tone per colour, hard-edged, about 18-22% darker than the base. Light comes from upper left in interiors; exteriors follow the time of day (section 4). |
| Gradients | None. No soft shadows, blurs, glows or fades. Light is shown with flat shapes and flat colour swaps. |
| Cyan | **Reserved.** Cyan halftone appears only inside thought-burst layers (`THT-xx`). No environment, prop, effect or field may contain cyan. Window glass is a pale warm grey-blue (`#CFE0E6`, low saturation) and is checked by script. |
| Orange | Reserved for the protagonist's accent (hoodie, tie, cardigan) and the family's orange accent. Wood tones stay brown. |
| Red | Used sparingly: the motorcycle, the red F, the SUSPENDED stamp. Environments stay desaturated around the bike so it is the first read in S42. |
| Halftone | Reality may use a **neutral** halftone for colour fields and the S08 shockwave. The cyan halftone tile is loaded only inside THT layers. |
| Palette | Colours on the concept boards are **provisional** and must be matched to the approved REV2 sheets during asset preparation. |

## 3. Master plate, crops and the aspect-ratio dependency

- **Master canvas: 3840 x 2160 (16:9).** Every plate is drawn on it so any crop stays at least 1080p. A 9:16 delivery window cut from the same master is about 1215 x 2160, which scales cleanly to 1080 x 1920.
- Long plates (BG3 office: 2.5 frames wide; BG4 wealthy strip: 6 frames wide and 1.39 frames tall; BG5 road: tiling) are drawn at the same height so the camera can track.
- **Crops, not new drawings.** Each environment document lists crop codes (C1, C2 ...). A close-up is a scaled crop of the master with detail layers swapped in, never a new background.
- **Aspect ratio is still undecided** (V2_CREATIVE_CHANGES decision 8). I did not choose it. The shot matrix flags how each shot's staging would survive a 9:16 window: **20 OK, 16 need a pan inside the shot, 24 need their own vertical composition.** Those are my estimates, not measurements. The recommendation is to decide the ratio before any final plate is generated (`OPEN_DECISIONS.md`, item 3).

## 4. Layers, parallax and lighting

### 4.1 Standard layer stack (every plate)

| Layer | Content | Default parallax speed |
|---|---|---|
| L0 | Sky / far distance | 0.1x |
| L1 | Back wall / far architecture | 0.3x |
| L2 | Mid background (crowd, far furniture) | 0.6x |
| L3 | Main stage plane (where characters act) | 1.0x |
| L4 | Foreground (desk edge, hook, hedge, plant pot) | 1.3-1.5x |
| OV | Removable overlays (party, dent, helmet on hook, caption-safe items) | follows its parent |
| LT | Lighting: one flat tint layer and one flat shadow-shape layer per variant | follows L3 |

Characters and animated props sit **between L3 and L4** so a foreground element can cross in front of them. Parallax speeds above are starting values to test in the animatic, not tested values.

### 4.2 Lighting and colour variants (palette sets, not repaints)

| Set | Use | Method |
|---|---|---|
| P-DAY | Default: classroom, corridor, office, house front | Base palette |
| P-INT-WARM | Home interiors, wealthy hall | Flat warm tint layer + lamp-shape overlays |
| P-DUSK | S40 apartment door (he leaves at dusk) | Flat cool-warm tint, window colour swap |
| P-DAWN | S41 apartment | Flat pale-gold tint, window swap, mugs lit |
| P-LOWSUN | S52 road | Sky swap, long flat shadow shapes |
| P-SUNSET | S54-S58 road and verge | Sky + hills + verge swaps |

One tint layer is one flat colour at a fixed opacity. That is not a gradient. Each variant is produced by swapping the palette and switching two layers, so a plate is paid for once.

## 5. Continuity rules that cross environments

1. **Age match-frame (S09 to S10):** BG1 crop C1 holds the corner at screen-left in both shots. Same framing, taller boy.
2. **Bully staging (S16-S25):** teen screen-left, bully screen-right, camera never crosses. The plate is symmetrical enough that no art is mirrored.
3. **The plant only grows:** tiny (S29-S33), small (S34-S41), huge (S42+). The huge plant sits in the same frame position as the small one at the end of S41.
4. **One home skeleton.** Floor line, door at the far left of the entry bay, window at the right of the living bay, sofa centred in the living bay. Family home, apartment and wealthy house are dressings of it.
5. **The motorcycle:** one drawing, two finishes (old scuffed in S33, gleaming son's from S42). Same model in the S47 photograph.
6. **The helmet:** son lifts it off the seat (S43), hangs it on the hook (S44), grandfather takes it (S50), wears it (S51-S56), it rolls on the verge (S57).
7. **The jar:** S40, S41 and, as a keepsake with a brass $ plate, S45. One drawing, three dressings.
8. **Photographs are sepia-washed and framed; live action never is.**
9. **No names** on any sign, caption, certificate, magazine masthead or newspaper.
10. **Door direction:** the child's exterior door opens at the right edge of the frame (S43); the interior hall door is at the left of the entry bay and closes behind the camera (S44). The track moves left to right throughout.

## 6. Phone-size readability rules

Carried from V2_PRODUCTION_GUIDE 6.1 and applied to the plates. They are my rules of thumb and have **not been tested on a phone**; the animatic is where they are tested.

| What must read | Rule |
|---|---|
| Hero trophy (BEST COFFEE) | At least 1/5 of frame width, bold text |
| Magazine headline | Letters at least 1/20 of frame height, three words |
| Each framed photo | About 70% of frame width, one subject per frame |
| House front | At least 2/3 of frame width |
| Bike | Large enough to read red and chrome |
| Signature on the report | Heavier than any other mark on the page, with a SIGNED tag |
| Any lettering | Letters at least 1/20 of frame height |

The concept boards were drawn to these sizes and re-checked after rendering (several first drafts broke them and were corrected; see the QC report).

## 7. Environment summary

| ID | Environment | Shots | Plate | Variants | Notes |
|---|---|---|---|---|---|
| ENV-01 | BG1 Classroom | 10 | 1 frame | party overlay, test-day X1 / X2 | Corner at screen-left |
| ENV-02 | BG2 Corridor | 10 | 1 frame | dented-locker overlay | One plate for the whole fight |
| ENV-03 | BG3 Office | 8 | 2.5 frames wide | desk dressing states | S30 and S38 are pans |
| ENV-04 | BG4 Home | 12 | skeleton | family / apartment / wealthy dressings | Wealthy strip is 6 bays |
| ENV-05 | BG5 Exterior | 9 | house plate + road set + verge crop | day / low sun / sunset | Window view reuses the driveway layers |

BG1-BG5 cover 49 shots; 11 shots use flat colour fields (no environment art). Counts match STORYBOARD_V2 Appendix A and are verified by script (`05_Visual_Assets/tools/build.py`).

## Stage 3B amendments (2026-12-13): pending your approval where marked

Approved direction is unchanged. These are technical rules from the pilots (`PARALLAX_PILOT_REPORT.md`, `SCALE_VALIDATION.md`, `VERTICAL_CROP_GUIDE.md`).

1. **Format:** 16:9 master, 9:16 delivered from guides (decision resolved). A 9:16 window of full height is 607 px of the 1920 px master.
2. **Scale budget (px per metre, 1080p; x2 for 4K):** classroom 240, corridor 330, office 250, home 240, house wide 90, road 180, macro photo wall 1400. Adult protagonist = 1.75 m (my assumption). Environment elements within +-15% of the norm table in `SCALE_VALIDATION.md`.
3. **Hero-prop rule (pending):** trophy, magazine, plant and similar story props may be exaggerated up to about 3x, declared in the prop table and consistent in every shot.
4. **Layer width rule:** a layer of speed s is at least frame + s x camera travel + 2 x 40 px wide. Not "every layer the full plate width".
5. **Contact rule:** anything standing or hanging on a surface uses that surface's speed and zoom gain. A faster nearer surface carries its own contact objects.
6. **Placement rule:** foreground layers stay out of the character lane and every key staging box.
7. **Overscan:** plates used with shake, punch-in or whip carry 106% (60 px per side at 1080p).
8. **Roll rule:** a shot with camera roll gets roll-safe plates covering a disc of radius half the frame diagonal (about 1101 px).
9. **Walk rule:** walk shots are planned in metres and seconds first; 1.4 m/s is a walk, 3.3 m/s is the limit I use for a cartoon stride.
10. **Vertical rule:** key content within 607 px at the shot's zoom, or the shot is on the RECOMPOSE list; GFX get 9:16 variants.
11. **Proposed asset (pending):** ENV-04M macro photo wall, ppm 1400. The asset register still says 100 assets; I have not rebuilt it.
