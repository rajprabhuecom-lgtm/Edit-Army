"""Green-screen keyer for EDITING ARMY.

Alpha comes from green dominance: d = G - max(R, B). Green screen has d >> 0,
skin, hair, pink/red clothes have d <= ~10. Then spill suppression clamps G
towards max(R,B) on the soft edge, and the subject is composited over a
background plate.

Use as a filter on raw RGB frames (rgb24) piped from ffmpeg:
  ffmpeg -i in -vf transpose=2,scale=1080:1920 -f rawvideo -pix_fmt rgb24 - |
  python3 greenkey.py --bg bg.png --w 1080 --h 1920 |
  ffmpeg -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 25 -i - ...
"""
import argparse, sys
import numpy as np
from PIL import Image, ImageFilter

def key_frame(rgb, lo=14.0, hi=42.0, spill=0.9, choke=0):
    f = rgb.astype(np.float32)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    mx = np.maximum(r, b)
    d = g - mx
    a = 1.0 - np.clip((d - lo) / (hi - lo), 0, 1)          # 1 = subject
    # soften / choke the matte a touch to kill chatter on hair edges
    am = Image.fromarray((a * 255).astype(np.uint8))
    if choke:
        am = am.filter(ImageFilter.MinFilter(choke))
    am = am.filter(ImageFilter.GaussianBlur(1.2))
    a = np.asarray(am).astype(np.float32) / 255.0
    # despill: wherever green exceeds max(R,B), pull it down
    g2 = np.where(g > mx, mx + (g - mx) * (1 - spill), g)
    out = np.stack([r, g2, b], -1)
    return out, a[..., None]

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--bg', required=True); p.add_argument('--w', type=int, default=1080)
    p.add_argument('--h', type=int, default=1920); p.add_argument('--lo', type=float, default=14)
    p.add_argument('--hi', type=float, default=42)
    p.add_argument('--alpha-out', help='write RGBA instead of compositing', action='store_true')
    a = p.parse_args()
    W, H = a.w, a.h
    bg = np.asarray(Image.open(a.bg).convert('RGB').resize((W, H))).astype(np.float32)
    n = W * H * 3
    inp, out = sys.stdin.buffer, sys.stdout.buffer
    while True:
        buf = inp.read(n)
        if len(buf) < n: break
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        fg, al = key_frame(fr, a.lo, a.hi)
        if a.alpha_out:
            out.write(np.concatenate([fg, al * 255], -1).clip(0, 255).astype(np.uint8).tobytes())
        else:
            out.write((fg * al + bg * (1 - al)).clip(0, 255).astype(np.uint8).tobytes())

if __name__ == '__main__':
    main()
