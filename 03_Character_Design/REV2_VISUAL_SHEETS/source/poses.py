import math
def _n(v):
    l = math.sqrt(sum(a * a for a in v)) or 1
    return tuple(a / l for a in v)

def hand(B, d, reach=0.95):
    """shoulder-relative hand target: d=(outward, up, forward) direction, reach=fraction of arm length."""
    L = (B['arm']['up'] + B['arm']['lo']) * reach
    n = _n(d)
    return (n[0] * L, n[1] * L, n[2] * L)

def foot(dx=0.0, lift=0.0, dz=0.0):
    return (dx, lift, dz)

def make(B, name):
    P = {}
    if name == 'neutral':
        return dict(B.get('neutral_pose', {}))
    if name == 'hands_hips':
        P.update(handL=hand(B, (0.75, -0.6, 0.15), 0.62), handR=hand(B, (0.75, -0.6, 0.15), 0.62),
                 poleL=(-1, 0, -0.2), poleR=(1, 0, -0.2))
    elif name == 'arms_up':
        P.update(handL=hand(B, (0.45, 0.9, 0.1), 0.95), handR=hand(B, (0.45, 0.9, 0.1), 0.95), poleL=(-1, 0, -0.5), poleR=(1, 0, -0.5))
    elif name == 'cheer':
        P.update(handL=hand(B, (0.5, 0.85, 0.2), 0.95), handR=hand(B, (0.1, -0.9, 0.2), 0.9), poleL=(-1, 0, -0.5))
    elif name == 'point':
        P.update(handR=hand(B, (0.15, 0.1, 1.0), 1.0), handL=hand(B, (0.75, -0.6, 0.15), 0.62), poleR=(0.2, 1, 0), poleL=(-1, 0, -0.2), lean=4)
    elif name == 'point_up':
        P.update(handR=hand(B, (0.3, 0.9, 0.5), 1.0), handL=hand(B, (0.75, -0.6, 0.15), 0.62), poleR=(1, 0, -0.5), poleL=(-1, 0, -0.2))
    elif name == 'crossed':
        P.update(handL=(0.0 + B['sx'] * 0.55, -B['arm']['up'] * 0.95, B['arm']['up'] * 0.55), handR=(B['sx'] * 0.55, -B['arm']['up'] * 0.95, B['arm']['up'] * 0.55))
        P['handL'] = (-B['sx'] * 0.45, -B['arm']['up'] * 0.95, B['arm']['up'] * 0.6)
        P['handR'] = (-B['sx'] * 0.45, -B['arm']['up'] * 1.1, B['arm']['up'] * 0.6)
        P.update(poleL=(-0.3, -1, 0), poleR=(0.3, -1, 0))
    elif name == 'shrug':
        P.update(handL=hand(B, (0.8, 0.0, 0.35), 0.7), handR=hand(B, (0.8, 0.0, 0.35), 0.7), poleL=(-0.3, -1, 0), poleR=(0.3, -1, 0))
    elif name == 'walk':
        P.update(handL=hand(B, (0.1, -0.7, 0.7), 0.9), handR=hand(B, (0.1, -0.8, -0.6), 0.9),
                 footL=foot(0, 0.0, 0.42), footR=foot(0, 0.16, -0.42), poleL=(-0.2, -0.2, -1), poleR=(0.2, -0.2, -1), lean=3)
    elif name == 'fists':
        P.update(handL=hand(B, (0.25, 0.35, 0.9), 0.6), handR=hand(B, (0.25, 0.3, 0.9), 0.62), poleL=(-1, -1, 0), poleR=(1, -1, 0),
                 footL=foot(-0.05, 0, 0.3), footR=foot(0.05, 0, -0.3), lean=5)
    elif name == 'slump':
        P.update(lean=16, hip_dz=-0.05)
    elif name == 'wave':
        P.update(handR=hand(B, (0.5, 0.8, 0.3), 0.95), poleR=(1, 0, -0.4))
    elif name == 'haymaker':
        P.update(handR=hand(B, (1.0, 0.1, 0.5), 1.0), handL=hand(B, (0.3, -0.3, 0.8), 0.5), poleR=(0, -1, -0.5),
                 footL=foot(-0.1, 0, 0.35), footR=foot(0.1, 0, -0.35), lean=12)
    elif name == 'swagger':
        P.update(handL=hand(B, (0.25, -0.5, 0.5), 0.55), handR=hand(B, (0.3, -0.5, -0.4), 0.8), footL=foot(0, 0, 0.3), footR=foot(0, 0.1, -0.3), lean=-4, hip_dx=0.1)
    elif name == 'clasp':
        P.update(handL=hand(B, (-0.5, -0.8, 0.5), 0.8), handR=hand(B, (-0.5, -0.8, 0.5), 0.8))
    elif name == 'lean_in':
        P.update(lean=22, handL=hand(B, (0.2, -0.7, 0.6), 0.9), handR=hand(B, (0.2, -0.7, 0.6), 0.9))
    elif name == 'stoop_cane':
        P.update(lean=16, handR=hand(B, (0.2, -0.9, 0.5), 0.9))
    elif name == 'stomp':
        P.update(handR=hand(B, (0.5, 0.1, 0.9), 1.0), handL=hand(B, (0.8, -0.55, 0.1), 0.6), footL=foot(-0.05, 0, 0.45), footR=foot(0.05, 0, -0.3), lean=10)
    for k, v in B.get('neutral_pose', {}).items():
        if k in ('hip_dz',) and k not in P:
            P[k] = v
    return P
