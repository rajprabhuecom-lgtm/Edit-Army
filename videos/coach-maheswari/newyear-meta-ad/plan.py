"""Coach Maheswari New Year ad - engine v8 'editorial' plan. Times below are in VO (source) seconds;
pauses are cut, so everything is converted to output time with o()."""
import json
M = '/home/user/m/'
KEEP = [(0.88, 10.05), (10.52, 20.50), (21.16, 31.55), (32.10, 40.82), (41.45, 48.80)]
TAIL = 0.9                      # hold on the end card after the last word
def o(t):
    acc = 0
    for s, e in KEEP:
        if t <= e: return acc + max(0, t - s)
        acc += e - s
    return acc + (t - KEEP[-1][1])
TOTAL = round(o(48.80) + TAIL, 2)

# ---- picture track: (vo_t0, vo_t1, kind, file, in_point, zoom_from, zoom_to, note)
BASE = [
 (0.88, 2.22, 'v', 'm45743.mp4', 0.6, 1.00, 1.10, 'STOCK Mixkit 45743: fireworks, couple watching'),
 (2.22, 4.02, 'v', 'm38501.mp4', 3.0, 1.06, 1.00, 'STOCK Mixkit 38501: crossing out December days'),
 (4.02, 8.50, 'v', 'm100005.mp4', 19.0, 1.00, 1.08, 'STOCK Mixkit 100005: woman in confetti, new-year joy'),
 (8.50, 10.05, 'v', 'm40881.mp4', 3.5, 1.05, 1.00, 'STOCK Mixkit 40881: couple jogging'),
 (10.52, 13.40, 'v', 'm24849.mp4', 3.0, 1.00, 1.07, 'STOCK Mixkit 24849: stepping on the scale'),
 (13.40, 15.00, 'v', 'm28823.mp4', 4.0, 1.00, 1.06, 'STOCK Mixkit 28823: climbing stairs easily'),
 (15.00, 17.31, 'v', 'm31407.mp4', 0.6, 1.00, 1.06, 'STOCK Mixkit 31407: fresh morning stretch'),
 (17.31, 19.20, 'v', 'm52278.mp4', 2.0, 1.00, 1.05, 'STOCK Mixkit 52278: confident in a fitted dress'),
 (19.20, 20.50, 'paper', None, 0, 1, 1, 'GFX: three real transformations as photo cards'),
 (21.16, 23.40, 'v', 'm44429.mp4', 1.0, 1.00, 1.06, 'STOCK Mixkit 44429: tired, drained (crash-diet pain)'),
 (23.40, 25.20, 'v', 'm43912.mp4', 0.0, 1.06, 1.00, 'STOCK Mixkit 43912: healthy fruit bowl'),
 (25.20, 26.85, 'blur', 'p02.jpg', 0, 1, 1, 'CLIENT: Coach Maheswari portrait (shown as card)'),
 (26.85, 31.55, 'paper', None, 0, 1, 1, 'GFX: 3+ years / 500+ persons + client before/after cards'),
 (32.10, 35.95, 'blur', 'p01.jpg', 0, 1, 1, 'CLIENT: consultation room (blurred) under venue card'),
 (35.95, 40.82, 'paper', None, 0, 1, 1, 'GFX: offer ticket - no B-roll over the offer'),
 (41.45, 46.05, 'paper', None, 0, 1, 1, 'GFX: CTA - no B-roll over the CTA'),
 (46.05, 48.80 + TAIL, 'paper', None, 0, 1, 1, 'GFX: end card'),
]

# ---- captions: (vo_t0, vo_t1, chunks) ; '*' = gold keyword
CAP = [
 (0.95, 2.20, ['Hello', 'திருச்சி', 'மக்களே!']),
 (2.25, 3.95, ['*2026 is', 'going to', '*END!']),
 (4.10, 8.45, ['*2027-ல', 'weight loss', 'பண்ணணும்', '*healthy, *fit', '& *energetic-ஆ', 'இருக்கணும்னு', 'ஆசைப்படுறீங்களா?']),
 (8.60, 9.98, ['அப்போ இந்த', 'video-வ', 'full-ஆ பாருங்க']),
 (10.60, 13.30, ['Weight loss-னா', 'வெறும் scale-ல', '*number', 'குறையுறது', 'மட்டும் இல்ல!']),
 (13.45, 15.00, ['Easy-ஆ *stairs', 'climb பண்ணணும்']),
 (15.00, 17.30, ['Morning', '*tiredness', 'இல்லாம', '*energetic-ஆ', 'எழுந்திருக்கணும்']),
 (17.35, 19.20, ['*Favourite dress', '*confident-ஆ', 'wear பண்ணணும்']),
 (19.20, 20.42, ['இதுதான்', '*REAL', '*transformation!']),
 (21.25, 23.30, ['Weight loss-னா', 'body-அ', 'கஷ்டப்படுத்துறது', 'இல்ல']),
 (23.50, 25.00, ['*Healthy lifestyle', 'build பண்றது!']),
 (25.30, 26.70, ['இவங்க தான்', 'உங்க *Coach', '*Maheswari']),
 (26.90, 31.45, ['*3+ years', 'experience-ல', '*500+ persons', 'oda transformation', 'journey-க்கு', 'support', 'பண்ணியிருக்காங்க']),
 (32.20, 35.85, ['இப்போ', '*New Year', 'special offer-ஆ', 'Trichy-ல இருக்குற', '*Amirtham Wellness', 'Center-அ', 'visit பண்ற']),
 (36.30, 40.75, ['*First 10', 'members-க்கு', 'மட்டும்', '*3 Days', 'Weight Transformation', 'Program', '*FREE-ஆ', 'குடுக்கப் போறாங்க!']),
 (41.50, 45.90, ['So, New Year-க்காக', 'wait பண்ணாம', 'இப்பவே', 'கீழே இருக்குற', '*link-ஐ click', 'பண்ணி உங்க', '*appointment-ஐ', 'book பண்ணுங்க']),
 (46.20, 48.70, ['*Fit body', 'வேணும்னா', 'first', '*healthy lifestyle', 'build பண்ணணும்']),
]

