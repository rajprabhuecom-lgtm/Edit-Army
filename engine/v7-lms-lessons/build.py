"""v7 LMS lesson builder: one long recording -> branded lesson MP4s + LMS manifest.

python3 build.py <plan.json> <workdir> [lesson numbers...] [--gfx-only] [--preview SECONDS]

plan.json (see videos/tamil-ai-powerhouse-sessions/session-2-live-qa-2026-12-05/plan.json):
  src, src16k (mono 16 kHz wav for silence detection), date_label, course,
  layout: [[start, end, x, y, w, h], ...]   source-pixel crop of the real content per span (black margins removed)
  silence: {db, min, pad}                    silences longer than `min` s are cut down to 2*pad
  redact: [[start, end, x, y, w, h], ...]   optional: blur these source-pixel boxes (phone numbers, emails on screen)
  lessons: [{n, title, sub, start, end, cuts:[[a,b]], callouts:[{t, kind, text, small, dur}]}]
           callout t is SOURCE time; kinds QUESTION ANSWER STEP TIP KEY DEMO, FLOW (+steps:[...])
           optional learn:[3 lines] (card after title) and recap:[3-4 lines] (card before outro)
Output: <workdir>/out/LNN_<slug>.mp4, thumbnails, and course.json / course.csv next to plan.json."""
import json, os, re, subprocess, sys, csv, math, shutil

HERE = os.path.dirname(os.path.abspath(__file__)); BRAND = os.path.join(HERE, '..', '..', 'brand', 'tamil-ai-powerhouse')
FPS = 25; FR = 1 / FPS; TOPBAR = 60; CW, CH = 1920, 1080 - TOPBAR
VENC = '-c:v libx264 -preset medium -crf 23 -profile:v high -pix_fmt yuv420p -r 25 -g 50 -video_track_timescale 12800'
AENC = '-c:a aac -b:a 160k -ar 48000 -ac 2'
NODE = 'NODE_PATH=/opt/node22/lib/node_modules node'

def sh(c, **k):
    r = subprocess.run(c, shell=True, capture_output=True, text=True, **k)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(f'failed: {c[:300]}')
    return r
def snap(x): return round(round(x / FR) * FR, 3)
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:48]
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def silences(P, W):
    f = os.path.join(W, 'silences.json')
    if os.path.exists(f): return json.load(open(f))
    s = P['silence']; r = sh(f"ffmpeg -hide_banner -i {P['src16k']} -af silencedetect=n={s['db']}dB:d={s['min']} -f null -")
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r.stderr)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
    out = list(zip(st, en)); json.dump(out, open(f, 'w')); return out

def keep_ranges(P, L, sil):
    """lesson span minus long silences minus manual cuts, snapped to the frame grid"""
    pad = P['silence']['pad']; cuts = [(a + pad, b - pad) for a, b in sil if b - a > P['silence']['min']] + [tuple(c) for c in L.get('cuts', [])]
    cuts.sort(); keep = []; cur = L['start']
    for a, b in cuts:
        if b <= cur or a >= L['end']: continue
        if a > cur: keep.append((cur, a))
        cur = max(cur, b)
    if cur < L['end']: keep.append((cur, L['end']))
    keep = [(snap(a), snap(b)) for a, b in keep]; return [(a, b) for a, b in keep if b - a >= 0.2]

def src2out(t, keep):
    acc = 0
    for a, b in keep:
        if t < a: return acc
        if t < b: return acc + t - a
        acc += b - a
    return acc

def gfx_jobs(P, L, W, total_lessons, body_dur):
    G = os.path.join(W, 'gfx', f"L{L['n']:02d}"); jobs = []
    mins = max(1, round((body_dur + 10) / 60))
    nxt = next((x for x in P['lessons'] if x['n'] == L['n'] + 1), None)
    jobs.append({'cfg': {'mode': 'title', 'n': L['n'], 'of': total_lessons, 'title': esc(L['title']), 'sub': esc(L.get('sub', '')),
                         'chips': [esc(P['date_label']), f'{mins} min']}, 'out': f'{G}/title', 'dur': 3.0, 'fps': FPS, 'transparent': False})
    jobs.append({'cfg': {'mode': 'outro', 'n': L['n'], 'next': esc(nxt['title']) if nxt else None, 'dur': 3.5}, 'out': f'{G}/outro', 'dur': 3.5, 'fps': FPS, 'transparent': False})
    jobs.append({'cfg': {'mode': 'topbar', 'n': L['n'], 'title': esc(L['title']), 'right': esc(P['date_label'])}, 'out': f'{G}/topbar', 'frames': 1, 'fps': FPS,
                 'clip': {'x': 0, 'y': 0, 'width': 1920, 'height': TOPBAR}})
    if L.get('learn'):
        jobs.append({'cfg': {'mode': 'learn', 'n': L['n'], 'items': [esc(x) for x in L['learn']], 'dur': 5.5}, 'out': f'{G}/learn', 'dur': 5.5, 'fps': FPS, 'transparent': False})
    if L.get('recap'):
        jobs.append({'cfg': {'mode': 'recap', 'n': L['n'], 'items': [esc(x) for x in L['recap']], 'dur': 6.5}, 'out': f'{G}/recap', 'dur': 6.5, 'fps': FPS, 'transparent': False})
    for i, c in enumerate(L.get('callouts', [])):
        d = c.get('dur', 5.0)
        if c['kind'] == 'FLOW':
            jobs.append({'cfg': {'mode': 'flow', 'text': esc(c['text']), 'steps': [esc(x) for x in c['steps']], 'dur': d},
                         'out': f'{G}/co{i:02d}', 'dur': d, 'fps': FPS, 'clip': {'x': 0, 'y': 700, 'width': 1920, 'height': 380}})
            continue
        jobs.append({'cfg': {'mode': 'callout', 'kind': c['kind'], 'text': esc(c['text']), 'small': esc(c.get('small', '')), 'dur': d},
                     'out': f'{G}/co{i:02d}', 'dur': d, 'fps': FPS, 'clip': {'x': 0, 'y': 700, 'width': 1920, 'height': 380}})
    return G, jobs

