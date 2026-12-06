# INTRUSIVE THOUGHTS: Expressions, Poses and Rig Breakdown (with Production Asset Checklist)
**Status:** DRAFT / FOR CREATIVE REVIEW. **Not approved.** Provisional, based on the unapproved V2 Revision 2 storyboard (commit `066efdb`).
**Image sheets in this file: NOT CREATED.** The "sheets" here (including required sheet 10, the supporting-character expression and pose sheet) are written specifications. No image, rig, animation or test has been produced.
Shot IDs (S01–S60) refer to `STORYBOARD_V2.md`. Palette, scale and continuity rules: `STAGE_2_CHARACTER_DESIGN_BIBLE_DRAFT.md`. Character descriptions: `PROTAGONIST_AGE_DESIGN_SHEETS_DRAFT.md`, `SUPPORTING_CHARACTER_DESIGNS_DRAFT.md`. Counts below are **estimates** that must be re-counted against a real animatic (none has been built).

---

## 1. Rig philosophy and global rules

1. **2D cutout, limited animation.** The V2 guide says no shot needs frame-by-frame animation and cutout shots use only 2–4 moving parts. These rigs are built for that: parts rotate and translate; heads, eyes, brows, mouths and hands **swap**.
2. **Never mirror a head.** The protagonist's identity is asymmetric (tuft, higher brow, higher grin side, gap side). Heads are drawn **separately for left- and right-facing views**. Bodies, props and hands (hands carry no identity asymmetry) may be flipped.
3. **One rig per character, many outfits as parts.** Outfit changes (teen clean vs bruised, adult office vs delivery) are overlays or part swaps on the same rig.
4. **Special artwork** is used instead of rigging when a pose or expression is difficult or one-off (section 6). The full-body drawing replaces the rig for that shot.
5. **Photos and silhouettes** are flat swaps, not rigs.
6. **Cyan halftone never appears on any character part.**
7. **No shot should need a character to turn through 360°.** Turns are swaps between a front/three-quarter/side head, with a 2-frame smear.

### 1.1 Legend (Rig method column)

| Code | Meaning |
|---|---|
| HS | Head or face swap (expression drawn on the head library) |
| PR | Part rotation or translation on the cutout rig |
| BP | Full-body pose swap (one drawing replaces the rig for that shot) |
| OV | Overlay (tint, injury layer, smear, sweat, vein, stars) |
| SP | **Special artwork** (see section 6) |
| PH | Photograph bust (flat, sepia-washed, framed) |

`★` marks a **difficult expression or pose that needs special artwork** or an explicit test.

---

## 2. Tier structure

| Tier | Characters | Treatment |
|---|---|---|
| **A: full cutout rig** | `PRO-C`, `PRO-T` (+ `PRO-T-BRZ` overlay set), `PRO-A` (+ `PRO-A-DEL` overlay), `PRO-G`, `WIFE`, `BUL`, `TCH`, `BOS` | ~16-part rig; full head, eye, brow, mouth and hand libraries; walk cycles where the storyboard needs them |
| **B: simple rig** | `SON`, `DAU` | ~10 parts (head, torso, two arms, two legs, plus the helmet); 4-frame walk cycle; two expressions each |
| **C: flat art** | `TOD`, `BAB`, photo busts, `CRD`, `CWK` | Single drawings, two-frame wiggles, flat swaps |

---

## 3. Expression and pose references (master tables)

The IDs and names below are the same IDs and names used in the model sheets. Shots are from `STORYBOARD_V2.md`.

### 3.1 Protagonist, child (`PRO-C`)

| ID | Name | Shots | Rig | Notes |
|---|---|---|---|---|
| `C-E01` | Polite closed-mouth smile | S01 | HS | Neutral |
| `C-E02` | Wide-eyed, pupils dilated, brows ping up | S02 | HS | ECU on eyes and brows |
| `C-E03` | Devilish grin, eyes slid to camera | S03 | HS | |
| `C-E04` | Frosted lopsided gap-tooth grin | S04, S60 | SP ★ | **Key art, reused in S60**; must align with `G-E13` for the dissolve |
| `C-E05` | Blank / perfectly still | S05 | HS | Frosting smear overlay on the cheek |
| `C-E06` | Darting eyes + sweat drop | S06 | HS | Eye states plus sweat overlay |
| `C-E07` | Strain: puffed cheeks, red tint, bulging eyes | S07 | HS+OV | FLUSH-RED overlay; 2-pose vibrate swap at 12 fps |
| `C-E08` | Quivering open oval mouth | S07 | HS | Last 0.5 s of S07 |
| `C-E09` | Scream, eyes shut, hair blown back | S08 | SP ★ | Full-frame mouth with radial lines; **also the model for `BAB-E01`** |
| `C-E10` | Tiny proud smirk (profile) | S09 | HS | Right-facing profile |
| `C-P01` | Polite stand, hands clasped | S01 | BP | Neutral standing pose |
| `C-P02` | Lean-in profile | S03 | BP | Flames bend toward him |
| `C-P03` | Face-first dive, cake impact | S03 | SP ★ | Two smear frames, one white impact frame |
| `C-P04` | Seated still, hands flat on desk | S05 | BP | |
| `C-P05` | Seated strain, fists white-knuckled on desk edge | S07 | BP+OV | Whole-body vibrate |
| `C-P06` | March (4-frame walk cycle) | S09 | PR | Cutout walk |
| `C-P07` | Corner stand, back to camera, with profile head turn | S09, S10 | BP+HS | The S09 → S10 match frame |

