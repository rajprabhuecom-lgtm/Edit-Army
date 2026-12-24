"""audio.py TL.json SOURCE.mp4 WORKDIR : cut + denoise + speed the voice, then SFX and ducked BGM -> WORKDIR/mix.wav"""
import json, subprocess, sys, os, re, numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../base/audio'))
from synth import build_bgm, sfx, SR, add
tl = json.load(open(sys.argv[1])); W = sys.argv[3].rstrip('/') + '/'; total = tl['total']; n = int(total * SR)
run = lambda c: subprocess.run(c, shell=True, check=True, capture_output=True, text=True).stderr
lufs = lambda p: float(re.findall(r'I:\s+(-?[\d.]+) LUFS', run(f'ffmpeg -nostats -i {p} -af ebur128 -f null -'))[-1])
run(f'ffmpeg -v error -y -i {sys.argv[2]} -vn -ac 1 -ar {SR} -af "highpass=f=85,afftdn=nr=14:nf=-42:tn=1,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3400:t=q:w=1.2:g=2.5" {W}clean.wav')
a, _ = sf.read(W + 'clean.wav'); parts = []
for s in tl['segs']:
    m = int(round((s['t1'] - s['t0']) * tl['speed'] * SR)); i = int(s['src'] * SR); p = a[i:i + m].copy(); p = np.pad(p, (0, m - len(p)))
    k = int(.012 * SR); r = np.linspace(0, 1, k); p[:k] *= r; p[-k:] *= r[::-1]; parts.append(p)
sf.write(W + 'cut.wav', np.concatenate(parts), SR)
run(f'ffmpeg -v error -y -i {W}cut.wav -af "atempo={tl["speed"]},acompressor=threshold=0.09:ratio=2.6:attack=8:release=160:makeup=2,apad=whole_dur={total}" -t {total} {W}v0.wav')
run(f'ffmpeg -v error -y -i {W}v0.wav -af "volume={-14.6 - lufs(W + "v0.wav"):.2f}dB,alimiter=limit=0.8:level=false" -ar {SR} {W}voice.wav')
L = dict(whoosh=.34, swipe=.22, pop=.26, ding=.22, hit=.36, tick=.18, riser=.24, thud=.32, cash=.3)
def snd(x):
    if x != 'cash': return sfx(x)
    t = np.arange(int(.45 * SR)) / SR; b = lambda f, d: np.sin(2 * np.pi * f * t) * np.exp(-t / d)
    s = b(2093, .12) + .6 * b(3136, .1); s2 = np.zeros_like(s); k = int(.09 * SR); s2[k:] = (b(2637, .18) + .5 * b(3951, .12))[:-k]; return (s + s2) / 2.2
cues = [(0, 'hit'), (.02, 'thud')]; B = [(i['t0'], i['t1']) for i in tl['items']]; k = 0
for t0, t1 in B: cues += [(t0 - .14, 'whoosh'), (t1 - .1, 'swipe')]
inner = dict(confuse=[(.5, 'pop'), (.8, 'pop'), (1.1, 'pop')], camp=[(.3, 'ding')], meter=[(.9, 'tick'), (1.2, 'tick'), (1.5, 'tick'), (1.8, 'ding')], basket=[(.25, 'pop'), (.5, 'pop'), (.75, 'pop'), (1.0, 'pop')], map=[(.35, 'thud'), (.6, 'ding')])
for i in tl['items']: cues += [(i['t0'] + d, x) for d, x in inner.get(i['clip'], [])]
for o in tl['over']:                                              # name tag, offer card, seats, call to action
    t0, ty = o['t0'], o['type']
    if ty == 'name': cues.append((t0, 'pop'))
    elif ty == 'offer': cues += [(t0 - 1.0, 'riser'), (t0, 'hit'), (o['cues'][1], 'pop'), (o['cues'][2], 'cash')]
    elif ty == 'seats': cues += [(t0, 'pop')] + [(o['cues'][0] + j * .07, 'tick') for j in range(10)]
    elif ty == 'cta': cues += [(t0 - 1.2, 'riser'), (t0, 'hit'), (o['cues'][0], 'pop')]
for c in tl['captions']:
    for w in c['words']:
        if w[2] and not any(x - .1 <= w[1] <= y for x, y in B) and not any(abs(w[1] - q[0]) < .25 for q in cues): cues.append((w[1], ('ding', 'pop')[k % 2])); k += 1
cues.sort()
fx = np.zeros(n + 3 * SR)
for t, x in cues: add(fx, snd(x) * L[x], max(0, t))
sf.write(W + 'sfx.wav', fx[:n].astype(np.float32), SR)
r = next(o['t0'] for o in tl['over'] if o['type'] == 'offer')
bg = build_bgm([(0, r, 'warm'), (r, total, 'uplift')], total, dict(warm=104, uplift=112)); bg = np.asarray(bg)[:n]; bg = bg / (np.abs(bg).max() + 1e-9) * .7
bg[-int(.8 * SR):] *= (np.linspace(1, 0, int(.8 * SR)) if bg.ndim == 1 else np.linspace(1, 0, int(.8 * SR))[:, None]); sf.write(W + 'bgm.wav', bg.astype(np.float32), SR)
g = -32 - lufs(W + 'bgm.wav')
fc = (f'[1:a]highpass=f=60,equalizer=f=2800:t=q:w=1.5:g=-4,volume={g:.2f}dB[m];[0:a]asplit=2[v][k];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[d];'
      f'[2:a]volume=-2dB[x];[v][d][x]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.84:level=false[o]')
run(f'ffmpeg -v error -y -i {W}voice.wav -i {W}bgm.wav -i {W}sfx.wav -filter_complex "{fc}" -map "[o]" -ar {SR} -ac 2 {W}m0.wav')
g = -14 - lufs(W + 'm0.wav') + .25
run(f'ffmpeg -v error -y -i {W}m0.wav -af "volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=false,aresample={SR}" {W}mix.wav')
print(len(cues), 'cues, mix', lufs(W + 'mix.wav'), 'LUFS')
