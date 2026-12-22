# v3 plan: full-screen face, animated B-roll inserts (plan time = pre-1.15x speed)
import json
p = json.load(open('/tmp/v2/w/plan.json'))
cap = p['caps']
def wt(word, after=0):  # time of first caption word that starts with `word` after `after`
    for c in cap:
        for w, a, b in c['words']:
            if a >= after and w.lower().startswith(word.lower()): return round(a, 2)
    raise KeyError(word)
B = [
 dict(name='notjust',  t0=4.75, t1=8.45,  cues=[wt('ಕೇವಲ', 5), wt('weight', 6.3), wt('ಅಲ್ಲ!', 7)]),
 dict(name='wellness4',t0=12.6, t1=20.3,  cues=[wt('daily'), wt('physical'), wt('healthy', 14), wt('nutrition'), wt('wellness.')]),
 dict(name='happier',  t0=25.3, t1=28.9,  cues=[wt('healthier'), wt('happier')]),
 dict(name='families', t0=37.45,t1=41.05, cues=[wt('9', 37), wt('100', 38)]),
 dict(name='journeys', t0=45.45,t1=49.35, cues=[wt('journey-ಯಲ್ಲಿ', 47), wt('ವಿಭಿನ್ನ')]),
 dict(name='pillars',  t0=51.2, t1=55.7,  cues=[wt('guidance'), wt('motivation'), wt('consistency', 53), wt('support', 54)]),
 dict(name='timeplant',t0=66.35,t1=69.2,  cues=[wt('results', 66), wt('time', 67)]),
 dict(name='offer',    t0=79.0, t1=84.0,  cues=[79.6, 80.4, 81.2, 82.0]),
 dict(name='endcard',  t0=p['speech'], t1=p['total'], cues=[]),
]
O = [dict(name='namecard', t0=31.55, t1=35.6), dict(name='cta', t0=85.62, t1=p['speech'])]
KEY = {'wellness', 'wellness.', 'healthy', 'healthier,', 'happier', 'lifestyle', 'lifestyle.', 'consistency', 'support', 'guidance,',
       'motivation,', 'transformation', 'habits,', 'nutrition', 'madhavi,', 'difference.', 'ready?', '9', '100'}
caps = []
for c in cap:
    ws = [[w, round(a, 3), round(b, 3), 1 if w.lower() in KEY else 0] for w, a, b in c['words']]
    caps.append(dict(a=round(c['a'], 3), b=round(c['b'], 3), big=1 if c['a'] < 2.45 else 0, words=ws))
segs = []
for i, g in enumerate(p['segs']):
    segs.append(dict(clip=g['clip'], s=g['s'], e=g['e'], o=g['o'], z=1.0 if i % 2 == 0 else 1.13))
json.dump(dict(total=p['total'], speech=p['speech'], items=B, ov=O, caps=caps, segs=segs), open('/tmp/v3/w/tl.json', 'w'), indent=1)
cov = sum(b['t1'] - b['t0'] for b in B[:-1]); print('coverage', round(cov, 1), round(cov / p['speech'] * 100), '%')
for b in B: print(b['name'], b['t0'], b['t1'], b['cues'])
