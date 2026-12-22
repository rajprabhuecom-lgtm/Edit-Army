# Madhavi v4 plan: Coach Muthu look. Reads v3 timeline (segs, caps, cue times) and writes tl4.json.
import json, re
src = json.load(open('/tmp/v3/w/tl_ba.json'))
T, SP = src['total'], src['speech']
cue = {}
for it in src['items']: cue.setdefault(it['name'], []).append(it)
C = lambda n, k=0: cue[n][k]['cues']
BA = 'file:///tmp/v3/ba_img/ba%d.jpg'
items = [
 dict(type='notjust', t0=4.75, t1=8.45, cues=C('notjust'), title='TRANSFORMATION', label='WEIGHT LOSS', stamp='NOT ONLY', foot="IT'S YOUR LIFESTYLE ✨"),
 dict(type='rows', t0=12.6, t1=20.3, cues=C('wellness4'), title='WHAT IS <span class="g">WELLNESS?</span>', top=290, rh=150,
      rows=[['⏰', 'DAILY HABITS'], ['🏃‍♀️', 'PHYSICAL ACTIVITY'], ['🥗', 'HEALTHY FOOD CHOICE'], ['🍎', 'PROPER NUTRITION']],
      foot='= WELLNESS 💚', ftc=C('wellness4')[4]),
 dict(type='duo', t0=25.3, t1=28.9, cues=C('happier'), title='A NEW <span class="y">VERSION</span> OF YOU',
      cards=[dict(e='💪', t='HEALTHIER', col='#00C896'), dict(e='😊', t='HAPPIER', col='#FFD60A', bc='rgba(255,214,10,.7)')]),
 dict(type='families', t0=37.45, t1=41.05, cues=C('families'), title='COACH <span class="g">MADHAVI</span>'),
 dict(type='duo', t0=45.45, t1=49.35, cues=C('journeys'), title='EVERY JOURNEY IS <span class="y">DIFFERENT</span>',
      cards=[dict(e='⚖️', t='WEIGHT LOSS', fs=58, col='#00C896', line='10,20 120,60 240,90 350,140'),
             dict(e='🏋️‍♀️', t='WEIGHT GAIN', fs=58, col='#FFD60A', bc='rgba(255,214,10,.7)', line='10,140 120,100 240,60 350,15')]),
 dict(type='rows', t0=51.2, t1=55.7, cues=C('pillars'), title='HOW I <span class="g">SUPPORT</span> YOU', top=300, rh=160,
      rows=[['🧭', 'PROPER GUIDANCE'], ['🔥', 'MOTIVATION'], ['🔁', 'CONSISTENCY'], ['🤝', 'SUPPORT']]),
 dict(type='photos', tfs=72, lfs=30, t0=56.5, t1=62.7, per=2.07, title='REAL <span class="g">CLIENT</span> JOURNEYS', imgs=[BA % i for i in (1, 2, 3)]),
 dict(type='growth', t0=66.35, t1=69.2, cues=C('timeplant'), title='RESULTS NEED <span class="y">TIME</span> ⏳'),
 dict(type='photos', tfs=72, lfs=30, t0=69.2, t1=72.45, per=1.63, title='REAL <span class="g">CLIENT</span> JOURNEYS', imgs=[BA % i for i in (4, 5)]),
 dict(type='offer', t0=79.0, t1=84.0, cues=C('offer'), head='NEW YEAR SPECIAL 🎉', sub='ಹೊಸ ವರ್ಷದ ಕೊಡುಗೆ',
      rows=['3 ದಿನಗಳ Trial Program', 'BMI &amp; Body Fat Analysis', 'Personal Nutrition Consultation'], ribbon='FIRST 20 PEOPLE • LIMITED SLOTS'),
 dict(type='offercard', t0=SP, t1=T, icon='🌿', l1='THE REAL CHANGE STARTS<br>WITH YOUR FIRST STEP', l2='COACH MADHAVI',
      l3='ANUSHREE WELLNESS CENTER<br>YELAHANKA, BENGALURU', btn='👇 DM NOW TO REGISTER', l4='🎉 NEW YEAR SPECIAL • FIRST 20 PEOPLE', loc=''),
]
for it in items:
    it['nocap'] = it['type'] in ('offer', 'offercard')
    if 'cues' in it: it['cues'] = [round(c - it['t0'], 3) for c in it['cues']]
    if 'ftc' in it: it['ftc'] = round(it['ftc'] - it['t0'], 3)
ov = [
 dict(type='text', t0=0.1, t1=2.4, y=880, size=104, html='WEIGHT LOSS<br><span class="y">GOAL?</span> 🎯'),
 dict(type='badge', t0=8.6, t1=12.5, y=900, html='🔑 HEALTHY LIFESTYLE', bg='var(--em)', fg='#04110c', size=54),
 dict(type='text', t0=20.45, t1=25.2, y=880, size=92, html='TRANSFORM YOUR<br><span class="g">LIFESTYLE</span>'),
 dict(type='lower', t0=31.55, t1=35.6, y=870, name='COACH MADHAVI', role='WELLNESS COACH • 9 YEARS'),
 dict(type='badge', t0=41.2, t1=45.3, y=900, html='👨‍👩‍👧 100+ FAMILIES • 9 YEARS', size=50),
 dict(type='badge', t0=62.8, t1=66.3, y=900, html='⏳ RESULTS NEED TIME', bg='#fff', size=54),
 dict(type='badge', t0=72.55, t1=75.3, y=900, html="🤝 YOU'RE NOT ALONE", bg='var(--em)', fg='#04110c', size=54),
 dict(type='badge', t0=75.5, t1=78.95, y=900, html='🎉 NEW YEAR SPECIAL', size=56),
 dict(type='cta', t0=85.62, t1=SP, y=870, label='👇 DM NOW TO REGISTER', badge='FIRST 20 PEOPLE ONLY'),
]
for o in ov: o['ovl'] = True
# captions: Muthu chunks of 1-3 words, keywords coloured y/g/r in turn
words = [w for c in src['caps'] for w in c['words']]
chunks, cur = [], []
for i, w in enumerate(words):
    if cur and (len(cur) == 3 or w[1] - cur[-1][2] > .3 or len(' '.join(x[0] for x in cur + [w])) > 20): chunks.append(cur); cur = []
    cur.append(w)
    if re.search(r'[.,!?]$', w[0]) and len(cur) >= 1: chunks.append(cur); cur = []
if cur: chunks.append(cur)
caps, k = [], 0
for j, ch in enumerate(chunks):
    t0 = ch[0][1] - .04; nxt = chunks[j + 1][0][1] - .04 if j + 1 < len(chunks) else SP
    t1 = min(nxt, ch[-1][2] + .45)
    ws = []
    for w in ch:
        col = ''
        if w[3]: col = 'ygr'[k % 3]; k += 1
        ws.append([w[0], round(w[1] - .03, 3), col])
    caps.append(dict(t0=round(t0, 3), t1=round(t1, 3), words=ws, pos=''))
tl = dict(total=T, speech=SP, segs=src['segs'], items=items + ov, captions=caps)
json.dump(tl, open('/tmp/v4/w/tl4.json', 'w'), ensure_ascii=False, indent=0)
print(len(items), len(ov), len(caps), 'chunks')
