"""comp.py TL.json FG.mkv BG.png BROLL.mp4 OVERLAY_DIR OUT_DIR WORKER WORKERS [frame,frame]
Speaker (bgra, new background) + split / full layout + B-roll + overlay PNGs. A clip is either a cut of BROLL.mp4 (clips)
or a folder of broll3d.py frames at $B3D/<clip>/%04d.png (every 2nd frame is enough, the rest is flow-interpolated). Text never meets the face:
the head is tracked from the matte and parked under the badge (full) or under the panel (split)."""
import sys, json, subprocess, numpy as np, cv2, os
tl, fgp, bgp, brp, ovd, out, wk, wn = sys.argv[1:9]; wk, wn = int(wk), int(wn)
tl = json.load(open(tl)); N = round(tl['total'] * 30); W, H = 464, 832; S0 = 1080 / W
cv2.setNumThreads(1)
def dec(path, fmt, w, h, c, vf=''):
    raw = f'{path}.{fmt}.raw'                                     # decoded once, shared by all workers through the page cache
    if os.path.exists(raw): return np.memmap(raw, np.uint8, 'r').reshape(-1, h, w, c)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '2', '-i', path, '-vf', 'fps=30' + vf, '-f', 'rawvideo', '-pix_fmt', fmt, '-'], capture_output=True).stdout
    open(f'{raw}.{os.getpid()}', 'wb').write(r); os.replace(f'{raw}.{os.getpid()}', raw)
    return np.frombuffer(r, np.uint8).reshape(-1, h, w, c)
FG = dec(fgp, 'bgra', W, H, 4); BR = dec(brp, 'bgr24', 1024, 576, 3); BG = cv2.imread(bgp)
clips = dict(land_a=(0.25, 0, 1.0)); B3D = os.environ.get('B3D', 'b3d')
# speaker grade: lift, warm up, a little saturation (uint8 LUTs)
x = np.arange(256) / 255.; lift = lambda g, m: np.clip((x ** g) * 255 * m, 0, 255).astype(np.uint8)
LUT = np.dstack([lift(.88, .95), lift(.85, 1.0), lift(.81, 1.05)])
src = []; seg = []
for f in range(N):
    t = f / 30 + 1e-6; k = next((i for i, s in enumerate(tl['segs']) if t < s['t1']), None)
    if k is None: src.append(None); seg.append(-1); continue
    s = tl['segs'][k]; src.append(min(len(FG) - 1, round((s['src'] + (t - s['t0']) * tl['speed']) * 30))); seg.append(k)
def headtop(i):
    r = np.where((FG[i, :, :, 3] > 128).sum(1) > 25)[0]; return float(r[0]) if len(r) else 190.
ht = {i: headtop(i) for i in sorted({s for s in src if s is not None})}
def smooth(f):
    v = [(ht[src[g]], np.exp(-((g - f) / 7) ** 2 / 2)) for g in range(f - 18, f + 19) if 0 <= g < N and seg[g] == seg[f]]
    return sum(a * b for a, b in v) / sum(b for _, b in v)
