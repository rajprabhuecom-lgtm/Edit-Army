"""v7 wedding-ads builder: python3 build.py <ads.py dir> [ad ids...] [--prev]
For each ad: pick shots (snapped inside detected shot boundaries), face-aware 9:16 crop from 16:9 film, slow push/pull,
light grade -> base.mp4 (45 s, 1080x1920, 30 fps); write timeline.json; render overlay PNGs (render.js); synth BGM + SFX;
composite + export. Work dir: /home/user/g/<ad>/"""
import json, os, subprocess, sys, importlib.util, numpy as np, cv2, soundfile as sf
G = '/home/user/g'; E = os.path.dirname(os.path.abspath(__file__)); FPS = 30; TOTAL = 45.0
sys.path.insert(0, '/home/user/Edit-Army/engine/v6-vertical-aurora'); import synth
SRC = {'dinesh': 'dinesh.mp4', 'nivash': 'nivash.mp4', 'naveen': 'naveen.mov', 'praveen': 'praveen.mp4', 'vicky': 'vicky.mov'}
BOX = {'dinesh': (840, 120)}  # active picture (h, y) for letterboxed films
DUR = {}; CUTS = {}
for k, f in SRC.items():
    DUR[k] = float(subprocess.run(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {G}/src/{f}', shell=True, capture_output=True, text=True).stdout)
    CUTS[k] = [0.0] + [float(x) for x in open(f'{G}/cuts/{k}.txt').read().split()] + [DUR[k]]
det = cv2.FaceDetectorYN.create('/home/user/w/models/yunet.onnx', '', (960, 540), 0.6)
def run(c): return subprocess.run(c, shell=True, check=True, capture_output=True, text=True)
def shot(film, t):
    c = CUTS[film]
    for a, b in zip(c, c[1:]):
        if a <= t < b: return a, b
    return c[-2], c[-1]
def face_x(film, t):
    raw = subprocess.run(f'ffmpeg -v error -ss {t:.2f} -i {G}/src/{SRC[film]} -frames:v 1 -vf scale=960:540 -f rawvideo -pix_fmt bgr24 -', shell=True, capture_output=True).stdout
    if len(raw) < 960 * 540 * 3: return 960
    _, f = det.detect(np.frombuffer(raw, np.uint8).reshape(540, 960, 3))
    if f is None or not len(f): return 960
    return float(np.mean([(r[0] + r[2] / 2) * 2 for r in f]))
def make_base(ad, d):
    os.makedirs(f'{d}/clips', exist_ok=True); t = 0.0; lst = []; cuts = []; i = 0; picks = list(ad['clips'])
    while t < TOTAL - 0.01:
        film, at, want = picks[i % len(picks)]; i += 1
        want = min(want, TOTAL - t); a, b = shot(film, at); dur = min(want, b - a - 0.2)
        if dur < min(want, 1.15): continue
        st = min(max(at - 0.4, a + 0.1), b - 0.1 - dur)
        xs = [face_x(film, st + dur * p) for p in (0.25, 0.75)]; bh, by = BOX.get(film, (1080, 0)); cw = int(bh * 9 / 16) // 2 * 2; x = int(min(max(np.mean(xs) - cw / 2, 0), 1920 - cw)) // 2 * 2
        z = ("scale=w='2*trunc(540*(1.03+0.08*t/%f))':h=-2:eval=frame" % dur) if len(lst) % 2 == 0 else ("scale=w='2*trunc(540*(1.11-0.08*t/%f))':h=-2:eval=frame" % dur)
        out = f'{d}/clips/{len(lst):02d}.mp4'
        run(f"ffmpeg -v error -y -ss {st:.3f} -t {dur:.3f} -i {G}/src/{SRC[film]} -an -vf \"crop={cw}:{bh}:{x}:{by},fps={FPS},{z}:flags=lanczos,crop=1080:1920,eq=contrast=1.04:saturation=1.1,unsharp=5:5:0.6:5:5:0\" -frames:v {round(dur*FPS)} -c:v libx264 -preset fast -crf 13 -pix_fmt yuv420p {out}")
        lst.append(out); cuts.append(t); t += round(dur * FPS) / FPS
    open(f'{d}/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in lst))
    run(f'ffmpeg -v error -y -f concat -safe 0 -i {d}/list.txt -c copy {d}/base.mp4'); return cuts
def audio(ad, d, cuts):
    bpm = ad.get('bpm', 100); sw = ad.get('lift', 31.2)
    bg = synth.build_bgm([(0, sw, ad.get('mood', 'warm')), (sw, TOTAL, 'uplift')], TOTAL, {'warm': bpm, 'uplift': bpm, 'dark': bpm, 'pulse': bpm, 'tech': bpm})
    bg = bg / (np.abs(bg).max() + 1e-9) * 0.8; n = len(bg); fo = int(1.2 * synth.SR); bg[-fo:] *= np.linspace(1, 0, fo)
    fx = np.zeros(n + synth.SR * 3); lvl = {'hit': .5, 'boom': .4, 'swoosh': .3, 'whoosh': .3, 'pop': .3, 'ding': .3, 'riser': .4, 'toggle': .3, 'cash': .45, 'tick': .25, 'type': .3, 'shutter': .25}
    sfx = list(ad.get('sfx', [])) + [(c, 'shutter') for c in cuts[1:] if c < 38.3]
    for t, nm in sfx: synth.add(fx, synth.sfx(nm) * lvl[nm], max(0, t - (1.55 if nm == 'riser' else 0)))
    sf.write(f'{d}/pre.wav', (bg + fx[:n] * 0.9).astype(np.float32), synth.SR)
    run(f'ffmpeg -v error -y -i {d}/pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.9" -ar 48000 -ac 2 {d}/mix.wav')
def build(ad, prev=False):
    d = f"{G}/{ad['id']}"; os.makedirs(f'{d}/ov', exist_ok=True)
    cuts = make_base(ad, d) if not (prev and os.path.exists(f'{d}/base.mp4')) else json.load(open(f'{d}/cuts.json'))
    json.dump(cuts, open(f'{d}/cuts.json', 'w'))
    items = [{'k': 'base', 'a': 0, 'b': 38.6}] + ad['items'] + [{'k': 'flash', 'a': c, 'b': c + 0.2, 'o': .35} for c in cuts[1:] if c < 38.3]
    items.append({'k': 'wipe', 'a': 38.4 - .18, 'b': 38.4 + .22}); items.append({'k': 'endcard', 'a': 38.4, 'b': 45.1, 'logo': f'file://{G}/logo_gold.png', **ad.get('end', {})})
    json.dump({'fps': FPS, 'total': TOTAL, 'items': items}, open(f'{d}/timeline.json', 'w'), ensure_ascii=False)
    run(f'cp {E}/engine.html /home/user/w/gfx/wedding.html')
    if prev:
        fr = json.dumps([round(t * FPS) for t in ad.get('prev', [1.5, 5, 10, 14, 19, 23, 27, 33, 36, 41, 44])]); open(f'{d}/prev.json', 'w').write(fr)
        run(f'cd /home/user/w/gfx && node {E}/render.js {d} 0 1 {d}/prev.json')
        ims = []
        for f in json.loads(fr):
            run(f'ffmpeg -v error -y -ss {f/FPS:.3f} -i {d}/base.mp4 -i {d}/ov/{f:05d}.png -filter_complex overlay -frames:v 1 {d}/p_{f:05d}.jpg'); ims.append(cv2.resize(cv2.imread(f'{d}/p_{f:05d}.jpg'), (324, 576)))
        cv2.imwrite(f"{G}/prev_{ad['id']}.jpg", np.hstack(ims)); return
    audio(ad, d, cuts)
    subprocess.run(f'cd /home/user/w/gfx && (for w in 0 1 2; do node {E}/render.js {d} $w 3 & done; wait)', shell=True, check=True)
    out = f"{G}/out/gopi_{ad['id']}.mp4"; os.makedirs(f'{G}/out', exist_ok=True)
    run(f'ffmpeg -v error -y -i {d}/base.mp4 -framerate {FPS} -i {d}/ov/%05d.png -i {d}/mix.wav -filter_complex "[0:v][1:v]overlay=shortest=1[v]" -map "[v]" -map 2:a -t {TOTAL} -r {FPS} -c:v libx264 -preset slow -crf 16 -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -c:a aac -b:a 256k {out}')
    print('done', out, flush=True)
if __name__ == '__main__':
    spec = importlib.util.spec_from_file_location('ads', sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    ids = [a for a in sys.argv[2:] if not a.startswith('--')]; prev = '--prev' in sys.argv
    for ad in m.ADS:
        if not ids or ad['id'] in ids: build(ad, prev)
