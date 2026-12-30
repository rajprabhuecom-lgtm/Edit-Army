"""Session overview video ("00 · What was done") for a finished v7 session.

python3 overview.py <session dir> <out.mp4> [--title "Session 6 · Q&A (21 Dec 2026)"]

Reads <session dir>/plan.json, manifest.json, report.json and final/LNN_thumb.jpg.
Output: intro sting -> cover -> lesson list (5 per slide, with thumbnails) -> how each lesson is built
-> what was cut -> what was blurred -> close. Slides cross-fade; a soft pad plus a whoosh on each slide."""
import json, os, sys, subprocess, html, math
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__)); BRAND = os.path.join(HERE, '..', '..', 'brand', 'tamil-ai-powerhouse')
NODE = 'NODE_PATH=/opt/node22/lib/node_modules node'; SR = 48000; FADE = 0.6
def sh(c): return subprocess.run(c, shell=True, check=True, capture_output=True, text=True)
def e(s): return html.escape(str(s))
def mmss(s): s = int(round(s)); return f'{s // 60}:{s % 60:02d}'

D, OUT = sys.argv[1], sys.argv[2]
P = json.load(open(f'{D}/plan.json')); M = json.load(open(f'{D}/manifest.json')); R = json.load(open(f'{D}/report.json'))
title = sys.argv[sys.argv.index('--title') + 1] if '--title' in sys.argv else P['date_label']
lessons = sorted(M.values(), key=lambda x: x['n']); total = sum(x['duration_s'] for x in lessons)
src_min = P['src_duration'] / 60
foot = e(P['course'])

T = OUT + '.tmp'; os.makedirs(T, exist_ok=True)
def still(x):  # a frame from the middle of the lesson body (real footage), else the title-card thumbnail
    v, j = f"{D}/final/{x['file']}", f"{T}/st{x['n']:02d}.jpg"
    if os.path.exists(v):
        try: sh(f"ffmpeg -v error -y -ss {6.2 + (x['duration_s'] - 9.7) * 0.4:.1f} -i '{v}' -frames:v 1 -vf scale=448:252 {j}"); return 'file://' + os.path.abspath(j)
        except subprocess.CalledProcessError: pass
    t = f"{D}/final/{x['thumbnail']}"; return 'file://' + os.path.abspath(t) if os.path.exists(t) else ''
slides = [({'mode': 'cover', 'kick': 'WHAT WAS DONE', 'title': e(title),
            'sub': f'A {src_min:.0f}-minute live recording, cut into {len(lessons)} short lessons you can watch one at a time.',
            'chips': [f'{len(lessons)} lessons', f'{mmss(total)} total', 'silences removed', 'private details blurred']}, 7)]
for i in range(0, len(lessons), 5):
    rows = [{'n': f"{x['n']:02d}", 't': e(x['title']), 'd': mmss(x['duration_s']), 'img': still(x)} for x in lessons[i:i + 5]]
    slides.append(({'mode': 'lessons', 'kick': f'THE LESSONS · {i + 1}–{i + len(rows)} OF {len(lessons)}', 'rows': rows}, 8))
slides.append(({'mode': 'bullets', 'kick': 'HOW EVERY LESSON IS BUILT', 'title': 'Same look, every lesson', 'items': [
    'Tamil AI Powerhouse intro with its own sound, then a title card with the lesson number and length',
    'Black margins cropped away (never a face-only zoom); logo and lesson title on a top bar',
    'Pauses longer than 1 second trimmed; voice levelled to −16 LUFS',
    'Callouts pop up for each key point, step, tip and member question',
    '"Lesson complete" card that names the next lesson']
    + (['New: an animated "What you\'ll learn" card at the start and a "Key takeaways" recap at the end',
        'New: animated step-by-step diagrams wherever a process is taught']
       if any(L.get('learn') for L in P['lessons']) else [])}, 9))
cuts = [e(c) for c in R.get('cuts', [])]
for i in range(0, len(cuts), 6):
    slides.append(({'mode': 'bullets', 'kick': 'WHAT WAS CUT', 'title': 'Removed so the lessons stay tight', 'items': cuts[i:i + 6], 'color': '#FFD60A'}, 9))
