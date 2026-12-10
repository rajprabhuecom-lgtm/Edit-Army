"""EDL for the 3 Trichy Fit Club Meta ads (Coach Pradheesh).  python3 plan.py ad1|ad2|ad3

Source = /home/user/w/src_all.mkv: the three green-screen clips keyed to the light backdrop and joined
(C0074 at 0 s, C0075 at 495.333 s, C0076 at 589.867 s; offsets are frame-exact).
Takes are authored in CLIP time (c74/c75/c76) from the Whisper word timings in transcripts/*_win.json,
then tightened against the audio (leading/trailing silence and pauses inside a take are cut).
Output (pre-speed) time -> final time = output / SPEED (1.3x)."""
import json, bisect, csv, os, sys, wave
import numpy as np

AD = sys.argv[1] if len(sys.argv) > 1 else 'ad1'
W = f'/home/user/w/{AD}/'
SPEED = 1.3
O75, O76 = 14860 / 30, (14860 + 2836) / 30
c74 = lambda t: t
c75 = lambda t: t + O75
c76 = lambda t: t + O76

# ---------------------------------------------------------------- takes (clip time) ----------
HOOK = {
 'ad1': [(c74, 68.62, 73.60), (c74, 75.02, 80.00)],
 'ad2': [(c75, 13.30, 19.42), (c75, 24.98, 29.12)],
 'ad3': [(c76, 31.48, 37.22), (c76, 38.92, 43.00)],
}
WHY = {
 'ad1': [(c74, 86.00, 96.48)],
 'ad2': [(c75, 49.00, 51.80), (c75, 63.60, 70.38)],
 'ad3': [(c76, 53.48, 61.70), (c76, 113.12, 115.90)],
}
CLUB = {
 'ad1': [(c74, 177.94, 179.98), (c74, 222.10, 228.28), (c74, 235.64, 238.68)],
 'ad2': [(c74, 177.94, 179.98), (c74, 222.10, 228.28), (c74, 235.64, 238.68)],
 'ad3': [(c76, 144.90, 148.62), (c76, 152.00, 159.26), (c76, 173.14, 176.24)],
}
SHARED = [(c74, 246.60, 253.40), (c74, 316.34, 320.40),            # coach with you
          (c74, 324.30, 332.16),                                    # Day 5
          (c74, 371.00, 376.54),                                    # no sacrifice
          (c74, 401.00, 404.02), (c74, 410.22, 412.18),             # ₹99 ... next batch ₹399
          (c74, 417.94, 421.54), (c74, 437.36, 442.02),             # link, tracker bonus
          (c74, 455.00, 458.30), (c74, 489.92, 492.56)]             # WhatsApp, 2027
TAIL = 2.6                                                          # end card hold after the last word
TAKES = HOOK[AD] + WHY[AD] + CLUB[AD] + SHARED

# ---------------------------------------------------------------- tighten against audio ------
A16 = '/home/user/w/src_all_a16.wav'
wf = wave.open(A16); SR = wf.getframerate()
aud = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
HOP = 0.01
rms = np.sqrt(np.convolve(aud ** 2, np.ones(int(0.02 * SR)) / (0.02 * SR), 'same')[::int(HOP * SR)] + 1e-10)
db = 20 * np.log10(rms)
def speech_runs(a, b, gap=0.30, pre=0.07, post=0.12):
    i0, i1 = int(a / HOP), int(b / HOP)
    loc = db[max(0, i0 - 300):i1 + 300]
    thr = np.percentile(loc, 12) + 11                     # room-tone floor + 11 dB
    on = db[i0:i1] > thr
    runs = []; k = 0
    while k < len(on):
        if on[k]:
            j = k
            while j < len(on) and on[j]: j += 1
            runs.append([a + k * HOP, a + j * HOP]); k = j
        else: k += 1
    runs = [r for r in runs if r[1] - r[0] > 0.05]
    merged = []
    for r in runs:
        if merged and r[0] - merged[-1][1] < gap: merged[-1][1] = r[1]
        else: merged.append(r)
    return [[max(a - 0.08, s - pre), min(b + 0.15, e + post)] for s, e in merged]

