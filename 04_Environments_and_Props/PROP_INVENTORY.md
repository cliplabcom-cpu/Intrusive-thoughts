# INTRUSIVE THOUGHTS: Prop Inventory (Stage 3A)

**Status:** DRAFT FOR CREATIVE REVIEW. No prop has been drawn. Source: STORYBOARD_V2 (V2 Revision 2) and V2_PRODUCTION_GUIDE section 7.3. Asset IDs, shots and counts come from `05_Visual_Assets/tools/catalog.py` and `shots.py` and are re-checked by `build.py`.

## 1. Rules

1. **A prop gets a PRP ID only if it appears in two or more shots or needs states, sizes or versions.** Anything else is drawn into the scene illustration that needs it (for example the dessert and takeout box on the comic page live in SCN-01). Ten props are used in a single shot (PRP-04, 10, 12, 14, 16, 19, 20, 21, 26, 30); they are kept because you named them or because they carry states.
2. **One drawing per prop, changed by state, not redrawn.** A wrecked cake is a state of the cake; a dented locker is an overlay on the locker.
3. **Detachable character parts** (bully's cap PRP-09, teacher's glasses PRP-05, delivery cap and bag PRP-21) are tracked here but **must match the approved REV2 sheets**. I did not modify any sheet and could not open them in this session: check these three first.
4. **Prop colour never fights a character.** Orange stays with the protagonist and his family. Bags, cups and furniture use neutral or muted colours.
5. **No names or readable writing** on any prop (newspaper, certificates, magazine masthead, plaques).
6. **Every prop that must read at phone size** follows the size rules in `ENVIRONMENT_BIBLE.md` section 6.

## 2. Your priority list and where each item lives

| Priority | Item | Where it is |
|---|---|---|
| Cake, candles, decorations | Cake and 8 candles | PRP-01 (states: whole, flames bending, wrecked) |
| | Bunting, balloons, banner | ENV-01P overlay (removable environment layer, not a prop) |
| | Paper plates | PRP-02 |
| School | Desks | PRP-06 student desk, PRP-07 teacher's desk |
| | Lockers | Environment component of ENV-02, with the ENV-02D dent overlay |
| | Backpack | PRP-08 (hanging, floor, overhead, on head) |
| | Books | PRP-10 |
| | Test paper with red F, exam sheets | PRP-03 |
| Office | Office furniture | ENV-03 plate (desks, cubicle panels); boss report PRP-14 |
| | Stapler | PRP-16 |
| | Mug | PRP-15 (boss, home-his, home-hers) |
| | Cardboard box | PRP-17 |
| Home | Savings jar and notes | PRP-18 (jar levels, table and hero sizes; two note colourways) |
| | Laptop | PRP-19 |
| | Household objects | Sofa PRP-22 (3 versions), lamps PRP-23 (3), blanket PRP-20, ice pack PRP-11, juice box PRP-12; stove, kettle, desk are ENV-04A components |
| Memories | Family photographs | PRP-29 frame set + SCN-PH1 café, SCN-PH2 wedding, SCN-PH3 family, SCN-PH4 sepia bike, SCN-PH5 her portrait, SCN-PH6 son |
| | Trophies and awards | PRP-30 (three sizes, BEST COFFEE hero, plaques); magazine SCN-MAG |
| Motorcycle | Motorcycle | PRP-27 (one drawing, two finishes, eight poses) |
| | Open-face helmet | PRP-28 |
| Grandfather | Newspaper, tea cup, armchair | PRP-26, PRP-25, PRP-24 |

## 3. Props that need multiple states, sizes or versions