### 3.2 Protagonist, teen (`PRO-T`, `PRO-T-BRZ`)

| ID | Name | Shots | Rig | Notes |
|---|---|---|---|---|
| `T-E01` | Bored side-glance, lopsided smirk | S10 | HS | |
| `T-E02` | Chin-up unimpressed | S11 | HS | |
| `T-E03` | Eyes narrow, brow twitch, slow lopsided grin | S12 | HS | ECU; 3 sub-states |
| `T-E04` | Smug (arms-crossed bench) | S15 | HS | |
| `T-E05` | "Oh no" dawning | S15 | HS | 2-pose swap over a 1.0 s hold |
| `T-E06` | Sweat-drop frozen after swing | S14 | HS+OV | |
| `T-E07` | Blank, then tired | S16 | HS | |
| `T-E08` | Hop strain / miss | S17 | HS | |
| `T-E09` | Eye-twitch under the backpack | S17 | HS | Backpack straps over the eyes; left eye twitch |
| `T-E10` | Fed-up sag | S18 | HS | ECU |
| `T-E11` | Narrowed eyes | S18 | HS | |
| `T-E12` | One brow drops + vein | S18 | HS+OV | Vein mark overlay |
| `T-E13` | Resolved, tight nod | S18 | HS | |
| `T-E14` | Eyes shrink to dots | S21 | HS | |
| `T-E15` | Pop-up relieved grin | S21 | HS | |
| `T-E16` | Frozen smile | S21 | HS | |
| `T-E17` | Squished-cheek headlock | S22 | SP ★ | Part of the combined headlock art |
| `T-E18` | Dizzy spirals | S22 | HS+OV | Spiral overlay |
| `T-E19` | Determined wobble, fists up | S23 | HS | |
| `T-E20` | Cross-eyed + small 'o' | S24 | SP ★ | Forehead ECU with the finger and impact ring |
| `T-E21` | Stars, flat KO | S25 | HS+OV | Star loop overlay |
| `T-E22` | B-neutral miserable stare to camera | S26 | HS+OV | Injury layers `I-01` to `I-07` |
| `T-E23` | Slow one-eye blink | S26 | HS | Only the visible eye blinks (ice pack covers the other) |
| `T-E24` | Eyes flick sideways | S27 | HS | |
| `T-E25` | Straw sip, hollow cheeks | S28 | HS | |
| `T-E26` | Painful lopsided grin forming | S28 | SP ★ | Three poses; **must show full gap-free teeth despite the swollen lip** |
| `T-E27` | Wince, eye squeeze, grin stays | S28 | HS | |
| `T-P01` | Corner stand facing the wall, hand in hoodie pocket | S10 | BP | Neutral standing pose |
| `T-P02` | Head turn toward camera | S10, S11 | HS | Slow turn |
| `T-P03` | Spin-round swing, silhouette only | S13 | SP | Shadow of the arm on the wall; **no contact shown** |
| `T-P04` | Raised hand frozen | S14 | BP | |
| `T-P05` | Bench sit, arms crossed | S15 | BP | |
| `T-P06` | Locker bounce (2 poses, squash and stretch) | S16 | BP | |
| `T-P07` | Stacking books | S16 | PR | |
| `T-P08` | Hop-for-backpack (2-pose loop) | S17 | BP | 6 fps loop |
| `T-P09` | Slump with backpack on head | S17 | BP | |
| `T-P10` | Step-and-plant, palms out | S19 | BP | |
| `T-P11` | Held contact pose (palms on the bully's chest) | S19 | BP+OV ★ | Key pose, 0.3 s hold, impact burst |
| `T-P12` | Standing, hands half raised | S21 | BP | Key pose A |
| `T-P13` | Duck | S21 | BP | Key pose B |
| `T-P14` | Pop-up with weak jab | S21 | BP | Key pose D |
| `T-P15` | Headlock victim, running legs (2-pose loop) | S22 | SP ★ | **Combined art with `B-P13`** |
| `T-P16` | Dizzy stagger | S22 | PR | |
| `T-P17` | Boxer wobble (2 poses) | S23 | BP | |
| `T-P18` | Rigid wobble back | S25 | BP | |
| `T-P19` | Plank fall | S25 | BP | Smear, one bounce |
| `T-P20` | Flat KO, stars orbiting | S25 | BP+OV | |
| `T-P21` | Sofa sit, ice pack to eye | S26 | BP ★ | Character's left eye covered; bruise layers visible |
| `T-P22` | Ice pack lowering (2 poses) | S27 | BP | Reveals `I-02` |
| `T-P23` | Juice-box sip | S28 | BP | Crooked straw |
| `T-P24` | Ice pack slides out and plops | S28 | BP | |

### 3.3 Protagonist, adult (`PRO-A`, `PRO-A-DEL`)

| ID | Name | Shots | Rig | Notes |
|---|---|---|---|---|
| `A-E01` | Content watering, soft smile | S29 | HS | Neutral |
| `A-E02` | Shock, wide eyes at overpour | S29 | HS | |
| `A-E03` | Nervous freeze 'nope' | S30 | HS | **Nervousness** |
| `A-E04` | Resolved stride | S30 | HS | |
| `A-E05` | Forced-casual nervous-cool | S31 | HS | **Nervousness** |
| `A-E06` | Elbow-slip embarrassed wince | S31 | HS | **Embarrassment** |
| `A-E07` | Shock to joy | S32 | HS | **Excitement** |
| `A-E08` | Sweat, spilled-soup embarrassment | S33 | HS+OV | **Embarrassment**; comic-page panel 1 |
| `A-E09` | Wide grin riding | S33 | HS | Panel 2 |
| `A-E10` | Spoon-clash smile | S33 | HS | Panel 3 |
| `A-E11` | Content on the couch | S33 | HS | Panel 4 |
| `A-E12` | Calm shock | S34 | HS | |
| `A-E13` | Eyes slide to the signature | S34 | HS | Pupils only |
| `A-E14` | Twitch, jaw tight | S35 | HS | **Anger** (building) |
| `A-E15` | Rant anger, tuft up | S36 | SP ★ | **Anger**; tuft stands taller; mouth-flap set |
| `A-E16` | Smug on the desk | S37 | HS | Still smiling |
| `A-E17` | Rock-star nod, grin fades | S38 | HS | 2-pose swap |
| `A-E18` | Slumped blank | S39 | HS | **Exhaustion** |
| `A-E19` | Deadpan | S39 | HS | |
| `A-E20` | Asleep | S40 | HS | **Exhaustion** |
| `A-E21` | Glazed café-dream grin | S41 | HS | **Excitement** |
| `A-P01` | Watering and overpour | S29 | PR | Water gush overlay |
| `A-P02` | Half-rise, sit, hug plant | S30 | PR | Hesitation gag |
| `A-P03` | Plant-shield stride (walk cycle) | S30 | PR | Tracking shot |
| `A-P04` | Forced-casual lean, elbow slip | S31 | BP | |
| `A-P05` | Plant-overhead joy pump | S32 | BP | Water splash |
| `A-P06` | Comic page panel 1: candlelit date table | S33 | SP | Couple art with `W-P03` |
| `A-P07` | Comic page panel 2: on the old red motorcycle | S33, S47 | SP | **Reused cropped as the S47 sepia photo**; open-face helmet, tuft through the vent |
| `A-P08` | Comic page panel 3: foreheads together, one dessert | S33 | SP | |
| `A-P09` | Comic page panel 4: couch, feet up | S33 | SP | Plant bigger on the shelf |
| `A-P10` | Desk stand, calm shock | S34 | BP | |
| `A-P11` | Chair-crash rise and leap onto the desk | S36 | PR | |
| `A-P12` | Desk-top point at the boss's tie | S36 | SP ★ | Tie loosened; **two ties on screen** (see QC) |
| `A-P13` | Walk-out with the box | S38 | PR | Plant and her photo in the box |
| `A-P14` | Sofa slump with the box | S39 | BP | |
| `A-P15` | Delivery walk-out with the bag | S40 | BP | `PRO-A-DEL`; split-screen left half |
| `A-P16` | Cooking at the stove | S40 | BP | |
| `A-P17` | Asleep under the shared blanket | S40 | SP | Shared with `W-P11`; one drawing of two sleepers |
| `A-P18` | Dawn mug sit | S41 | BP | |
| `A-P19` | Hand over the jar | S41 | BP | Hand over hers; shared art with `W-P13` |
| `A-B01` | Photo bust: café opening | S44, S45 | PH | Couple with the giant scissors; also the magazine cover art |
| `A-B02` | Photo bust: wedding | S45 | PH | Suit, orange tie or pocket square |
| `A-B03` | Photo bust: family photo | S45 | PH | Grey at the temples |

### 3.4 Protagonist, grandfather (`PRO-G`)

| ID | Name | Shots | Rig | Notes |
|---|---|---|---|---|
| `G-E01` | Content, eyes half closed (tea) | S46 | HS | **Happiness**; neutral |
| `G-E02` | Nostalgia: eyes drift, mouth corners lift | S47 | HS | **Nostalgia**; eyes also reflected faintly in the photo glass |
| `G-E03` | Amazed, brows up | S48 | HS | |
| `G-E04` | Innocent look + lopsided grin | S48 | HS | **Mischief** |
| `G-E05` | Grin spreads, tiny nod | S49 | HS | **Mischief**; ECU, 3 states |
| `G-E06` | Cheeks squished by the too-small helmet | S50 | HS ★ | Helmet part pressing the cheeks |
| `G-E07` | Huge grin, goggles up | S51 | HS | **Happiness** |
| `G-E08` | Huge grin, hair streaming | S52 | HS | **Happiness** |
| `G-E09` | Eyes behind clear-lens goggles, lopsided grin | S53 | SP ★ | **Eyes must stay visible behind the goggles** |
| `G-E10` | Grin freezes, pupils shrink | S55 | HS | **Shock** ("oh no" 2-pose swap) |
| `G-E11` | Eyes closed, calm half-smile | S58 | HS | Slow push-in; leaf overlay |
| `G-E12` | Smile with tooth (before the pop) | S59 | HS | Tooth is a separate part |
| `G-E13` | Gap-toothed lopsided grin | S59, S60 | SP ★ | **Only after the tooth pops**; matches `C-E04` |
| `G-P01` | Armchair, tea and newspaper | S46 | BP | Neutral pose (seated) |
| `G-P02` | Half-rise at the window, setting down the tea | S48 | PR | |
| `G-P03` | Hall: lifts helmet, knee crack, stuffs helmet on | S50 | PR | |
| `G-P04` | Mount: swing leg, pat tank, thumb the start button | S51 | PR | Rotation about the bike |
| `G-P05` | Riding, seated | S52 | BP | Side tracking |
| `G-P06` | Wheelie lean-back, arms stretched | S54 | PR | |
| `G-P07` | Wheelie vertical hang, "oh no" | S55 | PR ★ | Rotation about the rear wheel; goes off-screen S56 |
| `G-P08` | Lying motionless on the grass | S58 | BP | S57 has only the bike and helmet; S56 has no character |

### 3.5 Partner / wife (`WIFE`)

| ID | Name | Shots | Rig | Notes |
|---|---|---|---|---|
| `W-E01` | Hair-flip passing, serene | S29 | HS | Sparkle overlay |
| `W-E02` | Eyebrow up, appraising | S31 | HS | |
| `W-E03` | Amused, dry warm smile | S31 | HS | Neutral |
| `W-E04` | Laughing behind hand | S33 | HS | Panel 1 |
| `W-E05` | Eyes shut, hanging on | S33 | HS | Panel 2 |
| `W-E06` | Smiling, spoon-clash | S33 | HS | Panel 3 |
| `W-E07` | Content, stealing food | S33 | HS | Panel 4 |
| `W-E08` | Warm teasing | S39 | HS | |
| `W-E09` | Snort-laugh | S39 | HS | |
| `W-E10` | Focused at laptop | S40 | HS | |
| `W-E11` | Tired, rubbing eyes | S40 | HS | |
| `W-E12` | Asleep | S40 | HS | |
| `W-E13` | Head tilt, noticing | S41 | HS | |
| `W-E14` | Intimate whisper | S41 | HS | |
| `W-E15` | Photo wink | S35 | PH | Two-frame wink on the framed desk photo |
| `W-P01` | Passing walk with sparkle | S29 | PR | Background walk |
| `W-P02` | Seated at desk | S31 | BP | |
| `W-P03` | Comic page: date table (panel 1) | S33 | SP | |
| `W-P04` | Comic page: on the bike behind him (panel 2) | S33 | SP | Plum helmet; shared art with `A-P07` |
| `W-P05` | Comic page: foreheads together, one dessert (panel 3) | S33 | SP | |
| `W-P06` | Comic page: couch, in his hoodie (panel 4) | S33 | SP | **Wears his orange hoodie** |
| `W-P07` | Sofa lean, head on his shoulder | S39 | BP | |
| `W-P08` | Drops bag and sits | S39 | PR | |
| `W-P09` | Working at the laptop | S40 | BP | Split-screen right half |
| `W-P10` | Rubbing eyes over spreadsheets | S40 | BP | |
| `W-P11` | Asleep under the shared blanket | S40 | SP | Shared with `A-P17` |
| `W-P12` | Dawn robe walk-in | S41 | PR | |
| `W-P13` | Hand on the jar | S41 | BP | |
| `W-B01` | Photo bust: café opening | S44, S45 | PH | With the giant scissors; also the magazine cover art |
| `W-B02` | Photo bust: wedding | S45 | PH | |
| `W-B03` | Photo bust: family photo | S45 | PH | **Silver streak (the only appearance)** |
| `W-B04` | Photo bust: desk portrait | S34, S35, S38 | PH | Soft focus; wink is `W-E15` |

### 3.6 Bully (`BUL`)

| ID | Name | Shots | Rig | Notes |
|---|---|---|---|---|
| `B-E01` | Default permanent smirk | S16–S25 | HS | Viewer's-left smirk; neutral |
| `B-E02` | Lazy shoulder-shaking laugh | S16 | HS+PR | |
| `B-E03` | Cry-baby mime face | S17 | HS | Fists at the eyes |
| `B-E04` | Mid-laugh, head back, unaware | S19 | HS | |
| `B-E05` | Surprise: eyes bulge, mouth drops | S19 | HS | |
| `B-E06` | Stare down at own chest, slow blink | S20 | HS | MCU; cap-less head; hair sticking up |
| `B-E07` | Disbelief, a little hurt (speaking) | S20 | HS | "...You pushed me?" |
| `B-E08` | Furious brow drop, nostrils flare | S20 | HS | |
| `B-E09` | Straining, fist stuck | S21 | HS | |
| `B-E10` | Slow look-down | S21 | HS | The teen's frozen smile is `T-E16` |
| `B-E11` | Grinning noogie | S22 | SP | Part of the combined headlock art |
| `B-E12` | Unbothered head tilt | S23 | HS | |
| `B-E13` | Cocked-finger smirk | S23, S24 | HS | |
| `B-E14` | Smug swagger-off | S25 | HS | |
| `B-P01` | Smirk stand | S16 | BP | Neutral standing pose |
| `B-P02` | Shadow slide on the lockers (silhouette) | S16 | SP | The anticipation shadow |
| `B-P03` | One-handed shove (2 poses) | S16 | BP | |
| `B-P04` | Backpack snatch and hold overhead | S17 | BP | Detachable backpack |
| `B-P05` | Cry-baby mime, hip cocked | S17 | BP | |
| `B-P06` | Backpack drop and cheek pats | S17 | BP | |
| `B-P07` | Shoved recoil, slide, windmill | S19 | BP | Cap flies off (separate part) |
| `B-P08` | Haymaker wind-up (key pose A) | S21 | BP | |
| `B-P09` | Haymaker swing, smear (B) | S21 | SP ★ | |
| `B-P10` | Fist stuck in locker, tugging (C) | S21 | BP | Dented locker prop |
| `B-P11` | Fist pops out, slow look down (E) | S21 | BP | |
| `B-P12` | Scoop | S22 | PR | |
| `B-P13` | Headlock and noogie | S22 | SP ★ | **Combined art with `T-P15`** |
| `B-P14` | Release | S22 | PR | |
| `B-P15` | Finger cock | S23 | BP | The finger is on screen before it moves |
| `B-P16` | Finger flick (ECU hand) | S24 | SP ★ | Hand and forehead art, impact ring |
| `B-P17` | Cap pick-up, dust, put on | S25 | PR | |
| `B-P18` | Swagger exit (walk cycle) | S25 | PR | Screen-right exit |

### 3.7 Teacher (`TCH`)

| ID | Name | Shots | Rig | Notes |
|---|---|---|---|---|
| `TC-E01` | Laughing behind paper plates | S01, S04 | HS | |
| `TC-E02` | Calm, back turned | S05 | BP | Back view |
| `TC-E03` | Stern, chalk snapping | S09 | HS | |
| `TC-E04` | Icy flat "Corner." | S09 | HS | |
| `TC-E05` | Furious scold: brows slam, mouth flap, glint, vein, spit | S11 | HS+OV ★ | Test at CU snap-in |
| `TC-E06` | Mouth-flap set | S11 | HS | Mouth shapes for the scold |
| `TC-E07` | Head whip with stars, glasses off | S13 | SP | 2-frame smear |
| `TC-E08` | Stunned, glasses off | S14 | HS | |
| `TC-P01` | Standing with paper plates | S01, S04 | BP | Neutral pose |
| `TC-P02` | At the board, back turned | S05 | BP | |
| `TC-P03` | Slow turn and point | S09 | PR | Torso rotation |
| `TC-P04` | Stomp-in, paper slam on the wall | S11 | PR | The red F |
| `TC-P05` | Finger-jab scolding | S11 | BP | |
| `TC-P06` | Head whip | S13 | SP | |
| `TC-P07` | Turning back, hands at sides | S14 | PR | |

### 3.8 Boss (`BOS`)

| ID | Name | Shots | Rig | Notes |
|---|---|---|---|---|
| `BO-E01` | Stormy anger, veins | S34 | HS+OV | Neutral |
| `BO-E02` | Shouting mouth wide | S34 | HS | "AGAIN." |
| `BO-E03` | Eyes pop, tie fluttering shock | S36 | HS | |
| `BO-E04` | Red-faced fury | S37 | HS+OV | FLUSH-RED overlay |
| `BO-E05` | White blanched, stunned | S37 | HS+OV | BLANCH overlay |
| `BO-E06` | Quiet flat "You're fired." | S37 | HS | |
| `BO-P01` | Storm-in with the mug | S34 | PR | |
| `BO-P02` | Report slam | S34 | BP | |
| `BO-P03` | Finger-jab intrusion | S35 | BP | Hand and finger at frame edge |
| `BO-P04` | Hair-blown shock, tie fluttering | S36 | PR | |
| `BO-P05` | Sharp point at the door | S37 | BP | |

### 3.9 Son, daughter, toddler, baby

| ID | Name | Shots | Rig | Notes |
|---|---|---|---|---|
| `SO-E01` | Proud half-grin | S43 | HS | Neutral; symmetrical, **not** the protagonist's lopsided grin |
| `SO-E02` | Flourish, helmet hang | S44 | HS | |
| `SO-P01` | Helmet lift, tuck under arm | S43 | PR | Helmet is a separate part |
| `SO-P02` | Walk (cutout cycle) | S43 | PR | 4 frames, two-figure walk |
| `SO-P03` | Hand to the door handle | S43 | BP | |
| `SO-P04` | Hang helmet on the hook | S44 | PR | |
| `SO-B01` | Photo bust: grown-son bust (sill) | S48 | PH | |
| `DA-E01` | Admiring silent "wow" | S43 | HS | Neutral |
| `DA-E02` | Fond glance at the trophies | S44 | HS | |
| `DA-P01` | Tank tap | S43 | BP | Dropped first if time runs short (V2 scope-cut list) |
| `DA-P02` | Walk (cutout cycle) | S43 | PR | |
| `DA-P03` | Walk past toward the kitchen | S44 | PR | |
| `TOD-E01` | Laughing wave | S45 | PH | 2-frame wiggle |
| `TOD-B01` | Photo: toddler figure | S45 | PH | |
| `BAB-E01` | Baby scream (copy of S08 pose) | S45 | SP ★ | Redrawn from `C-E09` at baby proportions; cheeks vibrate |
| `BAB-B01` | Photo: baby | S45 | PH | |

### 3.10 Crowd and coworker silhouettes

| ID | Name | Shots | Rig | Notes |
|---|---|---|---|---|
| `CRD-S01` | Laugh (shoulders shake, 2 frames) | S16, S17 | PR | Teen scale |
| `CRD-S02` | Freeze, jaw drop | S09, S14 | PR | Child scale (S09) and teen scale (S14) |
| `CRD-S03` | Swivel, pose A | S16–S25 | PR | |
| `CRD-S04` | Swivel, pose B | S16–S25 | PR | |
| `CRD-S05` | "Ohhh" lean-in | S20, S25 | PR | |
| `CRD-S06` | Seated, heads down (exam) | S05 | PR | Child scale |
| `CRD-S07` | Sway in unison (humming, 2-frame loop) | S01, S04 | PR | Child scale |
| `CWK-S01` | Watching (heads turned) | S38 | PR | |
| `CWK-S02` | Frozen (a stapler drops) | S37 | PR | |
| `CWK-S03` | One slow clap | S38 | PR | |

---

## 4. Rig breakdown

### 4.1 Tier A body parts (for cutout animation)

| # | Part | Pivot | Notes |
|---|---|---|---|
| 1 | Head (swap library) | Neck base | See 4.2; **never mirrored** |
| 2 | Tuft / hair-front | Hairline | Own layer so it wiggles, stands up (adult anger, `A-E15`) and flattens (`I-07`) |
| 3 | Hair-back / cap (where applicable) | Skull | Bully's cap and the adult's delivery cap sit above this layer |
| 4 | Neck | Torso top | Hidden under hoodies/collars; mostly a connector |
| 5 | Torso, upper | Waist | Chest and shoulders; carries tie, cardigan, hoodie bunch |
| 6 | Torso, lower / pelvis | Hip | Belt line; boss's belly is part of this |
| 7 | Upper arm (L, R) | Shoulder | |
| 8 | Forearm (L, R) | Elbow | |
| 9 | Hand (L, R) | Wrist | Swap library, 4.5 |
| 10 | Thigh (L, R) | Hip | |
| 11 | Shin and foot (L, R) | Knee | Foot swap: flat, toe-up |
| 12 | Clothing flap parts (shirt hem, cardigan hem, tie) | Attachment point | Secondary motion, 2-frame loops |

Typical shot uses 2–4 of these moving at once, as the V2 guide requires.

### 4.2 Head library (drawn per direction, never mirrored)

| View | Code | Use |
|---|---|---|
| Front | F | Most MCU and ECU shots |
| Three-quarter facing left | 3Q-L | |
| Three-quarter facing right | 3Q-R | |
| Profile facing left | P-L | |
| Profile facing right | P-R | Teen in the fight (screen-left, facing right) |
| Back | B | S09, S10, S05 (teacher), S30/S38 (adult), S50 (grandfather) |

Estimated minimum head set (re-count against the animatic):

| Character | Head views needed | Why |
|---|---|---|
| `PRO-C` | 6 | Back for the corner; profiles for lean-in and march |
| `PRO-T` | 6 | Profile-right for the fight; back for the corner |
| `PRO-T-BRZ` | 2 | Front and one three-quarter; injury layers on top |
| `PRO-A` | 6 | Back for tracking and walk-out |
| `PRO-G` | 6 | Back for the hall exit |
| `WIFE` | 5 | No back needed |
| `BUL` | 6 | Front, 3Q-L and P-L are primary (he faces left); back for the exit; plus **cap-less** 3Q-L and P-L |
| `TCH` | 6 | Back at the board |
| `BOS` | 5 | No back needed |
| `SON` | 4 | F, 3Q-L, 3Q-R, B |
| `DAU` | 4 | F, 3Q-L, 3Q-R, B |
| `TOD`, `BAB` | 1 each | Photo only |
| **Total** | **58** | Estimate |

### 4.3 Eye and brow library (per Tier A head, as swap or part states)

**Eyes** (white, pupil, upper lid, lower lid as parts; shapes below as states):
open · wide · narrow · half-lid · shut · blink (in-between) · cross-eyed · dots (shrunken pupils) · darting (pupil offsets L/R/up/down). **9 states**.

**Brows** (left and right independent parts, so the **right brow stays higher** and the pair can act):
neutral (right higher at rest, protagonist) · both raised · both lowered / angry · worried · one raised (sceptical) · twitch (2-frame) · flat (bully's default). **7 states**.

The teacher's brows are thin and angular; the bully's are flat and heavy; the protagonist's are thick commas. Same state names, different drawings per character.

### 4.4 Mouth shapes

| Shape | Use |
|---|---|
| M1 Closed neutral | Default |
| M2 Closed smile (lopsided for the protagonist, right side higher) | Content |
| M3 Open small "o" | Surprise, "o" |
| M4 Open wide "ah" | Speaking, laugh |
| M5 Grin with teeth (**protagonist: gap states for child and grandfather-after-S59 only**) | Joy |
| M6 Downturn | Sad, tired |
| M7 Shout (wide, teeth) | Teacher, boss, adult rant |
| M8 Scream (full frame) | Special art, S08 |
| M9 Teeth clench | Strain |
| M10 Flap set (3 mouths cycling) | Teacher and boss scolds, protagonist rant |

Dialogue is sparse (27 lines, ~95 words), so a **4-shape talk cycle** (M1, M3, M4, M7-lite) is enough; lip-sync accuracy is not required (V2: sound-off readability and limited animation).

### 4.5 Hand library (mirrorable; hands carry no identity asymmetry)

| Hand | Use |
|---|---|
| Relaxed | Default |
| Fist | Strain, fight, desk grip |
| Open palm (spread) | Surprise |
| Flat palm out | The shove (S19) |
| Point (index) | Teacher, boss, desk-top point |
| Grip (cylinder) | Mug, handle, bag strap, straw |
| Pinch / finger-curl | The bully's cocked finger (S23–S24) |
| Thumb press | The start button (S51) |
Eight states per Tier A character; the bully's fist is oversized.

### 4.6 Reusable body pose bank

Neutral stand · seated front · seated side · slouch · arms crossed · point · walk cycle, 4 frames, side · walk cycle, 4 frames, front/back (corner march, exit) · squash-and-stretch bounce (2 poses) · wobble (2 poses) · fall/flat (4 poses).

### 4.7 Detachable accessories

| Accessory | Character | Shots | Detach/transform note |
|---|---|---|---|
| Backpack | `PRO-T` / `BUL` | S15, S17, S19, S26 | Held overhead, dropped on head, lies on floor (S19 on), at feet (S26) |
| Cap | `BUL` | S16, S19–S25 | Flies off (S19), spins, lies on floor, picked up (S25) |
| Glasses | `TCH` | S11, S13, S14 | Flies off, lands on the ledge |
| Chalk, test paper, paper plates | `TCH` | S01, S09, S11 | Separate props |
| Plant (3 sizes) | `PRO-A` | S29–S41 (tiny/small), S42 onward (huge) | Not a character part but in many character shots |
| Orange tie | `PRO-A` | S29–S41 | Loosens in S36 (2 states) |
| Mug | `BOS` | S34, S36 | Detachable |
| Loud tie | `BOS` | S34–S37 | Flaps (2-frame loop) |
| Report with the bold signature | prop | S34 | |
| Cardboard box | `PRO-A` | S38–S39 | |
| Delivery cap and bag | `PRO-A-DEL` | S40 | Different cap shape from the bully's |
| Jar and notes | both | S40, S41, S45 | |
| Shared blanket | both | S40 | One drawing |
| Ice pack, juice box | `PRO-T-BRZ` | S26–S28 | |
| Helmet (open-face with goggles) | `SON`, `PRO-G` | S43, S44, S50, S51, S57 | The son's; too small for the grandfather |
| Goggles | `PRO-G` | S51, S53 | Clear lenses; pushed up (S51), down (S53) |
| Tooth | `PRO-G` | S59 | Loose, falls past the lens |
| Cheek leaf | `PRO-G` | S58 | Overlay |
| His orange hoodie, worn by the wife | `WIFE` | S33 panel 4 | Overlay on her couch pose |

### 4.8 Overlays (not new character art)
Face tints (FLUSH-RED, BLANCH), sweat drops, vein marks, spiral drill lines, stars, hearts and sparkles, frosting smears, impact bursts, injury layers `I-01` to `I-07`, stubble dot layer (adult), laugh-line layer (grandfather).

---

## 5. Supporting-character expression and pose sheet (required sheet 10) — specification

**Image sheet: NOT CREATED.** One sheet containing every supporting character's expression strip and pose bank at **phone-readable size**.

**Layout (landscape, one row per character):**
1. Row label (role name only), front-view neutral at the left.
2. Expression strip: every expression ID in sections 3.5–3.9 for that character, as head-only at equal size.
3. Pose strip: the key poses from sections 3.5–3.9, each as a full-body silhouette-friendly drawing.
4. A **phone-size reduction** of the whole sheet at 10% of frame height per head: every expression must still read.
5. Annotation: the single silhouette hook for the character (Bible 5.3).

Rows: `WIFE` (15 expressions, 13 poses, 4 busts) · `BUL` (14 expressions, 18 poses) · `TCH` (8 expressions, 7 poses) · `BOS` (6 expressions, 5 poses) · `SON` (2 expressions, 4 poses, 1 bust) · `DAU` (2 expressions, 3 poses) · `TOD`/`BAB` (2 expressions, 2 busts) · `CRD`/`CWK` (10 states).

---

## 6. Difficult expressions and poses requiring special artwork

| # | Item | Shots | Why it is special | Risk |
|---|---|---|---|---|
| 1 | `C-E04` Frosted lopsided gap-tooth grin | S04, S60 | **Reused as the film's last image**; its mouth must align with `G-E13` for the dissolve | High value: if misaligned the callback fails |
| 2 | `C-P03` Face-first cake dive and impact smear | S03 | Smear frames plus a white impact frame | Medium |
| 3 | `C-E09` Scream; and `BAB-E01` baby copy | S08, S45 | Full-frame mouth; the baby must be the **same pose** at 2.5 heads tall | Medium |
| 4 | `T-P03` Swing silhouette and `TC-P06` head whip | S13 | Silhouette-only; **no contact shown** | Low (mostly a shadow) |
| 5 | `T-P15` + `B-P13` Headlock and noogie | S22 | **Two characters interlocked in one drawing**, running legs loop | High: needs one combined drawing, not two rigs |
| 6 | `T-E20` + `B-P16` Forehead flick | S24 | ECU: forehead, finger, impact ring | Medium |
| 7 | `B-P09` Haymaker swing smear and S21 poses A–E | S21 | Five key poses plus a smear in 2.0 s | High readability risk (V2 already flags it) |
| 8 | `T-E26` Painful grin with swollen lip | S28 | **Must read as a grin, not a missing tooth**; grin shows full teeth | High (gap-timeline risk) |
| 9 | `PRO-T-BRZ` head and layers `I-01` to `I-07`; ice-pack lowering | S26–S28 | Injury amount exceeds what the fight shows (**unresolved story issue, decision D1**) | Story risk, not a drawing risk |
| 10 | `A-P06` to `A-P09` + `W-P03` to `W-P06` comic page | S33 | Four panels of couple art; panel 2 doubles as the S47 sepia photo | Medium; helmets must not hide the tuft and bob |
| 11 | `A-E15` + `A-P12` Rant on the desk | S36 | Tie loosened, **two ties on screen**, tuft up, desk-top pose | Medium: tie contrast |
| 12 | `A-P17` + `W-P11` Asleep under one blanket | S40 | One drawing of two sleepers | Low |
| 13 | `G-E12` → `G-E13` Tooth pop | S59 | Separate tooth part, falling past the lens, then the gap mouth | **Gap must not appear earlier** |
| 14 | `G-E09` Eyes behind the goggles | S53 | **Eyes must remain visible** | Medium |
| 15 | `G-P07` Wheelie vertical hang | S55–S56 | Rotation about the rear wheel; goes off-screen; no character in S56 | Medium |
| 16 | `G-E06` Cheeks squished by the helmet | S50 | Helmet part must deform the cheek shape | Low |
| 17 | Photo busts | S34, S35, S38, S44, S45, S47, S48 | Eight small drawings, one with a wink | Low |
| 18 | `TC-E05` Furious scold with spit and glint | S11 | Mouth-flap set, vein, glint, spit overlays | Low |

---

## 7. Production asset checklist (characters only)

**All boxes are unchecked: nothing has been drawn.** Counts are estimates. Backgrounds, props not tied to a character, effects, lettering and audio are in `V2_PRODUCTION_GUIDE.md` §7 and are out of scope for this stage.

### 7.1 Counts by character (from section 3)

Counted by script from the ID tables in section 3 (248 rows). "States" are the crowd and coworker silhouette states. Estimates, not production counts.

| Character | Expressions | Poses | Photo busts | States |
|---|---|---|---|---|
| PRO-C child | 10 | 7 | — | — |
| PRO-T teen (incl. bruised) | 27 | 24 | — | — |
| PRO-A adult (incl. delivery, busts) | 21 | 19 | 3 | — |
| PRO-G grandfather | 13 | 8 | — | — |
| WIFE | 15 | 13 | 4 | — |
| BUL bully | 14 | 18 | — | — |
| TCH teacher | 8 | 7 | — | — |
| BOS boss | 6 | 5 | — | — |
| SON | 2 | 4 | 1 | — |
| DAU | 2 | 3 | — | — |
| TOD toddler | 1 | — | 1 | — |
| BAB baby | 1 | — | 1 | — |
| CRD crowd | — | — | — | 7 |
| CWK coworkers | — | — | — | 3 |
| **Total** | **120** | **108** | **10** | **10** |

Several entries are the same drawing or a 2-frame state change (for example `A-P17` = `W-P11`, `T-P15` + `B-P13`, comic-page panels shared by both characters), so the number of distinct drawings is lower than 248.

### 7.2 Library assets (Tier A)

| Asset | Per Tier A character | Total (8 characters) |
|---|---|---|
| Head views | per 4.2 | 58 (estimate, includes Tier B and C) |
| Eye states | 9 | 72 |
| Brow states | 7 | 56 |
| Mouth shapes | 10 | 80 |
| Hand states | 8 | 64 |
| Body part sets | 1 rig | 8 rigs |

These are **maximums**. The animatic should cut every state a shot does not use; the V2 guide makes the same point about scope.

### 7.3 Checklist

**Foundation (do first, needed by many shots)**
- [ ] Palette swatch file (Bible section 4)
- [ ] Protagonist four-age comparison sheet (drawn)
- [ ] Silhouette test, all characters, black fill
- [ ] Head library, `PRO-C`, `PRO-T`, `PRO-A`, `PRO-G`
- [ ] Body rigs, four protagonist ages
- [ ] Eye, brow, mouth and hand libraries, four protagonist ages
- [ ] Tuft layer behaviours: wiggle, stand up (adult anger), flatten (bruised)

**Per-character rigs**
- [ ] `BUL` rig, cap-less head variants, backpack-handling arms
- [ ] `TCH` rig and glasses (detachable)
- [ ] `BOS` rig, mug, loud tie, tint overlays
- [ ] `WIFE` rig, five outfits, round earrings, parting
- [ ] `SON`, `DAU` simple rigs, helmet part
- [ ] `TOD`, `BAB`, photo busts
- [ ] `CRD` 3 variants × 2 scales × 7 states; `CWK` 3 variants × 3 states

**Special artwork (section 6)**
- [ ] `C-E04` key art (reused in S60)
- [ ] `G-E13` gap mouth aligned with `C-E04`
- [ ] Headlock combined art (`T-P15` + `B-P13`)
- [ ] Bully fight poses A–E plus smear
- [ ] Forehead-flick ECU
- [ ] Comic page, four panels
- [ ] Bruised variant, all injury layers, ice pack, juice box
- [ ] Baby scream (copy of S08 pose)
- [ ] Goggles with visible eyes

**Reuse map (so assets are drawn once)**
- S04 art → S60
- S08 scream pose → baby in S45
- S33 panel 2 → S47 sepia photo (and its `A-P07` / `W-P04` heads)
- Teacher design → S01 through S14
- One BG2 frame, two character rigs, for the whole fight (V2 guide)
- Café photo art → magazine cover (S44) and the S45 café photo
- Crowd silhouettes scaled copies, not new art
- Shared drawings: `A-P17` = `W-P11`; `A-P19` ↔ `W-P13`

**Priority order (to align with V2 schedule Day 1)**
1. Protagonist heads and rigs, four ages; `C-E04`; gap-tooth timeline
2. Bully rig and the fight poses (the largest single risk)
3. Wife, teacher, boss
4. Son and daughter; photo busts; crowd and coworkers
5. Bruised variant (**after decision D1**)

**Not to be done until the V2 storyboard is approved:** all of the above. This stage produced specifications only.

---

## 8. Dependencies on unapproved story choices
(Also listed in the QC report.)

| Design depends on | Unapproved choice |
|---|---|
| Bruised variant (all layers) | The unexplained injuries (D1) |
| Son/daughter as adults; toddler/baby in the photo | V2 decision 7: "my reading of 'two children outside near the motorcycle'" |
| Business type (café) and BEST COFFEE trophy | V2 decision 4 |
| Tooth-pop ending and double-exposure dissolve | V2 decision 6 |
| Wife's lines, voice-only at 72 | V2 decision 5 and the risk list |
| Vertical frame / crop-safe design | Aspect ratio still open (V2 decision 8) |
| Child and teen designs | Order and location of the childhood scenes (V2 decision 1) |
