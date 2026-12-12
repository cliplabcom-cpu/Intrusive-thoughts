"""Per-shot 9:16 analysis table. EVERY number here is an ESTIMATE derived from the STORYBOARD_V2 wording and the
Stage 3B scale budget (metres x px-per-metre). Nothing in this table was measured on final art.
 z16   = how much tighter than the full 1920x1080 master the 16:9 shot is (1.0 = full master frame). ASSUMED from framing words.
 span  = widest horizontal extent (m) of content that must be visible AT THE SAME TIME, as the storyboard/3A plate has it.
 span_c= same, after the proposed staging constraint (None = no constraint needed).
 kind  = optional override: TRACK (moving camera, path must be redesigned), PAN (one motivated pan), RECOMPOSE.
Fit rule: content fits a 9:16 window if span*1.1 (10% margin) <= 607/z px / ppm.
  EXTEND = fits only if the plate is extended vertically (flat wall).
  SIMPLE    = same-zoom crop fits.   REFRAME = fits only if the 9:16 version is framed wider (zoom lowered, never below 1.0).
  CONSTRAINT = does not fit as staged; fits after the staging rule in span_c.   PAN / TRACK / RECOMPOSE as stated."""
WIN = 607  # px of the 1080p master that a 9:16 window of full height covers (1080*9/16 = 607.5)