ease = lambda p: 1 - (1 - min(1, max(0, p))) ** 3
zt = [0] + tl['zooms']
def face(f, split):
    t = f / 30; i = src[f]; k = max(j for j, z in enumerate(zt) if t >= z)
    lv = [1.0, 1.075][k % 2]; pv = [1.0, 1.075][(k - 1) % 2] if k else 1.0
    z = pv + (lv - pv) * ease((t - zt[k]) / .16) + .010 * min(1, (t - zt[k]) / 3)
    s = S0 * z; top = 935 if split else 425; h = smooth(f); ty = top - h * s
    if not split: ty = max(ty, 1920 - H * s) if 1920 - H * s > ty else ty
    cx = 540 * (1 - z); M = np.float32([[s, 0, cx], [0, s, ty]])
    fg = cv2.warpAffine(cv2.LUT(FG[i, :, :, :3], LUT), M, (1080, 1920), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    fg = cv2.addWeighted(fg, 1.55, cv2.GaussianBlur(fg, (0, 0), 2.4), -.55, 0)
    a = cv2.warpAffine(FG[i, :, :, 3], M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    zb = 1 + (z - 1) * .5 + .02; dy = (300 if split else 0)
    b = cv2.warpAffine(BG, np.float32([[zb, 0, 540 - 600 * zb], [0, zb, 960 - 1010 * zb + dy]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE)
    return blend(b, fg, a)
def blend(b, fg, a):
    a = cv2.merge([a, a, a]); return cv2.add(cv2.multiply(fg, a, scale=1 / 255), cv2.multiply(b, 255 - a, scale=1 / 255))
blut = np.dstack([lift(.86, 1.0), lift(.84, 1.03), lift(.82, 1.06)])
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def clip3d(it, t):
    d = f"{B3D}/{it['clip']}"; ks = sorted(int(n[:4]) for n in os.listdir(d)); q = min(ks[-1], round((t - it['t0']) * 30)); rd = lambda k: cv2.imread(f'{d}/{k:04d}.png')
    a = max(k for k in ks if k <= q); im = rd(a)
    if a != q:
        b = min(k for k in ks if k > q); u = (q - a) / (b - a); nx = rd(b); g = [cv2.cvtColor(v, cv2.COLOR_BGR2GRAY) for v in (im, nx)]; h, w = g[0].shape
        X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); wp = lambda s, fl, k: cv2.remap(s, X - fl[..., 0] * k, Y - fl[..., 1] * k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        im = cv2.addWeighted(wp(im, dis.calc(g[0], g[1], None), u), 1 - u, wp(nx, dis.calc(g[1], g[0], None), 1 - u), u, 0)
    im = cv2.addWeighted(im, 1.14, im, 0, -20); return cv2.addWeighted(im, 1.22, cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR), -.22, 0)
def broll(it, t, full):
    if it['clip'] not in clips:
        im = clip3d(it, t); w, h = (1080, 1920) if full else (1080, 856); ih, iw = im.shape[:2]; z = max(w / iw, h / ih) * (1.005 + .08 * (1 - ease((t - it['t0']) / .2)))
        r = cv2.warpAffine(im, np.float32([[z, 0, w / 2 - iw / 2 * z], [0, z, h / 2 - ih / 2 * z]]), (w, h), flags=cv2.INTER_CUBIC)
        return cv2.addWeighted(r, 1.35, cv2.GaussianBlur(r, (0, 0), 1.6), -.35, 0)
    st, port, sp = clips[it['clip']]; im = BR[min(len(BR) - 1, int((st + (t - it['t0']) * sp) * 30))]
    if port: im = cv2.rotate(im, cv2.ROTATE_90_CLOCKWISE)
    w, h = (1080, 1920) if full else (1080, 856); ih, iw = im.shape[:2]
    z = max(w / iw, h / ih) * (1.03 + .06 * (t - it['t0']) / (it['t1'] - it['t0']) + .10 * (1 - ease((t - it['t0']) / .2)))
    r = cv2.warpAffine(cv2.LUT(im, blut), np.float32([[z, 0, w / 2 - iw / 2 * z], [0, z, h / 2 - ih / 2 * z]]), (w, h), flags=cv2.INTER_LANCZOS4)
    return cv2.addWeighted(r, 1.4, cv2.GaussianBlur(r, (0, 0), 2.2), -.4, 0)
def frame(f):
    t = f / 30 + 1e-4; it = next((i for i in tl['items'] if not i.get('ovl') and i['t0'] <= t < i['t1']), None)
    ty = it and it['type']; full = ty == 'endcard' or (it and it.get('full'))
    if ty == 'endcard' or src[f] is None: im = np.zeros((1920, 1080, 3), np.uint8)
    elif full: im = broll(it, t, 1)
    else:
        im = face(f, bool(it))
        if ty == 'footage': im[:856] = broll(it, t, 0)
    o = cv2.imread(f'{ovd}/{f:04d}.png', -1)
    if o.shape[2] == 3: im = o
    else: im = blend(im, o[..., :3], o[..., 3])
    for i in tl['items']:                                         # soft white flash on every scene change
        d = f - round(i['t0'] * 30)
        if not i.get('ovl') and 0 <= d < 4: im = cv2.addWeighted(im, 1, np.full_like(im, 255), 0, [70, 42, 22, 9][d])
    return im
only = sys.argv[9:] and [int(v) for v in sys.argv[9].split(',')]
if only:
    for f in only: cv2.imwrite(f'{out}/s{f:04d}.jpg', frame(f))
else:
    a, b = N * wk // wn, N * (wk + 1) // wn
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', f'{out}/p{wk}.mp4'], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait()
