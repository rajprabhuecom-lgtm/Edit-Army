"""Build the base picture track for a voiceover ad: real centre clips / photos laid on the VO timeline.
SEQ entries: (vo_t0, vo_t1, kind, file, in_point, motion)  motion = (z0, z1, cx, cy, pan_x)
Clips are 478x850 phone video -> upscaled to 1080x1920 (x2.26) with a light unsharp mask.
Output: base.mp4 (1080x1920, 30 fps, VO-length, no audio)."""
import json, subprocess, sys, numpy as np, cv2
W, H, FPS = 1080, 1920, 30
D = '/home/user/b/'
SEQ = json.load(open(D + 'seq.json'))
def upscale(f):
    h, w = f.shape[:2]; s = max(W / w, H / h)
    f = cv2.resize(f, (int(w * s + .5), int(h * s + .5)), interpolation=cv2.INTER_CUBIC)
    y0 = (f.shape[0] - H) // 2; x0 = (f.shape[1] - W) // 2; f = f[y0:y0 + H, x0:x0 + W]
    bl = cv2.GaussianBlur(f, (0, 0), 2.0); return cv2.addWeighted(f, 1.3, bl, -0.3, 0)
def img_card(path):
    """photo -> 9:16 frame: blurred fill behind, photo fitted on top"""
    im = cv2.imread(path); h, w = im.shape[:2]
    bg = cv2.resize(im, (W, H)); bg = cv2.GaussianBlur(bg, (0, 0), 40); bg = (bg * .45).astype(np.uint8)
    s = min(W / w, H / h); fg = cv2.resize(im, (int(w * s), int(h * s)), interpolation=cv2.INTER_CUBIC)
    y0 = (H - fg.shape[0]) // 2; x0 = (W - fg.shape[1]) // 2; bg[y0:y0 + fg.shape[0], x0:x0 + fg.shape[1]] = fg
    return bg
def move(f, p, m):
    z0, z1, cx, cy, px = m; z = z0 + (z1 - z0) * p; dx = px * (p - .5)
    M = np.float32([[z, 0, cx - z * cx + dx], [0, z, cy - z * cy]])
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def clip_frames(path, t_in, n):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(t_in), '-i', path, '-vf', 'fps=30', '-frames:v', str(n),
                          '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    w, h = 478, 850; last = None
    for _ in range(n):
        b = p.stdout.read(w * h * 3)
        if len(b) == w * h * 3: last = np.frombuffer(b, np.uint8).reshape(h, w, 3)
        yield last
    p.kill()
total = SEQ[-1][1]; N = int(round(total * FPS))
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', D + 'base.mp4'], stdin=subprocess.PIPE)
done = 0
for t0, t1, kind, fn, tin, m in SEQ:
    a, b = int(round(t0 * FPS)), int(round(t1 * FPS)); n = b - a
    if kind == 'img':
        card = img_card(D + 'src/' + fn); src = (card for _ in range(n))
    elif kind == 'ph':
        def ph(n, label):
            f = np.full((H, W, 3), (40, 28, 20), np.uint8); cv2.rectangle(f, (40, 40), (W - 40, H - 40), (0, 214, 255), 8)
            for k, line in enumerate(['GOOGLE FLOW SHOT', fn, label]):
                cv2.putText(f, line, (80, 860 + k * 110), cv2.FONT_HERSHEY_DUPLEX, 1.6 if k else 2.0, (0, 214, 255) if k < 2 else (255, 255, 255), 3)
            return f
        card = ph(fn, str(tin)); src = (card for _ in range(n))
    elif kind == 'ai':
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(tin), '-i', D + 'flow/' + fn, '-vf',
                              f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30', '-frames:v', str(n),
                              '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
        def aiframes():
            last = None
            for _ in range(n):
                b = p.stdout.read(W * H * 3)
                if len(b) == W * H * 3: last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
                yield last
        src = aiframes()
    elif kind == 'blur':
        src = ((cv2.GaussianBlur(upscale(f), (0, 0), 28) * .42).astype(np.uint8) for f in clip_frames(D + 'src/' + fn, tin, n))
    else:
        src = (upscale(f) for f in clip_frames(D + 'src/' + fn, tin, n))
    for k, f in enumerate(src):
        enc.stdin.write(move(f, k / max(1, n - 1), m).tobytes())
    done += n
enc.stdin.close(); enc.wait(); print('base frames', done, 'of', N)