keep = []
for f, a, b in TAKES:
    for r in speech_runs(f(a), f(b)):
        if keep and keep[-1][0] <= r[0] <= keep[-1][1] + 0.02: keep[-1][1] = max(keep[-1][1], r[1])
        else: keep.append(r)
LAST = keep[-1][1]
keep.append([LAST, LAST + TAIL])
END = LAST + TAIL
ostarts = []; acc = 0
for a, b in keep: ostarts.append(acc); acc += b - a
TOTAL = acc
def s2o(t):
    """source -> output time. Takes are out of source order, so look for the segment holding t;
    a time inside a removed pause maps to the next kept segment of the same take (or the end of the previous one)."""
    for (a, b), o in zip(keep, ostarts):
        if a <= t <= b: return o + (t - a)
    nxt = [(a - t, o) for (a, b), o in zip(keep, ostarts) if 0 < a - t < 3.5]
    if nxt: return min(nxt)[1]
    prv = [(t - b, o + b - a) for (a, b), o in zip(keep, ostarts) if 0 < t - b < 3.5]
    if prv: return min(prv)[1]
    raise ValueError(f'time {t} not near any kept segment')
def o2s(t):
    i = max(0, bisect.bisect_right(ostarts, t) - 1); return keep[i][0] + (t - ostarts[i])

# ---------------------------------------------------------------- B-roll + graphics ----------
# (id, clip, s0, s1, scene, layout, extra, keyword). 'cues' are CLIP times, converted to scene time.
TOG = 'நீங்க <span class="g">தனியா இல்ல</span>'
B_AD = {
 'ad1': [
  ('B01', c74, 70.10, 73.60, 'calendar', 'split', dict(cues=[71.50]), '"every January gym join, stop in February"'),
  ('B02', c74, 75.02, 80.00, 'together', 'split', dict(cues=[75.90, 77.84], title=TOG), '"நீங்க தனியா இல்ல - Trichy Fit Club"'),
 ],
 'ad2': [
  ('B02', c75, 24.98, 29.12, 'together', 'split', dict(cues=[25.70, 27.32], title='கவலையே <span class="g">படாதீங்க</span>', tsz=84), '"don\'t worry - Trichy Fit Club is for you"'),
  ('B03', c75, 63.60, 66.90, 'alarm', 'split', dict(cues=[64.40, 65.20, 65.84]), '"alarm rings, nobody to wake you"'),
 ],
 'ad3': [
  ('B01', c76, 33.16, 37.22, 'receipt', 'split', dict(cues=[34.48]), '"paid gym fees, couldn\'t go even a month"'),
  ('B02', c76, 38.92, 43.00, 'together', 'split', dict(cues=[39.70, 41.22], title='ஒன்னுமே <span class="g">பிரச்சனை இல்ல</span>', tsz=70), '"no problem - Trichy Fit Club is for you"'),
  ('B03', c76, 53.48, 61.70, 'blockers', 'split', dict(cues=[56.40, 57.42, 57.96]), '"problem isn\'t fees: traffic, time, not knowing what to do"'),
  ('B04', c76, 113.12, 115.90, 'homegym', 'split', dict(cues=[113.94, 114.80]), '"so we brought the gym to your home"'),
 ],
}
CLUB_B = {
 'ad1': [('B05', c74, 222.10, 228.28, 'days5', 'split', dict(cues=[222.30, 224.50, 226.40]), '"5 days, evening 6-7, live on Zoom"')],
 'ad2': [('B05', c74, 222.10, 228.28, 'days5', 'split', dict(cues=[222.30, 224.50, 226.40]), '"5 days, evening 6-7, live on Zoom"')],
 'ad3': [('B05', c76, 144.90, 159.26, 'days5', 'split', dict(cues=[146.68, 148.10, 154.86]), '"5 days, evening 6-7, live fitness on Zoom"'),
         ('B06', c76, 173.14, 176.24, 'bodyweight', 'split', dict(cues=[174.74]), '"no equipment, body weight is enough"')],
}
SHARED_B = [
 ('B07', c74, 246.60, 253.40, 'zoomgrid', 'split', dict(), '"I\'ll be live with you, my team and I correct every move" (illustration of the format)'),
 ('B08', c74, 324.30, 332.16, 'bodyage', 'split', dict(cues=[328.40, 325.30]), '"Day 5: come to the centre with family, Real Age vs Body Age"'),
 ('B09', c74, 371.00, 376.54, 'nosac', 'full', dict(cues=[373.10, 374.10, 375.00]), '"no gym, no travel, beginners OK"'),
]
BROLL = B_AD[AD] + CLUB_B[AD] + SHARED_B

