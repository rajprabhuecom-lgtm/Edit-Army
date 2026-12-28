"""comp.py TL.json SOURCE60.mp4 CONSULT60.mp4 B3D_DIR OVERLAY_DIR OUT_DIR WORKER WORKERS [frame,frame]
Vertical composite, 1080x1920 at 30 fps: talking head with zoom punches about the face, full-screen cutaways, overlay PNGs from render.js.
Both videos are first made constant 60 fps (ffmpeg -r 60), so frame number = seconds x 60. tl.consult lists the consultation shots as [start second, frames]."""
import sys, json, subprocess, numpy as np, cv2
tl, srcp, conp, b3d, ovd, out, wk, wn = sys.argv[1:9]; wk, wn = int(wk), int(wn); tl = json.load(open(tl)); N = round(tl['total'] * 30); cv2.setNumThreads(1)
class Vid:
    def __init__(s, p): s.c = cv2.VideoCapture(p); s.i = -1; s.im = None; s.n = int(s.c.get(cv2.CAP_PROP_FRAME_COUNT))
    def at(s, i):
        i = min(i, s.n - 1)
        if i != s.i:
            if not 0 < i - s.i < 120: s.c.set(cv2.CAP_PROP_POS_FRAMES, i); s.i = i - 1
            while s.i < i: ok, im = s.c.read(); s.i += 1; s.im = im if ok else s.im
        return s.im
src, con = Vid(srcp), Vid(conp); ease = lambda p: 1 - (1 - min(1, max(0, p))) ** 3
zt = [0] + tl['zooms']; LV = [1.0, 1.09]; FY = 770                 # zoom pivot: her face, output px
def sharp(im, k): return cv2.addWeighted(im, 1 + k, cv2.GaussianBlur(im, (0, 0), 2.2), -k, 0)
def fill(im, z, cx=.5, cy=.5, k=.35):                             # cover 1080x1920, zoomed by z about (cx, cy)
    h, w = im.shape[:2]; s = max(1080 / w, 1920 / h) * z; tx = min(0, max(1080 - w * s, 540 - cx * w * s)); ty = min(0, max(1920 - h * s, 960 - cy * h * s))
    return sharp(cv2.warpAffine(im, np.float32([[s, 0, tx], [0, s, ty]]), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), k)
def face(f):
    t = f / 30 + 1e-6; g = next(s for s in tl['segs'] if t < s['t1'] + 1e-3); im = src.at(round((g['src'] + (t - g['t0']) * tl['speed']) * 60))
    k = max(j for j, z in enumerate(zt) if t >= z - 1e-3); a = LV[k % 2]; b = LV[(k - 1) % 2] if k else 1.12
    z = b + (a - b) * ease((t - zt[k]) / (.16 if k else .5)) + .012 * min(1, (t - zt[k]) / 3); s = 1080 / im.shape[1] * z
    im = cv2.warpAffine(im, np.float32([[s, 0, 540 - im.shape[1] / 2 * s], [0, s, min(0, FY - FY * z)]]), (1080, 1920), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    return sharp(im, .55)
def scene(it, f):
    q = f - round(it['t0'] * 30); z = 1.05 - .05 * ease(q / 7)
    if it['clip'] == 'photos': return np.zeros((1920, 1080, 3), np.uint8)
    if it['clip'] == 'consult':
        for a, n, z0, cy in tl['consult']:
            if q < n: return fill(con.at(round((a + q / 30 * 1.1) * 60)), z0 + .04 * q / n, .5, cy)
            q -= n
    im = cv2.imread(f"{b3d}/{it['clip']}/{q:04d}.png"); g = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    return fill(cv2.addWeighted(im, 1.42, g, -.24, -8), z)
def frame(f):
    t = f / 30 + 1e-4; it = next((i for i in tl['items'] if i['t0'] <= t < i['t1']), None)
    im = scene(it, f) if it else face(f) if t < tl['talk'] else np.zeros((1920, 1080, 3), np.uint8)
    for e in [x for i in tl['items'] for x in (i['t0'], i['t1'])] + tl['flash'] + [tl['talk']]:
        d = f - round(e * 30)
        if 0 <= d < 4: im = cv2.addWeighted(im, 1, np.full_like(im, 255), 0, [78, 44, 20, 8][d])
    o = cv2.imread(f'{ovd}/{f:04d}.png', -1); 
    if o.shape[2] == 3: return o                                  # a fully covered frame is saved without alpha
    a = cv2.merge([o[..., 3]] * 3)
    return cv2.add(cv2.multiply(o[..., :3], a, scale=1 / 255), cv2.multiply(im, 255 - a, scale=1 / 255))
if len(sys.argv) > 9:
    for f in map(int, sys.argv[9].split(',')): cv2.imwrite(f'{out}/s{f:04d}.jpg', frame(f), [1, 92])
else:
    a, b = N * wk // wn, N * (wk + 1) // wn
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', f'{out}/p{wk}.mp4'], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(cv2.cvtColor(frame(f), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); p.wait()
