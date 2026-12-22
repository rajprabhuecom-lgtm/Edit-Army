"""EDL for Coach Muthu Ad 2 "Coach Muthu's Story" (raw take IMG_3393, 1080p proxy = src.mkv). Engine v7-coach-story.
Teleprompter audio removed: KEEP holds only on-camera coach speech (loud runs; prompter is quiet), source seconds.
Authored in SOURCE time; converted to OUTPUT (pre-speed) time. Final = output / 1.2."""
import json, bisect, csv
W = '/home/user/w/'
KEEP = [(9.54, 14.56),                            # 18 years IT, good salary, but my body age?
        (20.30, 22.62), (25.18, 27.82),            # no sleep, tired at 4 / weight creeping up
        (33.88, 37.64),                            # body ageing faster than me
        (42.28, 44.54),                            # tuned my food and habits
        (47.48, 48.88), (51.12, 52.24),            # 16 kilo weight loss / sleep came back
        (62.20, 64.26), (64.64, 67.68),            # Jey Nutrition centre: body age in 15 minutes
        (71.24, 74.46),                            # then 20 minutes one-to-one
        (79.26, 81.58), (87.00, 91.00),            # 8 years coaching / teach food + habits (retake 85.1-85.9 dropped)
        (93.05, 95.68),                            # no strict diet, no gym needed (91.0-92.9 is the prompter reading it: cut)
        (98.52, 99.82),                            # just Rs 99
        (102.40, 105.44), (105.84, 107.12),        # click link, book appointment ("AI skin analysis" aside 107.8-112.5 cut)
        (112.98, 114.14), (114.52, 117.82), (118.24, 119.64),   # location
        (119.64, 123.60)]                          # hold under the end card (source ends 121.54: last frame is held under a full-screen card)
END = 123.60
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

