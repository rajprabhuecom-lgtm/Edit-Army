"""EDL for Go Natural Nutrition Centre, Erode Bhavani - Meta ad (Balaji Manickam folder).
Inputs: client voiceover (WhatsApp audio, 52.7 s) + client script + real centre footage (phone clips 478x850) and photos.
No talking head: the picture track is built from the real centre clips on the VO timeline (base.py), then the v7 engine
adds captions, animated scenes, signature effects, SFX, ducked BGM, end card; final = output / SPD (1.15x).
All times below are VO (source) time. v2 (10 Dec): client asked for the before/after photos on the transformation lines (21.3 s, 30.1 s VO time).
Note: Meta's personal-health policy usually rejects weight-loss before/after imagery - v1 without them is kept in final/."""
import json, bisect, csv
W = '/home/user/b/'
SIL = [(0.0, 0.98), (8.35, 8.56), (10.18, 10.42), (15.95, 16.19), (19.40, 19.78), (22.76, 23.06), (25.13, 25.39),
       (26.90, 27.20), (29.88, 30.09), (32.92, 33.15), (34.46, 34.66), (41.25, 41.53), (44.28, 44.56), (48.82, 49.02)]
END, TAIL = 52.40, 2.8
SPD = 1.15
segs = []; t = 0.0
for a, b in SIL:
    if a > t: segs.append([t, a])
    t = b
segs.append([t, END])
PRE, POST = 0.05, 0.08
keep = []
for s, e in segs:
    a, b = max(0, s - PRE), min(END, e + POST)
    if keep and a <= keep[-1][1] + 0.02: keep[-1][1] = max(keep[-1][1], b)
    else: keep.append([a, b])
ostarts = []; acc = 0
for a, b in keep: ostarts.append(acc); acc += b - a
VTOTAL = acc; TOTAL = acc + TAIL
def s2o(t):
    if t >= END: return VTOTAL + (t - END)
    for (a, b), o in zip(keep, ostarts):
        if t < a: return o
        if t <= b: return o + (t - a)
    return VTOTAL
def o2s(t):
    if t >= VTOTAL: return END - 0.04
    i = max(0, bisect.bisect_right(ostarts, t) - 1); return keep[i][0] + (t - ostarts[i])

