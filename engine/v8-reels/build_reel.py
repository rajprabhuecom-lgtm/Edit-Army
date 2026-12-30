"""v8 reel builder: long landscape recording -> vertical 1080x1920 30 fps reel in the Tamil AI Powerhouse style.

python3 build_reel.py <reels.json> <workdir> [reel ids...]

reels.json: {"src": ..., "src16k": ..., "sil": silences.json ([[a,b],...] pauses >= 0.25 s), "redact": [[t0,t1,x,y,w,h],...],
             "reels": [{id, slug, title, segs:[...], cues:[...], cta:{dur, sub}}]}
seg:  {in, out, mode: cam|inset|screen|duo, crop:[x,y,w,h], tile:[x,y,w,h], zoom:[z0,z1], gap: max pause kept (s)}
      cam    = crop (9:16) fills the frame, with a slow push-in zoom
      inset  = crop sits in a glowing frame on the grid floor (cards above it)
      screen = crop (screen share) on top, host camera tile below
      duo    = crop (host) on top, tile (member) below
cue:  {t: SOURCE time | r: REEL time, type: headline|caption|card|bignum|vs|stamp, dur, ...type fields}
Layers: grid floor (rendered once, looped) -> video -> transparent HTML overlay (cues, frames, flashes, CTA).
Audio: voice cleaned to a studio chain, music bed ducked under the voice, SFX on every cut and graphic, -14 LUFS."""
import json, os, sys, subprocess, math, shutil
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30; SR = 48000; NODE = 'NODE_PATH=/opt/node22/lib/node_modules node'
VENC = '-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 30 -g 60'
GRADE = 'eq=contrast=1.08:saturation=1.2:brightness=0.012:gamma=0.98,colorbalance=rs=0.035:gs=0.005:bs=-0.03:rh=0.02:bh=-0.035,unsharp=5:5:0.55'
VOICE = ('highpass=f=85,afftdn=nr=14:nf=-32:tn=1,equalizer=f=220:t=q:w=1.1:g=-3,equalizer=f=3300:t=q:w=1.3:g=3.5,'
         'equalizer=f=9500:t=h:w=2500:g=2.5,acompressor=threshold=-24dB:ratio=3.2:attack=6:release=110:makeup=5,deesser=i=0.45,alimiter=limit=0.92')
def sh(c): return subprocess.run(c, shell=True, check=True, capture_output=True, text=True)
def snap(x): return round(round(x * FPS) / FPS, 4)

def keeps(seg, sil):
    a, b, gap = seg['in'], seg['out'], seg.get('gap', 0.2); pad = 0.07; out = []; cur = a
    for s, e in sil:
        if e <= a or s >= b or e - s <= gap: continue
        s2, e2 = max(a, s + pad), min(b, e - pad)
        if s2 > cur: out.append([cur, s2])
        cur = max(cur, e2)
    if b > cur: out.append([cur, b])
    return [[snap(x), snap(y)] for x, y in out if y - x > 0.12]

def s2r(t, plan, idx=False):
    for i, p in enumerate(plan):
        acc = p['r0']
        for a, b in p['keep']:
            if a <= t <= b: return (acc + (t - a), i) if idx else acc + (t - a)
            acc += b - a
    return (None, None) if idx else None

CAP_Y = {'cam': 1560, 'inset': 1665, 'screen': 1645, 'duo': 1665}

# ---------- audio assets ----------
def sfx_bank(d):
    os.makedirs(d, exist_ok=True); rng = np.random.default_rng(7)
    def env(n, a, r): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / r)
    def wr(nm, x): sf.write(f'{d}/{nm}.wav', np.stack([x, x], 1).astype(np.float32), SR)
    n = int(.55 * SR); t = np.arange(n) / SR; noise = rng.standard_normal(n)
    sweep = np.sin(np.pi * t / .55) ** 2
    lp = np.convolve(noise, np.ones(18) / 18, 'same'); wr('whoosh', lp * sweep * .5)
    n = int(.12 * SR); t = np.arange(n) / SR; wr('pop', np.sin(2 * np.pi * (900 - 2600 * t) * t) * env(n, .003, .035) * .5)
    n = int(.9 * SR); t = np.arange(n) / SR; wr('ding', (np.sin(2 * np.pi * 1318 * t) + .5 * np.sin(2 * np.pi * 2637 * t)) * env(n, .002, .25) * .28)
    n = int(.06 * SR); t = np.arange(n) / SR; wr('click', rng.standard_normal(n) * env(n, .0005, .008) * .5)
    n = int(1.2 * SR); t = np.arange(n) / SR; f = 55 * np.exp(-t * 3); ph = 2 * np.pi * np.cumsum(f) / SR
    wr('impact', (np.sin(ph) * env(n, .002, .35) + np.convolve(rng.standard_normal(n), np.ones(40) / 40, 'same') * env(n, .001, .08) * 2) * .7)
    n = int(.35 * SR); t = np.arange(n) / SR; wr('notify', (np.sin(2 * np.pi * 1568 * t) * (t < .12) + np.sin(2 * np.pi * 2093 * t) * (t >= .12)) * env(n, .002, .12) * .3)
    n = int(1.6 * SR); t = np.arange(n) / SR; nz = np.convolve(rng.standard_normal(n), np.ones(6) / 6, 'same')
    wr('riser', (nz * .25 + .2 * np.sin(2 * np.pi * (200 + 900 * (t / 1.6) ** 2) * t)) * (t / 1.6) ** 2 * .6)

