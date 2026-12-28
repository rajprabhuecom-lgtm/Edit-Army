"""audio.py TL.json SOURCE.mp4 WORKDIR : cut, clean and speed the voice, add sound effects and an original festive music bed -> WORKDIR/mix.wav
The music is composed in code here (sleigh bells, bells, piano, plucks, bass, drums), so there is no third-party licence. It starts light, opens up when
she introduces herself and lifts again on the New Year line; tl.over 'name' and 'newyear' set those two points."""
import json, subprocess, sys, os, re, numpy as np, soundfile as sf
from scipy.signal import fftconvolve
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../base/audio'))
from synth import sfx, SR, add, kick, clap, hat, sub, pad, pluck, piano, bell, riser, boom, hp, bp, lp, midi, t_, rng
tl = json.load(open(sys.argv[1])); W = sys.argv[3].rstrip('/') + '/'; total = tl['total']; n = int(total * SR)
run = lambda c: subprocess.run(c, shell=True, check=True, capture_output=True, text=True).stderr
lufs = lambda p: float(re.findall(r'I:\s+(-?[\d.]+) LUFS', run(f'ffmpeg -nostats -i {p} -af ebur128 -f null -'))[-1])
# ---- voice
run(f'ffmpeg -v error -y -i {sys.argv[2]} -vn -ac 1 -ar {SR} -af "highpass=f=90,afftdn=nr=12:nf=-45:tn=1,equalizer=f=260:t=q:w=1.2:g=-2,equalizer=f=3400:t=q:w=1.2:g=2.5" {W}clean.wav')
a, _ = sf.read(W + 'clean.wav'); parts = []
for s in tl['segs']:
    m = int(round((s['t1'] - s['t0']) * tl['speed'] * SR)); i = int(s['src'] * SR); p = a[i:i + m].copy(); p = np.pad(p, (0, m - len(p)))
    k = int(.012 * SR); r = np.linspace(0, 1, k); p[:k] *= r; p[-k:] *= r[::-1]; parts.append(p)
sf.write(W + 'cut.wav', np.concatenate(parts), SR)
run(f'ffmpeg -v error -y -i {W}cut.wav -af "atempo={tl["speed"]},acompressor=threshold=0.09:ratio=2.6:attack=8:release=160:makeup=2,apad=whole_dur={total}" -t {total} {W}v0.wav')
run(f'ffmpeg -v error -y -i {W}v0.wav -af "volume={-14.6 - lufs(W + "v0.wav"):.2f}dB,alimiter=limit=0.8:level=false" -ar {SR} {W}voice.wav')
# ---- music
over = {o['type']: o for o in tl['over']}; T1 = over['name']['t0'] - .29; T2 = over['newyear']['t0']; T3 = tl['talk']
def sleigh(amp=.1):
    t = t_(.16); x = hp(rng.standard_normal(len(t)), 6500) * .5 + sum(np.sin(2 * np.pi * f * t + f) for f in (5230, 6120, 7340, 8810)) * .22; return x * np.exp(-t / .045) * np.minimum(1, t / .004) * amp
