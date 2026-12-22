# Madhavi v5: v4 timeline + text moved below chin, freeze cut (plan 28.75-30.23), B-roll slots.
import json, os
tl = json.load(open('/tmp/v4/w/tl4.json'))
C0, C1 = 28.75, 30.23; D = C1 - C0
sh = lambda t: t if t <= C0 else (C0 if t < C1 else t - D)
# 1) segs: seg starting 24.91 runs to 30.23 -> ends at C0; later segs shift
for g in tl['segs']:
    if g['o'] >= C1 - 1e-6: g['o'] = round(g['o'] - D, 3)
# 2) items
for it in tl['items']:
    if it['type'] == 'duo' and abs(it['t0'] - 25.3) < .01: it['t1'] = C0
    elif it['t0'] >= C1 - 1e-6:
        it['t0'] = round(it['t0'] - D, 3)
        if isinstance(it['t1'], (int, float)): it['t1'] = round(it['t1'] - D, 3)
# overlay positions: keep every overlay below her chin (max chin ~1006 px)
Y = dict(text=1080, badge=1100, lower=1080, cta=1080)
for it in tl['items']:
    if it.get('ovl'):
        it['y'] = Y[it['type']]
        if it['type'] == 'text': it['size'] = min(it['size'], 84)
# 3) captions: retime "happier version of / yourself." into the spoken run before the pause
caps = []
for c in tl['captions']:
    w0 = c['words'][0][0]
    if w0 == 'happier':
        c.update(t0=27.51, t1=28.25); c['words'] = [['happier', 27.52, 'y'], ['version', 27.8, ''], ['of', 28.05, '']]
    elif w0 == 'yourself.':
        c.update(t0=28.25, t1=C0); c['words'] = [['yourself.', 28.27, '']]
    elif c['t0'] >= C1 - .05:
        c['t0'] = round(c['t0'] - D, 3); c['t1'] = round(c['t1'] - D, 3)
        for w in c['words']: w[1] = round(w[1] - D, 3)
    caps.append(c)
tl['captions'] = caps
tl['total'] = round(tl['total'] - D, 3); tl['speech'] = round(tl['speech'] - D, 3)
# 4) real B-roll slots (plan time after cut), full screen, never over offer/price/CTA
B = '/mnt/project-files/madhavi-anushree/broll/'
tl['broll'] = [b for b in [
    dict(t0=21.0, t1=23.6, src=B + 'walk.mp4', line='transforming your lifestyle'),
    dict(t0=round(41.05-D,3), t1=sh(43.6), src=B + 'food.mp4', line='healthy lifestyle maintain'),
    dict(t0=sh(72.6), t1=sh(75.4), src=B + 'yoga.mp4', line="you're not alone"),
] if os.path.exists(b['src'])]
json.dump(tl, open('/tmp/v5/w/tl5.json', 'w'), ensure_ascii=False, indent=0)
print('total', tl['total'], 'broll', [b['src'] for b in tl['broll']])