G_AD = {
 'ad1': [('text', c74, 86.00, 90.64, {'html': '<span class="r">WILLPOWER</span> இல்ல ✕', 'y': 230, 'size': 92}),
         ('text', c74, 90.72, 96.48, {'html': '<span class="r">தனியா</span> ✕<br><span class="g">COACH</span> கூட ✓', 'y': 200, 'size': 104})],
 'ad2': [('text', c75, 13.80, 19.42, {'html': 'நாளைலேர்ந்து<br><span class="y">MORNING WALK</span>… 🤔', 'y': 210, 'size': 88}),
         ('badge', c75, 49.00, 51.80, {'html': '🤔 அந்த நாள் ஏன் வரல?', 'y': 240, 'bg': 'var(--yl)', 'fg': '#000', 'size': 62}),
         ('text', c75, 66.90, 70.38, {'html': '👥 <span class="g">GROUP</span> இருந்தா<br>நீங்களே எழுந்துருவீங்க', 'y': 210, 'size': 80})],
 'ad3': [],
}
G_CLUB = {
 'ad1': [('badge', c74, 177.94, 179.98, {'html': '🏃 TRICHY FIT CLUB', 'y': 240, 'bg': 'var(--em)', 'fg': '#04110c', 'size': 64}),
         ('badge', c74, 235.64, 238.68, {'html': '🏠 வீட்டுல இருந்தே', 'y': 240, 'bg': 'var(--yl)', 'fg': '#000', 'size': 64})],
 'ad3': [],
}
G_CLUB['ad2'] = G_CLUB['ad1']
SHARED_G = [
 ('badge', c74, 316.34, 320.40, {'html': '👨‍👩‍👧 TRICHY FAMILIES கூட', 'y': 240, 'bg': 'var(--em)', 'fg': '#04110c', 'size': 58}),
 ('ticket', c74, 401.00, 412.18, {'y': 150, 'cues': [0.0, 1.9, 8.6]}),
 ('flash', c74, 417.94, 418.09, {}),
 ('cta', c74, 417.94, 421.54, {'label': '👇 BOOK NOW · ₹99', 'badge': '⏳ இப்பவே SLOT CONFIRM', 'y': 1060}),
 ('bonus', c74, 437.36, 442.02, {'y': 190, 'chips': [['🎁 21-DAY FAMILY TRACKER', '#FFC21A', '#1a1200'], ['BONUS · PAY பண்ணதும்', '#0b1f17', '#FFD60A']], 'cues': [0.0, 1.6]}),
 ('bonus', c74, 455.00, 458.30, {'y': 190, 'chips': [['💬 ZOOM LINK → WHATSAPP GROUP', '#25D366', '#04110c']], 'cues': [0.0]}),
 ('badge', c74, 489.92, 492.56, {'html': '💪 2027 FIT-ஆ START!', 'y': 240, 'bg': 'var(--em)', 'fg': '#04110c', 'size': 60}),
]
GFX = G_AD[AD] + G_CLUB[AD] + SHARED_G

