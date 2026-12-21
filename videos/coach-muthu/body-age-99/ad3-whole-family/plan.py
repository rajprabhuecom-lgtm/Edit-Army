"""EDL for Coach Muthu Ad 3 "Whole Family" (raw take IMG_3394, 1080p proxy = src.mkv).
Teleprompter audio removed: KEEP holds only on-camera coach speech (loudness: coach -15..-25 dB, prompter -32..-38 dB),
source seconds. Authored in SOURCE time; converted to OUTPUT (pre-speed) time. Final = output / 1.2.
Vijimuthu does not appear in this take: the coach is alone on camera."""
import json, bisect, csv
W = '/home/user/w/'
KEEP = [(5.39, 9.55),                            # birth-certificate age 40, amma's age 65
        (14.21, 18.16),                          # but the real age of everyone in your family?
        (24.47, 27.44),                          # amma knee pain, appa tired at 4
        (30.49, 33.26),                          # your weight creeping up
        (47.97, 51.51), (51.81, 54.88),          # Jey Nutrition Centre: whole family's body age in one visit
        (59.49, 62.46),                          # then I sit with you for 20 minutes
        (67.39, 69.58),                          # my 8 years of wellness coaching
        (74.35, 78.70),                          # I'll guide how to fix your family's habits
        (84.99, 86.78),                          # plus a report card for your family
        (90.43, 93.36),                          # 7-day family plate plan
        (98.57, 100.28),                         # free re-check after 21 days
        (102.29, 104.52),                        # no strict diet, no gym needed
        (106.93, 108.00),                        # just 99 rupees
        (111.09, 114.40),                        # click the link below, fix the appointment
        (119.73, 121.05), (121.55, 125.90),      # location
        (125.90, 128.60)]                        # quiet hold under the end card
# cut on purpose: 36.87-39.56 "do you know your family's body age?" (repeats the hook question; keeps the ad near 40 s)
# cut on purpose: 114.70-119.45 "free AI skin(?) analysis" - not in the script or the offer brief, word unclear
END = 128.6
PRE, POST = 0.05, 0.08
keep = []
for i, (s, e) in enumerate(KEEP):
    a, b = s - PRE, e + (POST if i < len(KEEP) - 1 else 0)
    if keep and a <= keep[-1][1] + 0.02: keep[-1][1] = max(keep[-1][1], b)
    else: keep.append([a, b])
ostarts = []; acc = 0
for a, b in keep: ostarts.append(acc); acc += b - a
TOTAL = acc
def s2o(t):
    for (a, b), o in zip(keep, ostarts):
        if t < a: return o
        if t <= b: return o + (t - a)
    return TOTAL
def o2s(t):
    i = max(0, bisect.bisect_right(ostarts, t) - 1); return keep[i][0] + (t - ostarts[i])

# B-roll: (id, s0, s1, scene, layout, extra, keyword). 'cues' are SOURCE times, converted to scene-relative output time.
# client before/after photos from the Drive "Tranformation Images" folder (all carry before/after labels; the scene adds a results-vary chip)
IMG = ['img/t1.jpg', 'img/t2.jpg', 'img/t3.jpg', 'img/t4.jpg', 'img/t5.jpg']