IMG = [f'img/t{i}.jpg' for i in range(1, 7)]   # all 6 client before/after photos from the Drive "Tranformation Images" folder
# B-roll: (id, s0, s1, scene, layout, extra, keyword). 'cues' are SOURCE times, converted to scene-relative output time.
BROLL = [
 ('B01', 10.55, 14.60, 'itlife', 'split', dict(cues=[10.62, 11.35, 12.75]), '"18 years in IT, good salary - but my body age?"'),
 ('B02', 20.25, 27.86, 'symptoms', 'split', dict(cues=[20.35, 21.55, 25.25], order=[1, 0, 2], foot='',
        title='அப்போ <span class="r">என் LIFE</span> 😩'), '"sleep gone, tired at 4, weight creeping up"'),
 ('B03', 33.84, 37.68, 'agefast', 'split', dict(cues=[33.98, 35.30]), '"my body was ageing faster than me"'),
 ('B04', 42.24, 44.58, 'tune', 'split', dict(cues=[42.35, 43.30]), '"I tuned my food and my habits"'),
 ('B05', 47.44, 52.28, 'kgdown', 'split', dict(cues=[47.52, 51.15], kg=16), '"16 kilo weight loss, sleep came back"'),
 ('B06', 62.16, 74.50, 'scan', 'split', dict(cues=[62.60, 71.30], title='<span class="y">JEY NUTRITION</span> CENTRE'), '"body age in 15 minutes, then 20 minutes one-to-one"'),
 ('B07', 79.22, 91.04, 'photos', 'full', dict(imgs=IMG, per=1.06, size=880, ftop=170, ly=1075, lfs=34, ttop=50, title='<span class="y">8 YEARS</span> COACHING'), '"8 years wellness coaching - food and habits"'),
 ('B08', 93.00, 95.72, 'norules', 'split', dict(cues=[93.12, 94.30], foot=''), '"no strict diet, no gym needed"'),
]
GFX = [
 ('text', 9.54, 10.55, {'html': '<span class="y">18 YEARS</span><br>IN IT 💻', 'y': 200, 'size': 130}),
 ('flash', 98.52, 98.67, {}),
 ('text', 98.52, 99.87, {'html': 'JUST <span class="y">₹99</span>', 'y': 210, 'size': 170}),
 ('cta', 102.40, 107.12, {'label': '👇 BOOK NOW', 'badge': '📅 BOOK YOUR APPOINTMENT', 'y': 1060}),
 ('badge', 112.98, 119.64, {'html': '📍 OPP. SRM SCHOOL • NELLIKUPPAM ROAD', 'y': 230, 'bg': 'var(--yl)', 'fg': '#000', 'size': 44}),
 ('offercard', 119.64, END, {'icon': '🧬', 'l1': 'FAMILY<br>BODY AGE CHECK', 'l2': '₹99', 'l3': '15 MIN CHECK • 20 MIN 1-ON-1 COACHING',
                             'btn': '👇 BOOK NOW', 'l4': '📍 OPP. SRM SCHOOL, NELLIKUPPAM ROAD', 'loc': 'JEY NUTRITION CENTRE • GUDUVANCHERY'}),
]
# captions: Tamil + English mix, Alex-Amos style chunks. * green, ^ yellow, ! red
CAP = [
 (9.54, 14.56, [['^18 வருஷம்', 'IT'], ['EXPERIENCE'], ['நல்ல', '*SALARY'], ['BUT', 'என்', '^BODY-க்கு'], ['என்ன', 'AGE', '!தெரியுமா?']]),
 (20.30, 22.62, [['!தூக்கம்', 'சரியா', 'வரல'], ['^4 மணிக்கே', '!TIRED']]),
 (25.18, 27.82, [['!WEIGHT', 'கொஞ்சம்'], ['கொஞ்சமா', '^ஏறிட்டே', 'இருந்துச்சு']]),
 (33.88, 37.64, [['அப்போ', 'தான்', 'புரிஞ்சுது'], ['என்', '^BODY'], ['என்னை', 'விட', '!வேகமா'], ['வயசாயிட்டு', 'இருக்குன்னு']]),
 (42.28, 44.54, [['என்னுடைய', '^FOOD'], ['என்னுடைய', '^HABITS'], ['*TUNE', 'பண்ணேன்']]),
 (47.48, 48.88, [['*16 KILO'], ['WEIGHT', '*LOSS']]),
 (51.12, 52.24, [['^தூக்கம்', '*திரும்ப', 'வந்துச்சு']]),
 (62.20, 67.68, [['இப்போ', '*JEY NUTRITION'], ['CENTRE-ல', 'உங்களுடைய'], ['^BODY AGE-ஐ'], ['*15 MINUTES-ல'], ['சொல்லப்', 'போறேன்']]),
 (71.24, 74.46, [['அதுக்கப்புறம்', 'உங்க', 'கூட'], ['^ONE-TO-ONE', '*20 MINUTES'], ['உட்கார்ந்து', 'பேசப்', 'போறேன்']]),
 (79.26, 81.58, [['என்னோட', '*8 YEARS'], ['^WELLNESS', 'COACHING']]),
 (87.00, 91.00, [['உங்களுடைய', '^FOOD', '&', '^HABITS'], ['எப்படி', '*TUNE', 'பண்ணணும்னு'], ['சொல்லித்', 'தரப்', 'போறேன்']]),
 (93.05, 95.68, [['!NO', 'STRICT', 'DIET'], ['!NO', 'GYM', 'NEEDED']]),
 (98.52, 99.82, [['JUST', '^₹99', 'தான்']]),
 (102.40, 107.12, [['இப்பவே', 'கீழ', 'இருக்குற'], ['^LINK-ஐ', 'CLICK', 'பண்ணி'], ['*APPOINTMENT'], ['BOOK', 'பண்ணுங்க']]),
 (112.98, 119.64, [['நம்ம', 'NUTRITION', 'CENTRE'], ['^குடுவாஞ்சேரி'], ['^நெல்லிக்குப்பம்', 'ROAD-ல'], ['*SRM SCHOOL', 'OPPOSITE-ல'], ['இருக்கு']]),
]
PUNCH = [(9.4, 10.6, 1.14), (98.4, 99.9, 1.20), (102.3, 107.2, 1.06), (112.9, 119.7, 1.10)]
DESAT = []
MUSIC = [(9.4, 62.2, 'tech'), (62.2, END, 'uplift')]
# SFX pattern from the reference ads: boom (+thud) on frame 1, whoosh into every scene (auto), pop on text/badge (auto),
# ding/pop alternating on keyword cues, hit every 10-15 s, cash on the price, riser before the CTA, whoosh + tick into the end card.
SFX = [(9.54, 'hit'), (9.56, 'thud'), (33.88, 'hit'), (47.52, 'hit'), (62.20, 'hit'), (79.26, 'hit'), (98.52, 'cash'), (98.52, 'hit'), (102.40, 'riser')]
CUE_SFX = {'itlife': 'ding', 'symptoms': 'pop', 'tune': 'ding', 'kgdown': 'ding', 'scan': 'pop', 'norules': 'thud'}

def build():
    items = []; captions = []; sfx = list(SFX)
    for bid, s0, s1, sc, lay, ex, _ in BROLL:
        o0, o1 = s2o(s0), s2o(s1); d = dict(type=sc, t0=o0, t1=o1, layout=lay, id=bid)
        ex = dict(ex)
        rel = lambda ts: [round(s2o(x) - o0, 3) for x in ts]
        if 'cues' in ex:
            c = ex.pop('cues'); d['cues'] = rel(c)
            if sc in CUE_SFX: sfx += [(x + (0.35 if sc == 'norules' else 0), CUE_SFX[sc]) for x in c[1:] if not any(abs(x - y[0]) < 0.3 for y in SFX)]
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
            w.writerow([bid, f'{s0:.2f}-{s1:.2f}', f'{s2o(s0)/1.2:.1f}-{s2o(s1)/1.2:.1f}', kw, f'animated "{sc}" scene (engine v7)', 'P5 motion graphics' if sc != 'photos' else 'client-supplied photos (Drive)',
                        'split screen' if lay == 'split' else 'full cutaway', f'{(s2o(s1)-s2o(s0))/1.2:.1f}', 'rendered', 'original - no licence needed' if sc != 'photos' else 'client-owned, supplied for ads'])
    cov = sum(it['t1'] - it['t0'] for it in items if it.get('layout'))
    print(f'total {TOTAL:.2f}s -> {TOTAL/1.2:.2f}s | {len(keep)} cuts | B-roll {cov/TOTAL*100:.0f}% | captions {len(captions)} | sfx {len(sfxo)}')
if __name__ == '__main__': build()