# ---- picture track: real centre footage on the VO timeline (t0, t1, kind, file, in, (z0, z1, cx, cy, pan)) ----
BASE = [  # v3 (10 Dec): Herbalife-free real footage only + Google Flow slots ('ph' = placeholder until the clip arrives, then 'ai')
 (0.00, 3.75, 'clip', 'a_4245b.mp4', 3.6, (1.00, 1.35, 452, 950, 0), 'REAL: road to the GO NATURAL signboard'),
 (3.75, 6.00, 'clip', 'a_4245.mp4', 24.6, (1.05, 1.15, 540, 1250, 0), 'REAL: weighing scale in the assessment room'),
 (6.00, 8.56, 'ai', 'm40881.mp4', 2.0, (1, 1, 540, 960, 0), 'STOCK (Mixkit): couple jogging, energetic'),
 (8.56, 10.42, 'blur', 'a_4245.mp4', 25.0, (1.00, 1.04, 540, 960, 0), '(under VS card)'),
 (10.42, 13.00, 'ai', 'm24849.mp4', 3.0, (1, 1, 540, 960, 0), 'STOCK (Mixkit): stepping on the scale'),
 (13.00, 15.95, 'ai', 'e_bodycomp.mp4', 0.0, (1, 1, 540, 960, 0), 'CLIENT IMAGE: body composition analysis (slow pan)'),
 (15.95, 17.60, 'ai', 'm28823.mp4', 4.0, (1, 1, 540, 960, 0), 'STOCK (Mixkit): climbing stairs easily'),
 (17.60, 19.60, 'ai', 'm31407.mp4', 1.0, (1, 1, 540, 960, 0), 'STOCK (Mixkit): fresh morning stretch'),
 (19.60, 21.30, 'ai', 'm52278.mp4', 2.0, (1, 1, 540, 960, 0), 'STOCK (Mixkit): confident in a fitted dress'),
 (21.30, 22.76, 'blur', 'a_4245b.mp4', 5.0, (1.00, 1.04, 540, 960, 0), '(under before/after cards)'),
 (22.76, 25.30, 'ai', 'm44429.mp4', 1.0, (1, 1, 540, 960, 0), 'STOCK (Mixkit): tired, drained (crash-diet pain)'),
 (25.30, 27.20, 'ai', 'm43912.mp4', 0.0, (1, 1, 540, 960, 0), 'STOCK (Mixkit): healthy fruit bowl'),
 (27.20, 30.09, 'ai', 'coach_v1105.mp4', 0.0, (1, 1, 540, 960, 0), 'REAL: coach talking to members (v_1105, cropped, TV logo masked)'),
 (30.09, 33.15, 'blur', 'a_4245b.mp4', 7.0, (1.00, 1.04, 540, 960, 0), '(under before/after cards)'),
 (33.15, 34.60, 'ai', 'e_coachplan.mp4', 0.0, (1, 1, 540, 960, 0), 'CLIENT IMAGE: coach explaining wellness plan (sign logo removed)'),
 (34.60, 41.40, 'blur', 'a_4245.mp4', 24.0, (1.00, 1.04, 540, 960, 0), 'blurred assessment room - guarantee line kept clean'),
 (41.40, 44.40, 'blur', 'b_4244a.mp4', 0.0, (1.00, 1.04, 540, 960, 0), '(under transformation wall)'),
 (44.40, 48.90, 'blur', 'a_4245b.mp4', 2.0, (1.00, 1.04, 540, 960, 0), 'blurred road - offer line kept clean'),
 (48.90, END, 'blur', 'a_4245b.mp4', 5.5, (1.00, 1.04, 540, 960, 0), 'blurred signboard - CTA line kept clean'),
]
GRID_T = [0.5, 2.0, 3.0, 4.5, 5.5, 13.5, 14.5, 15.5]

