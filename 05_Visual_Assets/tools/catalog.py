# Asset catalog: single source of truth for Stage 3A IDs.
# Line format: ID | category | name | effort S/M/L | priority 1-3 | states / sizes / reuse notes
# Priority 1 = pilot plates and critical path, 2 = normal, 3 = low / only if time allows.
# Shots are NOT stored here: they come from shots.py, so the register cannot drift from the shot map.
# Prop IDs are issued only for objects used in 2+ shots or needing states; one-off objects are drawn
# into their scene-specific (SCN) illustration instead.

CATALOG = """
ENV-01|Environment|BG1 Classroom master plate (layered, 16:9 master with crops C1-C5)|L|1|Base room. Corner = screen-left. Same art serves age 8 and age 16.
ENV-01P|Environment|BG1 party dressing overlay (bunting, balloons, banner)|S|2|Removable overlay. States: party (S01-S04). Never present again after S04.
ENV-01X|Environment|BG1 test-day desk arrangement (uses PRP-06 desks)|S|2|States: X1 exam sheets on desks (S05-S09), X2 empty desks (S10-S14).
ENV-02|Environment|BG2 School corridor master plate (lockers, bench, crowd layer)|L|1|ONE side-on plate for S15-S25. Fight crops C1-C4 come from it. Bench is a removable far-left layer.
ENV-02D|Environment|BG2 dented-locker overlay|S|1|States: clean (S15-S21 first 0.6 s), dented (S21 from 0.6 s to S25). Fist-stuck variant for S21.
ENV-03|Environment|BG3 Office master plate (2.5x frame width: his desk, floor strip, her desk, door)|L|1|One long plate. S30 and S38 are pans across it. Crops C1-C5.
ENV-04|Environment|BG4 Home skeleton (shared layout bones: door bay, wall bay, living bay, window)|M|1|Line-art bones only. All three dressings sit on it so crops line up. Palette sets: day, dusk, dawn.
ENV-04F|Environment|BG4 family-home dressing (modest, teen years)|M|2|Used only in S26-S28. Living bay only. Warm, tidy, worn.
ENV-04A|Environment|BG4 small-apartment dressing (door bay, desk/kitchen bay, sofa bay)|M|1|Day / dusk (S40 door) / dawn (S41). Four vignette crops for the S40 split.
ENV-04W|Environment|BG4 wealthy-house strip (hall -> photo wall -> living room, one continuous track plate)|L|1|One long plate. Hall, wall, living room are bays of the same strip. Window glass layer sits over the BG5 driveway plate.
ENV-05H|Environment|BG5 wealthy house front and driveway master (layered for parallax and crane)|L|1|Day. Crops: C1 plant/door match-cut, C2 pull-back wide, C3 driveway wide, C4 low-medium at the bike.
ENV-05R|Environment|BG5 road parallax set (sky, far hills, near verge, road, kerb posts)|M|1|Palette sets: low sun (S52), sunset (S54-S56). One bird layer for S56.
ENV-05V|Environment|BG5 grass verge (S57-S58)|S|2|Crop of ENV-05R near verge layer plus a leaf/grass detail layer. Not a new painting.
PRP-01|Prop|Birthday cake with eight candles|M|1|States: whole, flames bending, wrecked (2 smear frames + final). Sizes: wide (S01), profile (S03), face-level (S04).
PRP-02|Prop|Paper plates (stack and held)|S|3|Held by teacher in S01 and S04. One drawing.
PRP-03|Prop|Exam sheets and test papers|S|2|States: blank exam sheet (S05), mid-air papers (S09), hero test paper with red F (S11, hero size).
PRP-04|Prop|Chalk (whole / snapped)|S|3|S09 only. Two states.
PRP-05|Prop|Teacher glasses (detached rig part)|S|2|Character-rig part tracked here. States: on-face (rig), flying (S13), on board ledge (S14). Must match the approved REV2 teacher.
PRP-06|Prop|School student desk and chair|M|1|One size for both ages (same room, match frame). States: clean, with exam sheet. Foreground-edge version for S07.
PRP-07|Prop|Teacher's desk|S|2|S01, S03, S04. Cake sits on it. One drawing.
PRP-08|Prop|Teen backpack|M|1|States: hanging / standing, on floor, held overhead, on head. One size. Orange accent stays with the character, bag is a neutral colour.
PRP-09|Prop|Bully cap (detached rig part)|S|1|States: on head, in flight (spin), on floor, in hand. Must match the approved REV2 bully.
PRP-10|Prop|Books (stack and fluttering)|S|2|S16 only. Stack plus 3 flutter poses.
PRP-11|Prop|Blue gel ice pack|S|1|States: held to eye, lowered, in lap. Same drawing as S26-S28.
PRP-12|Prop|Juice box with crooked straw|S|2|S28 only. States: raised, lowered.
PRP-13|Prop|Plant (3 sizes: tiny, small, huge) with cup, pot and stone-pot variants|M|1|Sizes only grow: tiny S29-S33, small S34-S41, huge S42+. Tiny + paper cup (S29), small in pot, huge in stone pot. Same leaf shape at all sizes.
PRP-14|Prop|Boss report (full page and signature close-up)|M|1|States: on desk, snap-zoom close-up with bold signature scribble + SIGNED tag. Signature must read at phone size.
PRP-15|Prop|Mug (boss office mug, two home mugs)|S|2|Same shape, three colourways: boss, home-his, home-hers.
PRP-16|Prop|Stapler|S|3|S37 only. States: on desk, falling.
PRP-17|Prop|Cardboard box (carried: plant + photo inside)|S|2|S38, S39. States: carried, on lap.
PRP-18|Prop|Savings jar and notes|M|1|Jar levels: empty, partial, full. Sizes: table (S40, S41) and hero keepsake with brass $ plate on a shelf (S45). Notes: two colourways [SUGGESTION: one colour per partner].
PRP-19|Prop|Laptop (her desk)|S|3|S40 only, closed and open. Flat screen, no glow gradient.
PRP-20|Prop|Shared blanket|S|3|S40 final frame. One drawing, rises and falls.
PRP-21|Prop|Delivery cap and bag (costume prop)|S|3|S40 only. Must match the REV2 adult.
PRP-22|Prop|Sofa (three versions: family, apartment, premium)|M|1|Same position on the skeleton at every stage. Sizes: family (3-seat, worn), apartment (compact), premium (large, designer).
PRP-23|Prop|Lamp set (family lamp, shelf lamp, designer lamp)|S|2|Three drawings, same placement logic. Warm light shape is a flat overlay, not a gradient.
PRP-24|Prop|Armchair (premium)|M|2|S46, S48. Matching tone with the premium sofa.
PRP-25|Prop|Teacup and saucer|S|2|States: held, on side table.
PRP-26|Prop|Newspaper|S|3|S46 only. States: held open, rustle. No readable headline needed (no names).
PRP-27|Prop|Red motorcycle (one drawing, two finishes)|L|1|Finishes: old scuffed (S33 panel 2) and gleaming son's (S42 on). Poses: side parked, 3/4 parked, mount, riding, wheelie, vertical, upside-down, tiny-in-window. Parts: front wheel group, rear wheel group, body, seat.
PRP-28|Prop|Open-face helmet with goggles|M|1|States: on seat, under arm, on hook, on head (goggles up / down), rolling. One drawing. Too-small is a character gag, not a second helmet.
PRP-29|Prop|Photo frame set (desk, wall x3, side-table, sill, magazine frame)|M|2|One moulding family, 5 sizes. Photos are swapped in as SCN-PH layers.
PRP-30|Prop|Trophies and awards set|M|1|Three trophy sizes, hero BEST COFFEE trophy, plaques. Cabinet itself is part of ENV-04W.
SCN-01|Scene illustration|S33 comic page panels P1-P4 (candlelit table, bike ride, dessert, couch)|M|2|Four panels on a vertical-friendly page. P2 is the source art for SCN-PH4.
SCN-PH1|Scene illustration|Photo: couple outside their tiny café (giant scissors, COFFEE sign, OPEN sign)|M|1|Also the source for SCN-MAG and the linework for THT-07. Sepia wash only in the framed version.
SCN-PH2|Scene illustration|Photo: wedding portrait (plant on table beside them)|S|2|Sepia wash. Bust crop, readable at 70% of frame width.
SCN-PH3|Scene illustration|Photo: family (couple, toddler son, baby daughter mid-scream)|M|1|Baby pose copied from S08 character art. Cowlicks on both children.
SCN-PH4|Scene illustration|Photo: young couple on the old red bike (sepia)|S|2|Cropped and washed from SCN-01 panel 2. No new drawing.
SCN-PH5|Scene illustration|Photo: her portrait for the desk frame|S|2|Bust. The same photo travels in the box (S38, S39).
SCN-PH6|Scene illustration|Photo: grown son's portrait (sill)|S|3|Bust with cowlick. S48.
SCN-MAG|Scene illustration|Magazine cover: BEST COFFEE IN TOWN|M|2|Reuses the SCN-PH1 illustration under a masthead and a three-word headline. No names, no real mastheads.
THT-00|Thought-burst|Thought-burst bubble frame (jagged, white, normal / full-frame / pop-in)|M|1|The ONLY place cyan halftone may appear. Variants: standard, full-frame (S12), shrink.
THT-01|Thought-burst|Face in frosting under a crown of candles|S|2|S02. Cyan halftone, inked.
THT-02|Thought-burst|Wide-open screaming mouth|S|2|S06. Reuse mouth shape as the S08 scream.
THT-03|Thought-burst|Swinging hand silhouette and flying glasses|S|2|S12. Full-frame variant of THT-00.
THT-04|Thought-burst|Hero teen flinging the bully through a wall-shaped hole|M|2|S18. Fills at least a third of the frame.
THT-05|Thought-burst|Two people at a candlelit table|S|2|S29.
THT-06|Thought-burst|Protagonist standing on the desk|S|2|S35.
THT-07|Thought-burst|Tiny cafe storefront with hand-painted COFFEE sign|S|2|S41. Linework derived from SCN-PH1 storefront.
THT-08|Thought-burst|Young protagonist on the red bike, hair flying|S|2|S49. Derived from SCN-01 panel 2, passenger removed.
THT-09|Thought-burst|Motorcycle on its rear wheel|S|2|S53. Derived from the PRP-27 wheelie pose, silhouette plus inked detail.
FXO-01|Comic effect|Speed lines (radial and horizontal)|S|2|Neutral ink, never cyan.
FXO-02|Comic effect|Impact bursts (small / medium / large)|S|1|SPLOOSH, WHAP, SMACK, SHOVE, DONK, TINK ring, stamp lines.
FXO-03|Comic effect|White flash frame|S|3|One frame.
FXO-04|Comic effect|Halftone shockwave (neutral halftone, NOT cyan)|S|2|S08. Reality halftone is warm/neutral.
FXO-05|Comic effect|Sweat, vein and tension marks|S|2|Sweat drop, vein, eye twitch ticks.
FXO-06|Comic effect|Orbiting stars and dizzy spirals|S|2|Loopable. Stars on a 4-pose loop.
FXO-07|Comic effect|Spiral drill lines (noogie)|S|3|S22 only.
FXO-08|Comic effect|Confetti and balloon pop|S|3|S04.
FXO-09|Comic effect|Hearts, sparkles and chrome glints|S|2|Hair-flip sparkle, joy hearts, bike chrome glint, tooth sparkle.
FXO-10|Comic effect|Water gush and splash|S|3|S29, S32.
FXO-11|Comic effect|Calendar page flutter|S|2|S28 to S29 wipe.
FXO-12|Comic effect|Split-screen frame with dissolving divider|S|2|S40. Divider orientation is an aspect-ratio dependency.
FXO-13|Comic effect|Iris-out mask|S|3|S60.
FXO-14|Comic effect|Flying papers and red scribbles|S|3|S09 mid-air papers, S11 scribbles.
FXO-15|Comic effect|Steam wisps|S|3|S40.
FXO-16|Comic effect|Leaf, loose tooth, and small debris|S|3|S58 leaf, S59 tooth.
FXO-17|Comic effect|Jagged speech bubbles (bombardment)|S|2|S36.
GFX-CAP|Graphic element|Caption box (AGE 8 / 16 / 25 / 27 / 72)|S|1|One template, five texts. No names ever.
GFX-CHIP|Graphic element|Caption chips: DATE 1, 3 DAYS LATER, 3 WEEKS LATER, 6 MONTHS LATER|S|2|S33.
GFX-PAGE|Graphic element|Comic-page panel frames with pop-in bounce|S|2|S33.
GFX-STAMP|Graphic element|SUSPENDED stamp|S|2|S15.
GFX-LT01|Graphic element|Lettering: SPLOOSH!|S|2|S03.
GFX-LT02|Graphic element|Lettering: AAAAAAHHH!|S|2|S08. Bursts past the panel border.
GFX-LT03|Graphic element|Lettering: WHAP! (shared)|S|2|S11 and S34. Same file both times (planted echo).
GFX-LT04|Graphic element|Lettering: SMACK!|S|2|S13.
GFX-LT05|Graphic element|Lettering: BANG! BANG!|S|2|S16.
GFX-LT06|Graphic element|Lettering: SHOVE!|S|2|S19.
GFX-LT07|Graphic element|Lettering: DONK!|S|2|S21.
GFX-LT08|Graphic element|Lettering: TINK!|S|2|S24.
GFX-LT09|Graphic element|Lettering: CRIME!|S|2|S36.
GFX-LT10|Graphic element|Lettering: VROOM!|S|2|S51.
GFX-LT11|Graphic element|Lettering: VRRROOOM!|S|2|S54.
GFX-LT12|Graphic element|Lettering: KA-DUNK (small, distant)|S|2|S56.
GFX-FLD-W|Graphic element|Warm halftone colour field (reality, neutral halftone)|S|2|[SUGGESTION] reality fields are never cyan.
GFX-FLD-C|Graphic element|Cool halftone colour field (reality, neutral halftone)|S|2|[SUGGESTION] tension shots.
GFX-FLD-N|Graphic element|Neutral halftone colour field|S|2|[SUGGESTION] comic page, scream peak, ending.
GFX-PAL|Graphic element|Palette and light-variant sets (day, interior, dawn, golden hour, dusk)|M|1|Global. Flat colour swaps, no gradients. Orange and cyan are reserved colours.
GFX-HT|Graphic element|Halftone tiles (cyan thought tile, neutral field tile)|S|1|Global. Cyan tile is only ever loaded inside THT-xx layers.
GFX-INK|Graphic element|Ink and cel-shade style card (line weights, one shadow tone)|S|1|Global specification, not an illustration.
""".strip()


def load():
    """Return {id: dict}. Raises on duplicate IDs."""
    out = {}
    for line in CATALOG.splitlines():
        i, cat, name, effort, pri, note = [p.strip() for p in line.split("|", 5)]
        assert i not in out, f"duplicate ID {i}"
        out[i] = dict(id=i, cat=cat, name=name, effort=effort, pri=int(pri), note=note)
    return out
