"""EDL for Coach Muthu Ad 1 "Body Age" (raw take IMG_3392, 1080p proxy = src.mkv).
Teleprompter audio removed: KEEP holds only on-camera coach speech (lip motion + loudness), source seconds.
Authored in SOURCE time; converted to OUTPUT (pre-speed) time. Final = output / 1.2."""
import json, bisect, csv
W = '/home/user/w/'
KEEP = [(7.10, 9.74), (9.98, 12.22),            # birthday age 40 / body age?
        (15.50, 17.26),                          # body number = real age
        (31.44, 32.90), (36.58, 37.98), (42.20, 44.50),   # tired / sleep / weight
        (53.18, 58.60),                          # Guduvanchery Jey Nutrition, 15 min check
        (77.28, 79.32),                          # 20 min with me
        (83.14, 85.42), (87.70, 88.36), (91.82, 94.44),   # 8 years / food / habits
        (98.08, 100.26),                         # no strict diet, no gym
        (103.18, 104.80),                        # just Rs 99
        (107.82, 111.10),                        # click link, fix appointment
        (115.26, 119.48),                        # location
        (119.48, 123.00)]                        # quiet hold under the end card
END = 123.0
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
BROLL = [
 ('B01', 8.30, 17.30, 'bodyage', 'split', dict(cues=[8.55, 11.00]), '"birthday age 40 - but your body age?"'),
 ('B02', 31.40, 44.55, 'symptoms', 'split', dict(cues=[31.55, 36.65, 42.30], ftc=43.40), '"tired at 4, poor sleep, weight creeping up"'),
 ('B03', 54.20, 79.35, 'scan', 'split', dict(cues=[56.40, 77.50]), '"Guduvanchery centre: 15 min body check, 20 min with me"'),
 ('B05', 83.10, 94.50, 'beforeafter', 'full', dict(ocues=[0.12, 1.30, 2.25, 3.15, 4.05, 4.95],
        imgs=[f'ba/{i}.jpg' for i in range(1, 7)], title='<span class="y">8 YEARS</span> • REAL RESULTS', disc='RESULTS VARY FROM PERSON TO PERSON'),
  '"8 years of wellness coaching, food + habits" -> real client before/after photos'),
 ('B04', 98.05, 100.30, 'norules', 'split', dict(cues=[98.25, 99.20], ftc=99.75), '"no strict diet, no gym needed"'),
]
GFX = [
 ('badge', 7.10, 8.30, {'html': '🎂 AGE 40?', 'y': 230, 'bg': 'var(--yl)', 'fg': '#000', 'size': 76}),
 ('flash', 103.18, 103.33, {}),
 ('text', 103.18, 104.85, {'html': 'JUST <span class="y">₹99</span>', 'y': 210, 'size': 170}),
 ('cta', 107.82, 111.10, {'label': '👇 BOOK NOW', 'badge': '📅 FIX YOUR APPOINTMENT', 'y': 1060}),
 ('badge', 115.26, 119.48, {'html': '📍 OPP. SRM SCHOOL • NELLIKUPPAM ROAD', 'y': 230, 'bg': 'var(--yl)', 'fg': '#000', 'size': 44}),
 ('offercard', 119.48, END, {'icon': '🧬', 'l1': 'FAMILY<br>BODY AGE CHECK', 'l2': '₹99', 'l3': '15 MIN CHECK • 20 MIN 1-ON-1 COACHING',
                             'btn': '👇 BOOK NOW', 'l4': '📍 OPP. SRM SCHOOL, NELLIKUPPAM ROAD', 'loc': 'JEY NUTRITION CENTRE • GUDUVANCHERY'}),
]
# captions: Tamil + English mix, Alex-Amos style chunks. * green, ^ yellow, ! red
CAP = [
 (7.10, 9.74, [['உங்க', '^BIRTHDAY', 'படி'], ['உங்க', 'AGE', '*40']]),
 (9.98, 12.22, [['BUT', 'உங்க', '^BODY-ஓட'], ['AGE', '!தெரியுமா?']]),
 (15.50, 17.26, [['உங்க', '^BODY NUMBER', 'தான்'], ['*REAL AGE']]),
 (31.44, 32.90, [['^4 மணிக்கே'], ['!TIRED', 'ஆயிடுறீங்க']]),
 (36.58, 37.98, [['ஏன்', '!தூக்கம்'], ['சரியா', 'வரல?']]),
 (42.20, 44.50, [['ஏன்', '!WEIGHT'], ['கொஞ்சம்', 'கொஞ்சமா', 'ஏறுது?']]),
 (53.18, 58.60, [['^குடுவாஞ்சேரி'], ['*JEY NUTRITION', 'CENTRE-ல'], ['உங்க', 'BODY', 'FITNESS'], ['*15 MINUTES-ல', '^CHECK']]),
 (77.28, 79.32, [['அப்புறம்', 'நான்', 'உங்க', 'கூட'], ['*20 நிமிஷம்']]),
 (83.14, 85.42, [['என்னோட', '*8 YEARS'], ['WELLNESS', '^COACHING', 'EXPERIENCE-ல']]),
 (87.70, 88.36, [['உங்க', '^FOOD']]),
 (91.82, 94.44, [['உங்க', '^HABITS'], ['எப்படி', '*சரி', 'பண்ணணும்னு'], ['காட்டப்', 'போறேன்']]),
 (98.08, 100.26, [['!NO', 'STRICT', 'DIET'], ['!NO', 'GYM', 'NEEDED']]),
 (103.18, 104.80, [['JUST', '^₹99', 'தான்']]),
 (107.82, 111.10, [['இப்பவே', 'கீழ', '^LINK-ஐ'], ['CLICK', 'பண்ணி'], ['*APPOINTMENT', 'FIX', 'பண்ணுங்க']]),
 (115.26, 119.48, [['நம்ம', 'CENTRE'], ['^நெல்லிக்குப்பம்', 'ROAD-ல'], ['*SRM SCHOOL', 'OPPOSITE']]),
]
PUNCH = [(7.0, 8.3, 1.14), (15.4, 17.3, 1.10), (83.0, 85.5, 1.12), (87.6, 88.4, 1.16), (91.7, 94.5, 1.08),
         (103.1, 104.9, 1.20), (107.7, 111.2, 1.06), (115.2, 119.5, 1.10)]