R, G, Y = ('#2a1010', '#fff', '#FF3B30'), ('#0f2a20', '#fff', '#00C896'), ('#080A0D', '#FFD60A', '#FFD60A')
LOC = '📍 ERODE • BHAVANI'
# Scenes (type, s0, s1, extras, spoken line). Cue keys ending in 'cues'/'c' are SOURCE times, converted to relative.
SCN = [
 ('flash', 0.98, 1.10, {}, ''),
 ('text', 0.98, 2.45, {'html': 'ERODE<br><span class="y">BHAVANI</span>-ல?', 'size': 130, 'y': 300}, 'Erode Bhavani-la irukeengala?'),
 ('badge', 2.45, 8.40, {'html': LOC, 'y': 110, 'bg': 'var(--em)', 'fg': '#04110c', 'size': 50}, ''),
 ('vid', 3.75, 6.00, {'cy': 300, 'csz': 56, 'chips': [['⚖️ WEIGHT LOSS?', *R]], 'ccues': [4.0]}, 'weight loss panna aasai padureengala'),
 ('vid', 6.00, 8.56, {'cy': 300, 'csz': 54, 'chips': [['💪 HEALTHY', *G], ['⚡ FIT', *Y], ['🔋 ENERGETIC', *G]], 'ccues': [6.45, 6.95, 7.35]},
  'healthy, fit & energetic body venum'),
 ('vs', 8.56, 10.42, {'layout': 'full', 'vcues': [8.62, 8.9, 9.5], 'foot': 'BIG DIFFERENCE ⚡'}, 'rendukkum periya difference'),
 ('stuck', 10.42, 13.00, {'y': 230, 'sc': 1.25, 'html': 'SCALE NUMBER ↓ மட்டும்?', 'kg': ''}, 'scale-la number kammi aaganum-nu focus'),
 ('badge', 13.00, 15.95, {'html': '❌ NOT JUST A NUMBER', 'y': 260, 'size': 62}, 'healthy body-na number kammi aagaradhu mattum illa'),
 ('ticks', 16.19, 21.30, {'y': 220, 'rows': [['🪜', 'EASY-ஆ STAIRS CLIMB'], ['🌅', 'MORNING TIRED இல்லாம'], ['👗', 'FAVOURITE DRESS CONFIDENT-ஆ', 44]],
  'tcues': [16.25, 17.62, 19.82]}, 'stairs / morning / favourite dress'),
 ('bastack', 21.30, 22.76, {'layout': 'full', 'title': 'REAL <span class="g">TRANSFORMATION</span> ✨', 'ts': 62, 'imgs': ['ba/c_4551.jpeg', 'ba/c_4710.jpeg', 'ba/c_4746.jpeg'],
  'bcues': [21.35, 21.8, 22.25]}, 'idhu dhaan real transformation - REAL client before/after photos (client Drive)'),
 ('badge', 23.06, 25.13, {'html': '❌ BODY-ஐ கஷ்டப்படுத்துறது இல்ல', 'y': 260, 'size': 44}, 'weight loss-na body-ah kashtapaduthuradhu illa'),
 ('badge', 25.39, 27.20, {'html': '✅ HEALTHY LIFESTYLE', 'y': 260, 'bg': 'var(--em)', 'fg': '#04110c', 'size': 64}, 'healthy lifestyle build panradhu'),
 ('nameplate', 27.20, 30.09, {'name': 'COACH PRABHA', 'quals': 'GO NATURAL NUTRITION CENTRE', 'years': 5, 'xp': '+ YEARS EXPERIENCE', 'xc': 28.55, 'y': 230},
  'ivungadhan Coach Prabha, 5+ years experience'),
 ('bastack', 30.09, 33.15, {'layout': 'full', 'title': 'MEMBERS <span class="g">TRANSFORMED</span>', 'ts': 70, 'count': [1000, '+'], 'cy': 330, 'ch': 1110,
  'imgs': ['ba/c_4638.jpeg', 'ba/c_4729.jpeg', 'ba/c_4817.jpeg', 'ba/c_4613.jpeg', 'ba/c_4443c.jpeg'],
  'bcues': [30.12, 30.7, 31.3, 31.9, 32.45]}, '1000+ members transformation support - REAL client before/after photos (client Drive)'),
 ('flash', 33.15, 33.27, {}, ''),
 ('badge', 33.15, 34.60, {'html': '🔥 EXCLUSIVE OFFER', 'y': 300, 'bg': 'var(--yl)', 'fg': '#000', 'size': 76}, 'ippo exclusive offer ennana'),
 ('guarantee', 34.66, 41.30, {'y': 200, 'days': 30, 'l1': '💯 FULL REFUND', 'l2': '30 DAYS-ல TRANSFORM ஆகலைன்னா', 'c1': 38.05},
  'guarantee: transform illana full amount refund'),
 ('bagrid', 41.40, 44.40, {'layout': 'full', 'title': 'REAL MEMBERS • <span class="g">REAL RESULTS</span>', 'ts': 52, 'gy': 200, 'chh': 320,
  'imgs': ['ba/c_4551.jpeg', 'ba/c_4710.jpeg', 'ba/c_4746.jpeg', 'ba/c_4638.jpeg', 'ba/c_4729.jpeg', 'ba/c_4817.jpeg', 'ba/c_4613.jpeg', 'ba/c_4443c.jpeg']},
  'fit body venumna first healthy body build pannunga - wall of all 8 real client results'),
 ('seats', 44.56, 48.90, {'y': 190, 'title': 'FIRST <span class="y">10</span> MEMBERS', 'stamp': '🎁 3 DAYS TRIAL FREE', 'seatc': 46.55}, 'first 10 members-ku 3 days trial free'),
 ('flash', 49.02, 49.14, {}, ''),
 ('badge', 49.02, END, {'html': LOC, 'y': 100, 'bg': 'var(--em)', 'fg': '#04110c', 'size': 46}, ''),
 ('cta', 49.02, END, {'label': '👇 BOOK APPOINTMENT', 'badge': '🎁 3 DAYS TRIAL FREE', 'y': 640}, 'link click panni appointment book pannunga'),
 ('end2', END, END + TAIL, {'icon': '💪', 'l1': 'HEALTHY BODY', 'l2': 'FIT LIFE', 'l3': '30-DAY FULL REFUND GUARANTEE<br>FIRST 10 MEMBERS • 3 DAYS TRIAL FREE',
  'btn': '👇 BOOK NOW', 'name': 'GO NATURAL NUTRITION CENTRE', 'loc': LOC}, ''),
]
LEAKS = [8.30, 21.20, 27.00, 48.80]
CAP = [
 (0.98, 2.45, [['^ஈரோடு', '^பவானி-ல'], ['இருக்கீங்களா?']], 'lo'),
 (2.45, 3.75, [['அப்போ', 'இந்த', 'VIDEO'], ['*உங்களுக்குதான்!']], None),
 (3.75, 6.00, [['நீங்க', '*WEIGHT LOSS'], ['பண்ண', 'ஆசைப்படுறீங்களா?']], None),
 (6.00, 8.35, [['இல்ல', '*HEALTHY,', '*FIT'], ['&', '*ENERGETIC', 'BODY'], ['வேணும்னு', 'ஆசைப்படுறீங்களா?']], None),
 (8.56, 10.18, [['ரெண்டுக்கும்', 'பெரிய'], ['^DIFFERENCE', 'இருக்கு!']], 'lo'),
 (10.42, 13.00, [['நிறைய', 'பேர்', '!SCALE-ல'], ['!NUMBER', 'கம்மி', 'ஆகணும்னு'], ['தான்', 'FOCUS', 'பண்ணுவாங்க']], None),
 (13.00, 15.95, [['ஆனா', '*HEALTHY BODY-னா'], ['NUMBER', 'கம்மி', 'ஆகுறது'], ['மட்டும்', '!இல்ல']], None),
 (16.19, 17.60, [['*EASY-ஆ', 'STAIRS'], ['CLIMB', 'பண்ண', 'முடியணும்']], None),
 (17.60, 19.40, [['காலையில', 'TIRED', 'இல்லாம'], ['*எழுந்திருக்கணும்']], None),
 (19.78, 21.30, [['*FAVOURITE DRESS'], ['^CONFIDENT-ஆ', 'போடணும்']], None),
 (21.30, 22.76, [['இது', 'தான்'], ['*REAL', '*TRANSFORMATION']], None),
 (23.06, 25.13, [['*WEIGHT LOSS-னா'], ['BODY-ஐ', '!கஷ்டப்படுத்துறது'], ['இல்ல']], None),
 (25.39, 26.90, [['*HEALTHY', '*LIFESTYLE'], ['^BUILD', 'பண்றது']], None),
 (27.20, 29.88, [['இவங்க', 'தான்', '^COACH PRABHA'], ['*5+', 'YEARS', 'EXPERIENCE-ல']], None),
 (30.09, 32.92, [['*1000+', 'MEMBERS'], ['TRANSFORMATION-க்கு'], ['SUPPORT', 'பண்ணிருக்காங்க']], None),
 (33.15, 34.46, [['இப்போ', '^EXCLUSIVE', '^OFFER'], ['என்னன்னா']], None),
 (34.66, 38.00, [['இவங்க', '*GUIDANCE', 'FOLLOW', 'பண்ணி'], ['*30 DAYS-ல'], ['TRANSFORM', 'பண்ண', '!முடியலன்னா']], None),
 (38.00, 41.25, [['நீங்க', 'கட்டின'], ['*FULL AMOUNT-ஐயும்'], ['திரும்ப', '^REFUND', 'பண்ணிருவாங்க!']], None),
 (41.53, 44.28, [['FIT', 'BODY', 'வேணும்னா'], ['முதல்ல', '*HEALTHY BODY'], ['^BUILD', 'பண்ணுங்க']], None),
 (44.56, 48.82, [['முதல்ல', 'JOIN', 'பண்ற'], ['*10 MEMBERS-க்கு'], ['^3 DAYS', 'TRIAL', 'PROGRAM'], ['*FREE!']], None),
 (49.02, 52.29, [['இப்போவே', 'கீழ', 'இருக்குற'], ['^LINK-ஐ', 'CLICK', 'பண்ணி'], ['உங்க', '*APPOINTMENT'], ['^BOOK', 'பண்ணுங்க!']], None),
]
PUNCH = [(0.98, 2.45, 1.0), (6.0, 8.56, 1.04), (13.0, 15.95, 1.05), (21.3, 22.76, 1.10), (27.2, 30.0, 1.04), (41.53, 44.28, 1.08)]
DESAT = [(10.42, 13.00)]
FX = dict(spot=(-1, -1), shake=[(0.98, 1.35), (10.42, 10.75)], glitch=[(10.42, 10.70)],
          whip=[2.45, 13.0, 21.3, 33.15, 41.53], grid=(27.20, 27.95))
