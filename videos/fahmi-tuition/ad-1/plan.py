"""Smart Learners' Academy (Fahmi Tuition), talking-head ad. Source times -> timeline JSON.
KEEP drops the walk-in, the pauses and the look-down after the last line. Usage: plan.py out.json"""
import json, sys
SPEED = 1.05
KEEP = [(1.88,3.66),(3.80,8.10),(8.29,9.02),(9.20,10.52),(10.68,12.52),(12.66,16.12),(16.28,17.40),(17.64,18.56),
        (18.80,20.54),(20.74,22.64),(22.84,23.80),(24.01,27.02),(27.82,31.04),(31.32,32.36),(32.51,34.86),
        (35.02,36.28),(36.42,38.58),(38.76,39.42)]
END = 3.6
segs, t = [], 0.0
for a, b in KEEP:
    n = round((b - a) / SPEED * 30); segs.append(dict(src=a, t0=t, t1=t + n / 30)); t += n / 30
speech = t; total = round(t + END, 3)
def T(s):
    for k, (a, b) in zip(segs, KEEP):
        if s < a: return k['t0']
        if s <= b: return min(k['t0'] + (s - a) / SPEED, k['t1'])
    return speech
# captions: words with source times. y yellow, c cyan, g green, r coral
C = [
 [('ALANDUR-ல',1.94,'y'),('இருக்கிற',2.55)], [('PARENTS-ஆ',2.82,'c'),('நீங்க?',3.2)],
 [('உங்க',3.84),('CHILD',4.10,'c')], [('EXAM-ல',4.46),('நல்ல',4.92)], [('MARKS',5.24,'y'),('வாங்கி',5.5)],
 [('TOP RANK',5.88,'y')], [('ACHIEVE',6.42,'g'),('பண்ணணுமா?',6.70)], [('அப்போ',7.06),('இந்த',7.26)],
 [('OPPORTUNITY-ய',7.50,'c')], [('MISS',8.32,'r'),('பண்ணாதீங்க!',8.56)],
 [('SMART',9.24,'y'),('LEARNERS',9.45,'y')], [('ACADEMY-ல',9.80,'c')],
 [('12TH STD',10.70,'y'),('வரை',11.55)], [('STATE BOARD',11.98,'g')], [('& CBSE',12.70,'c')], [('STUDENTS-க்கு',13.30)],
 [('20+ YEARS',13.78,'y'),('OF',14.6)], [('TEACHING',14.86),('EXPERIENCE',15.36,'g')],
 [('QUALITY',16.36,'y'),('COACHING',16.90,'y')], [('PROVIDE',17.68,'c'),('பண்றோம்',18.02)],
 [('SPACIOUS-ஆன',18.86)], [('AC',19.74,'c'),('CLASSROOM',20.02,'y')], [('ஒவ்வொரு',20.80),('SUBJECT-க்கும்',21.22,'c')],
 [('SEPARATE',21.80),('STAFF',22.30,'y')], [('SMALL',22.88,'g'),('BATCHES',23.28,'g')], [('INDIVIDUAL',24.06),('ATTENTION',24.56,'y')],
 [('உங்க',25.16),('CHILD-க்கு',25.46,'c')], [('SPECIAL',26.28,'y'),('CARE',26.66,'y')],
 [('LAST',27.90),('5 YEARS-ல',28.28,'y')], [('ALANDUR',29.04,'c'),('SURROUNDING-ல',29.52)], [('இருக்கிற',29.94),('SCHOOLS-ல',30.44,'g')],
 [('TOP RANK',31.34,'y'),('HOLDERS',31.88,'y')], [('& CENTUM',32.54,'g'),('RESULTS',33.12)], [('PRODUCE',33.92,'c'),('பண்ணிருக்கோம்',34.32)],
 [('உங்க',35.06),('CHILD-ஓட',35.30)], [('SUCCESS-க்கு',35.74,'g')], [('இன்னைக்கே',36.44,'c')], [('FIRST STEP',36.80,'y'),('எடுங்க',37.14)],
 [('SMART LEARNERS',37.56,'y')], [('ACADEMY-ஐ',38.1,'c')],
]
caps = [dict(words=[[w[0], round(T(w[1]) - .03, 3), w[2] if len(w) > 2 else None] for w in c]) for c in C]
for i, c in enumerate(caps):
    c['t0'] = max(0, c['words'][0][1]); c['t1'] = min(caps[i+1]['words'][0][1] if i + 1 < len(caps) else 99, c['words'][-1][1] + 1.3)
items = []
def sc(typ, a, b, cues=(), **k):
    t0, t1 = T(a), T(b); items.append(dict(type=typ, t0=round(t0,3), t1=round(t1,3), cues=[round(T(x) - t0 - .03, 3) for x in cues], **k))
def ov(typ, a, b, **k): sc(typ, a, b, **k); items[-1]['ovl'] = 1
END_T = 38.76
ov('badge', 1.98, 3.78, y=170, html="📍 ALANDUR PARENTS!", size=60)
# tuition footage is used once (land_a); every other clip is our own 3D animation (engine broll3d.py)
sc('footage', 3.82, 5.20, [3.82], clip='exam', tag="📝 EXAM TIME")
sc('rank', 5.20, 7.02, [5.24, 5.88], title="உங்க CHILD <span class=y>TOP RANK</span>")
ov('badge', 7.5, 9.18, y=170, html="🎯 GOLDEN CHANCE", bg="var(--cy)", rot=2, size=58)
sc('footage', 9.22, 10.6, [9.24], clip='land_a', tag="SMART LEARNERS' ACADEMY", fs=50)
sc('classes', 10.68, 13.74, [11.10, 11.98, 12.70], title="<span class=y>12TH STD</span> வரை", frm=6)
sc('years', 13.78, 16.2, [13.78], title="<span class=y>TEACHING</span> EXPERIENCE", n=20, plus='+', unit='YEARS')
sc('footage', 16.32, 18.7, [16.36], clip='coaching', full=1, tag="✨ QUALITY COACHING")
sc('footage', 18.84, 20.68, [18.86], clip='classroom', tag="❄️ SPACIOUS AC CLASSROOM", fs=46)
sc('rows', 20.68, 22.8, [20.80, 21.80], title="எங்க <span class=y>SPECIALITY</span>", rh=134,
   rows=[["📚","EVERY SUBJECT",52],["👩‍🏫","SEPARATE STAFF",52]])
sc('footage', 22.86, 25.1, [22.88], clip='batch', tag="👥 SMALL BATCHES")
sc('footage', 25.14, 27.8, [25.46], clip='care', full=1, tag="❤️ SPECIAL CARE")
ov('badge', 28.0, 31.2, y=170, html="🏅 LAST 5 YEARS", size=62)
sc('results', 31.32, 35.0, [31.34, 32.54], title="<span class=y>5 YEARS</span> RESULTS")
ov('badge', 35.1, 36.4, y=170, html="CHILD SUCCESS 🎓", bg="var(--gr)", rot=2, size=58)
ov('cta', 36.44, END_T, y=170, label="ADMISSIONS OPEN")
items.append(dict(type='endcard', t0=round(T(END_T),3), t1=total + 1, cues=[]))
zooms = [round(T(x), 3) for x in (5.24, 8.32, 11.98, 14.86, 19.74, 21.8, 24.06, 29.52, 32.54, 33.92, 36.44, 37.56)]
json.dump(dict(total=total, speech=round(speech,3), speed=SPEED, segs=segs, items=items, captions=caps, zooms=zooms), open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
print('total', total, 'speech', round(speech,2)); [print(i['type'], i['t0'], i['t1'], i['cues']) for i in items]