DESAT = []
MUSIC = [(7.0, 54.2, 'tech'), (54.2, END, 'uplift')]
# SFX pattern from the reference ads: boom on frame 1, whoosh into every scene (auto), pop on text/badge (auto),
# hit every 10-15 s, cash on the price, riser before the CTA, whoosh into the end card.
SFX = [(7.10, 'hit'), (53.18, 'hit'), (83.14, 'hit'), (103.18, 'cash'), (103.18, 'hit'), (107.82, 'riser')]
CUE_SFX = {'symptoms': 'ding', 'scan': 'pop', 'norules': 'thud'}   # bodyage gauge rides on its whoosh

def build():
    items = []; captions = []; sfx = list(SFX)
    for bid, s0, s1, sc, lay, ex, _ in BROLL:
        o0, o1 = s2o(s0), s2o(s1); d = dict(type=sc, t0=o0, t1=o1, layout=lay, id=bid)
        ex = dict(ex)
        rel = lambda ts: [round(s2o(x) - o0, 3) for x in ts]
        if 'cues' in ex:
            c = ex.pop('cues'); d['cues'] = rel(c)
            if sc in CUE_SFX: sfx += [(x + (0.35 if sc == 'norules' else 0), CUE_SFX[sc]) for x in c]
        if 'ocues' in ex:   # cues given directly in scene-relative output time
            c = ex.pop('ocues'); d['cues'] = c
            sfx += [(o0 + x, 'swipe', 1) for x in c[1:]]
        if 'ftc' in ex: d['ftc'] = rel([ex.pop('ftc')])[0]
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
            w.writerow([bid, f'{s0:.2f}-{s1:.2f}', f'{s2o(s0)/1.2:.1f}-{s2o(s1)/1.2:.1f}', kw, f'animated "{sc}" scene (engine v6)', 'P5 motion graphics',
                        'split screen' if lay == 'split' else 'full cutaway', f'{(s2o(s1)-s2o(s0))/1.2:.1f}', 'rendered', 'original - no licence needed'])
    cov = sum(it['t1'] - it['t0'] for it in items if it.get('layout'))
    print(f'total {TOTAL:.2f}s -> {TOTAL/1.2:.2f}s | {len(keep)} cuts | B-roll {cov/TOTAL*100:.0f}% | captions {len(captions)} | sfx {len(sfxo)}')
if __name__ == '__main__': build()