priv = [e(p) for p in R.get('privacy', [])]
if priv: slides.append(({'mode': 'bullets', 'kick': 'PRIVACY', 'title': 'What was blurred', 'items': priv, 'color': '#22D3EE'}, 10))
slides.append(({'mode': 'close', 'title': 'Start with Lesson 1', 'sub': 'All lessons and the session plan PDF are in this folder.'}, 5))
for c, _ in slides: c['foot'] = '' if c['mode'] == 'lessons' else foot

jobs = [{'cfg': c, 'out': f'{T}/s{i:02d}.png'} for i, (c, _) in enumerate(slides)]
json.dump(jobs, open(f'{T}/jobs.json', 'w'))
js = f"""const {{chromium}}=require('playwright');const fs=require('fs');
(async()=>{{const b=await chromium.launch({{args:['--allow-file-access-from-files']}});const pg=await b.newPage({{viewport:{{width:1920,height:1080}}}});
for(const j of JSON.parse(fs.readFileSync('{T}/jobs.json'))){{await pg.goto('file://{HERE}/overview.html');await pg.evaluate(c=>show(c),j.cfg);
await pg.waitForTimeout(250);await pg.screenshot({{path:j.out}});}}await b.close();}})();"""
open(f'{T}/r.js', 'w').write(js); sh(f'{NODE} {T}/r.js')

# video: each slide a still clip, cross-faded
ins, fc, off, last = '', '', 0.0, None
for i, (_, d) in enumerate(slides):
    ins += f' -loop 1 -framerate 25 -t {d} -i {T}/s{i:02d}.png'
for i, (_, d) in enumerate(slides):
    fc += f'[{i}:v]format=yuv420p,setsar=1[v{i}];'
for i, (_, d) in enumerate(slides):
    if i == 0: last = 'v0'; off = d - FADE; continue
    fc += f'[{last}][v{i}]xfade=transition=fade:duration={FADE}:offset={off:.2f}[x{i}];'; last = f'x{i}'; off += d - FADE
dur = off + FADE
fc += f'[{last}]fade=t=out:st={dur - 0.5:.2f}:d=0.5[vout]'
open(f'{T}/fc.txt', 'w').write(fc)

# audio: soft pad (A minor 9 drone with slow swell) + whoosh on each slide change
t = np.arange(int(dur * SR)) / SR; pad = np.zeros_like(t)
for f, a in ((110, .5), (164.8, .35), (220, .3), (261.6, .22), (329.6, .18), (493.9, .1)):
    pad += a * np.sin(2 * np.pi * f * t + 3 * np.sin(2 * np.pi * .07 * t)) * (0.75 + 0.25 * np.sin(2 * np.pi * .05 * t + f))
pad *= 0.06 * np.minimum(1, t / 2) * np.minimum(1, (dur - t) / 1.5)
rng = np.random.default_rng(3); wl = int(0.7 * SR); wt = np.arange(wl) / SR
whoosh = np.convolve(rng.standard_normal(wl), np.ones(60) / 60, 'same') * np.sin(np.pi * wt / 0.7) ** 2 * 0.25
o = 0.0
for _, d in slides[:-1]:
    o += d - FADE; s = int((o - 0.3) * SR); pad[s:s + wl] += whoosh[:max(0, min(wl, len(pad) - s))]
sf.write(f'{T}/bed.wav', np.stack([pad, pad], 1).astype(np.float32), SR)
sh(f'ffmpeg -v error -y {ins} -i {T}/bed.wav -filter_complex_script {T}/fc.txt -map [vout] -map {len(slides)}:a '
   f'-c:v libx264 -preset medium -crf 20 -tune stillimage -pix_fmt yuv420p -r 25 -g 50 -video_track_timescale 12800 '
   f'-c:a aac -b:a 160k -ar 48000 -ac 2 -t {dur:.2f} {T}/slides.mp4')
open(f'{T}/list.txt', 'w').write(f"file '{os.path.abspath(BRAND)}/intro_sting.mp4'\nfile '{os.path.abspath(T)}/slides.mp4'\n")
sh(f'ffmpeg -v error -y -f concat -safe 0 -i {T}/list.txt -c copy -movflags +faststart {OUT}')
sh(f'ffmpeg -v error -y -i {T}/s00.png -vf scale=1280:720 {os.path.splitext(OUT)[0]}_thumb.jpg')
print('wrote', OUT, f'{dur + 3.2:.1f} s', len(slides), 'slides')
