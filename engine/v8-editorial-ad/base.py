"""Build the 1080x1920 picture track from seq.json (output time). One ffmpeg render per segment, then concat."""
import json, subprocess, os, numpy as np, cv2
M = '/home/user/m/'; W, H, FPS = 1080, 1920, 30
seq = json.load(open(M + 'seq.json')); os.makedirs(M + 'seg', exist_ok=True)
# cream paper texture (generated)
if not os.path.exists(M + 'paper.png'):
    y, x = np.mgrid[0:H, 0:W]; r = np.hypot((x - W * .5) / W, (y - H * .4) / H)
    base = np.dstack([233 - 18 * r, 244 - 16 * r, 255 - 12 * r])          # BGR cream, darker to edges
    rng = np.random.default_rng(3); n = cv2.GaussianBlur(rng.normal(0, 1, (H, W)), (0, 0), 0.8) * 4
    cv2.imwrite(M + 'paper.png', np.clip(base + n[..., None], 0, 255).astype(np.uint8))
GRADE = 'eq=contrast=1.06:saturation=1.12:gamma=0.98,colorbalance=rs=.05:gs=.01:bs=-.05:rm=.03:bm=-.03,vignette=PI/5,noise=alls=5:allf=t'
run = lambda c: subprocess.run(c, shell=True, check=True)
parts = []
for i, s in enumerate(seq):
    d = s['t1'] - s['t0']; n = int(round(s['t1'] * FPS)) - int(round(s['t0'] * FPS)); out = f"{M}seg/{i:02d}.mp4"
    if s['kind'] == 'v':
        z0, z1 = s['z0'], s['z1']
        zoom = f"zoompan=z='{z0}+({z1}-{z0})*on/{max(n-1,1)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}"
        vf = f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},{zoom},{GRADE}"
        src = f"-ss {s['tin']} -i {M}flow/{s['file']}"
    elif s['kind'] == 'paper':
        vf = f"fps={FPS},noise=alls=3:allf=t"; src = f"-loop 1 -i {M}paper.png"
    elif s['kind'] == 'blur':
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=38,eq=brightness=-0.08:saturation=0.8,colorbalance=rs=.06:bs=-.04,fps={FPS}"
        src = f"-loop 1 -i {M}src/{s['file']}"
    run(f"ffmpeg -v error -y {src} -vf \"{vf},format=yuv420p\" -frames:v {n} -an -c:v libx264 -crf 14 -preset fast {out}")
    parts.append(out)
open(M + 'seg/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
run(f"ffmpeg -v error -y -f concat -safe 0 -i {M}seg/list.txt -c copy {M}base.mp4")
print(subprocess.run(f"ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 {M}base.mp4", shell=True, capture_output=True, text=True).stdout)
