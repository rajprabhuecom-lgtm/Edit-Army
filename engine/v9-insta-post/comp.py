"""comp.py TL.json SOURCE.mp4 B3D_DIR OVERLAY_DIR OUT_DIR WORKER WORKERS [frame,frame]
Instagram post composite (1080x1350) from a 16:9 source: crop round the speaker, zoom punches about the face, full-width 3D B-roll clips,
overlay PNGs from render.js. The picture ends under the caption panel (solid from y 1013), which also hides captions burned into the source."""
import sys, json, subprocess, os, numpy as np, cv2
tl, srcp, b3d, ovd, out, wk, wn = sys.argv[1:8]; wk, wn = int(wk), int(wn); tl = json.load(open(tl)); N = round(tl['total'] * 30); cv2.setNumThreads(1)
S0, PH = 1.27, 1020                                               # source scale, picture height that stays visible above the panel
cap = cv2.VideoCapture(srcp); pos = [-1, None]; LAST = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) - 1
def source(i):
    if i != pos[0]:
        if not 0 < i - pos[0] < 60: cap.set(cv2.CAP_PROP_POS_FRAMES, i); pos[0] = i - 1
        while pos[0] < i: ok, im = cap.read(); pos[0] += 1; pos[1] = im if ok else pos[1]
    return pos[1]
shots = [(round(a * 30), c) for a, c in tl['shots']]; ease = lambda p: 1 - (1 - min(1, max(0, p))) ** 3
def srcframe(f):
    t = f / 30 + 1e-6; s = next(s for s in tl['segs'] if t < s['t1'] + 1e-3); return min(LAST, round((s['src'] + (t - s['t0']) * tl['speed']) * 30))
zt = [0] + tl['zooms']; LV = [1.0, 1.085]
def face(f):
    t = f / 30; i = srcframe(f); cx = [c for a, c in shots if a <= i][-1]; k = max(j for j, z in enumerate(zt) if t >= z - 1e-6)
    lv = LV[k % 2]; pv = LV[(k - 1) % 2] if k else 1.; z = pv + (lv - pv) * ease((t - zt[k]) / .15) + .012 * min(1, (t - zt[k]) / 3)
    s = S0 * z; ty = min(0, 300 * S0 - 300 * s)                    # grows about the face (source y 300), never opens a gap at the top
    im = cv2.warpAffine(source(i), np.float32([[s, 0, 540 - cx * s], [0, s, ty]]), (1080, PH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.7), -.35, 0)
def broll(it, f):
    q = min(it['frames'] - 1, f - round(it['t0'] * 30)); im = cv2.imread(f"{b3d}/{it['clip']}/{q:04d}.png"); h, w = im.shape[:2]
    z = 1080 / w * (1.0 + .07 * (1 - ease(q / 6))); im = cv2.warpAffine(im, np.float32([[z, 0, 540 - w / 2 * z], [0, z, 510 - h * .47 * z]]), (1080, PH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    g = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); im = cv2.addWeighted(im, 1.4, g, -.28, -14)    # richer colour and contrast
    return cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.6), -.35, 0)
def frame(f):
    t = f / 30 + 1e-4; it = next((i for i in tl['items'] if i['t0'] <= t < i['t1']), None); pic = broll(it, f) if it else face(f)
    for i in tl['items']:                                         # short white flash into and out of every B-roll clip
        for e in (i['t0'], i['t1']):
            d = f - round(e * 30)
            if 0 <= d < 4: pic = cv2.addWeighted(pic, 1, np.full_like(pic, 255), 0, [66, 38, 18, 7][d])
    im = np.zeros((1350, 1080, 3), np.uint8); im[:PH] = pic; o = cv2.imread(f'{ovd}/{f:04d}.png', -1); a = cv2.merge([o[..., 3]] * 3)
    return cv2.add(cv2.multiply(o[..., :3], a, scale=1 / 255), cv2.multiply(im, 255 - a, scale=1 / 255))
if len(sys.argv) > 8:
    for f in map(int, sys.argv[8].split(',')): cv2.imwrite(f'{out}/s{f:04d}.jpg', frame(f), [1, 92])
else:
    a, b = N * wk // wn, N * (wk + 1) // wn
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1350', '-r', '30', '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', f'{out}/p{wk}.mp4'], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(cv2.cvtColor(frame(f), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); p.wait()
