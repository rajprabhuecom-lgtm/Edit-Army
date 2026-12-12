"""EDL for the 3 Trichy Fit Club Meta ads (Coach Pradheesh).  python3 plan.py ad1|ad2|ad3

Source = /home/user/w/src_studio.mkv: the three green-screen clips keyed to the light studio backdrop and joined
(C0074 at 0 s, C0075 at 495.333 s, C0076 at 589.867 s; offsets are frame-exact).
Takes are authored in CLIP time (c74/c75/c76) from the Whisper word timings in transcripts/*_win.json,
then tightened against the audio (leading/trailing silence and pauses inside a take are cut).
v2 (10 Dec 2026): takes are chosen from gaze data (gaze/*.json, engine/base/gaze.py) so the coach looks into
the camera; any moment where he glances at his notes is covered by a FULL-screen scene. build() ends with a
gaze audit of every frame where his face is visible.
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

# ---------------------------------------------------------------- lines -------------------------
# Each line: take=(clip, a, b) in clip time; cap=[(s0, s1, chunks)]; vis=[(type, layout, s0, s1, extra)]; gfx=[(type, s0, s1, extra)]
# chunk marks: *green ^yellow !red
TOG = dict(take=(c74, 75.02, 80.06),
           cap=[(75.02, 76.80, [['நீங்க', '*தனியா', '*இல்ல']]), (76.80, 80.00, [['உங்களுக்காகவே'], ['*திருச்சி', '*FIT CLUB'], ['START', 'பண்ணியிருக்கோம்']])],
           vis=[('together', 'split', 75.02, 80.06, dict(cues=[75.90, 77.84]))])
CLUB74 = [
 dict(take=(c74, 189.96, 191.72), cap=[(189.96, 191.72, [['அதுக்காகத்தான்'], ['இந்த', '*திருச்சி', '*FIT CLUB']])],
      gfx=[('badge', 189.96, 191.72, {'html': '🏃 TRICHY FIT CLUB', 'y': 240, 'bg': 'var(--em)', 'fg': '#04110c', 'size': 64})]),
 dict(take=(c74, 196.38, 202.02), cap=[(196.38, 199.50, [['^5 DAYS', 'EVENING', '^6 TO 7']]), (199.50, 202.02, [['*ZOOM-ல', 'LIVE', 'SESSION'], ['CONDUCT', 'பண்றோம்']])],
      vis=[('days5', 'full', 196.38, 236.95, dict(cues=[196.60, 198.70, 200.20]))]),
 dict(take=(c74, 236.90, 238.70), cap=[(236.90, 238.70, [['உங்க', '*வீட்டுல', 'இருந்தே'], ['ATTEND', 'பண்ணலாம்']])],
      gfx=[('badge', 236.90, 238.70, {'html': '🏠 வீட்டுல இருந்தே', 'y': 240, 'bg': 'var(--yl)', 'fg': '#000', 'size': 64})]),
]
SHARED = [
 dict(take=(c74, 283.80, 285.86), cap=[(283.80, 285.86, [['நான்', '*LIVE-ஆ'], ['உங்க', 'கூட', 'இருப்பேன்']])],
      gfx=[('badge', 283.80, 285.86, {'html': '🔴 LIVE · COACH PRADHEESH', 'y': 240, 'bg': 'var(--rd)', 'fg': '#fff', 'size': 54})]),
 dict(take=(c74, 285.86, 290.50), cap=[(285.86, 290.50, [['உங்க', '^EVERY MOVE-யும்'], ['NOTICE', 'பண்ணி'], ['*CORRECTION', 'பண்ணுவோம்']])],
      vis=[('zoomgrid', 'full', 285.86, 290.50, dict())]),
 dict(take=(c74, 311.40, 315.00), cap=[(311.40, 315.00, [['உங்கள', 'மாதிரியே'], ['நிறைய', 'திருச்சில', 'இருக்குற'], ['*PEOPLE-உம்', 'அங்க', 'இருப்பாங்க']])],
      vis=[('together', 'full', 311.40, 315.00, dict(cues=[311.60, 313.70], title='உங்கள மாதிரியே<br><span class="g">TRICHY FAMILIES</span>', tsz=84))]),
 dict(take=(c74, 335.80, 340.50), cap=[(335.80, 340.50, [['^5-வது', 'நாள்', 'நீங்களும்'], ['உங்க', '*FAMILY-யோட'], ['FITNESS CENTRE-க்கு', 'வாங்க']])],
      vis=[('bodyage', 'full', 338.90, 346.10, dict(cues=[342.40, 339.20]))],
      gfx=[('badge', 335.80, 338.90, {'html': '📍 5-வது நாள் · FITNESS CENTRE', 'y': 240, 'bg': 'var(--em)', 'fg': '#04110c', 'size': 52})]),
 dict(take=(c74, 341.66, 346.10), cap=[(341.66, 346.10, [['உங்களோட', '!BODY AGE', 'VS', '*REAL AGE'], ['^NUMBER-ஆ', 'பாக்கலாம்']])]),
 dict(take=(c74, 371.00, 376.60), cap=[(371.00, 376.60, [['!GYM', 'வேண்டாம்'], ['!TRAVEL', 'வேண்டாம்'], ['*BEGINNER-ஆ', 'இருந்தாலும்'], ['பரவாயில்ல']])],
      vis=[('nosac', 'full', 371.00, 376.60, dict(cues=[373.10, 374.10, 375.00]))]),
 dict(take=(c74, 401.00, 404.10), cap=[(401.00, 402.28, [['5 DAYS', 'FITNESS', 'SESSION']]), (402.28, 404.10, [['JUST', '*₹99', 'மட்டும்தான்']])],
      vis=[('card', 'full', 401.00, 402.28, dict(emoji='🏋️', esz=170, lines=[['5 DAYS', 120, '#00A57C'], ['LIVE FITNESS SESSION', 62]]))],
      gfx=[('ticket', 402.28, 412.30, {'y': 150, 'cues': [0.0, 0.5, 2.6]})]),
 dict(take=(c74, 410.22, 412.30), cap=[(410.22, 412.30, [['ஆனா', 'NEXT BATCH-க்கு', '!₹399']])]),
 dict(take=(c74, 417.94, 421.60), cap=[(417.94, 419.85, [['கீழ', 'இருக்குற', '^LINK-ஐ'], ['CLICK', 'பண்ணி']]), (419.85, 421.60, [['இப்பவே', '*SLOT-ஐ', 'BOOK', 'பண்ணுங்க']])],
      vis=[('card', 'full', 417.94, 419.85, dict(emoji='👇', esz=180, lines=[['கீழ இருக்குற', 76], ['LINK-ஐ CLICK பண்ணுங்க', 70, '#00A57C']], btn='BOOK NOW · ₹99', top=300))],
      gfx=[('flash', 419.85, 420.00, {}), ('cta', 419.85, 421.60, {'label': '👇 BOOK NOW · ₹99', 'badge': '⏳ இப்பவே SLOT CONFIRM', 'y': 1060})]),
 dict(take=(c74, 437.36, 442.10), cap=[(437.36, 442.10, [['நீங்க', 'PAY', 'பண்ணதும்'], ['*21-DAY', '*FAMILY TRACKER'], ['^BONUS-ஆ', 'தருவோம்']])],
      gfx=[('bonus', 437.36, 442.10, {'y': 190, 'chips': [['🎁 21-DAY FAMILY TRACKER', '#FFC21A', '#1a1200'], ['BONUS · PAY பண்ணதும்', '#0b1f17', '#FFD60A']], 'cues': [0.0, 1.6]})]),
 dict(take=(c74, 455.00, 458.20), cap=[(455.00, 456.50, [['FITNESS ZOOM LINK']]), (456.50, 458.20, [['*WHATSAPP', 'GROUP-ல'], ['SEND', 'பண்ணிடுவோம்']])],
      vis=[('wagroup', 'full', 455.00, 456.50, dict(cues=[0, 0]))],
      gfx=[('bonus', 456.50, 458.20, {'y': 190, 'chips': [['💬 ZOOM LINK → WHATSAPP GROUP', '#25D366', '#04110c']], 'cues': [0.0]})]),
 dict(take=(c74, 489.80, 492.60), cap=[(489.80, 491.35, [['^2027', 'நம்ம', 'எல்லாருமே']]), (491.35, 492.60, [['*FIT-ஆ', 'START', 'பண்ணுவோம்!']])],
      vis=[('card', 'full', 458.25, 491.35, dict(lines=[['2027', 220, '#00A57C'], ['நம்ம எல்லாருமே 💪', 72]], top=520))],
      gfx=[('badge', 491.35, 492.60, {'html': '💪 2027 FIT-ஆ START!', 'y': 240, 'bg': 'var(--em)', 'fg': '#04110c', 'size': 60})]),
]
AD_LINES = {
 'ad1': [
  dict(take=(c74, 68.62, 73.60), cap=[(68.62, 71.50, [['திருச்சில'], ['ஒவ்வொரு', '^JANUARY-யும்'], ['*GYM', 'JOIN', 'பண்ணி']]), (71.50, 73.60, [['!FEBRUARY-ல', 'நிறுத்துறோம்னு'], ['FEEL', 'பண்றீங்களா?']])],
       vis=[('card', 'full', 68.62, 70.30, dict(emoji='🏋️', esz=170, lines=[['திருச்சில', 150, '#00A57C'], ['ஒவ்வொரு JANUARY…', 70]], top=560)),
            ('calendar', 'full', 71.40, 73.60, dict(cues=[71.70]))]),
  TOG,
  dict(take=(c74, 123.40, 127.30), cap=[(123.40, 125.40, [['நீங்க', '!FAIL', 'ஆனதுக்கு', 'காரணம்']]), (125.40, 127.30, [['^CONSISTENCY', 'இல்லாததால', 'இல்ல']])],
       vis=[('card', 'full', 123.40, 127.30, dict(emoji='🤔', lines=[['FAIL ஆனதுக்கு காரணம்', 72], ['<span style="color:#E5302A">CONSISTENCY</span> இல்ல ✕', 80]], cues=[0.1, 1.9]))]),
  dict(take=(c74, 135.90, 138.60), cap=[(135.90, 138.60, [['நீங்க', '*தனியா', 'பண்றதால', 'தான்']])],
       gfx=[('text', 135.90, 154.00, {'html': '<span class="r">தனியா</span> ✕<br><span class="g">COACH</span> கூட ✓', 'y': 200, 'size': 104})]),
  dict(take=(c74, 149.44, 154.00), cap=[(149.44, 151.70, [['ஒரு', '*TRAINED COACH'], ['உங்க', 'கூடவே', 'இருந்தா']]), (151.70, 154.00, [['நீங்க', '^CONSISTENTLY', 'FOLLOW', 'பண்ணலாம்']])]),
 ] + CLUB74,
 'ad2': [
  dict(take=(c75, 13.30, 19.42), cap=[(13.30, 16.64, [['திருச்சில'], ['^நாளை', 'காலையிலிருந்து'], ['*WALKING', 'START', 'பண்ணலாம்னு']]), (16.64, 19.42, [['நினைச்சு', 'அந்த', 'நாள்'], ['!இன்னும்', 'வரலைன்னு'], ['FEEL', 'பண்றீங்களா?']])],
       gfx=[('text', 14.80, 19.42, {'html': 'நாளைலேர்ந்து<br><span class="y">MORNING WALK</span>… 🤔', 'y': 210, 'size': 88})]),
  TOG,
  dict(take=(c75, 49.00, 51.80), cap=[(49.00, 51.80, [['அந்த', 'நாள்', 'ஏன்'], ['^வரலைன்னு', 'தெரியுமா?']])],
       gfx=[('badge', 49.00, 51.80, {'html': '🤔 அந்த நாள் ஏன் வரல?', 'y': 240, 'bg': 'var(--yl)', 'fg': '#000', 'size': 62})]),
  dict(take=(c75, 62.78, 70.38), cap=[(62.78, 66.90, [['காலைல', '^ALARM', 'அடிச்சோனே'], ['எழுப்ப', '!ஆளில்ல']]), (66.90, 70.38, [['ஆனா', 'உங்க', 'கூட'], ['ஒரு', '*GROUP', 'இருந்தா'], ['நீங்களே', 'எந்திருச்சு', 'வந்துருவீங்க']])],
       vis=[('alarm', 'full', 62.78, 66.90, dict(cues=[64.40, 65.20, 65.84]))],
       gfx=[('text', 66.90, 70.38, {'html': '👥 <span class="g">GROUP</span> இருந்தா<br>நீங்களே எழுந்துருவீங்க', 'y': 210, 'size': 80})]),
 ] + CLUB74,
 'ad3': [
  dict(take=(c76, 31.45, 37.22), cap=[(31.45, 35.08, [['திருச்சில'], ['*GYM FEES', 'கட்டிட்டு'], ['ஒரு', 'மாசம்', 'கூட']]), (35.08, 37.22, [['!CORRECT-ஆ', 'போக', 'முடியலைன்னு'], ['FEEL', 'பண்றீங்களா?']])],
       vis=[('receipt', 'full', 35.00, 37.95, dict(cues=[35.90]))],
       gfx=[('badge', 33.10, 35.00, {'html': '💸 GYM FEES', 'y': 240, 'bg': 'var(--yl)', 'fg': '#000', 'size': 66})]),
  TOG,
  dict(take=(c76, 84.00, 87.20), cap=[(84.00, 87.20, [['GYM-ல', 'பிரச்சனை'], ['!FEES', 'கிடையாது']])],
       vis=[('blockers', 'full', 86.50, 94.60, dict(items=[['🚗', 'TRAFFIC'], ['⏰', 'TIMING'], ['🤷', 'என்ன பண்றது?']], cues=[89.85, 90.70, 92.20]))]),
  dict(take=(c76, 89.75, 94.60), cap=[(89.75, 90.55, [['^TRAFFIC']]), (90.55, 91.60, [['உங்க', '^TIMING']]), (91.60, 94.60, [['அங்க', 'போனா'], ['என்ன', 'பண்றதுன்னு', 'தெரியாம'], ['!நிக்கிறது', 'தான்']])]),
  dict(take=(c76, 113.12, 115.95), cap=[(113.12, 115.95, [['அதனாலதான்', '*GYM-ஐ'], ['உங்க', '*வீட்டுக்கே'], ['கொண்டு', 'வந்தோம்']])],
       vis=[('homegym', 'split', 113.12, 115.95, dict(cues=[113.94, 114.80]))]),
  dict(take=(c76, 145.00, 148.70), cap=[(145.00, 148.70, [['இந்த', '*திருச்சி', '*FIT CLUB-ல'], ['^5 DAYS', 'EVENING', '^6 TO 7']])],
       vis=[('days5', 'full', 145.00, 149.40, dict(cues=[146.68, 147.60, 148.10]))]),
  dict(take=(c76, 156.40, 159.30), cap=[(156.40, 159.30, [['*ZOOM-ல', 'LIVE-ஆ'], ['FITNESS', 'SESSION'], ['CONDUCT', 'பண்றோம்']])],
       gfx=[('badge', 156.40, 159.30, {'html': '📹 ZOOM · LIVE 🔴', 'y': 240, 'bg': '#2D8CFF', 'fg': '#fff', 'size': 64})]),
  dict(take=(c76, 173.12, 176.30), cap=[(173.12, 176.30, [['உங்களுக்கு', '!EQUIPMENT-ஏ', 'வேண்டாம்'], ['*BODY WEIGHT-ஏ', 'போதும்']])],
       vis=[('bodyweight', 'split', 173.12, 176.30, dict(cues=[174.74]))]),
 ],
}
LINES = AD_LINES[AD] + SHARED
TAIL = 2.6
TAKES = [l['take'] for l in LINES]
# ---------------------------------------------------------------- tighten against audio ------
A16 = '/home/user/w/src_all_a16.wav'
wf = wave.open(A16); SR = wf.getframerate()
aud = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
HOP = 0.01
rms = np.sqrt(np.convolve(aud ** 2, np.ones(int(0.02 * SR)) / (0.02 * SR), 'same')[::int(HOP * SR)] + 1e-10)
db = 20 * np.log10(rms)
EDGE_WARN = []
HARD_STARTS = {135.90, 236.90, 489.80, round((14860 + 2836) / 30 + 31.45, 2)}   # joined-source times; the last is C0076 31.45                                   # verified by ear: cut sits in the dip between two words
def speech_runs(a, b, gap=0.30, pre=0.07, post=0.12):
    """Speech inside a take, with sharp edges: a word that starts before a / ends after b is followed outward to
    its real onset / decay (up to 0.6 s), and padding only ever covers silence, so no word is clipped and no
    neighbouring (practice) speech leaks in. Where speech is continuous across an edge, the cut snaps to the
    deepest energy dip within 0.15 s and is reported in EDGE_WARN."""
    i0, i1 = int(a / HOP), int(b / HOP)
    loc = db[max(0, i0 - 300):i1 + 300]
    thr = np.percentile(loc, 12) + 11                     # room-tone floor + 11 dB
    on = db[i0:i1] > thr
    runs = []; k = 0
    while k < len(on):
        if on[k]:
            j = k
            while j < len(on) and on[j]: j += 1
            runs.append([i0 + k, i0 + j]); k = j
        else: k += 1
    runs = [r for r in runs if (r[1] - r[0]) * HOP > 0.05]
    if not runs: return []
    def dip(i): w = db[i - 15:i + 16]; return i - 15 + int(np.argmin(w))
    if runs[0][0] == i0 and round(a, 2) not in HARD_STARTS:  # take starts inside a word: find its onset
        k = i0
        while k > i0 - 60 and db[k - 1] > thr: k -= 1
        if db[k - 1] > thr: k = dip(i0); EDGE_WARN.append(('start', round(a, 2), round(k * HOP, 2)))
        runs[0][0] = k
    if runs[-1][1] == i1:                                 # take ends inside a word: follow its decay
        k = i1
        while k < i1 + 60 and db[k] > thr: k += 1
        if db[k] > thr: k = dip(i1); EDGE_WARN.append(('end', round(b, 2), round(k * HOP, 2)))
        runs[-1][1] = k
    merged = []
    for r in runs:
        if merged and (r[0] - merged[-1][1]) * HOP < gap: merged[-1][1] = r[1]
        else: merged.append(r)
    out = []
    for s0, e0 in merged:
        s1 = s0
        while s1 > s0 - int(pre / HOP) and db[s1 - 1] <= thr: s1 -= 1
        e1 = e0
        while e1 < e0 + int(post / HOP) and db[e1] <= thr: e1 += 1
        out.append([s1 * HOP, e1 * HOP])
    return out

keep = []
for f, a, b in TAKES:
    for r in speech_runs(f(a), f(b)):
        if keep and keep[-1][0] <= r[0] <= keep[-1][1] + 0.02: keep[-1][1] = max(keep[-1][1], r[1])
        else: keep.append(r)
LAST = keep[-1][1]
keep.append([LAST, LAST + TAIL])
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

# gaze lookup on the joined source (C0074 | C0075 | C0076)
HERE = os.path.dirname(os.path.abspath(__file__))
GZ = {k: json.load(open(f'{HERE}/gaze/{k}.json')) for k in ('C0074', 'C0075', 'C0076')}
def reading(ts):
    k, t = ('C0076', ts - O76) if ts >= O76 else (('C0075', ts - O75) if ts >= O75 else ('C0074', ts))
    g = GZ[k]; i = min(len(g) - 1, max(0, int(round(t * 10))))
    x = g[i]; return bool(x['face'] and x['blink'] < 0.5 and x['eh'] >= 0.35)

CLIPN = {c74: 'C0074', c75: 'C0075', c76: 'C0076'}
MUSIC = [(0.0, s2o(TOG['take'][0](TOG['take'][2])), 'pulse'), (s2o(TOG['take'][0](TOG['take'][2])), s2o(c74(401.0)), 'tech'), (s2o(c74(401.0)), TOTAL, 'uplift')]
SFX_O = [(s2o(c74(402.28)), 'cash'), (s2o(c74(419.85)) - 0.02, 'hit'), (s2o(c74(419.85)) - 1.15, 'riser'), (s2o(LAST), 'hit')]

def build():
    for w in EDGE_WARN: print('  EDGE (continuous speech, snapped to dip):', w)
    os.makedirs(W + 'gfx', exist_ok=True); os.makedirs(W + 'audio', exist_ok=True)
    items = []; captions = []; sfx = list(SFX_O); blog = []
    for n, L in enumerate(LINES):
        f = L['take'][0]
        for ty, lay, s0, s1, ex in L.get('vis', []):
            o0, o1 = s2o(f(s0)), s2o(f(s1)); d = dict(type=ty, t0=o0, t1=o1, layout=lay, id=f'B{len(blog)+1:02d}'); ex = dict(ex)
            if 'cues' in ex and ty not in ('card', 'wagroup'):
                d['cues'] = [round(s2o(f(x)) - o0, 3) for x in ex.pop('cues')]
                sfx += [(o0 + c, 'pop') for c in d['cues']]
            d.update(ex); items.append(d); sfx.append((o0 - 0.12, 'whoosh'))
            blog.append((d['id'], CLIPN[f], s0, s1, ty, lay, o0, o1, ' / '.join(' '.join(w.lstrip('*!^') for w in c) for _, _, ch in L['cap'] for c in ch)))
        for ty, s0, s1, ex in L.get('gfx', []):
            d = dict(type=ty, t0=s2o(f(s0)), t1=s2o(f(s1))); d.update(ex); items.append(d)
            if ty in ('text', 'badge', 'bonus'): sfx.append((d['t0'], 'pop'))
            if ty == 'cta': sfx.append((d['t0'] + 0.35, 'click'))
            if ty == 'ticket': sfx.append((d['t0'] + 0.5, 'thud'))
        for s0, s1, chunks in L['cap']:
            o0, o1 = s2o(f(s0)), s2o(f(s1)); wts = [sum(len(w) for w in c) + 4 for c in chunks]; tot = sum(wts); t = o0
            for c, wt in zip(chunks, wts):
                dd = (o1 - o0) * wt / tot
                words = [w.lstrip('*!^') for w in c]; hl = [i for i, w in enumerate(c) if w[:1] in '*!^']
                col = '#FF3B30' if any(w.startswith('!') for w in c) else ('#FFD60A' if any(w.startswith('^') for w in c) else '#00C896')
                captions.append(dict(t0=t, t1=t + dd, words=words, hl=hl, col=col)); t += dd
    items.append(dict(type='fitend', t0=s2o(LAST), t1=TOTAL))
    captions.sort(key=lambda c: c['t0'])
    for a, b in zip(captions, captions[1:]):
        if b['t0'] - a['t1'] < 0.45: a['t1'] = b['t0']
    for c in captions:
        mid = (c['t0'] + c['t1']) / 2
        for it in items:
            if it['t0'] <= mid < it['t1']:
                if it.get('layout') == 'split': c['pos'] = 'split'
                if it['type'] == 'cta': c['pos'] = 'hi'
                if it['type'] == 'fitend': c['pos'] = 'none'
    json.dump(dict(items=items, captions=captions, total=TOTAL), open(W + 'gfx/timeline.json', 'w'), ensure_ascii=False)
    fps = 30; frames = []; flagged = []
    for i in range(int(round(TOTAL * fps))):
        to = i / fps; ts = o2s(to); k = max(0, bisect.bisect_right(ostarts, to) - 1)
        z = 1.0 if k % 2 == 0 else 1.05                  # whole-frame alternate on jump cuts (no face punch-ins)
        L = None
        for it in items:
            if it.get('layout') and it['t0'] <= to < it['t1']: L = it['layout']
        if to >= s2o(LAST): L = 'full'                   # end card
        frames.append(dict(ts=round(ts, 4), z=z, L=L, V=None, des=False))
        if L != 'full' and reading(ts): flagged.append(to)
    json.dump(frames, open(W + 'frames.json', 'w'))
    json.dump(dict(keep=keep, music=MUSIC, sfx=sorted(sfx), total=TOTAL), open(W + 'audio/cues.json', 'w'))
    with open(f'{HERE}/broll_plan_{AD}.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['ID', 'Clip', 'Clip time (s)', 'Final time (s)', 'Line spoken', 'Visual', 'Source', 'Layout', 'On-screen (s, final)', 'Status', 'Licence'])
        for bid, clip, s0, s1, ty, lay, o0, o1, line in blog:
            w.writerow([bid, clip, f'{s0:.2f}-{s1:.2f}', f'{o0/SPEED:.1f}-{o1/SPEED:.1f}', line, f'animated "{ty}" scene (engine v7)', 'P5 motion graphics',
                        'split screen' if lay == 'split' else 'full cutaway', f'{(o1-o0)/SPEED:.1f}',
                        'rendered' + (' - illustration, not real members' if ty == 'zoomgrid' else ''), 'original - no licence needed'])
    # gaze audit: runs of visible-face frames where he looks at the notes
    runs = []
    for t in flagged:
        if runs and t - runs[-1][1] <= 0.05: runs[-1][1] = t
        else: runs.append([t, t])
    vis = sum(1 for f in frames if f['L'] != 'full') / fps
    cov = sum(it['t1'] - it['t0'] for it in items if it.get('layout'))
    full = sum(it['t1'] - it['t0'] for it in items if it.get('layout') == 'full')
    print(f'{AD}: total {TOTAL:.2f}s -> {TOTAL/SPEED:.2f}s | {len(keep)} cuts | B-roll {cov/TOTAL*100:.0f}% (full {full/SPEED:.1f}s) | captions {len(captions)}')
    print(f'  gaze audit: face visible {vis/SPEED:.1f}s, looking at notes {len(flagged)/fps/SPEED:.2f}s;', 'runs >0.15s:',
          [(round(a / SPEED, 2), round((b - a + 1 / fps) / SPEED, 2), round(o2s(a) - (O76 if o2s(a) >= O76 else (O75 if o2s(a) >= O75 else 0)), 2)) for a, b in runs if b - a >= 0.15])

if __name__ == '__main__': build()