BROLL = [
 ('B01', 6.30, 18.20, 'famage', 'split', dict(cues=[7.20, 8.75, 14.30]), '"birth certificate: you 40, amma 65 - family\'s real age?"'),
 ('B02', 24.42, 33.30, 'symptoms', 'split', dict(cues=[24.60, 26.10, 30.60], ftc=32.20, mini=['knee', 'bat', 'wl'],
   title='உங்க <span class="y">FAMILY</span>-ல? 🤔', foot='காரணம் தெரியலையா?',
   rows=[['🦵', 'அம்மா', 'மூட்டு வலி'], ['🔋', 'அப்பா', '4 மணிக்கே TIRED'], ['⚖️', 'நீங்க', 'WEIGHT ஏறுது ↑']]),
   '"amma knee pain, appa tired at 4, your weight creeping up"'),
 ('B03', 47.92, 54.95, 'famscan', 'split', dict(cues=[49.60, 51.90, 53.20], ftc=54.20), '"Jey Nutrition Centre: whole family\'s body age in one visit"'),
 ('B04', 84.94, 100.33, 'bonus', 'split', dict(cues=[85.10, 90.55, 98.70], ftc=99.70, stamps=['✓ BONUS', '✓ BONUS', '✓ FREE'],
   title='கூடவே <span class="y">🎁 BONUS</span>',
   rows=[['📋', 'FAMILY REPORT CARD', ''], ['🍛', '7-DAY FAMILY PLATE PLAN', ''], ['🔁', '21 நாள் கழிச்சு RE-CHECK', '']]),
   '"report card, 7-day family plate plan, free re-check after 21 days"'),
 ('B06', 59.44, 78.75, 'photos', 'split', dict(imgs=IMG, per=1.9, sz=540, top=90, ly=640, title='<span class="y">REAL</span> RESULTS',
        label='CLIENT RESULTS • RESULTS MAY VARY PERSON TO PERSON'), '"20 min with me, 8 years coaching, I guide your family habits" - client before/after photos'),
 ('B05', 102.24, 104.57, 'norules', 'split', dict(cues=[102.40, 103.40], ftc=104.00), '"no strict diet, no gym needed"'),
]
GFX = [
 ('badge', 5.39, 6.30, {'html': '📜 BIRTH CERTIFICATE AGE', 'y': 230, 'bg': 'var(--yl)', 'fg': '#000', 'size': 60}),
 ('flash', 106.93, 107.08, {}),
 ('text', 106.93, 108.05, {'html': 'JUST <span class="y">₹99</span>', 'y': 210, 'size': 170}),
 ('cta', 111.09, 114.40, {'label': '👇 BOOK NOW', 'badge': '📅 FIX YOUR APPOINTMENT', 'y': 1060}),
 ('badge', 119.73, 125.90, {'html': '📍 OPP. SRM SCHOOL • NELLIKUPPAM ROAD', 'y': 230, 'bg': 'var(--yl)', 'fg': '#000', 'size': 44}),
 ('offercard', 125.90, END, {'icon': '🧬', 'l1': 'FAMILY<br>BODY AGE CHECK', 'l2': '₹99', 'l3': 'REPORT CARD • 7-DAY PLATE PLAN • 21-DAY RE-CHECK',
                             'btn': '👇 BOOK NOW', 'l4': '📍 OPP. SRM SCHOOL, NELLIKUPPAM ROAD', 'loc': 'JEY NUTRITION CENTRE • GUDUVANCHERY'}),
]
# captions: Tamil + English mix, Alex-Amos style chunks. * green, ^ yellow, ! red
CAP = [
 (5.39, 9.55, [['உங்க', '^BIRTH CERTIFICATE-ல'], ['உங்க', 'AGE', '*40'], ['அம்மாக்கு', 'AGE', '*65']]),
 (14.21, 18.16, [['ஆனா', 'உங்க', '^FAMILY-ல'], ['இருக்குற', 'எல்லாருக்கும்'], ['*REAL AGE', '!தெரியுமா?']]),
 (24.47, 27.44, [['அம்மாக்கு', '!மூட்டு வலி'], ['அப்பா', '^4 மணிக்கே'], ['!TIRED']]),
 (30.49, 33.26, [['நீங்க', '!WEIGHT'], ['கொஞ்சம்', 'கொஞ்சமா', 'ஏறுதுன்னு'], ['FEEL', 'பண்றீங்க']]),
 (47.97, 54.88, [['நம்ம', '*JEY NUTRITION', 'CENTRE-ல'], ['உங்க', 'FAMILY-ல', 'எல்லாரோட'], ['^BODY AGE-ஐயும்'], ['*ஒரே VISIT-ல'], ['CALCULATE', 'பண்ணி', 'சொல்லப்', 'போறேன்']]),
 (59.49, 62.46, [['அதுக்கப்புறம்', 'உங்க', 'கூட'], ['*20 நிமிஷம்'], ['^ஒண்ணா', 'உட்காரப்', 'போறேன்']]),
 (67.39, 69.58, [['என்னோட', '*8 YEARS'], ['WELLNESS', '^COACHING', 'EXPERIENCE-ல']]),
 (74.35, 78.70, [['உங்க', '^FAMILY-ஓட', 'HABITS'], ['எப்படி', '*சரி', 'பண்ணணும்னு'], ['நான்', '^GUIDE', 'பண்றேன்']]),
 (84.99, 86.78, [['கூடவே', 'உங்க', 'FAMILY-க்கு'], ['^REPORT CARD']]),
 (90.43, 93.36, [['*7 DAYS'], ['^FAMILY', 'PLATE', 'PLAN']]),
 (98.57, 100.28, [['*21 நாள்', 'கழிச்சு'], ['^FREE-ஆ', 'RE-CHECK']]),
 (102.29, 104.52, [['!NO', 'STRICT', 'DIET'], ['!NO', 'GYM', 'NEEDED']]),
 (106.93, 108.00, [['JUST', '^₹99', 'தான்']]),
 (111.09, 114.40, [['இப்பவே', 'கீழ', '^LINK-ஐ'], ['CLICK', 'பண்ணி'], ['*APPOINTMENT', 'FIX', 'பண்ணுங்க']]),
 (119.73, 125.90, [['நம்ம', '*JEY NUTRITION', 'CENTRE'], ['^குடுவாஞ்சேரி'], ['நெல்லிக்குப்பம்', 'ROAD-ல'], ['*SRM SCHOOL', 'OPPOSITE'], ['வாங்க', '^நேர்ல', 'பார்க்கலாம்']]),
]
PUNCH = [(5.3, 6.3, 1.14),
         (106.9, 108.1, 1.20), (111.0, 114.5, 1.06), (119.7, 125.9, 1.10)]
