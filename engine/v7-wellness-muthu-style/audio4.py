# Muthu-style SFX + BGM mix for Madhavi v4. Cue rules from STYLE_SPEC:
# hit+thud at 0, whoosh on every scene in, pop on text/badge, ding/pop on keywords,
# hit every 10-15 s, cash on offer, riser 1.55 s before CTA, whoosh+tick on end card.
import json, subprocess, numpy as np, soundfile as sf, re, sys, os
sys.path.insert(0, '/home/claude/Edit-Army/engine/base/audio')
from synth import build_bgm, sfx, SR, add
W = os.environ.get('W','/tmp/v4/w/'); tl = json.load(open(os.environ.get('TL', W + 'tl4.json'))); total = tl['total']
voice = os.environ.get('VOICE','/tmp/v2/w/voice.wav')
L = {'whoosh': .34, 'swipe': .22, 'pop': .26, 'ding': .22, 'hit': .36, 'tick': .18, 'riser': .24, 'thud': .32, 'cash': .3}
def snd(n):
    if n != 'cash':
        return sfx(n)
    t = np.arange(int(.45 * SR)) / SR      # register "ka-ching": two bright bells
    b = lambda f, d: np.sin(2 * np.pi * f * t) * np.exp(-t / d)
    s = b(2093, .12) + .6 * b(3136, .1)
    s2 = np.zeros_like(s); k = int(.09 * SR); s2[k:] = (b(2637, .18) + .5 * b(3951, .12))[:-k]
    return (s + s2) / 2.2
cues = [(0.0, 'hit'), (0.02, 'thud')]
for it in tl['items']:
    t0, ty, c = it['t0'], it['type'], it.get('cues', [])
    if it.get('ovl'):
        if ty == 'cta':
            cues += [(t0 - 1.55, 'riser'), (t0, 'hit'), (t0 + .1, 'pop')]
        else:
            cues.append((t0, 'pop'))
        continue
    cues.append((t0 - .14, 'whoosh'))
    if ty == 'notjust': cues += [(t0 + .35, 'pop')] + [(t0 + x, n) for x, n in zip(c, ('hit', 'ding'))]
    if ty == 'rows': cues += [(t0 + .5 + i * .28, 'pop') for i in range(len(it['rows']))] + ([(t0 + it['ftc'], 'ding')] if 'ftc' in it else [])
    if ty == 'duo': cues += [(t0 + .3, 'pop'), (t0 + .62, 'pop')]
    if ty == 'families': cues += [(t0 + c[0] + i * .06, 'tick') for i in range(8)] + [(t0 + c[1], 'ding')]
    if ty == 'growth': cues += [(t0 + x, 'pop') for x in (.2, 1.0, 1.8)]
    if ty == 'photos':
        n = len(it['imgs']); cues += [(t0 + .2 + i * it['per'], 'swipe') for i in range(n)]
    if ty == 'offer': cues += [(t0 + .2, 'cash')] + [(t0 + x, 'pop') for x in c[:3]] + [(t0 + c[3], 'hit')]
    if ty == 'offercard': cues += [(t0 + .05, 'tick'), (t0 + .7, 'ding'), (t0 + 1.4, 'pop')]
# keyword dings/pops alternating, skip ones inside a scene (nocap)
scen = [(i['t0'], i['t1']) for i in tl['items'] if not i.get('ovl')]
k = 0
for ch in tl['captions']:
    for w in ch['words']:
        if w[2] and not any(a <= w[1] <= b for a, b in scen):
            cues.append((w[1], 'ding' if k % 2 == 0 else 'pop')); k += 1
# hit every ~12 s if nothing loud nearby
for t in np.arange(12, total - 4, 12):
    if not any(abs(t - x) < 1.2 for x, n in cues if n in ('hit', 'whoosh')): cues.append((float(t), 'hit'))
cues.sort()
fx = np.zeros(int((total + 3) * SR))
for t, n in cues: add(fx, snd(n) * L[n], max(0, t))
sf.write(W + 'sfx.wav', fx[:int(total * SR)].astype(np.float32), SR)
bpm = {'tech': 118 / 1.15, 'uplift': 118 / 1.15}
bg = build_bgm([(0, 56.0, 'tech'), (56.0, total, 'uplift')], total, bpm)
bg = bg / (np.max(np.abs(bg)) + 1e-9) * 0.7
sf.write(W + 'bgm_raw.wav', bg.astype(np.float32), SR)
r = subprocess.run(f'ffmpeg -i {W}bgm_raw.wav -af ebur128 -f null -', shell=True, capture_output=True, text=True).stderr
g = -33 - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
fc = (f'[1:a]highpass=f=60,equalizer=f=2800:t=q:w=1.5:g=-4,volume={g:.2f}dB[m];'
      f'[0:a]asplit=2[v][vk];[m][vk]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[md];'
      f'[2:a]volume=-2dB[fx];[v][md][fx]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.84:level=false[o]')
subprocess.run(f'ffmpeg -v error -y -i {voice} -i {W}bgm_raw.wav -i {W}sfx.wav -filter_complex "{fc}" -map "[o]" -ar {SR} -ac 2 {os.environ.get("MIX", W+"mix.wav")}', shell=True, check=True)
gaps = np.diff([t for t, _ in cues]); print('ok', len(cues), 'cues, mean gap %.2fs, max gap %.2fs' % (gaps.mean(), gaps.max()))
