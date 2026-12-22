import json, subprocess, numpy as np, soundfile as sf, re, sys, os
sys.path.insert(0, '/home/claude/Edit-Army/engine/base/audio')
from synth import build_bgm, sfx, SR, add
W = '/tmp/v3/w/'; tl = json.load(open(os.environ.get('TL', W + 'tl.json'))); total = tl['total']
run = lambda c: subprocess.run(c, shell=True, check=True, capture_output=True, text=True)
voice = '/tmp/v2/w/voice.wav'   # denoised, compressed, -14 LUFS voice on the plan timeline
L = {'whoosh': .32, 'swipe': .22, 'pop': .26, 'ding': .26, 'hit': .34, 'tick': .18, 'riser': .22, 'thud': .3}
cues = []
for it in tl['items']:
    cues.append((it['t0'] - .14, 'whoosh'))
    if it['name'] != 'endcard': cues.append((it['t1'] - .06, 'swipe'))
    c = it['cues']; n = it['name']
    if n == 'notjust': cues += [(c[0], 'pop'), (c[1], 'pop'), (c[2], 'hit'), (c[2] + .15, 'ding')]
    if n in ('wellness4', 'pillars'): cues += [(x - .05, 'pop') for x in c[:-1]] + [(c[-1] - .1, 'ding')]
    if n == 'happier': cues += [(x - .05, 'pop') for x in c]
    if n == 'families': cues += [(c[0] - .1 + i * .055, 'tick') for i in range(9)] + [(c[1] - .1, 'pop')] + [(c[1] + i * .07, 'tick') for i in range(0, 15, 2)]
    if n == 'journeys': cues += [(it['t0'] + .2, 'pop'), (c[1] + .3, 'ding')]
    if n == 'timeplant': cues += [(it['t0'] + x, 'pop') for x in (0, .95, 1.9)]
    if n == 'offer': cues += [(it['t0'] - 2.0, 'riser')] + [(x, 'pop') for x in c[:3]] + [(c[3], 'hit')]
    if n == 'beforeafter': cues += [(x - .12, 'swipe') for x in c[1:]] + [(x + .25, 'pop') for x in c]
    if n == 'endcard': cues += [(it['t0'] + .05, 'thud'), (it['t0'] + .9, 'ding')]
cues += [(tl['ov'][0]['t0'], 'pop'), (tl['ov'][1]['t0'], 'ding')]
fx = np.zeros(int((total + 3) * SR))
for t, n in cues: add(fx, sfx(n) * L[n], max(0, t))
sf.write(W + 'sfx.wav', fx[:int(total * SR)].astype(np.float32), SR)
bpm = {'warm': 92 / 1.15, 'pulse': 100 / 1.15, 'uplift': 118 / 1.15}
bg = build_bgm([(0, 30.0, 'warm'), (30.0, 69.0, 'pulse'), (69.0, total, 'uplift')], total, bpm)
bg = bg / (np.max(np.abs(bg)) + 1e-9) * 0.7
sf.write(W + 'bgm_raw.wav', bg.astype(np.float32), SR)
r = subprocess.run(f'ffmpeg -i {W}bgm_raw.wav -af ebur128 -f null -', shell=True, capture_output=True, text=True).stderr
g = -30 - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
fc = (f'[1:a]highpass=f=60,equalizer=f=2800:t=q:w=1.5:g=-4,volume={g:.2f}dB[m];'
      f'[0:a]asplit=2[v][vk];[m][vk]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[md];'
      f'[2:a]volume=-2dB[fx];[v][md][fx]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.84:level=false[o]')
run(f'ffmpeg -v error -y -i {voice} -i {W}bgm_raw.wav -i {W}sfx.wav -filter_complex "{fc}" -map "[o]" -ar {SR} -ac 2 {os.environ.get("MIX", W+"mix.wav")}')
print('ok', len(cues), 'sfx cues')
