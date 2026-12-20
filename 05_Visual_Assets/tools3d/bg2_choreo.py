"""Stage 3D BG2: S16-S25 choreography with posed REV2 figures. Time t = seconds from the start of S16 (0:27.0).
Shot starts: S16 0.0 | S17 2.0 | S18 4.6 | S19 7.2 | S20 9.0 | S21 11.2 | S22 13.2 | S23 14.8 | S24 16.0 | S25 16.7 | end 18.4."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scene import *
import fx
TB, BB = BP.TB, BP.BB
tp, bp, hd, ft = BP.tp, BP.bp, BP.hd, BP.ft
SHOTS = [("S16", 0.0), ("S17", 2.0), ("S18", 4.6), ("S19", 7.2), ("S20", 9.0), ("S21", 11.2), ("S22", 13.2), ("S23", 14.8), ("S24", 16.0), ("S25", 16.7), ("end", 18.4)]
def shot(t): return [n for n, s in SHOTS if s <= t + 1e-9][-1] if t < 18.4 else "end"
TX, BX, GY = 800, 1097, 860; DENT = (825, 395)
EXT = lambda **k: k
# ------------------------------------------------------------------ TEEN
def ts(**k): return tp(**k)
STAND = ts()
HANDS_HALF = dict(handL=hd(TB, (0, .2, .7), .6), handR=hd(TB, (0, .2, .7), .6))
HOP_ARMS = dict(handL=hd(TB, (0, .75, .65), 1.0), handR=hd(TB, (0, .8, .6), 1.0), poleL=(0, -.3, -1), poleR=(0, -.3, -1))
CROUCH = dict(dy=-.55, hip_dy=-.4, knee_pole=(0, 0, 1), footL=ft(0, 0, .45), footR=ft(0, 0, .1))
DUCK = dict(dy=-1.35, hip_dy=-1.0, lean=14, knee_pole=(0, 0, 1), footL=ft(0, 0, .55), footR=ft(0, 0, .1),
            handL=hd(TB, (0, .7, .35), .75), handR=hd(TB, (0, .7, .35), .75))
FISTS = dict(handL=hd(TB, (0.25, .35, .9), .6), handR=hd(TB, (0.25, .3, .9), .62), poleL=(-1, -1, 0), poleR=(1, -1, 0), footL=ft(-.05, 0, .3), footR=ft(.05, 0, -.3), lean=5)
TEEN_KEYS = [
 # S16 locker stack, two shoves
 Key(0.0, x=800, theta=165, pose=ts(lean=4, handL=hd(TB, (.2, .2, .9), .8), handR=hd(TB, (.2, .5, .9), .85), poleL=(0, -1, -.2), poleR=(0, -1, -.2)), ex="neutral", mode="h"),
 Key(0.5, x=782, theta=140, rot=-5, pose=ts(lean=-14, hip_dz=-.1, handL=hd(TB, (.9, .5, .2), 1.0), handR=hd(TB, (-.9, .2, .2), .9), poleL=(0, -1, 0), poleR=(0, -1, 0), footL=ft(0, 0, -.5), footR=ft(0, .1, .1)), ex="shock", mode="h"),
 Key(0.7, x=782, theta=140, rot=-5, pose=ts(lean=-14, hip_dz=-.1, handL=hd(TB, (.9, .5, .2), 1.0), handR=hd(TB, (-.9, .2, .2), .9), poleL=(0, -1, 0), poleR=(0, -1, 0), footL=ft(0, 0, -.5), footR=ft(0, .1, .1)), ex="shock"),
 Key(1.0, x=800, theta=165, pose=ts(lean=6, handL=hd(TB, (.1, 0, .9), .55), handR=hd(TB, (.1, 0, .9), .55), poleL=(0, -1, -.2), poleR=(0, -1, -.2)), ex="neutral", mode="h"),
 Key(1.4, x=762, theta=130, rot=-9, pose=ts(lean=-24, hip_dz=-.2, handL=hd(TB, (1, .6, -.1), 1.0), handR=hd(TB, (-.9, .7, .1), 1.0), poleL=(0, -1, 0), poleR=(0, -1, 0), footL=ft(0, .3, -.7), footR=ft(0, 0, .1)), ex="shock"),
 Key(1.65, x=762, theta=130, rot=-9, pose=ts(lean=-24, hip_dz=-.2, handL=hd(TB, (1, .6, -.1), 1.0), handR=hd(TB, (-.9, .7, .1), 1.0), poleL=(0, -1, 0), poleR=(0, -1, 0), footL=ft(0, .3, -.7), footR=ft(0, 0, .1)), ex="shock"),
 Key(2.0, x=790, theta=150, pose=ts(lean=14, handL=hd(TB, (0, -1, .3), .95), handR=hd(TB, (0, -1, .3), .95)), ex="blank", mode="h"),
 # S17 snatch (pack leaves his back at 2.2), turn, two hops, slump, pack on head, pats
 Key(2.2, x=790, theta=150, pose=ts(lean=-12, handL=hd(TB, (.3, .3, .6), 1.0), handR=hd(TB, (.3, .3, .6), 1.0)), ex="shock", nopack=True),
 Key(2.45, x=800, theta=90, pose=ts(lean=8, handL=hd(TB, (0, .2, .7), .7), handR=hd(TB, (0, .2, .7), .7)), ex="worried", nopack=True),
 Key(2.6, x=815, theta=90, pose=ts(**CROUCH, lean=10, **HOP_ARMS), ex="angry", nopack=True),
 Key(2.75, x=850, theta=90, lift=48, pose=ts(lean=4, footL=ft(0, .3, -.2), footR=ft(0, .5, -.4), **HOP_ARMS), ex="strain", nopack=True),
 Key(2.9, x=860, theta=90, pose=ts(**CROUCH, lean=14, handL=hd(TB, (0, -.2, .5), .8), handR=hd(TB, (0, -.2, .5), .8)), ex="worried", nopack=True),
 Key(3.05, x=860, theta=90, pose=ts(lean=8, handL=hd(TB, (0, .1, .6), .7), handR=hd(TB, (0, .1, .6), .7)), ex="angry", nopack=True),
 Key(3.2, x=872, theta=90, pose=ts(**CROUCH, lean=10, **HOP_ARMS), ex="angry", nopack=True),
 Key(3.35, x=900, theta=90, lift=50, pose=ts(lean=4, footL=ft(0, .3, -.2), footR=ft(0, .5, -.4), **HOP_ARMS), ex="strain", nopack=True),
 Key(3.5, x=905, theta=90, pose=ts(**CROUCH, lean=16, handL=hd(TB, (0, -.2, .5), .8), handR=hd(TB, (0, -.2, .5), .8)), ex="sad", nopack=True),
 Key(3.9, x=905, theta=90, pose=ts(lean=18, handL=hd(TB, (0, -1, .3), .95), handR=hd(TB, (0, -1, .3), .95)), ex="sad", nopack=True),
 Key(4.2, x=905, theta=90, pose=ts(lean=24, tilt=0, handL=hd(TB, (0, -1, .3), .95), handR=hd(TB, (0, -1, .3), .95)), ex="blank", nopack=True),
 Key(4.6, x=905, theta=90, pose=ts(lean=24, handL=hd(TB, (0, -1, .3), .95), handR=hd(TB, (0, -1, .3), .95)), ex="blank", nopack=True),
 # S19 push (S18 is the ECU face shot; 7.2 starts him at the mark 810)
 Key(7.2, x=810, theta=90, pose=ts(lean=8, handL=hd(TB, (0, -1, .3), .95), handR=hd(TB, (0, -1, .3), .95)), ex="angry", nopack=True, mode="h"),
 Key(7.45, x=835, theta=90, pose=ts(lean=10, footL=ft(0, 0, .75), footR=ft(0, 0, -.5), handL=hd(TB, (0, .5, .8), .9), handR=hd(TB, (0, .5, .8), .9)), ex="angry", nopack=True),
 Key(7.7, x=850, theta=90, pose=ts(lean=22, footL=ft(0, 0, .85), footR=ft(0, 0, -.55)), abs={"handL": (1022, 470), "handR": (1022, 462)}, ex="angry", nopack=True),
 Key(8.1, x=850, theta=90, pose=ts(lean=22, footL=ft(0, 0, .85), footR=ft(0, 0, -.55)), abs={"handL": (1030, 470), "handR": (1030, 462)}, ex="shock", nopack=True),
 Key(8.4, x=850, theta=90, pose=ts(lean=20, footL=ft(0, 0, .85), footR=ft(0, 0, -.55), handL=hd(TB, (0, .15, .95), .95), handR=hd(TB, (0, .1, .95), .95)), ex="shock", nopack=True),
 Key(9.0, x=850, theta=90, pose=ts(lean=20, footL=ft(0, 0, .85), footR=ft(0, 0, -.55), handL=hd(TB, (0, .15, .95), .95), handR=hd(TB, (0, .1, .95), .95)), ex="shock", nopack=True),
 # S21
 Key(11.2, x=800, theta=90, pose=ts(lean=6, **HANDS_HALF), ex=EXT(eye=.42, pupil=.3, browL=(-.03, -.9, .2), browR=(-.03, -.9, .2), mouth=dict(curve=-.01, skew=0, w=14)), nopack=True, mode="h"),
 Key(11.6, x=800, theta=90, pose=ts(lean=6, **HANDS_HALF), ex=EXT(eye=.42, pupil=.3, browL=(-.03, -.9, .2), browR=(-.03, -.9, .2), mouth=dict(curve=-.01, skew=0, w=14)), nopack=True),
 Key(11.8, x=800, theta=90, pose=ts(**{**DUCK, "lean": 10}), ex="shock", nopack=True, mode="h"),
 Key(12.2, x=800, theta=90, pose=ts(**{**DUCK, "lean": 10}), ex="shock", nopack=True),
 Key(12.3, x=806, theta=90, pose=ts(lean=4, handL=hd(TB, (0, .15, .8), .7), handR=hd(TB, (0, .15, .8), .7)), ex="grin", nopack=True),
 Key(12.5, x=826, theta=90, pose=ts(lean=16, footL=ft(0, 0, .5), footR=ft(0, 0, -.3), handL=hd(TB, (0, .1, .6), .6)), abs={"handR": ("head", -30, -12)}, ex="grin", nopack=True),
 Key(12.7, x=826, theta=90, pose=ts(lean=14, footL=ft(0, 0, .5), footR=ft(0, 0, -.3), handL=hd(TB, (0, .1, .6), .6)), abs={"handR": ("head", -30, -12)}, ex=EXT(**{k: v for k, v in BP.E_("teen16")["grin"].items()}, eye=1.2), nopack=True, mode="h"),
 Key(12.78, x=826, theta=90, pose=ts(lean=14, footL=ft(0, 0, .5), footR=ft(0, 0, -.3), handL=hd(TB, (0, .1, .6), .6), handR=hd(TB, (0, .3, .8), .7)), ex=EXT(**{k: v for k, v in BP.E_("teen16")["grin"].items()}, eye=1.2), nopack=True),
 Key(13.2, x=826, theta=90, pose=ts(lean=14, footL=ft(0, 0, .5), footR=ft(0, 0, -.3), handL=hd(TB, (0, .1, .6), .6), handR=hd(TB, (0, .3, .8), .7)), ex=EXT(**{k: v for k, v in BP.E_("teen16")["grin"].items()}, eye=1.2), nopack=True),
] 
GRIN_FROZEN = EXT(**{k: v for k, v in BP.E_("teen16")["grin"].items()}, eye=1.2)
HEADLOCK = dict(lean=72, dy=-.35, hip_dy=-.2, head_yaw=-20, handL=hd(TB, (0, .15, .8), .9), handR=hd(TB, (0, .1, .8), .9), poleL=(0, -1, 0), poleR=(0, -1, 0))
TEEN_KEYS += [
 # S22 headlock + noogie: scooped (x moves toward the bully), legs run in the air (2 cycles = 0.5 s each), release, stagger
 Key(13.5, x=830, theta=90, pose=ts(lean=40, footL=ft(0, 0, .45), footR=ft(0, 0, -.2), handL=hd(TB, (0, .3, .8), .8), handR=hd(TB, (0, .1, .8), .8)), ex="shock", nopack=True),
 Key(13.7, x=745, theta=90, lift=18, pose=ts(**HEADLOCK, footL=ft(0, .5, .7), footR=ft(0, 0, -.7)), ex="scream", nopack=True),
 Key(13.95, x=745, theta=90, lift=18, pose=ts(**HEADLOCK, footL=ft(0, 0, -.7), footR=ft(0, .5, .7)), ex="scream", nopack=True),
 Key(14.2, x=745, theta=90, lift=18, pose=ts(**HEADLOCK, footL=ft(0, .5, .7), footR=ft(0, 0, -.7)), ex="scream", nopack=True),
 Key(14.45, x=745, theta=90, lift=18, pose=ts(**HEADLOCK, footL=ft(0, 0, -.7), footR=ft(0, .5, .7)), ex="scream", nopack=True),
 Key(14.5, x=745, theta=90, lift=18, pose=ts(**HEADLOCK, footL=ft(0, .5, .7), footR=ft(0, 0, -.7)), ex="scream", nopack=True, mode="h"),
 Key(14.6, x=770, theta=90, pose=ts(lean=34, handL=hd(TB, (0, -.3, .4), .9), handR=hd(TB, (0, -.3, .4), .9)), ex="sleepy", nopack=True, rot=4),
 Key(14.8, x=820, theta=90, pose=ts(lean=18, handL=hd(TB, (0, -.8, .4), .9), handR=hd(TB, (0, -.8, .4), .9)), ex="sleepy", nopack=True, rot=-5),
 # S23 wobbles up, boxer bob, eyes cross to the finger
 Key(15.1, x=805, theta=90, pose=ts(**{**FISTS, "lean": 8}), ex="strain", nopack=True, rot=3),
 Key(15.25, x=800, theta=90, pose=ts(dy=-.1, **{**FISTS, "lean": 3}), ex="angry", nopack=True, rot=-2),
 Key(15.4, x=800, theta=90, pose=ts(**{**FISTS, "lean": 8}), ex="angry", nopack=True, rot=2),
 Key(15.5, x=800, theta=90, pose=ts(**{**FISTS, "lean": 8}), ex=EXT(eye=1.0, look=(1, 0), browL=(-.03, -.6, .2), browR=(-.03, -.6, .2), mouth=dict(curve=-.01, skew=0, w=14)), nopack=True),
 Key(16.0, x=800, theta=90, pose=ts(**{**FISTS, "lean": 8}), ex=EXT(eye=1.0, look=(1, 0), browL=(-.03, -.6, .2), browR=(-.03, -.6, .2), mouth=dict(curve=-.01, skew=0, w=14)), nopack=True),
 # S24 flick (eyes cross at 16.4), S25 rigid wobble, plank fall, flat
 Key(16.3, x=800, theta=90, pose=ts(**{**FISTS, "lean": 8}), ex=EXT(eye=1.0, look=(1, 0), browL=(-.03, -.6, .2), browR=(-.03, -.6, .2), mouth=dict(curve=-.01, skew=0, w=14)), nopack=True, rot=0),
 Key(16.4, x=800, theta=90, pose=ts(lean=-4, handL=hd(TB, (0, -1, .3), .95), handR=hd(TB, (0, -1, .3), .95), head_yaw=0), ex=EXT(eye=1.0, look=(0, 0), cross=1, browL=(-.04, -.5, .2), browR=(-.04, -.5, .2), mouth=dict(curve=0, skew=0, open=.05, w=8, pow=.6)), nopack=True, rot=0),
 Key(16.7, x=800, theta=90, pose=ts(lean=-4, handL=hd(TB, (0, -1, .3), .95), handR=hd(TB, (0, -1, .3), .95)), ex=EXT(eye=1.0, look=(0, 0), cross=1, mouth=dict(curve=0, skew=0, open=.05, w=8, pow=.6)), nopack=True, rot=0, pivx=-25),
 Key(16.9, x=800, theta=90, pose=ts(lean=-4, handL=hd(TB, (0, -1, .3), .95), handR=hd(TB, (0, -1, .3), .95)), ex=EXT(eye=1.0, cross=1, mouth=dict(curve=0, skew=0, open=.05, w=8, pow=.6)), nopack=True, rot=3, pivx=-25),
 Key(17.0, x=800, theta=90, pose=ts(lean=-4, handL=hd(TB, (0, -1, .3), .95), handR=hd(TB, (0, -1, .3), .95)), ex=EXT(eye=1.0, cross=1, mouth=dict(curve=0, skew=0, open=.05, w=8, pow=.6)), nopack=True, rot=3, pivx=-25),
 Key(17.1, x=800, theta=90, pose=ts(lean=-4, handL=hd(TB, (0, -1, .3), .95), handR=hd(TB, (0, -1, .3), .95)), ex=EXT(eye=1.0, cross=1, mouth=dict(curve=0, skew=0, open=.05, w=8, pow=.6)), nopack=True, rot=-6, pivx=-25),
 Key(17.4, x=800, theta=90, pose=ts(lean=-4, handL=hd(TB, (0, -.4, -.2), .9), handR=hd(TB, (0, -.4, -.2), .9)), ex="sleepy", nopack=True, rot=-92, pivx=-25),
 Key(17.5, x=800, theta=90, pose=ts(lean=-4, handL=hd(TB, (0, -.4, -.2), .9), handR=hd(TB, (0, -.4, -.2), .9)), ex="sleepy", nopack=True, rot=-86, lift=8, pivx=-25),
 Key(17.6, x=800, theta=90, pose=ts(lean=-4, handL=hd(TB, (0, -.4, -.2), .9), handR=hd(TB, (0, -.4, -.2), .9)), ex="sleepy", nopack=True, rot=-90, pivx=-25),
 Key(18.4, x=800, theta=90, pose=ts(lean=-4, handL=hd(TB, (0, -.4, -.2), .9), handR=hd(TB, (0, -.4, -.2), .9)), ex="sleepy", nopack=True, rot=-90, pivx=-25),
]

# ------------------------------------------------------------------ BULLY
SM = BP.E_("bully")["smile"]; LAUGH = BP.E_("bully")["laugh"]; ANGRY = BP.E_("bully")["angry"]; SHOCK = BP.E_("bully")["shock"]
STARE = EXT(eye=.55, lid=.5, look=(0, 1), browL=(.01, .4, 0), browR=(.01, .4, 0), mouth=dict(curve=0, skew=0, w=16))
DISBELIEF = EXT(eye=1.15, look=(0, 0), browL=(-.03, -1, .2), browR=(-.03, -1, .2), mouth=dict(curve=-.016, skew=0, open=.03, w=15))
FURIOUS = EXT(eye=.8, lid=.35, browL=(.025, 1.4, 0), browR=(.02, 1.4, 0), mouth=dict(curve=-.02, skew=0, open=.05, teeth=.035, teeth_lo=.03, w=20))
CRY = EXT(eye=1.0, browL=(-.02, -1.2, .2), browR=(-.02, -1.2, .2), mouth=dict(curve=-.03, skew=0, open=.07, w=18, teeth=0.0))
NOCAP = dict(nocap=True)
def bs(**k): return bp(**k)
BULLY_KEYS = [
 # S16: lazy idle, shadow, shove 1 (0.5), lazy watch, shove 2 (1.3), laugh
 Key(0.0, x=1097, theta=-90, pose=bs(), ex=SM, mode="h"),
 Key(0.3, x=1097, theta=-90, pose=bs(lean=4, handR=hd(BB, (0, .1, .5), .5), poleR=(0, -1, -.6), handL=hd(BB, (-.2, -.7, .3), .5)), ex=SM),
 Key(0.5, x=1090, theta=-90, pose=bs(lean=16, hip_dz=.15, handR=hd(BB, (0, .08, 1), 1.0), poleR=(0, -1, -.1), footR=ft(0, 0, .5), footL=ft(0, 0, -.35)), ex=LAUGH),
 Key(0.7, x=1090, theta=-90, pose=bs(lean=16, hip_dz=.15, handR=hd(BB, (0, .08, 1), 1.0), poleR=(0, -1, -.1), footR=ft(0, 0, .5), footL=ft(0, 0, -.35)), ex=LAUGH),
 Key(1.0, x=1097, theta=-90, pose=bs(), ex=SM, mode="h"),
 Key(1.2, x=1097, theta=-90, pose=bs(lean=6, handR=hd(BB, (0, .1, .5), .5), poleR=(0, -1, -.6)), ex=SM),
 Key(1.4, x=1085, theta=-90, pose=bs(lean=22, hip_dz=.22, handR=hd(BB, (0, .1, 1), 1.0), poleR=(0, -1, -.1), footR=ft(0, 0, .6), footL=ft(0, 0, -.4)), ex=LAUGH),
 Key(1.65, x=1085, theta=-90, pose=bs(lean=22, hip_dz=.22, handR=hd(BB, (0, .1, 1), 1.0), poleR=(0, -1, -.1), footR=ft(0, 0, .6), footL=ft(0, 0, -.4)), ex=LAUGH),
 Key(1.9, x=1097, theta=-90, pose=bs(lean=-4, tilt=6), ex=LAUGH, mode="h"),
 # S17: snatch with a visible stride (0.11 m), pack overhead + lean back, hops are dodged, cry mime, drop, two pats
 Key(2.0, x=1097, theta=-90, pose=bs(lean=-4, tilt=6), ex=LAUGH),
 Key(2.15, x=1062, theta=-90, pose=bs(lean=22, hip_dz=.2, handR=hd(BB, (0, .15, 1), 1.0), handL=hd(BB, (0, .1, 1), 1.0), poleR=(0, -1, -.2), poleL=(0, -1, -.2), footR=ft(0, 0, .8), footL=ft(0, 0, -.5)), ex=SM),
 Key(2.4, x=1105, theta=-90, pose=bs(lean=-12, handR=hd(BB, (0, 1, -.2), 1.0), poleR=(0, .2, 1), handL=hd(BB, (-.2, -.5, .4), .6)), ex=LAUGH),
 Key(2.75, x=1112, theta=-90, pose=bs(lean=-14, handR=hd(BB, (.1, 1, -.35), 1.0), poleR=(0, .2, 1), handL=hd(BB, (-.2, -.5, .4), .6)), ex=LAUGH),
 Key(3.0, x=1100, theta=-90, pose=bs(lean=-8, handR=hd(BB, (0, 1, .1), 1.0), poleR=(0, .2, 1), handL=hd(BB, (-.2, -.5, .4), .6)), ex=SM),
 Key(3.35, x=1112, theta=-90, pose=bs(lean=-14, handR=hd(BB, (.1, 1, -.35), 1.0), poleR=(0, .2, 1), handL=hd(BB, (-.2, -.5, .4), .6)), ex=LAUGH),
 # cry mime: far hand keeps the pack, near fist rubs the eye, hip cocked
 Key(3.5, x=1100, theta=-90, pose=bs(lean=-4, hip_dx=.1, handR=hd(BB, (.1, .8, .6), .42), poleR=(0, -.5, -.3), handL=hd(BB, (.1, .9, -.1), 1.0), poleL=(0, .2, 1)), ex=CRY),
 Key(3.7, x=1100, theta=-90, pose=bs(lean=-4, hip_dx=.1, handR=hd(BB, (.1, .85, .55), .4), poleR=(0, -.5, -.3), handL=hd(BB, (.1, .9, -.1), 1.0), poleL=(0, .2, 1)), ex=CRY),
 Key(3.9, x=1100, theta=-90, pose=bs(lean=-4, hip_dx=.1, handR=hd(BB, (.1, .8, .6), .42), poleR=(0, -.5, -.3), handL=hd(BB, (.1, .9, -.1), 1.0), poleL=(0, .2, 1)), ex=CRY),
 # drop pack on his head (4.0-4.2), pats at 4.3 and 4.45
 Key(4.0, x=1100, theta=-90, pose=bs(lean=8, handL=hd(BB, (0, .65, .85), 1.0), poleL=(0, -.3, -1), handR=hd(BB, (.1, -.6, .3), .5)), ex=SM),
 Key(4.2, x=1100, theta=-90, pose=bs(lean=6, handL=hd(BB, (0, .3, .9), 1.0), poleL=(0, -.3, -1), handR=hd(BB, (.1, -.6, .3), .5)), ex=SM),
 Key(4.3, x=1100, theta=-90, pose=bs(lean=8, handR=hd(BB, (0, .1, 1), .9), poleR=(0, -1, -.2)), abs={"handR": ("head", 36, -30)}, ex=SM),
 Key(4.4, x=1100, theta=-90, pose=bs(lean=4, handR=hd(BB, (0, .1, 1), .7), poleR=(0, -1, -.2)), abs={"handR": ("head", 62, -30)}, ex=SM),
 Key(4.5, x=1100, theta=-90, pose=bs(lean=8, handR=hd(BB, (0, .1, 1), .9), poleR=(0, -1, -.2)), abs={"handR": ("head", 36, -30)}, ex=SM),
 Key(4.6, x=1100, theta=-90, pose=bs(lean=4), ex=SM),
 # S19: mid-laugh head back, hit on the chest (7.7), slide back one 0.33 m step (8.0-8.6), windmill, cap pops
 Key(7.2, x=1097, theta=-90, pose=bs(lean=-6, tilt=8), ex=LAUGH, mode="h"),
 Key(7.65, x=1097, theta=-90, pose=bs(lean=-6, tilt=8), ex=LAUGH),
 Key(7.7, x=1100, theta=-90, pose=bs(lean=-16, tilt=4, handR=hd(BB, (0, .3, .1), .7), handL=hd(BB, (0, .3, .1), .7)), ex=SHOCK),
 Key(8.1, x=1100, theta=-90, pose=bs(lean=-18, handR=hd(BB, (0, .8, -.3), 1.0), poleR=(0, 0, 1), handL=hd(BB, (0, -.6, -.7), 1.0), poleL=(0, 0, 1), footL=ft(0, 0, -.6)), ex=SHOCK),
 Key(8.35, x=1150, theta=-90, pose=bs(lean=-12, handR=hd(BB, (0, -.5, -.8), 1.0), poleR=(0, 0, 1), handL=hd(BB, (0, .9, -.3), 1.0), poleL=(0, 0, 1), footL=ft(0, 0, -.9), footR=ft(0, .2, .1)), ex=SHOCK),
 Key(8.6, x=1206, theta=-90, pose=bs(lean=-4, handR=hd(BB, (0, -.3, .3), .6), handL=hd(BB, (0, -.3, .3), .6)), ex=SHOCK),
 Key(9.0, x=1206, theta=-90, pose=bs(lean=-4), ex=DISBELIEF),
]
BULLY_KEYS += [
 # S20 (MCU): reset to the 0.90 m mark across the cut; stare down, look up, line, furious brow
 Key(9.0, x=1097, theta=-90, pose=bs(lean=6, tilt=-16, handR=hd(BB, (0, -1, .3), .95)), ex=STARE, mode="h"),
 Key(9.7, x=1097, theta=-90, pose=bs(lean=4, tilt=-2), ex=DISBELIEF),
 Key(10.9, x=1097, theta=-90, pose=bs(lean=4, tilt=-2), ex=DISBELIEF),
 Key(11.0, x=1097, theta=-90, pose=bs(lean=8, tilt=-6), ex=FURIOUS),
 # S21: A wind-up (twisted, cocked fist behind the ear), B swing/smear, C impact on the dent, tug with a braced foot, D/E pop-out and slow look down
 Key(11.2, x=1110, theta=-78, pose=bs(lean=-6, dy=-.4, hip_dy=-.3, head_yaw=-18, handL=hd(BB, (0, 0, .8), .55), poleL=(0, -1, .2), footL=ft(0, 0, .55), footR=ft(0, 0, -.45), poleR=(0, -.7, -.7)), abs={"handR": (1245, 372)}, ex=FURIOUS, mode="h"),
 Key(11.55, x=1110, theta=-78, pose=bs(lean=-6, dy=-.4, hip_dy=-.3, head_yaw=-18, handL=hd(BB, (0, 0, .8), .55), poleL=(0, -1, .2), footL=ft(0, 0, .55), footR=ft(0, 0, -.45), poleR=(0, -.7, -.7)), abs={"handR": (1245, 372)}, ex=FURIOUS),
 Key(11.65, x=1085, theta=-80, pose=bs(lean=16, hip_dz=.15, poleR=(0, -1, -.2), handL=hd(BB, (0, -.5, -.8), .8), footR=ft(0, 0, .6), footL=ft(0, 0, -.6)), abs={"handR": (985, 345)}, ex=FURIOUS),
 Key(11.8, x=1060, theta=-90, pose=bs(lean=28, hip_dz=.25, footR=ft(0, 0, .9), footL=ft(0, 0, -.9), poleR=(0, -1, -.2), handL=hd(BB, (0, -.5, -.8), .8)), abs={"handR": (848, 395)}, ex=FURIOUS),
 Key(12.0, x=1060, theta=-90, pose=bs(lean=28, hip_dz=.25, footR=ft(0, 0, .9), footL=ft(0, 0, -.9), poleR=(0, -1, -.2), handL=hd(BB, (0, -.5, -.8), .8)), abs={"handR": (848, 395)}, ex=FURIOUS),
 Key(12.25, x=1100, theta=-90, pose=bs(lean=18, hip_dz=.1, footR=ft(0, 0.55, 1.4), footL=ft(0, 0, -.9), poleR=(0, -1, -.2), poleL=(0, -1, -.2)), abs={"handR": (848, 395), "handL": (925, 408)}, ex=SHOCK),
 Key(12.5, x=1100, theta=-90, pose=bs(lean=18, hip_dz=.1, footR=ft(0, 0.55, 1.4), footL=ft(0, 0, -.9), poleR=(0, -1, -.2), poleL=(0, -1, -.2)), abs={"handR": (848, 395), "handL": (925, 408)}, ex=SHOCK),
 Key(12.7, x=1128, theta=-90, pose=bs(lean=4, hip_dz=0, footR=ft(0, 0.55, 1.4), footL=ft(0, 0, -.9), poleR=(0, -1, -.2), poleL=(0, -1, -.2)), abs={"handR": (848, 395), "handL": (925, 408)}, ex=SHOCK),
 Key(12.8, x=1128, theta=-90, pose=bs(lean=-12, handR=hd(BB, (0, .6, -.5), .9), poleR=(0, 0, 1), handL=hd(BB, (0, -.3, -.6), .8), poleL=(0, 0, 1), footL=ft(0, 0, -.5)), ex=SHOCK),
 Key(13.0, x=1110, theta=-90, pose=bs(lean=-2, tilt=-14, handR=hd(BB, (0, -.5, .5), .8), handL=hd(BB, (0, -.5, .5), .8)), ex=STARE, mode="h"),
 Key(13.2, x=1110, theta=-90, pose=bs(lean=-2, tilt=-14, handR=hd(BB, (0, -.5, .5), .8)), ex=STARE),
 # S22 step in (0.1 m) + scoop, headlock + noogie (left fist drills), release
 Key(13.5, x=1060, theta=-90, pose=bs(lean=18, hip_dz=.15, handR=hd(BB, (0, -.2, 1), 1.0), poleR=(0, -1, -.2), footR=ft(0, 0, .8), footL=ft(0, 0, -.4)), ex=LAUGH),
 Key(13.7, x=1062, theta=-90, pose=bs(lean=14, poleR=(0, -1, 0), poleL=(0, -1, 0)), abs={"handR": ("head", 24, -34), "handL": ("head", 4, -98)}, ex=LAUGH),
 Key(14.0, x=1062, theta=-90, pose=bs(lean=14, poleR=(0, -1, 0), poleL=(0, -1, 0)), abs={"handR": ("head", 24, -34), "handL": ("head", 14, -92)}, ex=LAUGH),
 Key(14.25, x=1062, theta=-90, pose=bs(lean=16, poleR=(0, -1, 0), poleL=(0, -1, 0)), abs={"handR": ("head", 24, -34), "handL": ("head", -6, -98)}, ex=LAUGH),
 Key(14.5, x=1062, theta=-90, pose=bs(lean=14, poleR=(0, -1, 0), poleL=(0, -1, 0)), abs={"handR": ("head", 24, -34), "handL": ("head", 14, -92)}, ex=LAUGH),
 Key(14.65, x=1090, theta=-90, pose=bs(lean=0, handR=hd(BB, (0, -.2, .8), .8), handL=hd(BB, (0, -.8, .3), .7)), ex=SM),
 Key(14.8, x=1097, theta=-90, pose=bs(), ex=SM),
 # S23 unbothered head tilt, finger cocked (raised) and shown
 Key(15.3, x=1097, theta=-90, pose=bs(tilt=6), ex=SM),
 Key(15.5, x=1097, theta=-90, pose=bs(tilt=6, handR=hd(BB, (0, .1, .8), .5), poleR=(0, -1, -.3)), abs={"handR": (1010, 560)}, ex=SM),
 Key(16.0, x=1097, theta=-90, pose=bs(tilt=6, handR=hd(BB, (0, .1, .8), .5), poleR=(0, -1, -.3)), abs={"handR": (1000, 520)}, ex=SM),
 # S24 finger to the forehead, flick (16.3), follow-through
 Key(16.2, x=1097, theta=-90, pose=bs(lean=8, poleR=(0, -1, -.1)), abs={"handR": ("head", 66, -68)}, ex=SM),
 Key(16.3, x=1097, theta=-90, pose=bs(lean=8, poleR=(0, -1, -.1)), abs={"handR": ("head", 66, -68)}, ex=SM),
 Key(16.4, x=1097, theta=-90, pose=bs(lean=10, poleR=(0, -1, -.1)), abs={"handR": ("head", 42, -68)}, ex=SM),
 Key(16.7, x=1097, theta=-90, pose=bs(lean=6, poleR=(0, -1, -.1)), abs={"handR": ("head", 58, -68)}, ex=SM),
 # S25 relaxed smug, bend for the cap (17.5), dust + put on (18.1), swagger off
 Key(17.0, x=1097, theta=-90, pose=bs(lean=0, handR=hd(BB, (0, -.6, .3), .6)), ex=SM),
 Key(17.25, x=1097, theta=90, pose=bs(lean=0, handR=hd(BB, (0, -.6, .3), .6)), ex=SM),  # turns toward the cap (yaw sweep through front view)
 Key(17.5, x=1105, theta=90, pose=bs(lean=84, dy=-1.15, hip_dy=-.8, hip_dx=-.3, knee_pole=(0,0,1), handR=hd(BB, (0, -1, .9), 1.0), poleR=(0, 0, -1)), abs={"handR": (1140, 850)}, ex=SM),
 Key(17.8, x=1110, theta=90, pose=bs(lean=6, handR=hd(BB, (0, .2, .5), .5), poleR=(0, -1, -.5), handL=hd(BB, (0, .2, .5), .5), poleL=(0, -1, -.5)), abs={"handR": (1140, 520), "handL": (1150, 530)}, ex=SM),
 Key(18.0, x=1110, theta=90, pose=bs(lean=0, handR=hd(BB, (.2, .9, .4), .6), poleR=(.5, .5, -.4)), abs={"handR": (1118, 275)}, ex=SM),
 Key(18.4, x=1260, theta=90, pose=bs(lean=4, handR=hd(BB, (.3, -.6, .5), .7)), ex=SM),
]
for k in BULLY_KEYS:
    if 8.05 <= k.t < 17.95 and isinstance(k.ex, dict):
        k.ex = dict(k.ex, nocap=True, spiky=(k.t >= 9.0))
    elif 8.05 <= k.t < 17.95 and isinstance(k.ex, str):
        k.ex = dict(BP.E_("bully")[k.ex], nocap=True, spiky=(k.t >= 9.0))
teen = Track("teen16", TEEN_KEYS, 330, GY); bully = Track("bully", BULLY_KEYS, 330, GY)
