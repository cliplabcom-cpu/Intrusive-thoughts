"""Generic expression library. brow tuple = (dy, ang, bend): dy<0 raises; ang>0 drops the inner end (angry); bend arches."""
def X(**k): return k

def lib(skew=0.03, grinw=24):
    sk = skew
    E = {}
    E['neutral'] = X(mouth=dict(curve=0.008, skew=sk * 0.5, w=grinw * 0.7))
    E['smile'] = X(mouth=dict(curve=0.016, skew=sk, w=grinw * 0.85), browR=(-0.01, 0, 0.3))
    E['grin'] = X(mouth=dict(curve=0.022, skew=sk, open=0.05, teeth=0.03, w=grinw), browL=(-0.01, 0, .3), browR=(-0.03, 0, .3))
    E['laugh'] = X(eye=0.0, closed_curve=-0.5, browL=(-0.035, -0.3, .4), browR=(-0.05, -0.3, .4),
                   mouth=dict(curve=0.03, skew=sk, open=0.13, teeth=0.035, w=grinw * 1.05))
    E['angry'] = X(eye=0.8, lid=0.3, browL=(0.012, 1.0, 0), browR=(0.0, 1.0, 0), look=(0, 0),
                   mouth=dict(curve=-0.012, skew=0, open=0.03, teeth=0.025, teeth_lo=0.02, w=grinw * 0.8))
    E['shock'] = X(eye=1.3, pupil=0.7, browL=(-0.06, -0.4, .5), browR=(-0.08, -0.4, .5),
                   mouth=dict(curve=0.0, skew=0, open=0.12, w=8, pow=0.5, tongue=True))
    E['worried'] = X(eye=1.1, look=(0.7, -0.2), browL=(-0.03, -0.9, .2), browR=(-0.03, -0.9, .2),
                     mouth=dict(curve=-0.016, skew=-sk * .5, w=grinw * 0.6))
    E['smug'] = X(lid=0.38, look=(0.5, 0), browL=(0.0, 0.2, 0), browR=(-0.05, -0.1, .4),
                  mouth=dict(curve=0.018, skew=sk * 1.3, w=grinw * 0.8, shift=3))
    E['scream'] = X(eye=0.0, closed_curve=0.55, browL=(-0.03, 0.7, .3), browR=(-0.04, 0.7, .3),
                    mouth=dict(curve=-0.01, skew=0, open=0.22, teeth=0.03, w=grinw * 0.85, pow=0.55))
    E['sad'] = X(eye=0.85, lid=0.2, look=(0, 0.6), browL=(-0.01, -1.1, .1), browR=(-0.01, -1.1, .1),
                 mouth=dict(curve=-0.02, skew=0, w=grinw * 0.6))
    E['deadpan'] = X(eye=0.9, lid=0.3, browL=(0.004, 0, 0), browR=(0.0, 0, 0), mouth=dict(curve=0.0, skew=0, w=grinw * 0.55))
    E['blank'] = X(eye=0.9, pupil=0.45, no_glint=True, browL=(0.0, 0, 0), browR=(0.0, 0, 0), mouth=dict(curve=0.0, skew=0, w=grinw * 0.45))
    E['sleepy'] = X(eye=0.0, closed_curve=0.3, browL=(0.012, -0.3, .2), browR=(0.012, -0.3, .2), mouth=dict(curve=0.004, skew=0, open=0.03, w=grinw * 0.4, pow=0.6))
    E['strain'] = X(eye=1.25, pupil=1.0, browL=(0.0, 0.5, 0), browR=(-0.02, 0.5, 0), flush=('#E5484D', 0.35),
                    mouth=dict(curve=-0.02, skew=0, open=0.0, w=grinw * 0.5))
    return E