DESAT = []
MUSIC = [(5.3, 47.9, 'tech'), (47.9, END, 'uplift')]
# SFX pattern from the reference ads: boom on frame 1, whoosh into every scene (auto), pop on text/badge (auto),
# hit every 10-15 s, cash on the price, riser before the CTA, whoosh into the end card.
SFX = [(5.39, 'hit'), (24.47, 'hit'), (47.97, 'hit'), (67.39, 'hit'), (84.99, 'hit'), (106.93, 'cash'), (106.93, 'hit'), (111.09, 'riser')]
CUE_SFX = {'famage': 'pop', 'symptoms': 'ding', 'famscan': 'pop', 'bonus': 'ding', 'norules': 'thud'}

def build():
    items = []; captions = []; sfx = list(SFX)
    for bid, s0, s1, sc, lay, ex, _ in BROLL:
        o0, o1 = s2o(s0), s2o(s1); d = dict(type=sc, t0=o0, t1=o1, layout=lay, id=bid)
        ex = dict(ex)
        rel = lambda ts: [round(s2o(x) - o0, 3) for x in ts]
        if 'cues' in ex:
            c = ex.pop('cues'); d['cues'] = rel(c)
            if sc in CUE_SFX: sfx += [(x + (0.35 if sc == 'norules' else (0.4 if sc == 'bonus' else 0)), CUE_SFX[sc]) for x in c]
        if 'ftc' in ex: d['ftc'] = rel([ex.pop('ftc')])[0]
        if sc == 'photos': sfx += [(o0 + k * ex['per'], 'swipe', 1) for k in range(1, len(ex['imgs']))]
        d.update(ex); items.append(d)
        sfx.append((o0 - 0.12, 'whoosh', 1))
    for ty, s0, s1, ex in GFX:
        d = dict(type=ty, t0=s2o(s0), t1=s2o(s1)); d.update(ex); items.append(d)
        if ty in ('text', 'badge') and not any(len(x) == 2 and abs(x[0] - s0) < 0.2 for x in sfx): sfx.append((s0, 'pop'))
        if ty == 'cta': sfx.append((s0 + 0.35, 'click'))
        if ty == 'offercard': sfx += [(s2o(s0) - 0.12, 'whoosh', 1), (s0 + 1.2, 'tick')]
    for s0, s1, chunks in CAP:
        o0, o1 = s2o(s0), s2o(s1); wts = [sum(len(w) for w in c) + 4 for c in chunks]; tot = sum(wts); t = o0
        for c, wt in zip(chunks, wts):
            d = (o1 - o0) * wt / tot
            words = [w.lstrip('*!^') for w in c]; hl = [i for i, w in enumerate(c) if w[:1] in '*!^']
            col = '#FF3B30' if any(w.startswith('!') for w in c) else ('#FFD60A' if any(w.startswith('^') for w in c) else '#00C896')
            captions.append(dict(t0=t, t1=t + d, words=words, hl=hl, col=col)); t += d
    for a, b in zip(captions, captions[1:]):
        if b['t0'] - a['t1'] < 0.45: a['t1'] = b['t0']
    for c in captions:
        mid = (c['t0'] + c['t1']) / 2
        for it in items:
            if it['t0'] <= mid < it['t1']:
                if it.get('layout') == 'split': c['pos'] = 'split'
                if it['type'] == 'cta': c['pos'] = 'hi'
                if it['type'] in ('endcard', 'offercard'): c['pos'] = 'none'
    json.dump(dict(items=items, captions=captions, total=TOTAL), open(W + 'gfx/timeline.json', 'w'), ensure_ascii=False)
    fps = 30; frames = []
    for i in range(int(round(TOTAL * fps))):
        to = i / fps; ts = o2s(to); k = max(0, bisect.bisect_right(ostarts, to) - 1)
        z = 1.0 if k % 2 == 0 else 1.08
        for a, b, zz in PUNCH:
            if a <= ts <= b: z = zz
        L = None
        for it in items:
            if it.get('layout') and it['t0'] <= to < it['t1']: L = it['layout']
        frames.append(dict(ts=round(ts, 4), z=z, L=L, V=None, des=any(a <= ts <= b for a, b in DESAT)))
    json.dump(frames, open(W + 'frames.json', 'w'))
    sfxo = sorted([(x[0], x[1]) if len(x) == 3 else (s2o(x[0]), x[1]) for x in sfx])
    json.dump(dict(keep=keep, music=[(s2o(a), s2o(b), m) for a, b, m in MUSIC], sfx=sfxo, total=TOTAL), open(W + 'audio/cues.json', 'w'))
    with open(W + 'broll_plan.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['ID', 'Source time (s)', 'Final time (s)', 'Keyword spoken (meaning)', 'Visual', 'Source', 'Layout', 'On-screen (s, final)', 'Status', 'Licence'])
        for bid, s0, s1, sc, lay, ex, kw in BROLL:
            w.writerow([bid, f'{s0:.2f}-{s1:.2f}', f'{s2o(s0)/1.2:.1f}-{s2o(s1)/1.2:.1f}', kw, f'animated "{sc}" scene (engine v7)', 'P5 motion graphics',
                        'split screen' if lay == 'split' else 'full cutaway', f'{(s2o(s1)-s2o(s0))/1.2:.1f}', 'rendered', 'original - no licence needed'])
    cov = sum(it['t1'] - it['t0'] for it in items if it.get('layout'))
    print(f'total {TOTAL:.2f}s -> {TOTAL/1.2:.2f}s | {len(keep)} cuts | B-roll {cov/TOTAL*100:.0f}% | captions {len(captions)} | sfx {len(sfxo)}')
if __name__ == '__main__': build()