# ---------------------------------------------------------------- captions (spoken words) ----
# (clip, s0, s1, chunks)  *green  ^yellow  !red
C_HOOK = {
 'ad1': [(c74, 68.62, 71.50, [['திருச்சில'], ['ஒவ்வொரு', '^JANUARY-யும்'], ['*GYM', 'JOIN', 'பண்ணி']]),
         (c74, 71.50, 73.60, [['!FEBRUARY-ல', 'நிறுத்துறோம்னு'], ['FEEL', 'பண்றீங்களா?']]),
         (c74, 75.02, 76.80, [['நீங்க', '*தனியா', '*இல்ல']]),
         (c74, 76.80, 80.00, [['உங்களுக்காகவே'], ['*திருச்சி', '*FIT CLUB'], ['START', 'பண்ணியிருக்கோம்']])],
 'ad2': [(c75, 13.30, 16.64, [['திருச்சில'], ['^நாளை', 'காலையிலிருந்து'], ['*WALKING', 'START', 'பண்ணலாம்னு']]),
         (c75, 16.64, 19.42, [['நினைச்சு', 'அந்த', 'நாள்'], ['!இன்னும்', 'வரலைன்னு'], ['FEEL', 'பண்றீங்களா?']]),
         (c75, 24.98, 26.34, [['*கவலையே', 'படாதீங்க']]),
         (c75, 26.34, 29.12, [['உங்களுக்காகத்தான்'], ['*திருச்சி', '*FIT CLUB'], ['START', 'பண்ணியிருக்கோம்']])],
 'ad3': [(c76, 31.48, 35.08, [['திருச்சில'], ['*GYM FEES', 'கட்டிட்டு'], ['ஒரு', 'மாசம்', 'கூட']]),
         (c76, 35.08, 37.22, [['!CORRECT-ஆ', 'போக', 'முடியலைன்னு'], ['FEEL', 'பண்றீங்களா?']]),
         (c76, 38.92, 40.30, [['*ஒன்னுமே', 'பிரச்சனை', 'இல்ல']]),
         (c76, 40.32, 43.00, [['உங்களுக்காகவே'], ['*திருச்சி', '*FIT CLUB'], ['START', 'பண்ணியிருக்கோம்']])],
}
C_WHY = {
 'ad1': [(c74, 86.00, 90.64, [['நீங்க', '!FAIL', 'ஆனது'], ['^WILLPOWER', 'இல்லாததால', 'இல்ல']]),
         (c74, 90.72, 92.26, [['*தனியா', 'பண்ணதால', 'தான்']]),
         (c74, 92.26, 94.28, [['கூட', 'ஒரு', '*TRAINED COACH', 'இருந்தா']]),
         (c74, 94.42, 96.48, [['நீங்க', '^விடவே', 'மாட்டீங்க']])],
 'ad2': [(c75, 49.00, 51.80, [['அந்த', 'நாள்', 'ஏன்'], ['^வரலைன்னு', 'தெரியுமா?']]),
         (c75, 63.60, 66.90, [['காலைல', '^ALARM', 'அடிச்சோனே'], ['எழுப்ப', '!ஆளில்ல']]),
         (c75, 66.90, 70.38, [['ஆனா', 'உங்க', 'கூட'], ['ஒரு', '*GROUP', 'இருந்தா'], ['நீங்களே', 'எந்திருச்சு', 'வந்துருவீங்க']])],
 'ad3': [(c76, 53.48, 56.36, [['GYM-ல', 'பிரச்சனை'], ['!FEES', 'இல்ல']]),
         (c76, 56.40, 57.96, [['^TRAFFIC', '^நேரம்']]),
         (c76, 57.96, 61.70, [['அங்க', 'போனா'], ['என்ன', 'பண்றதுன்னு', 'தெரியாம'], ['!நிக்கிறது']]),
         (c76, 113.12, 115.90, [['அதனாலதான்', '*GYM-ஐ'], ['உங்க', '*வீட்டுக்கே'], ['கொண்டு', 'வந்தோம்']])],
}
C_CLUB = {
 'ad1': [(c74, 177.94, 179.98, [['அதுக்காகத்தான்'], ['இந்த', '*திருச்சி', '*FIT CLUB']]),
         (c74, 222.10, 225.38, [['^5 DAYS'], ['EVENING', '^6 TO 7']]),
         (c74, 225.38, 228.28, [['*ZOOM-ல', 'LIVE'], ['FITNESS', 'SESSION']]),
         (c74, 235.64, 238.68, [['உங்க', '*வீட்டுல', 'இருந்தே'], ['ATTEND', 'பண்ணலாம்']])],
 'ad3': [(c76, 144.90, 148.62, [['இந்த', '*திருச்சி', '*FIT CLUB-ல'], ['^5 DAYS', 'EVENING', '^6 TO 7']]),
         (c76, 152.00, 159.26, [['*ZOOM-ல', 'LIVE-ஆ'], ['FITNESS', 'SESSION'], ['CONDUCT', 'பண்றோம்']]),
         (c76, 173.14, 176.24, [['உங்களுக்கு', '!EQUIPMENT-ஏ', 'வேண்டாம்'], ['*BODY WEIGHT-ஏ', 'போதும்']])],
}
C_CLUB['ad2'] = C_CLUB['ad1']
C_SHARED = [
 (c74, 246.60, 249.62, [['நான்', '*LIVE-ஆ'], ['உங்க', 'கூட', 'இருப்பேன்']]),
 (c74, 249.62, 253.40, [['ஒவ்வொரு', '^MOVE-ஐயும்'], ['நானும்', 'என்', 'TEAM-உம்'], ['பாத்து', 'சொல்லித்', 'தருவோம்']]),
 (c74, 316.34, 320.40, [['உங்கள', 'மாதிரியே'], ['திருச்சில', 'இருக்குற', '*FAMILY'], ['எல்லாருமே', 'இருப்பாங்க']]),
 (c74, 324.30, 328.08, [['^5-வது', 'நாள்'], ['உங்க', '*FAMILY-யோட'], ['நம்ம', 'CENTRE-க்கு', 'வாங்க']]),
 (c74, 328.08, 332.16, [['*REAL AGE', 'VS', '!BODY AGE'], ['உண்மையான', '^NUMBER'], ['தெரிஞ்சுக்கலாம்']]),
 (c74, 371.00, 376.54, [['!GYM', 'வேண்டாம்'], ['!TRAVEL', 'வேண்டாம்'], ['*BEGINNER-ஆ', 'இருந்தாலும்'], ['பரவாயில்ல']]),
 (c74, 401.00, 404.02, [['5 DAYS', 'FITNESS', 'SESSION'], ['JUST', '*₹99', 'மட்டும்தான்']]),
 (c74, 410.22, 412.18, [['ஆனா', 'NEXT BATCH-க்கு', '!₹399']]),
 (c74, 417.94, 421.54, [['கீழ', 'இருக்குற', '^LINK-ஐ'], ['CLICK', 'பண்ணி'], ['இப்பவே', '*SLOT-ஐ', 'BOOK', 'பண்ணுங்க']]),
 (c74, 437.36, 442.02, [['நீங்க', 'PAY', 'பண்ணதும்'], ['*21-DAY', '*FAMILY TRACKER'], ['^BONUS-ஆ', 'தருவோம்']]),
 (c74, 455.00, 458.30, [['FITNESS ZOOM LINK'], ['*WHATSAPP', 'GROUP-ல'], ['SEND', 'பண்ணிடுவோம்']]),
 (c74, 489.92, 492.56, [['^2027', 'நம்ம', 'எல்லாருமே'], ['*FIT-ஆ', 'START', 'பண்ணுவோம்!']]),
]
CAP = C_HOOK[AD] + C_WHY[AD] + C_CLUB[AD] + C_SHARED