# id, bg, ppm, z16, span, span_c, kind, note
ROWS = [
 ("S01","BG1",240,1.0,5.5,2.2,"","Teacher stands 'at the edge' of the wide: cropped out of a vertical. Rule: teacher within 1.0 m of the cake desk."),
 ("S03","BG1",240,1.8,1.5,None,"","Low profile child+cake. 8% punch-in at impact narrows the window further: keep flame/cake gap <= 0.35 m."),
 ("S04","BG1",240,2.6,1.6,None,"","MCU frosted face is fine; teacher laughing behind plates is secondary. Pull-back ECU->MCU: use the same z-range in 9:16."),
 ("S05","BG1",240,1.0,5.5,None,"RECOMPOSE","Child's frosting smear + exam rows + teacher back turned cannot share a 2.5 m window. Smear is ~10 px at wide in BOTH formats (backlog)."),
 ("S07","BG1",240,2.6,0.8,None,"","MCU child + desk edge. Handheld jitter is applied to the 9:16 window, not baked into the plate."),
 ("S09","BG1",240,1.0,6.5,None,"RECOMPOSE","Frozen class + chalk snap + papers mid-air + child in corner. Match-cut anchor to S10 must be the corner (see guide)."),
 ("S10","BG1",240,1.0,1.2,None,"","Corner frame is narrow: SIMPLE. Anchor shared with S09 end frame."),
 ("S11","BG1",240,1.6,1.9,None,"","Teen at left, teacher enters from right, paper slam beside head. Fits when 9:16 framing is wider than the 16:9 (z<=1.0)."),
 ("S13","BG1",240,1.2,2.5,1.9,"","Whip: arm-swing shadow + teacher head snap + glasses. Keep the arc inside 1.9 m."),
 ("S14","BG1",240,1.0,6.0,None,"RECOMPOSE","Two gags (pencil off desk, glasses on board ledge) are ~5 m apart. Needs two vertical cut-ins."),
 ("S15","BG2",330,1.4,1.0,None,"","Stamp is a graphic: GFX-STAMP needs a 9:16 version. Whip-pan to S16 is a plate move: re-check per format."),
 ("S16","BG2",330,1.0,1.9,1.4,"","Teen and bully 450 px apart in the 3A layout (1.9 m span). Rule: centres <= 0.9 m apart."),
 ("S17","BG2",330,1.0,1.9,1.5,"","Same staging; backpack raised overhead needs 2.3 m of height: fits (3.27 m tall window)."),
 ("S19","BG2",330,1.6,1.9,1.2,"","Waist-up two-shot at contact. Fits at z<=1.4 once the staging rule holds."),
 ("S20","BG2",330,2.6,1.0,None,"","MCU bully; teen's raised hands at the left edge. Fit at z<=1.8."),
 ("S21","BG2",330,1.0,2.2,1.6,"","Haymaker + duck + locker dent. 3A dent locker (x 480-600) is unreachable: put the dent locker directly behind the teen."),
 ("S22","BG2",330,1.0,1.3,None,"","Headlock/noogie, +-4 px shake applied to figures."),
 ("S23","BG2",330,1.0,1.5,None,"","Boxer stance + finger curl."),
 ("S24","BG2",330,4.0,0.7,None,"","ECU: fits at z<=2.3 (smaller than 16:9). Impact ring is a GFX: author vertical-safe."),
 ("S25","BG2",330,1.0,2.8,None,"PAN","Teen falls flat (1.55 m plank) while bully picks up cap: two beats ~2.8 m apart. One 0.9 s pan from body to bully, or a cut-in."),
 ("S26","BG4",240,1.5,1.2,None,"","Dead-centre sofa shot: SIMPLE. Injuries on the face read better in portrait."),
 ("S27","BG4",240,1.5,1.2,None,"","Push-in to MCU: SIMPLE."),
 ("S28","BG4",240,2.6,0.8,None,"","MCU juice box: SIMPLE. Calendar-flip wipe needs a vertical direction (up) in 9:16."),
 ("S29","BG3",250,1.6,2.0,None,"","Desk + plant + cup + crush walking past: fits at z<=1.0 framing."),
 ("S30","BG3",250,1.6,3.7,None,"TRACK","Track follows the character in a 607 px window: her desk enters in the last ~0.4 s. Dedicated camera path."),
 ("S31","BG3",250,2.0,1.6,None,"","Two-shot over shoulder at her desk; fits at z<=1.4."),
 ("S34","BG3",250,1.6,2.6,None,"PAN","Photo+plant on desk, boss storms in from the side: window starts on the desk, pans to the boss entrance, then snap-zoom."),
 ("S35","BG3",250,3.0,1.1,None,"","CU: protagonist + finger at frame edge + soft photo: fits at z<=1.8."),
 ("S36","BG3",250,1.6,1.8,None,"","Man on desk is ~622 px tall (desk 185 + man 437): 16:9 crop must be about y 80-800 (3A C1 crop y 260-980 cuts the head). Portrait window shows it whole."),
 ("S37","BG3",250,1.0,4.5,None,"RECOMPOSE","Frozen office silhouettes + a stapler (0.15 m = ~37 px) drop: stapler needs a cut-in in both formats."),
 ("S38","BG3",250,1.2,2.0,None,"TRACK","Exit walk with box: only the last ~2 m of walk is possible in 1.3 s (1.5 m/s)."),
 ("S39","BG4",240,1.6,1.8,None,"","Sofa two-shot, box on lap: fits at z<=1.5. Seated REV2 poses are NOT drawn yet."),
 ("S40","BG4",240,1.0,5.5,None,"RECOMPOSE","Vertical split with a jar on the divider: needs a horizontal split and a re-stack of A1-A3 (see guide)."),
 ("S41","BG4",240,1.6,2.2,None,"","Table, jar, plant, two mugs, her entrance. Tilt-down to the small plant is the S42 match-cut anchor."),
 ("S42","BG5",90,1.0,18.0,None,"RECOMPOSE","House is ~18 m wide: a 6.7 m portrait window cannot show it. Use a vertical crane-up reveal instead of a lateral pull-back."),
 ("S43","BG5",90,2.5,3.0,None,"","Son+daughter+bike 3 m: fits at z<=2.0 (needs 4K plate detail)."),
 ("S44","BG4",240,1.0,5.5,None,"TRACK","Cabinet (left third) to hook (right third) are ~860 px apart: window travels ~2x the 16:9 track."),
 ("S45","BG4",1400,1.0,0.96,None,"EXTEND","Each photo must read at 70% of the delivered width: the 9:16 window must be ~1914 plate px wide = 3403 px tall. Wall plate needs vertical extension."),
 ("S46","BG4",240,1.0,3.0,2.1,"","Armchair + floor-to-ceiling window with the bike visible. Rule: window pane <= 2.1 m wide."),
 ("S47","BG4",240,5.0,0.4,None,"","ECU of framed sepia photo: SIMPLE if the S33 panel art is cropped portrait."),
 ("S48","BG4",240,1.6,1.2,None,"","Vertical window + sill photo: SIMPLE, better in portrait."),
 ("S50","BG4",240,1.0,4.8,None,"PAN","Hook -> door is ~4.8 m: window follows him left to the door."),
 ("S51","BG5",180,2.0,2.1,None,"","Low medium on bike mounting: SIMPLE."),
 ("S52","BG5",180,1.0,2.1,None,"TRACK","Bike-locked window; parallax identical, just narrower. Bike is 62% of the window width."),
 ("S54","BG5",180,1.0,2.5,None,"","Low-angle wide: SIMPLE."),
 ("S55","BG5",180,1.0,2.1,None,"","Wheelie rotating past vertical suits portrait. Needs the roll-safe plate."),
 ("S56","BG5",180,1.0,3.0,None,"","Bike flips out of frame; keep the distant bird inside the central window."),
 ("S57","BG5",180,1.0,3.6,2.8,"","Upside-down bike + rolling helmet: helmet must stop within 0.7 m of the bike."),
 ("S58","BG5",180,2.0,1.6,None,"","Medium -> ECU of the grandfather on the grass: SIMPLE."),
]

def classify(row):
    sid, bg, ppm, z, span, span_c, kind, note = row
    w916 = WIN / z / ppm  # metres visible in a 9:16 window at the same zoom
    need = lambda s: s * 1.1
    if kind in ("TRACK", "PAN", "RECOMPOSE", "EXTEND"):
        return kind, round(w916, 2)
    if need(span) <= w916:
        return "SIMPLE", round(w916, 2)
    if need(span) <= WIN / ppm:
        return "REFRAME", round(w916, 2)
    if span_c and need(span_c) <= WIN / ppm:
        return "CONSTRAINT", round(w916, 2)
    return "RECOMPOSE", round(w916, 2)
