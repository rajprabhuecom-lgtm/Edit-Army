import json, subprocess, numpy as np, cv2, sys, os
W = os.environ.get('W','/tmp/v4/w/'); tl = json.load(open(os.environ.get('TL', W + 'tl4.json'))); FPS = 30
N = int(round(tl['total'] * FPS)); OUT = sys.argv[1]
def read(src, ss, dur):
    b = subprocess.run(f'ffmpeg -v error -ss {ss:.3f} -i {src} -t {dur:.3f} -vf fps={FPS} -f rawvideo -pix_fmt rgb24 -',
                       shell=True, capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, 1024, 576, 3)
yy, xx = np.mgrid[0:1920, 0:1080]
vig = np.clip(1.0 - 0.38 * (((xx - 540) / 760) ** 2 + ((yy - 820) / 1150) ** 2), 0.62, 1.0)
vig = (vig * 256).astype(np.uint16)[..., None]
def face(img, z):
    s = 1080 / 576 * z
    M = np.float32([[s, 0, 540 * (1 - z)], [0, s, 760 * (1 - z)]])
    f = cv2.warpAffine(img, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    f = cv2.convertScaleAbs(f, alpha=1.06, beta=-6)
    return ((f.astype(np.uint16) * vig) >> 8).astype(np.uint8)
def overlay(fr, f):
    im = cv2.imread(f'{os.environ.get("OV", W+"ov")}/{f:04d}.png', cv2.IMREAD_UNCHANGED)
    if im.shape[2] == 3: return im[:, :, ::-1].copy(), True
    a = im[:, :, 3]
    if a.min() == 255: return im[:, :, 2::-1].copy(), True
    ys, xs = np.nonzero(a)
    if len(ys) == 0: return fr, False
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    al = a[y0:y1, x0:x1, None].astype(np.float32) / 255
    fr[y0:y1, x0:x1] = (im[y0:y1, x0:x1, 2::-1] * al + fr[y0:y1, x0:x1] * (1 - al)).astype(np.uint8)
    return fr, False
scenes = [it for it in tl['items'] if not it.get('ovl')]
BR = tl.get('broll', [])
def cover(src, t0, dur):
    b = subprocess.run(f'ffmpeg -v error -ss {t0:.3f} -i {src} -t {dur:.3f} -vf "fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -f rawvideo -pix_fmt rgb24 -',
                       shell=True, capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, 1920, 1080, 3)
for b in BR: b['fr'] = cover(b['src'], b.get('ss', 0), b['t1'] - b['t0'] + .2)
def broll(t):
    for b in BR:
        if b['t0'] <= t < b['t1']:
            fr = b['fr'][min(int((t - b['t0']) * FPS), len(b['fr']) - 1)]
            z = 1.0 + .06 * (t - b['t0']) / (b['t1'] - b['t0'])
            M = np.float32([[z, 0, 540 * (1 - z)], [0, z, 960 * (1 - z)]])
            return cv2.warpAffine(fr, M, (1080, 1920))
    return None
inb = lambda t: any(it['t0'] <= t < it['t1'] for it in scenes + BR)
flash = {}
for b in BR:
    f1 = int(round(b['t1'] * FPS))
    for k, v in enumerate((.45, .15)): flash[f1 + k] = max(flash.get(f1 + k, 0), v)
for it in scenes:
    f1 = int(round(it['t1'] * FPS))
    if it['type'] != 'offercard':
        for k, v in enumerate((.45, .15)): flash[f1 + k] = max(flash.get(f1 + k, 0), v)
enc = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r {FPS} -i - -i {os.environ.get("MIX", W+"mix.wav")} '
    f'-filter_complex "[0:v]setpts=PTS/1.15,fps=30,format=yuv420p[v];[1:a]atempo=1.15[a]" -map "[v]" -map "[a]" '
    f'-c:v libx264 -preset medium -crf 20 -c:a aac -b:a 256k -movflags +faststart {OUT}', shell=True, stdin=subprocess.PIPE)
blank = np.zeros((1920, 1080, 3), np.uint8); last = None; fi = 0
segs = tl['segs']
for si, g in enumerate(segs):
    dur = g['e'] - g['s']; f0 = int(round(g['o'] * FPS))
    f1 = int(round(segs[si + 1]['o'] * FPS)) if si + 1 < len(segs) else int(round(tl['speech'] * FPS))
    need = any(not inb(f / FPS) for f in range(f0, f1))
    src = read(f'/tmp/raw/{g["clip"]:02d}.mp4', g['s'], dur + 0.15) if need else None
    start = f0  # first visible face frame of this seg (after any B-roll) gets the punch
    for f in range(f0, f1):
        t = f / FPS
        if inb(t):
            br = broll(t); fr = br if br is not None else blank.copy(); start = f + 1
        else:
            i = min(f - f0, len(src) - 1); k = f - start
            z = g['z'] + 0.035 * (f - f0) / max(1, f1 - f0) + (0.06 * (1 - k / 7) ** 2 if k < 7 else 0)
            fr = face(src[i], z)
        fr, _ = overlay(fr, f)
        if f in flash: fr = cv2.addWeighted(fr, 1 - flash[f], np.full_like(fr, 255), flash[f], 0)
        enc.stdin.write(fr.tobytes()); fi += 1
for f in range(fi, N):
    fr, _ = overlay(blank.copy(), f)
    if f in flash: fr = cv2.addWeighted(fr, 1 - flash[f], np.full_like(fr, 255), flash[f], 0)
    enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait(); print('done', N)