def render_gfx(jobs, W, tag):
    todo = [j for j in jobs if not (os.path.isdir(j['out']) and len(os.listdir(j['out'])) >= (j.get('frames') or round(j['dur'] * j['fps'])))]
    if not todo: return
    jf = os.path.join(W, f'jobs_{tag}.json'); json.dump(todo, open(jf, 'w'))
    ps = [subprocess.Popen(f'{NODE} {HERE}/render.js {jf} {w} 2', shell=True) for w in range(2)]
    for p in ps: p.wait()

def body_filter(P, L, keep, t0, t1):
    """video: per-layout crop+fit -> concat -> select keep ranges -> top bar slot"""
    spans = [s for s in P['layout'] if s[1] > t0 and s[0] < t1]; n = len(spans); parts = []
    # privacy redaction: heavy blur over source-pixel boxes [start, end, x, y, w, h] (phone numbers, emails)
    fc, src = '', '[0:v]'
    for j, (a, b, x, y, w, h) in enumerate(r for r in P.get('redact', []) if r[1] > t0 and r[0] < t1):
        rad = max(2, min(20, w // 2 - 1, h // 2 - 1)); crad = max(1, min(rad, w // 4 - 1, h // 4 - 1))
        fc += (f"{src}split[rb{j}][rc{j}];[rc{j}]crop={w}:{h}:{x}:{y},boxblur=luma_radius={rad}:luma_power=4:chroma_radius={crad}:chroma_power=4[rz{j}];"
               f"[rb{j}][rz{j}]overlay={x}:{y}:enable='between(t,{max(a, t0) - t0:.3f},{min(b, t1) - t0:.3f})'[rd{j}];")
        src = f'[rd{j}]'
    fc += f'{src}split={n}' + ''.join(f'[s{i}]' for i in range(n)) + ';' if n > 1 else f'{src}null[s0];'
    for i, (a, b, x, y, w, h) in enumerate(spans):
        a, b = max(a, t0) - t0, min(b, t1) - t0
        fc += (f'[s{i}]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},'
               f'scale={CW}:{CH}:force_original_aspect_ratio=decrease:flags=lanczos,pad={CW}:{CH}:(ow-iw)/2:(oh-ih)/2:color=0x080A0D,setsar=1[p{i}];')
        parts.append(f'[p{i}]')
    fc += ''.join(parts) + f'concat=n={n}:v=1:a=0[cat];' if n > 1 else '[p0]null[cat];'
    sel = '+'.join(f'gte(t,{a - t0 - 0.001:.3f})*lt(t,{b - t0 - 0.001:.3f})' for a, b in keep)
    fc += f"[cat]select='{sel}',setpts=N/{FPS}/TB,pad=1920:1080:0:{TOPBAR}:color=0x080A0D[v0];"
    asel = '+'.join(f'gte(t,{a - t0:.3f})*lt(t,{b - t0:.3f})' for a, b in keep)
    fc += (f"[0:a]aselect='{asel}',asetpts=N/SR/TB,highpass=f=70,"
           "acompressor=threshold=0.08:ratio=2.5:attack=15:release=200:makeup=1.6,loudnorm=I=-16:TP=-1.5:LRA=11[voice];")
    return fc

def build_lesson(P, L, W, total_lessons, sil, preview=None):
    keep = keep_ranges(P, L, sil); body = sum(b - a for a, b in keep)
    if preview:
        keep2 = []; acc = 0
        for a, b in keep:
            if acc >= preview: break
            b = min(b, snap(a + preview - acc)); keep2.append((a, b)); acc += b - a
        keep, body = keep2, acc
    t0, t1 = keep[0][0], keep[-1][1]
    G, jobs = gfx_jobs(P, L, W, total_lessons, body); render_gfx(jobs, W, f"L{L['n']:02d}")
    O = os.path.join(W, 'out'); os.makedirs(O, exist_ok=True); T = os.path.join(W, 'tmp', f"L{L['n']:02d}"); os.makedirs(T, exist_ok=True)
    snd = os.path.join(W, 'snd')
    if not os.path.exists(f'{snd}/pop.wav'): sh(f'python3 {HERE}/sounds.py {snd}')
    # title + outro clips
    for nm, d, wav in (('title', 3.0, 'title'), ('outro', 3.5, 'outro')) + ((('learn', 5.5, 'title'),) if L.get('learn') else ()) + ((('recap', 6.5, 'outro'),) if L.get('recap') else ()):
        sh(f"ffmpeg -v error -y -framerate {FPS} -i {G}/{nm}/%04d.png -i {snd}/{wav}.wav -af loudnorm=I=-18:TP=-2,apad {VENC} {AENC} -t {d} {T}/{nm}.mp4")
    # body
    cos = [c for c in L.get('callouts', []) if keep[0][0] <= c['t'] < keep[-1][1]]
    ins = f'-ss {t0:.3f} -to {t1:.3f} -i {P["src"]} -loop 1 -framerate {FPS} -i {G}/topbar/0000.png'
    fc = body_filter(P, L, keep, t0, t1)
    fc += f"[v0][1:v]overlay=0:0:shortest=1,drawbox=x=0:y={TOPBAR-4}:w='iw*t/{body:.3f}':h=4:c=0x00C896:t=fill[vb0];"
    last = 'vb0'; ai = 2; amix = ['[voice]']
    for i, c in enumerate(L.get('callouts', [])):
        if c not in cos: continue
        to = src2out(c['t'], keep); idx = L['callouts'].index(c)
        ins += f' -framerate {FPS} -itsoffset {to:.3f} -i {G}/co{idx:02d}/%04d.png'
        fc += f'[{last}][{ai}:v]overlay=0:700:eof_action=pass[vb{i+1}];'; last = f'vb{i+1}'; ai += 1
    for c in cos:
        to = src2out(c['t'], keep); ins += f' -i {snd}/pop.wav'
        fc += f'[{ai}:a]adelay={int(to*1000)}|{int(to*1000)},volume=0.5[pp{ai}];'; amix.append(f'[pp{ai}]'); ai += 1
    fc += f"{''.join(amix)}amix=inputs={len(amix)}:duration=first:normalize=0,alimiter=limit=0.95[aout]" if len(amix) > 1 else '[voice]anull[aout]'
    fcf = f'{T}/fc.txt'; open(fcf, 'w').write(fc)
    sh(f"ffmpeg -v error -y {ins} -filter_complex_script {fcf} -map [{last}] -map [aout] {VENC} {AENC} -t {body:.3f} {T}/body.mp4")
    lst = f'{T}/list.txt'
    open(lst, 'w').write('\n'.join(f"file '{p}'" for p in [os.path.abspath(f'{BRAND}/intro_sting.mp4'), f'{T}/title.mp4'] + ([f'{T}/learn.mp4'] if L.get('learn') else []) + [f'{T}/body.mp4'] + ([f'{T}/recap.mp4'] if L.get('recap') else []) + [f'{T}/outro.mp4']))
    name = f"L{L['n']:02d}_{slug(L['title'])}{'_preview' if preview else ''}.mp4"
    sh(f'ffmpeg -v error -y -f concat -safe 0 -i {lst} -c copy -movflags +faststart {O}/{name}')
    sh(f"ffmpeg -v error -y -i {G}/title/0060.png -vf scale=1280:720 {O}/L{L['n']:02d}_thumb.jpg")
    dur = float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {O}/{name}').stdout)
    return {'n': L['n'], 'title': L['title'], 'description': L.get('desc', L.get('sub', '')), 'file': name, 'thumbnail': f"L{L['n']:02d}_thumb.jpg",
            'duration_s': round(dur, 1), 'source_in': L['start'], 'source_out': L['end'], 'removed_s': round(L['end'] - L['start'] - body, 1),
            'callouts': [c['text'] for c in cos]}

if __name__ == '__main__':
    av = sys.argv[1:]; pv = None
    if '--preview' in av: i = av.index('--preview'); pv = float(av[i + 1]); del av[i:i + 2]
    args = [a for a in av if not a.startswith('--')]; P = json.load(open(args[0])); W = os.path.abspath(args[1])
    only = [int(x) for x in args[2:]]; sil = silences(P, W); N = len(P['lessons'])
    if '--gfx-only' in sys.argv:
        for L in P['lessons']:
            if not only or L['n'] in only: render_gfx(gfx_jobs(P, L, W, N, sum(b - a for a, b in keep_ranges(P, L, sil)))[1], W, f"L{L['n']:02d}")
        raise SystemExit
    mf = os.path.join(W, 'manifest.json'); man = json.load(open(mf)) if os.path.exists(mf) else {}
    for L in P['lessons']:
        if only and L['n'] not in only: continue
        r = build_lesson(P, L, W, N, sil, pv); print('built', r['file'], r['duration_s'], 's, removed', r['removed_s'], 's')
        if not pv: man[str(L['n'])] = r; json.dump(man, open(mf, 'w'), indent=1)