def glock(m, amp=.12, d=1.1): t = t_(d); f = midi(m); return (np.sin(2 * np.pi * f * t) * np.exp(-t / .42) + .4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .12) + .15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / .05)) * amp
dry, wet, low = np.zeros(n + 4 * SR), np.zeros(n + 4 * SR), np.zeros(n + 4 * SR); duck = np.ones(n + 4 * SR)
CH = {'C': (48, (60, 64, 67)), 'G': (43, (59, 62, 67)), 'Am': (45, (60, 64, 69)), 'F': (41, (60, 65, 69)), 'Em': (40, (59, 64, 67)), 'Dm': (38, (62, 65, 69))}
MEL = [(0, 76), (1, 79), (1.5, 81), (2, 79), (3, 76), (4, 74), (5, 76), (5.5, 79), (6, 74), (8, 72), (9, 76), (9.5, 79), (10, 81), (11, 84), (12, 81), (13, 79), (14, 77), (15, 76)]   # 16-beat bell tune
def section(t0, t1, beats, prog, lvl):                            # lvl 0 light, 1 groove, 2 full; `beats` whole beats fill the section exactly
    b = (t1 - t0) / beats
    for q in range(beats):
        t = t0 + q * b; root, ch = CH[prog[(q // 4) % len(prog)]]
        if q % 4 == 0:
            add(wet, pad(ch, 4.2 * b, [.05, .07, .11][lvl], [1500, 2200, 3600][lvl], .15), t); add(wet, piano(root, 4 * b, .26), t)
            for j, m in enumerate(ch): add(wet, piano(m, 3.5 * b, .15), t + .014 * j)
        if q % 4 == 2: [add(wet, piano(m, 1.6 * b, .1), t) for m in ch[1:]]
        for h in (0, .5): add(dry, sleigh((.13 if h == 0 else .08) * [.8, 1, 1.15][lvl]), t + h * b)
        for h in range(4 if lvl else 2): add(wet, pluck(ch[(q * 2 + h) % 3] + 12, .3, [.05, .07, .08][lvl], 4200), t + h * b / (4 if lvl else 2))
        if lvl == 0 and q % 4 in (0, 2): add(low, kick(amp=.45, f0=95, f1=42), t)
        if lvl:
            add(low, kick(amp=.9), t); i = int(t * SR); e = int(.24 * SR); duck[i:i + e] = np.minimum(duck[i:i + e], np.linspace(.5, 1, e))
            if q % 2: add(wet, clap(amp=.34), t); add(dry, clap(amp=.16), t)
            add(dry, hat(amp=.09, open_=True), t + b / 2); add(low, sub(root - 12 if root > 43 else root, b * .42, .34), t + b / 2); add(low, sub(root - 12 if root > 43 else root, b * .3, .24), t + b * .02)
            if q % 8 == 7: [add(dry, clap(amp=.08 + .05 * j), t + j * b / 4) for j in range(4)]
    for q0 in range(0, beats, 16):
        for bt, m in MEL:
            if q0 + bt < beats: add(wet, glock(m, [.075, .085, .12][lvl]), t0 + (q0 + bt) * b); lvl == 2 and add(wet, glock(m + 12, .04), t0 + (q0 + bt) * b)
near = lambda d, bpm=110, m=2: max(m, int(round(d * bpm / 60 / m)) * m)
section(0, T1, near(T1), ['C', 'Am', 'F', 'G'], 0); section(T1, T2, near(T2 - T1), ['C', 'G', 'Am', 'F'], 1); section(T2, T3, near(T3 - T2), ['F', 'G', 'C', 'Am'], 2)
for t in (T1, T2): add(wet, riser(1.5, .22), t - 1.5); add(low, boom(.5), t); add(wet, hp(rng.standard_normal(int(1.6 * SR)), 5000) * np.exp(-t_(1.6) / .45) * .12, t)
add(low, boom(.7), T3); [add(wet, piano(m, 2.6, .3), T3 + .02 * j) for j, m in enumerate((36, 48, 60, 64, 67, 72))]; [add(wet, glock(m, .13, 1.8), T3 + .1 + .13 * j) for j, m in enumerate((72, 76, 79, 84, 88, 91))]
irt = t_(1.9); rev = lambda: (lambda x: x / np.sqrt((x ** 2).sum()))(lp(rng.standard_normal(len(irt)) * np.exp(-irt / .42), 6500))
L, Rr = (fftconvolve(wet, rev())[:len(wet)] for _ in range(2)); dl = int(.013 * SR); wr = np.concatenate([np.zeros(dl), wet[:-dl]])
ch = lambda w1, w2, rv: (w1 * .75 + w2 * .3 + rv * .3 + dry) * duck + low
bg = np.stack([ch(wet, wr, L), ch(wr, wet, Rr)], 1)[:n]; bg = np.tanh(bg / np.abs(bg).max() * 1.7) * .7; bg *= np.interp(np.arange(n) / SR, [0, T1 - .3, T1, T3, T3 + .05, total], [1.6, 1.6, 1, 1, 1.9, 1.9])[:, None]; bg[-int(.7 * SR):] *= np.linspace(1, 0, int(.7 * SR))[:, None]; sf.write(W + 'bgm.wav', bg.astype(np.float32), SR)
# ---- sound effects
V = dict(whoosh=.34, swipe=.24, pop=.26, ding=.22, hit=.34, tick=.2, riser=.22, thud=.3, stamp=.42, shutter=.34, firework=.3, page=.32)
def snd(x):
    if x == 'stamp': t = t_(.2); return np.sin(2 * np.pi * (70 + 90 * np.exp(-t / .02)) * t) * np.exp(-t / .06) + bp(rng.standard_normal(len(t)), 700, 3500) * np.exp(-t / .018)
    if x == 'shutter': y = np.zeros(int(.16 * SR)); [add(y, hp(rng.standard_normal(int(.03 * SR)), 2500) * np.exp(-t_(.03) / .007), d) for d in (0, .07)]; return y
    if x == 'page': t = t_(.3); return bp(rng.standard_normal(len(t)), 1800, 9000) * np.sin(np.pi * t / .3) ** 2 * (1 + .6 * np.sin(2 * np.pi * 38 * t))
    if x == 'firework':
        t = t_(1.0); y = np.sin(2 * np.pi * 55 * t) * np.exp(-t / .12) * .9 + lp(rng.standard_normal(len(t)), 1500) * np.exp(-t / .1)
        for _ in range(26): add(y, hp(rng.standard_normal(200), 4000) * np.exp(-np.arange(200) / 40) * .35, .12 + .75 * rng.random())
        return y
    return sfx(x)
it = {i['clip']: i for i in tl['items']}; cues = [(0, 'hit'), (.1, 'ding')]
for i in tl['items']: cues += [(i['t0'] - .14, 'whoosh'), (i['t1'] - .1, 'swipe')]
a = it['later']['t0']; cues += [(a + .42, 'stamp'), (a + 1.15, 'page'), (a + 1.57, 'stamp'), (a + 2.3, 'page'), (a + 2.72, 'stamp')]
a = it['steps']['t0']; cues += [(a + .33 + j * .476, 'pop') for j in range(5)] + [(a + 2.7, 'ding')]
a = it['photos']; d = (a['t1'] - a['t0']) / 6; cues += [(a['t0'] + j * d, 'shutter') for j in range(6)] + [(a['t0'] + j * d + .2, 'ding') for j in (0, 2, 4)]
cues += [(over['name']['t0'], 'pop'), (over['years']['t0'], 'thud'), (over['years']['t0'] + .1, 'ding'), (over['cta']['t0'], 'hit'), (over['offer']['t0'], 'firework'), (tl['talk'], 'hit'), (tl['talk'] + .34, 'pop'), (tl['talk'] + .56, 'ding')]
cues += [(over['newyear']['t0'] + d, 'firework') for d in (0, .9, 1.9)]
for c in tl['captions']:
    for w in c['words']:
        if w[2] and not any(i['t0'] - .1 <= w[1] <= i['t1'] for i in tl['items']) and not any(abs(w[1] - q[0]) < .3 for q in cues): cues.append((w[1], 'pop'))
fx = np.zeros(n + 3 * SR); [add(fx, snd(x) * V[x], max(0, t)) for t, x in sorted(cues)]; sf.write(W + 'sfx.wav', fx[:n].astype(np.float32), SR)
# ---- mix: music sits under the voice and comes up in the gaps and on the end card
g = -25.5 - lufs(W + 'bgm.wav')
fc = (f'[1:a]highpass=f=45,equalizer=f=2600:t=q:w=1.4:g=-4,volume={g:.2f}dB[m];[0:a]asplit=2[v][k];[k]aformat=channel_layouts=stereo[k2];[m][k2]sidechaincompress=threshold=0.04:ratio=3:attack=25:release=380[d];'
      f'[v]aformat=channel_layouts=stereo[v2];[2:a]volume=-2dB,aformat=channel_layouts=stereo[x];[v2][d][x]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.84:level=false[o]')
run(f'ffmpeg -v error -y -i {W}voice.wav -i {W}bgm.wav -i {W}sfx.wav -filter_complex "{fc}" -map "[o]" -ar {SR} -ac 2 {W}m0.wav')
run(f'ffmpeg -v error -y -i {W}m0.wav -af "volume={-13.8 - lufs(W + "m0.wav"):.2f}dB,aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=false,aresample={SR}" {W}mix.wav')
print(len(cues), 'cues, mix', lufs(W + 'mix.wav'), 'LUFS')
