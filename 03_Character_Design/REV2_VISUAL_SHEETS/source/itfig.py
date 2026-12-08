"""Wrap Head + Fig into one drawable character figure."""
from itcore import *
from ithead import Head
from itbody import Fig
from itdraw import draw_head

def figure(ch, theta, ox, ground, H, pose=None, ex=None, gap=False, head_yaw=0.0, sil=False, sil_col=None):
    """ch: dict(body=B, head=spec, hscale=head size relative to body H unit). H = px per head-height of THIS char."""
    prev = STATE['sil'], STATE['sil_col']
    STATE['sil'] = sil
    if sil_col: STATE['sil_col'] = sil_col
    B = ch['body']; spec = ch['head']
    pose = pose or {}
    fg = Fig(B, H, theta, ox, ground, pose)
    db = B.get('deco_back'); df = B.get('deco_front')
    body = fg.draw(None, db, df)
    hx, hy = fg.head_anchor
    head_th = theta + head_yaw + pose.get('head_yaw', 0)
    hd = Head(H * ch.get('hs', 1.0), spec, head_th, hx + pose.get('hx', 0) * H, hy - H * ch.get('hs', 1.0) + H * 0.02 * 0, lw=fg.lw)
    svg = body
    tilt = pose.get('tilt', 0)
    hsv = draw_head(hd, spec, ex or {}, gap=gap)
    if tilt:
        hsv = f'<g transform="rotate({tilt} {f(hx)} {f(hy)})">{hsv}</g>'
    svg += hsv
    STATE['sil'], STATE['sil_col'] = prev
    return svg
