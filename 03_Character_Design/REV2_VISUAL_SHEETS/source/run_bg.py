from model_sheet import *
import bgchars as bg
W, Hh = 2800, 1860
E = lib(skew=0.0)
K = 4.5
GROUPS = [('SCHOOL, AGE-8 SCENES (4 extras + protagonist for scale)', bg.SCHOOL_KIDS, 'C'),
          ('SCHOOL, AGE-16 SCENES (3 extras + protagonist)', bg.SCHOOL_TEENS, 'T'),
          ('OFFICE, AGE-40 SCENES (5 extras + protagonist)', bg.OFFICE, 'A')]
exprs = ['neutral', 'smile', 'deadpan', 'neutral', 'sleepy', 'worried', 'smile', 'deadpan']
STATE['flat'] = True
def row(gy, k, sil, labels=True):
    out = ''; x = 60; ei = 0
    for gi, (title, lst, pk) in enumerate(GROUPS):
        gx0 = x
        items = [(p, bg.build_extra(p), p['h']) for p in lst]
        pch = CAST[pk](); items.append((None, pch, UNITS[pk][0]))
        for j, (p, ch, hh) in enumerate(items):
            heads = ch['body']['heads']; Hpx = k * hh / heads
            wdt = 150 * k / 4.5 * (1.0 if hh > 80 else 0.9)
            cx = x + wdt / 2
            th = 0 if (j % 2 == 0) else 30
            pn = (p or {}).get('pose', 'neutral') if p else 'neutral'
            B = ch['body']
            pose = PZ.make(B, pn) if pn != 'neutral' else dict(B.get('neutral_pose', {}))
            ex = E[exprs[(ei + j) % len(exprs)]] if p else E['smile']
            STATE['flat'] = p is not None
            out += figure(ch, th, cx, gy, Hpx, pose=pose, ex=ex, sil=sil, gap=False)
            STATE['flat'] = True
            if labels and not sil:
                out += label(cx, gy + 22, (p['id'] if p else 'PROTAG ' + pk), 13, MUTE if p else '#B35A00', 'middle', 'bold')
                if p: out += label(cx, gy + 38, p['note'][:26], 11, MUTE, 'middle')
            x += wdt + 14
        if labels: out += label(gx0, 168, title, 15, INK, weight='bold')
        x += 40
    return out
out = rect(0, 0, W, Hh, PAPER, PAPER, 0, 0) + title_bar(W, 'BACKGROUND EXTRAS: SMALL REUSABLE SET', 'About 10-20% of main-cast detail: dot eyes, no nose or shading, one hair shape, one colour block, one accent. Not individual characters.', 'BG-K / BG-T / BG-O | REV2 DRAFT')
out += rect(24, 108, W - 48, 640)
out += label(44, 138, 'COLOUR: true relative heights (adult = 100). Extras are muted; the protagonist keeps the orange accent so he is findable in a crowd.', 19, INK, weight='bold')
for t, x_ in (('SCHOOL, AGE 8', 60), ('SCHOOL, AGE 16', 1000), ('OFFICE', 1700)): pass
out += row(700, K, False)
out += rect(24, 764, W - 48, 560)
out += label(44, 794, 'SILHOUETTE TEST: every extra must still differ by height, build, hair or bag with no colour or face', 19, INK, weight='bold')
out += row(1290, K * 0.95, True, labels=False)
out += rect(24, 1340, W - 48, 490)
out += label(44, 1370, 'CROWD TEST AT SMALL SIZE: extras overlap and repeat; protagonist (orange) stays the first read.', 19, INK, weight='bold')
# crowd: classroom (age 8), corridor (age 16), office
import random
rnd = random.Random(4)
def crowd(x0, x1, lst, pk, gy, k, n, seedoff):
    o = ''
    xs = [x0 + (x1 - x0) * (i + 0.5) / n for i in range(n)]
    pidx = n // 2 + 1
    order = list(range(n))
    for i in order:
        if i == pidx:
            ch = CAST[pk](); hh = UNITS[pk][0]; p = None
        else:
            p = lst[(i * 2 + seedoff) % len(lst)]; ch = bg.build_extra(p); hh = p['h'] + rnd.uniform(-2, 2)
        heads = ch['body']['heads']; Hpx = k * hh / heads
        B = ch['body']
        pn = 'neutral' if p is None else p['pose']
        pose = PZ.make(B, pn) if pn != 'neutral' else dict(B.get('neutral_pose', {}))
        STATE['flat'] = p is not None
        o += figure(ch, 0 if i % 3 else 25, xs[i] + rnd.uniform(-18, 18), gy + (i % 2) * 14, Hpx, pose=pose, ex=E['neutral'] if p else E['grin'])
    STATE['flat'] = True
    return o
out += crowd(50, 930, bg.SCHOOL_KIDS, 'C', 1780, 3.3, 8, 0)
out += crowd(960, 1850, bg.SCHOOL_TEENS, 'T', 1780, 3.3, 8, 1)
out += crowd(1880, 2770, bg.OFFICE, 'A', 1780, 3.3, 8, 2)
for x_, t in ((50, 'CLASSROOM (age 8)'), (960, 'CORRIDOR (age 16)'), (1880, 'OFFICE (age 40)')): out += label(x_, 1400, t, 14, MUTE, weight='bold')
svg = svg_doc(W, Hh, out, PAPER)
render_png(svg, 'out/background_extras.png', W, Hh, 1)
print('ok')