# ---------------------------------------------------------------- music / sfx ----------------
HOOK_END = TAKES[len(HOOK[AD]) - 1]
MUSIC = [(0.0, s2o(HOOK_END[0](HOOK_END[2])), 'pulse'), (s2o(HOOK_END[0](HOOK_END[2])), s2o(c74(401.0)), 'tech'), (s2o(c74(401.0)), TOTAL, 'uplift')]
SFX_O = [(s2o(c74(401.0)), 'cash'), (s2o(c74(417.94)) - 0.02, 'hit'), (s2o(c74(417.94)) - 1.55 + 0.4, 'riser'), (s2o(LAST), 'hit')]

def build():
    os.makedirs(W + 'gfx', exist_ok=True); os.makedirs(W + 'audio', exist_ok=True)
    items = []; captions = []; sfx = list(SFX_O)
    for bid, f, s0, s1, sc, lay, ex, _ in BROLL:
        o0, o1 = s2o(f(s0)), s2o(f(s1)); d = dict(type=sc, t0=o0, t1=o1, layout=lay, id=bid); ex = dict(ex)
        if 'cues' in ex:
            d['cues'] = [round(s2o(f(x)) - o0, 3) for x in ex.pop('cues')]
            sfx += [(o0 + c, 'pop') for c in d['cues']]
        d.update(ex); items.append(d); sfx.append((o0 - 0.12, 'whoosh'))
    for ty, f, s0, s1, ex in GFX:
        d = dict(type=ty, t0=s2o(f(s0)), t1=s2o(f(s1))); d.update(ex); items.append(d)
        if ty in ('text', 'badge', 'bonus'): sfx.append((d['t0'], 'pop'))
        if ty == 'cta': sfx.append((d['t0'] + 0.35, 'click'))
        if ty == 'ticket': sfx.append((d['t0'] + 0.5, 'thud'))
    items.append(dict(type='fitend', t0=s2o(LAST), t1=TOTAL))
    for f, s0, s1, chunks in CAP:
        o0, o1 = s2o(f(s0)), s2o(f(s1)); wts = [sum(len(w) for w in c) + 4 for c in chunks]; tot = sum(wts); t = o0
        for c, wt in zip(chunks, wts):
            dd = (o1 - o0) * wt / tot
            words = [w.lstrip('*!^') for w in c]; hl = [i for i, w in enumerate(c) if w[:1] in '*!^']
            col = '#FF3B30' if any(w.startswith('!') for w in c) else ('#FFD60A' if any(w.startswith('^') for w in c) else '#00C896')
            captions.append(dict(t0=t, t1=t + dd, words=words, hl=hl, col=col)); t += dd
    captions.sort(key=lambda c: c['t0'])
    for a, b in zip(captions, captions[1:]):
        if b['t0'] - a['t1'] < 0.45: a['t1'] = b['t0']
    for c in captions:
        mid = (c['t0'] + c['t1']) / 2
        for it in items:
            if it['t0'] <= mid < it['t1']:
                if it.get('layout') == 'split': c['pos'] = 'split'
                if it['type'] in ('cta', 'ticket'): c['pos'] = c.get('pos') or None
                if it['type'] == 'cta': c['pos'] = 'hi'
                if it['type'] == 'fitend': c['pos'] = 'none'
    json.dump(dict(items=items, captions=captions, total=TOTAL), open(W + 'gfx/timeline.json', 'w'), ensure_ascii=False)
    fps = 30; frames = []
    for i in range(int(round(TOTAL * fps))):
        to = i / fps; ts = o2s(to); k = max(0, bisect.bisect_right(ostarts, to) - 1)
        z = 1.0 if k % 2 == 0 else 1.05                  # whole-frame alternate on jump cuts (no face punch-ins)
        L = None
        for it in items:
            if it.get('layout') and it['t0'] <= to < it['t1']: L = it['layout']
        frames.append(dict(ts=round(ts, 4), z=z, L=L, V=None, des=False))
    json.dump(frames, open(W + 'frames.json', 'w'))
    sfxo = sorted(sfx)
    json.dump(dict(keep=keep, music=MUSIC, sfx=sfxo, total=TOTAL), open(W + 'audio/cues.json', 'w'))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'broll_plan_{AD}.csv')
    with open(out, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['ID', 'Clip', 'Clip time (s)', 'Final time (s)', 'Keyword spoken (meaning)', 'Visual', 'Source', 'Layout', 'On-screen (s, final)', 'Status', 'Licence'])
        for bid, f, s0, s1, sc, lay, ex, kw in BROLL:
            clip = {c74: 'C0074', c75: 'C0075', c76: 'C0076'}[f]
            w.writerow([bid, clip, f'{s0:.2f}-{s1:.2f}', f'{s2o(f(s0))/SPEED:.1f}-{s2o(f(s1))/SPEED:.1f}', kw, f'animated "{sc}" scene (engine v7)',
                        'P5 motion graphics', 'split screen' if lay == 'split' else 'full cutaway', f'{(s2o(f(s1))-s2o(f(s0)))/SPEED:.1f}',
                        'rendered' + (' - illustration, not real members' if sc == 'zoomgrid' else ''), 'original - no licence needed'])
    cov = sum(it['t1'] - it['t0'] for it in items if it.get('layout'))
    full = sum(it['t1'] - it['t0'] for it in items if it.get('layout') == 'full')
    print(f'{AD}: total {TOTAL:.2f}s -> {TOTAL/SPEED:.2f}s | {len(keep)} cuts | B-roll {cov/TOTAL*100:.0f}% (full {full/SPEED:.1f}s) | captions {len(captions)} | sfx {len(sfxo)}')

if __name__ == '__main__': build()