MUSIC = [(0.0, 8.5, 'pulse'), (8.5, 16.1, 'tech'), (16.1, 33.1, 'warm'), (33.1, END + TAIL, 'uplift')]
SFX = [(0.98, 'hit'), (2.45, 'swipe'), (13.0, 'swipe'), (21.3, 'swipe'), (33.15, 'hit'), (41.53, 'swipe'), (10.42, 'thud'),
       (21.3, 'hit'), (27.2, 'whoosh'), (28.55, 'ding'), (38.05, 'hit'), (46.55, 'hit'), (49.02, 'hit'), (49.02, 'riser'), (49.4, 'click'), (END, 'hit')]

def build():
    json.dump([[a, b, k, f, i, m] for a, b, k, f, i, m, _ in BASE], open(W + 'seq.json', 'w'))
    json.dump(GRID_T, open(W + 'grid_t.json', 'w'))
    items = []; captions = []; sfx = list(SFX)
    for ty, s0, s1, ex, _ in SCN:
        o0, o1 = s2o(s0), s2o(s1); d = dict(type=ty, t0=o0, t1=o1); ex = dict(ex)
        rel = lambda ts: [round(s2o(x) - o0, 3) for x in ts]
        if 'ccues' in ex: c = ex.pop('ccues'); d['ct'] = rel(c); sfx += [(x, 'pop') for x in c]
        if 'bcues' in ex: c = ex.pop('bcues'); d['cues'] = rel(c); sfx += [(x, 'whoosh' if i == 0 else 'thud') for i, x in enumerate(c)]
        for k in ('vcues', 'tcues', 'scues'):
            if k in ex: c = ex.pop(k); d['cues'] = rel(c); sfx += [(x, 'swipe' if k != 'scues' else 'pop') for x in c] + ([(x + .35, 'tick') for x in c] if k == 'tcues' else [])
        for k in ('xc', 'c1'):
            if k in ex: d[k] = rel([ex.pop(k)])[0]
        if 'seatc' in ex: d['sc'] = rel([ex.pop('seatc')])[0]
        d.update(ex); items.append(d)
        if ty in ('badge', 'stuck', 'text', 'seats', 'guarantee', 'nameplate'): sfx.append((s0, 'pop'))
        if ty == 'vs': sfx += [(s0, 'whoosh'), (s0 + .6, 'thud')]
    for s in LEAKS:
        items.append(dict(type='leak', t0=s2o(s), t1=s2o(s + .6))); sfx.append((s, 'whoosh'))
    for s0, s1, chunks, pos in CAP:
        o0, o1 = s2o(s0), s2o(s1); wts = [sum(len(w) for w in c) + 4 for c in chunks]; tot = sum(wts); t = o0
        for c, wt in zip(chunks, wts):
            d = (o1 - o0) * wt / tot
            words = [w.lstrip('*!^') for w in c]; hl = [i for i, w in enumerate(c) if w[:1] in '*!^']
            col = '#FF3B30' if any(w.startswith('!') for w in c) else ('#FFD60A' if any(w.startswith('^') for w in c) else '#00C896')
            cap = dict(t0=t, t1=t + d, words=words, hl=hl, col=col)
            if pos: cap['pos'] = pos
            captions.append(cap); t += d
    for a, b in zip(captions, captions[1:]):
        if b['t0'] - a['t1'] < 0.45: a['t1'] = b['t0']
    for c in captions:
        mid = (c['t0'] + c['t1']) / 2
        for it in items:
            if it['t0'] <= mid < it['t1']:
                if it['type'] == 'cta': c['pos'] = 'lo'
                if it['type'] == 'end2': c['pos'] = 'none'
                if it['type'] in ('bastack', 'bagrid'): c['pos'] = 'lo'
    json.dump(dict(items=items, captions=captions, total=TOTAL), open(W + 'gfx/timeline.json', 'w'), ensure_ascii=False)
    fps = 30; frames = []
    for i in range(int(round(TOTAL * fps))):
        to = i / fps; ts = o2s(to); k = max(0, bisect.bisect_right(ostarts, to) - 1)
        z = 1.0 if k % 2 == 0 else 1.05
        for a, b, zz in PUNCH:
            if a <= ts <= b: z = zz
        L = None
        for it in items:
            if it.get('layout') and it['t0'] <= to < it['t1']: L = it['layout']
        fx = {}
        for a, b in FX['shake']:
            if a <= ts < b: fx['shake'] = round((ts - a) / (b - a), 3)
        for a, b in FX['glitch']:
            if a <= ts < b: fx['glitch'] = i
        for c in FX['whip']:
            d = to - s2o(c)
            if -0.1 <= d < 0.1: fx['whip'] = round(d / 0.1, 3)
        a, b = FX['grid']; ga, gb = s2o(a), s2o(b)
        if ga <= to < gb: fx['grid'] = round((to - ga) / (gb - ga), 3)
        frames.append(dict(ts=round(ts, 4), z=z, L=L, V=None, des=any(a <= ts <= b for a, b in DESAT), fx=fx))
    json.dump(frames, open(W + 'frames.json', 'w'))
    sfxo = sorted([(s2o(x[0]), x[1]) for x in sfx])
    json.dump(dict(keep=keep, music=[(s2o(a), s2o(b), m) for a, b, m in MUSIC], sfx=sfxo, total=TOTAL, vtotal=VTOTAL), open(W + 'audio/cues.json', 'w'))
    with open(W + 'broll_plan.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['VO time (s)', 'Final time (s)', 'Picture', 'Source', 'Licence'])
        for a, b, k, fn, tin, m, note in BASE:
            w.writerow([f'{a:.2f}-{b:.2f}', f'{s2o(a)/SPD:.1f}-{s2o(b)/SPD:.1f}', note + (' [blurred]' if k == 'blur' else ''), f'client footage {fn} @{tin}s', 'client-supplied'])
        w.writerow([]); w.writerow(['Scene', 'VO time (s)', 'Final time (s)', 'Line', 'Source'])
        for ty, s0, s1, ex, line in SCN:
            if line: w.writerow([ty, f'{s0:.2f}-{s1:.2f}', f'{s2o(s0)/SPD:.1f}-{s2o(s1)/SPD:.1f}', line, 'original animated graphic'])
    print(f'total {TOTAL:.2f}s -> {TOTAL/SPD:.2f}s | {len(keep)} cuts | captions {len(captions)} | sfx {len(sfxo)}')
if __name__ == '__main__': build()