def music(dur, path, seed=1):
    """Light 100 bpm bed: kick, hats, bass, plucked minor arpeggio. Synth, royalty-free."""
    n = int(dur * SR); x = np.zeros(n); bpm = 112; beat = 60 / bpm; rng = np.random.default_rng(seed)
    def place(sig, t):
        s = int(t * SR); e = min(n, s + len(sig))
        if s < n: x[s:e] += sig[:e - s]
    kt = np.arange(int(.35 * SR)) / SR; kick = np.sin(2 * np.pi * np.cumsum(60 + 90 * np.exp(-kt * 30)) / SR) * np.exp(-kt * 9) * .9
    ht = np.arange(int(.05 * SR)) / SR; hat = rng.standard_normal(len(ht)) * np.exp(-ht * 90) * .16
    chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]   # Am F C G
    def note(m, d, a=.2, dec=3.0):
        tt = np.arange(int(d * SR)) / SR; f = 440 * 2 ** ((m - 69) / 12)
        return (np.sin(2 * np.pi * f * tt) + .3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * dec) * a
    i = 0; t = 0.0
    while t < dur:
        ch = chords[(i // 8) % 4]
        if i % 2 == 0: place(kick, t)
        place(hat, t + beat / 2); place(hat * .6, t + beat / 4); place(hat * .6, t + 3 * beat / 4)
        if i % 2 == 1: place(rng.standard_normal(int(.12 * SR)) * np.exp(-np.arange(int(.12 * SR)) / SR * 30) * .3, t)
        if i % 4 == 0: place(note(ch[0] - 24, beat * 4, .32, .6), t)
        place(note(ch[(i % 3)] + 12, beat, .11, 5), t)
        t += beat; i += 1
    fade = np.minimum(1, np.arange(n) / (SR * 1.0)) * np.minimum(1, (n - np.arange(n)) / (SR * 1.5))
    x *= fade / max(1e-6, np.abs(x).max()) * .5
    sf.write(path, np.stack([x, x], 1).astype(np.float32), SR)

# ---------- video ----------
def place_rect(crop, w=None, y=None, x=None):
    cw, ch = crop[2], crop[3]; w = w or 940; h = int(round(w * ch / cw / 2)) * 2
    return [x if x is not None else (1080 - w) // 2, y, w, h]

IRECT = [90, 940, 900, 716]

def seg_video(P, R, s, i, keep, W, dur, wins=()):
    src, base = P['src'], s['in']
    T = f'{W}/{R["id"]}'; out = f'{T}/seg{i:02d}.mp4'
    blur = []
    for t0, t1, x, y, w, h in P.get('redact', []):
        if t1 < s['in'] or t0 > s['out']: continue
        blur.append((t0 - base, t1 - base, int(x) // 2 * 2, int(y) // 2 * 2, int(w) // 2 * 2, int(h) // 2 * 2))
    fc = '[0:v]format=yuv420p[v0];'; last = 'v0'
    for k, (a, b, x, y, w, h) in enumerate(blur):
        fc += f"[{last}]split[bb{k}][bk{k}];[bk{k}]crop={w}:{h}:{x}:{y},boxblur={max(2, min(24, w // 2 - 1, h // 2 - 1))}:3:{max(1, min(12, w // 4 - 1, h // 4 - 1))}:3[bl{k}];[bb{k}][bl{k}]overlay={x}:{y}:enable='between(t,{a:.2f},{b:.2f})'[vb{k}];"; last = f'vb{k}'
    n = len(keep); fc += f'[{last}]fps=30,{GRADE}[vgr];[vgr]split={n}' + ''.join(f'[s{j}]' for j in range(n)) + ';'
    m = s['mode']; x0, y0, cw, ch = s['crop']
    zl = s.get('zooms', [1.0, 1.12])
    for j, (a, b) in enumerate(keep):
        fc += f'[s{j}]trim=start={a - base:.4f}:end={b - base:.4f},setpts=PTS-STARTPTS'
        if m == 'cam':   # Hormozi jump zoom: every phrase alternates between the zoom levels
            z = zl[j % len(zl)]
            fc += (f",split[r{j}][q{j}];[q{j}]crop={cw}:{ch}:{x0}:{y0},scale={int(1080 * z) // 2 * 2}:{int(1920 * z) // 2 * 2}:flags=lanczos,"
                   f"crop=1080:1920:(iw-1080)/2:(ih-1920)*0.3[z{j}];")
        else:
            fc += f'[t{j}];'
    if m == 'cam':
        fc += ''.join(f'[z{j}]' for j in range(n)) + f'concat=n={n}:v=1:a=0[camz];'
        fc += ''.join(f'[r{j}]' for j in range(n)) + f'concat=n={n}:v=1:a=0[vg];'
    else:
        fc += ''.join(f'[t{j}]' for j in range(n)) + f'concat=n={n}:v=1:a=0[vg];'
    if m == 'cam':
        z0, z1 = s.get('zoom', [1.0, 1.08])
        Z = f'({z0}+({z1}-{z0})*t/{dur:.3f})'
        if wins and s.get('icrop'):
            ix, iy, iw, ih = s['icrop']; r = IRECT; en = '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in wins)
            fc += (f"[vg]crop={iw}:{ih}:{ix}:{iy},scale={r[2]}:{r[3]}:flags=lanczos[ii];"
                   f"[1:v]format=yuv420p,trim=duration={dur:.3f}[bgv];[bgv][ii]overlay={r[0]}:{r[1]}[insv];[camz][insv]overlay=0:0:enable='{en}'[vo]")
            ins = f' -stream_loop -1 -framerate 30 -i {W}/bg/%05d.png'
        else:
            fc += "[vg]nullsink;[camz]null[vo]"; ins = ""
    else:
        ins = f' -stream_loop -1 -framerate 30 -i {W}/bg/%05d.png'
        if m == 'inset':
            r = s.get('rect') or place_rect(s['crop'], 940, 900)
            fc += f'[vg]crop={cw}:{ch}:{x0}:{y0},scale={r[2]}:{r[3]}:flags=lanczos[ins];[1:v]format=yuv420p,trim=duration={dur:.3f}[bgv];[bgv][ins]overlay={r[0]}:{r[1]}[vo]'
            s['_rects'] = [r]
        else:  # screen | duo
            r1 = s.get('rect') or place_rect(s['crop'], 1020 if m == 'screen' else 960, 330 if m == 'screen' else 380)
            tx, ty, tw, th = s['tile']; r2 = s.get('rect2') or place_rect(s['tile'], 800 if m == 'screen' else 960, r1[1] + r1[3] + 40)
            fc += (f'[vg]split[g1][g2];[g1]crop={cw}:{ch}:{x0}:{y0},scale={r1[2]}:{r1[3]}:flags=lanczos[a1];[g2]crop={tw}:{th}:{tx}:{ty},scale={r2[2]}:{r2[3]}:flags=lanczos[a2];'
                   f'[1:v]format=yuv420p,trim=duration={dur:.3f}[bgv];[bgv][a1]overlay={r1[0]}:{r1[1]}[o1];[o1][a2]overlay={r2[0]}:{r2[1]}[vo]')
            s['_rects'] = [r1, r2]
    # audio
    fc += ';' + ''.join(f'[0:a]atrim=start={a - base:.4f}:end={b - base:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={max(0, b - a - 0.012):.4f}:d=0.012[u{j}];' for j, (a, b) in enumerate(keep))
    fc += ''.join(f'[u{j}]' for j in range(n)) + f'concat=n={n}:v=0:a=1,aresample={SR}[ao]'
    open(f'{T}/fc{i:02d}.txt', 'w').write(fc)
    sh(f"ffmpeg -v error -y -ss {base:.3f} -t {s['out'] - base + 0.2:.3f} -i {src}{ins} -filter_complex_script {T}/fc{i:02d}.txt -map [vo] -map [ao] {VENC} -c:a pcm_s16le -ar {SR} -ac 1 -t {dur:.4f} {out}")
    return out

def build(P, R, W):
    T = f'{W}/{R["id"]}'; os.makedirs(T, exist_ok=True)
    sil = json.load(open(P['sil']))
    plan = []; r0 = 0.0
    for s in R['segs']:
        k = keeps(s, sil); d = snap(sum(b - a for a, b in k)); plan.append({'r0': r0, 'keep': k, 'dur': d}); r0 = snap(r0 + d)
    cta = R.get('cta', {}); cta_d = cta.get('dur', 4.5); total = snap(r0 + cta_d)
    # map cues to reel time (before video, so card windows can switch the layout)
    cues = []; sfx = []; wins = [[] for _ in R['segs']]
    def nearest(t):
        n = min(((abs(t - x), x) for p in plan for a, b in p['keep'] for x in (a, b)), default=(99, None))
        return n[1] if n[0] < 1.0 else None
    for c in R['cues']:
        c = dict(c)
        if 't' in c and s2r(c['t'], plan) is None and nearest(c['t']) is not None: c['t'] = nearest(c['t'])
        if 'r' in c:
            t = c['r']; si = next((i for i, p in enumerate(plan) if p['r0'] <= t < p['r0'] + p['dur']), 0)
        else: t, si = s2r(c['t'], plan, True)
        if t is None: print('  cue outside kept audio, skipped:', c.get('text') or c.get('title') or c['type']); continue
        sg = R['segs'][si]; m = sg['mode']; p = plan[si]
        if c['type'] == 'card': c['dur'] = min(c.get('dur', 6), 2.6 + 1.3 * len(c.get('rows', [])))
        if c['type'] == 'vs': c['dur'] = min(c.get('dur', 5), 5.2)
        if c['type'] == 'chat': c['dur'] = min(c.get('dur', 6), 2.0 + 1.1 * len(c.get('msgs', [])))
        c['t0'] = round(t, 3); c['t1'] = round(min(t + c.get('dur', 3.0), p['r0'] + p['dur'] - 0.05), 3)
        split = m == 'cam' and sg.get('icrop') and c['type'] in ('card', 'vs', 'bignum', 'chat', 'icons')
        if split: wins[si].append([max(0, c['t0'] - p['r0'] - 0.1), c['t1'] - p['r0'] + 0.25])
        c['_si'] = si; cues.append(c)
        sfx.append(('impact' if c['type'] in ('stamp', 'bignum') else 'click' if c['type'] == 'slam' else 'pop', c['t0']))
        if c['type'] == 'emoji': sfx.append(('ding', c['t0'] + 0.1))
        if c['type'] == 'chat':
            for j, mm in enumerate(c['msgs']):
                ma = s2r(mm['t'], plan) if 't' in mm else None
                if ma is None or ma < c['t0'] + 0.3 or ma > c['t1'] - 0.6: ma = c['t0'] + 0.4 + j * 0.9
                mm['at'] = round(ma, 3); sfx.append(('notify', ma))
        if c['type'] == 'icons':
            for j in range(len(c['items'])): sfx.append(('pop', c['t0'] + j * 0.25))
        if c['type'] == 'card':
            n = len(c.get('rows', []))
            for j, row in enumerate(c.get('rows', [])):
                ra = s2r(row['t'], plan) if 't' in row else None
                lo, hi = c['t0'] + 0.4 + j * 0.5, c['t1'] - 0.9
                if ra is None or ra < lo or ra > hi: ra = min(hi, c['t0'] + 0.45 + j * min(0.9, (c['t1'] - c['t0'] - 1.4) / max(1, n)))
                row['at'] = round(ra, 3); sfx.append(('pop', ra))
                if row.get('toggle', True): sfx.append(('ding', ra + 0.4))
    # one caption / one headline at a time: trim each to the next one's start
    for kind in ('caption', 'headline', 'slam'):
        cs = sorted([c for c in cues if c['type'] == kind and not c.get('_topic')], key=lambda c: c['t0'])
        for x, y in zip(cs, cs[1:]):
            if x['t1'] > y['t0'] - 0.3: x['t1'] = round(max(x['t0'] + 0.6, y['t0'] - 0.3), 3)
    # sticky topic header: fill empty top space in inset / duo layouts (as in the reference style)
    topic = R.get('topic') or next((c['text'] for c in R['cues'] if c['type'] == 'headline'), '')
    busy = sorted([(c['t0'] - 0.3, c['t1'] + 0.5) for c in cues if c['type'] in ('headline', 'card', 'vs', 'bignum', 'stamp')])
    for i, (sg, p) in enumerate(zip(R['segs'], plan)):
        if sg['mode'] != 'inset' or not topic: continue
        a, b = p['r0'] + 0.2, p['r0'] + p['dur'] - 0.2; cur = a
        for x, y in busy + [(b, b)]:
            if y < cur or x > b + 1: continue
            if min(x, b) - cur > 2.0:
                cues.append({'type': 'headline', 'text': topic, 'size': 86, 'y': 250 if sg['mode'] == 'inset' else 120 if False else 250, 't0': round(cur, 3), 't1': round(min(x, b), 3), '_si': i, '_topic': 1})
            cur = max(cur, y)
    # merge overlapping windows
    for k, w in enumerate(wins):
        w.sort(); mg = []
        for a, b in w:
            if mg and a <= mg[-1][1] + 0.6: mg[-1][1] = max(mg[-1][1], b)
            else: mg.append([a, b])
        wins[k] = mg
    # base video segments
    parts = []
    for i, (s, p) in enumerate(zip(R['segs'], plan)): parts.append(seg_video(P, R, s, i, p['keep'], W, p['dur'], wins[i]))
    sh(f"ffmpeg -v error -y -stream_loop -1 -framerate 30 -i {W}/bg/%05d.png -f lavfi -i anullsrc=r={SR}:cl=mono -t {cta_d:.3f} -map 0:v -map 1:a {VENC} -c:a pcm_s16le -ar {SR} -ac 1 {T}/cta.mp4")
    parts.append(f'{T}/cta.mp4')
    open(f'{T}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in parts))
    sh(f'ffmpeg -v error -y -f concat -safe 0 -i {T}/list.txt -c copy {T}/base.mov')
    # placement that depends on the layout at that moment
    def in_win(t):
        for i, p in enumerate(plan):
            for a, b in wins[i]:
                if p['r0'] + a <= t <= p['r0'] + b: return True
        return False
    for c in cues:
        sg = R['segs'][c['_si']]; m = sg['mode']; rr = sg.get('_rects') or [[0, 0, 0, 0]]
        if c['type'] == 'caption' and 'y' not in c: c['y'] = 1690 if (m == 'cam' and in_win(c['t0'])) else CAP_Y[m]
        if c['type'] in ('card', 'vs') and 'y' not in c: c['y'] = rr[0][1] + rr[0][3] + 40 if m in ('screen', 'duo') else (230 if m == 'inset' else 330)
        if c['type'] == 'bignum' and m == 'screen': c['y'] = 1560
        if c['type'] == 'bignum' and 'y' not in c: c['y'] = 360
        if c['type'] in ('chat', 'icons') and 'y' not in c: c['y'] = rr[0][1] + rr[0][3] + 40 if m in ('screen', 'duo') else 300
        if c['type'] == 'slam' and 'y' not in c:
            c['y'] = (1700 if in_win(c['t0']) else 1160) if m == 'cam' else {'inset': 1400, 'screen': 1620, 'duo': 1580}[m]
    for i, (s, p) in enumerate(zip(R['segs'], plan)):
        for rect in s.get('_rects', []): cues.append({'type': 'frame', 'rect': rect, 't0': p['r0'], 't1': p['r0'] + p['dur']})
        for a, b in wins[i]:
            cues.append({'type': 'frame', 'rect': IRECT, 't0': p['r0'] + a, 't1': p['r0'] + b})
            cues.append({'type': 'flash', 't0': p['r0'] + a - 0.12, 't1': p['r0'] + a + 0.2}); sfx.append(('whoosh', p['r0'] + a - 0.28))
            if b < p['dur'] - 0.3: cues.append({'type': 'flash', 't0': p['r0'] + b - 0.12, 't1': p['r0'] + b + 0.2}); sfx.append(('whoosh', p['r0'] + b - 0.28))
        if i > 0: cues.append({'type': 'flash', 't0': p['r0'] - 0.12, 't1': p['r0'] + 0.2}); sfx.append(('whoosh', p['r0'] - 0.28))
    cues.append({'type': 'flash', 't0': r0 - 0.12, 't1': r0 + 0.2}); sfx.append(('whoosh', r0 - 0.28))
    cues.append({'type': 'cta', 'sub': cta.get('sub', 'Link in bio · தமிழில் AI கற்போம்'), 't0': r0, 't1': total + 1}); sfx += [('pop', r0 + 1.1), ('ding', r0 + 1.4), ('click', r0 + 2.95)]
    sfx.append(('impact', 0.0)); sfx.append(('riser', max(0, r0 - 1.6)))
    cues.append({'type': 'wflash', 't0': 0.0, 't1': 0.2}); cues.append({'type': 'prog', 't0': 0.0, 't1': r0})
    cues.sort(key=lambda c: 0 if c['type'] == 'frame' else 1)   # glow frames under cards and captions
    nf = int(round(total * FPS))
    job = {'cfg': {'layer': 'fg', 'cues': cues, 'ctaAt': r0}, 'out': f'{T}/fg', 'frames': nf, 'fps': FPS, 'transparent': True}
    json.dump(job, open(f'{T}/fg.json', 'w'))
    ps = [subprocess.Popen(f'{NODE} {HERE}/render.js {T}/fg.json {w} 4', shell=True) for w in range(4)]
    for p in ps: p.wait()
    # audio mix
    sh(f'ffmpeg -v error -y -i {T}/base.mov -vn -af "{VOICE}" -ar {SR} -ac 1 {T}/voice.wav')
    music(total, f'{T}/music.wav', seed=hash(R['id']) % 97)
    bank = f'{W}/sfx'; L = np.zeros(int((total + 1) * SR))
    for nm, t in sfx:
        x, _ = sf.read(f'{bank}/{nm}.wav'); x = x[:, 0]; s0 = int(max(0, t) * SR); e = min(len(L), s0 + len(x)); L[s0:e] += x[:e - s0]
    sf.write(f'{T}/sfx.wav', np.stack([L, L], 1).astype(np.float32), SR)
    sh(f'ffmpeg -v error -y -i {T}/voice.wav -i {T}/music.wav -i {T}/sfx.wav -filter_complex '
       f'"[0:a]aformat=channel_layouts=stereo,asplit[v1][v2];[1:a]volume=0.32[m];[m][v2]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[md];'
       f'[2:a]volume=0.55[fx];[v1][md][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9" -ar {SR} -t {total:.3f} {T}/mix.wav')
    os.makedirs(f'{W}/out', exist_ok=True); name = f"{R['id']}_{R['slug']}.mp4"
    sh(f'ffmpeg -v error -y -i {T}/base.mov -framerate 30 -i {T}/fg/%05d.png -i {T}/mix.wav -filter_complex "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]" '
       f'-map [v] -map 2:a {VENC} -c:a aac -b:a 192k -ar {SR} -movflags +faststart -t {total:.3f} {W}/out/{name}')
    sp = R.get('speed', P.get('speed', 1.2))
    if sp != 1:
        os.replace(f'{W}/out/{name}', f'{T}/slow.mp4')
        sh(f'ffmpeg -v error -y -i {T}/slow.mp4 -filter_complex "[0:v]setpts=PTS/{sp},fps=30[v];[0:a]atempo={sp}[a]" -map [v] -map [a] {VENC} -c:a aac -b:a 192k -ar {SR} -movflags +faststart {W}/out/{name}')
        total = total / sp
    sh(f'ffmpeg -v error -y -ss 0.4 -i {W}/out/{name} -frames:v 1 {W}/out/{R["id"]}_cover.jpg')
    print('built', name, f'{total:.1f} s', len(R['segs']), 'segments', flush=True)
    return {'id': R['id'], 'file': name, 'title': R['title'], 'duration_s': total}

if __name__ == '__main__':
    P = json.load(open(sys.argv[1])); W = sys.argv[2]; only = sys.argv[3:]
    os.makedirs(W, exist_ok=True)
    if not os.path.exists(f'{W}/sfx/pop.wav'): sfx_bank(f'{W}/sfx')
    if not os.path.isdir(f'{W}/bg') or len(os.listdir(f'{W}/bg')) < 240:
        json.dump({'cfg': {'layer': 'bg'}, 'out': f'{W}/bg', 'frames': 240, 'fps': FPS, 'transparent': False}, open(f'{W}/bg.json', 'w'))
        ps = [subprocess.Popen(f'{NODE} {HERE}/render.js {W}/bg.json {w} 4', shell=True) for w in range(4)]
        for p in ps: p.wait()
    man = []
    for R in P['reels']:
        if only and R['id'] not in only: continue
        if os.path.exists(f"{W}/out/{R['id']}_cover.jpg"): print('skip (done)', R['id'], flush=True); continue
        man.append(build(P, R, W))
    json.dump(man, open(f'{W}/out/manifest_{"_".join(only) or "all"}.json', 'w'), indent=1)