# ---- graphic scenes (vo_t0, vo_t1, type, data)
P = 'file:///home/user/m/src/'
SCN = [
 (0.95, 2.22, 'hello', {}),
 (2.22, 5.60, 'year', {'flip': 4.15}),
 (4.80, 8.45, 'pills', {'items': ['💪 HEALTHY', '⚡ FIT', '🔋 ENERGETIC'], 'cues': [6.55, 7.15, 7.55]}),
 (8.55, 10.05, 'watch', {}),
 (10.55, 13.40, 'scale', {'stamp': 12.55}),
 (13.45, 15.00, 'point', {'n': '01', 'txt': 'Easy-ஆ stairs ஏறணும்', 'ic': '🪜'}),
 (15.00, 17.31, 'point', {'n': '02', 'txt': 'காலையில tired இல்லாம', 'ic': '🌅'}),
 (17.31, 19.20, 'point', {'n': '03', 'txt': 'Favourite dress, confident-ஆ', 'ic': '👗'}),
 (19.20, 20.50, 'polaroids', {'imgs': [P+'p03.jpg', P+'p12.jpg', P+'p08.jpg'], 'title': 'Real', 'sub': 'Transformation'}),
 (21.20, 23.40, 'strike', {'items': ['Crash diet', 'பட்டினி', 'Over workout'], 'cues': [21.6, 22.2, 22.8]}),
 (23.45, 25.20, 'tag', {'txt': 'Healthy lifestyle', 'ic': '🥗'}),
 (25.20, 26.85, 'coach', {'img': P+'p02.jpg'}),
 (26.85, 31.55, 'stats', {'a': 27.0, 'b': 28.7, 'imgs': [P+f'p{k}.jpg' for k in ('11','03','07','13','12','14','04','15','18','08','05','17','19')]}),
 (32.10, 35.95, 'venue', {}),
 (35.95, 40.82, 'offer', {'free': 39.55, 'seats': 36.4}),
 (41.45, 46.05, 'cta', {'tap': 43.9}),
 (46.05, 48.80 + TAIL, 'end', {}),
]
WIPES = [2.22, 4.02, 8.50, 10.52, 13.40, 15.00, 17.31, 19.20, 21.16, 23.40, 25.20, 26.85, 32.10, 35.95, 41.45, 46.05]

def build():
    seq = [{'t0': round(o(a), 3), 't1': round(o(b), 3), 'kind': k, 'file': f, 'tin': tin, 'z0': z0, 'z1': z1, 'note': n}
           for a, b, k, f, tin, z0, z1, n in BASE]
    caps = []
    for a, b, ch in CAP:
        L = [max(2, len(c.replace('*', ''))) for c in ch]; tot = sum(L); t = o(a); d = o(b) - o(a); words = []
        for c, l in zip(ch, L):
            words.append({'t': round(t, 3), 'e': round(t + d * l / tot, 3), 'w': c}); t += d * l / tot
        caps.append({'t0': round(o(a), 3), 't1': round(o(b), 3), 'w': words})
    scn = []
    for a, b, ty, dd in SCN:
        d = dict(dd)
        for k in ('flip', 'stamp', 'a', 'b', 'free', 'seats', 'tap'):
            if k in d: d[k] = round(o(d[k]), 3)
        if 'cues' in d: d['cues'] = [round(o(x), 3) for x in d['cues']]
        scn.append({'t0': round(o(a), 3), 't1': round(o(b), 3), 'type': ty, 'd': d})
    tl = {'total': TOTAL, 'caps': caps, 'scn': scn, 'wipes': [round(o(w), 3) for w in WIPES]}
    json.dump(seq, open(M + 'seq.json', 'w'), indent=1)
    json.dump(tl, open(M + 'gfx/timeline.json', 'w'), ensure_ascii=False, indent=1)
    json.dump({'keep': KEEP, 'total': TOTAL, 'wipes': tl['wipes'],
               'pops': [s['t0'] for s in scn]}, open(M + 'cues.json', 'w'))
    print('total', TOTAL, 'segments', len(seq))
if __name__ == '__main__': build()