| Prop | States | Sizes | Versions |
|---|---|---|---|
| PRP-01 Cake | whole, flames bending, wrecked (2 smear frames + final) | wide, profile, face-level crops | none |
| PRP-03 Papers | blank, mid-air, hero F test paper | hero (S11) and normal | none |
| PRP-05 Glasses | on face, flying, on ledge | none | must match REV2 |
| PRP-06 Desk | clean, with exam sheet | foreground-edge version for S07 | decision pending: one size for both ages (default) |
| PRP-08 Backpack | hanging, floor, overhead, on head | none | none |
| PRP-09 Cap | on head, spinning, floor, in hand | none | must match REV2 |
| PRP-11 Ice pack | held, lowered, in lap | none | none |
| PRP-13 Plant | in cup, pot, stone pot | **tiny, small, huge** | none |
| PRP-14 Report | on desk, close-up with signature | full and close-up | none |
| PRP-15 Mug | none | none | boss, home-his, home-hers (colourways) |
| PRP-17 Box | carried, on lap | none | none |
| PRP-18 Jar | empty, partial, full | table and **hero keepsake** | with brass $ plate (S45) |
| PRP-22 Sofa | none | family, apartment, premium | **3 versions** |
| PRP-23 Lamp | none | none | **3 versions** |
| PRP-25 Teacup | held, on side table | none | none |
| PRP-27 Motorcycle | parked, mount, riding, wheelie, vertical, upside-down, distant | tiny-in-window and full | **old scuffed / gleaming** finishes |
| PRP-28 Helmet | on seat, under arm, on hook, on head (goggles up / down), rolling | none | none |
| PRP-29 Frames | empty, with photo | desk, wall x3, side-table, sill, magazine | one moulding family |
| PRP-30 Trophies | none | **three sizes + hero** | none |

## 4. Props with story echoes (draw them so the echo is visible)

| Echo | Where |
|---|---|
| Plant tiny to small to huge | S29 to S34 to S42 |
| Jar S40, S41, S45 | same drawing, three dressings |
| Bike S33 (old), S47 (photo), S42+ (new) | one drawing, finish swap, sepia wash for the photo |
| Helmet seat, hook, head, verge | S43, S44, S50, S51, S57 |
| WHAP! lettering | S11 and S34 use the same file |
| Baby scream pose | S08 and the family photo |
| BEST COFFEE | boss rant S36, trophy and magazine S44 |
| Red F test paper | planted S11, echoes in the boss's red-circled report S34 |

## 5. Generated table (from `catalog.py` and `shots.py`)

| ID | Prop | Needs | Shots | Notes |
|---|---|---|---|---|
| PRP-01 | Birthday cake with eight candles | states, sizes | S01, S03, S04 | States: whole, flames bending, wrecked (2 smear frames + final). Sizes: wide (S01), profile (S03), face-level (S04). |
| PRP-02 | Paper plates (stack and held) | single | S01, S04 | Held by teacher in S01 and S04. One drawing. |
| PRP-03 | Exam sheets and test papers | states, sizes | S05, S09, S11 | States: blank exam sheet (S05), mid-air papers (S09), hero test paper with red F (S11, hero size). |
| PRP-04 | Chalk (whole / snapped) | states | S09 | S09 only. Two states. |
| PRP-05 | Teacher glasses (detached rig part) | states | S13, S14 | Character-rig part tracked here. States: on-face (rig), flying (S13), on board ledge (S14). Must match the approved REV2 teacher. |
| PRP-06 | School student desk and chair | states, sizes, versions | S05, S07, S09, S10, S11, S14 | One size for both ages (same room, match frame). States: clean, with exam sheet. Foreground-edge version for S07. |
| PRP-07 | Teacher's desk | single | S01, S03 | S01, S03, S04. Cake sits on it. One drawing. |
| PRP-08 | Teen backpack | states, sizes | S15, S16, S17, S19, S21, S22, S23, S25, S26 | States: hanging / standing, on floor, held overhead, on head. One size. Orange accent stays with the character, bag is a neutral colour. |
| PRP-09 | Bully cap (detached rig part) | states | S16, S17, S19, S21, S22, S23, S25 | States: on head, in flight (spin), on floor, in hand. Must match the approved REV2 bully. |
| PRP-10 | Books (stack and fluttering) | states | S16 | S16 only. Stack plus 3 flutter poses. |
| PRP-11 | Blue gel ice pack | states | S26, S27, S28 | States: held to eye, lowered, in lap. Same drawing as S26-S28. |
| PRP-12 | Juice box with crooked straw | states | S28 | S28 only. States: raised, lowered. |
| PRP-13 | Plant (3 sizes: tiny, small, huge) with cup, pot and stone-pot variants | sizes, versions | S29, S30, S31, S32, S33, S34, S35, S36, S37, S38, S39, S41, S42 | Sizes only grow: tiny S29-S33, small S34-S41, huge S42+. Tiny + paper cup (S29), small in pot, huge in stone pot. Same leaf shape at all sizes. |
| PRP-14 | Boss report (full page and signature close-up) | states, sizes | S34 | States: on desk, snap-zoom close-up with bold signature scribble + SIGNED tag. Signature must read at phone size. |
| PRP-15 | Mug (boss office mug, two home mugs) | versions | S34, S36, S41 | Same shape, three colourways: boss, home-his, home-hers. |
| PRP-16 | Stapler | states | S37 | S37 only. States: on desk, falling. |
| PRP-17 | Cardboard box (carried: plant + photo inside) | states | S38, S39 | S38, S39. States: carried, on lap. |
| PRP-18 | Savings jar and notes | states, sizes, versions | S40, S41, S45 | Jar levels: empty, partial, full. Sizes: table (S40, S41) and hero keepsake with brass $ plate on a shelf (S45). Notes: two colourways [SUGGESTION: one colour per partner]. |
| PRP-19 | Laptop (her desk) | single | S40 | S40 only, closed and open. Flat screen, no glow gradient. |
| PRP-20 | Shared blanket | single | S40 | S40 final frame. One drawing, rises and falls. |
| PRP-21 | Delivery cap and bag (costume prop) | single | S40 | S40 only. Must match the REV2 adult. |
| PRP-22 | Sofa (three versions: family, apartment, premium) | sizes, versions | S26, S27, S39, S40, S46 | Same position on the skeleton at every stage. Sizes: family (3-seat, worn), apartment (compact), premium (large, designer). |
| PRP-23 | Lamp set (family lamp, shelf lamp, designer lamp) | single | S26, S27, S45, S46 | Three drawings, same placement logic. Warm light shape is a flat overlay, not a gradient. |
| PRP-24 | Armchair (premium) | single | S46, S48 | S46, S48. Matching tone with the premium sofa. |
| PRP-25 | Teacup and saucer | states | S46, S48 | States: held, on side table. |
| PRP-26 | Newspaper | states | S46 | S46 only. States: held open, rustle. No readable headline needed (no names). |
| PRP-27 | Red motorcycle (one drawing, two finishes) | states, versions | S33, S42, S43, S46, S48, S51, S52, S54, S55, S56, S57 | Finishes: old scuffed (S33 panel 2) and gleaming son's (S42 on). Poses: side parked, 3/4 parked, mount, riding, wheelie, vertical, upside-down, tiny-in-window. Parts: front wheel group, rear wheel group, body, seat. |
| PRP-28 | Open-face helmet with goggles | states | S43, S44, S50, S51, S52, S53, S54, S55, S57 | States: on seat, under arm, on hook, on head (goggles up / down), rolling. One drawing. Too-small is a character gag, not a second helmet. |
| PRP-29 | Photo frame set (desk, wall x3, side-table, sill, magazine frame) | sizes | S34, S35, S38, S39, S44, S45, S47, S48 | One moulding family, 5 sizes. Photos are swapped in as SCN-PH layers. |
| PRP-30 | Trophies and awards set | sizes | S44 | Three trophy sizes, hero BEST COFFEE trophy, plaques. Cabinet itself is part of ENV-04W. |
