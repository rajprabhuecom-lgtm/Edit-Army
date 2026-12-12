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

_IC = {}
def interior_comp(fg, al, bg):
    """Composite for a warm interior plate: lift the subject's midtones, add a soft key light on the head,
    keep the plate 10% darker than the subject, and wrap a little blurred plate light round the edges.
    Static parts (grid, darkened + blurred plate, lift LUT) are computed once."""
    import cv2
    H, W = al.shape[:2]
    if not _IC:
        _IC['yy'], _IC['xx'] = np.mgrid[0:H, 0:W].astype(np.float32)
        _IC['b'] = bg * 0.90
        _IC['bb'] = cv2.GaussianBlur(_IC['b'], (0, 0), 18)
        _IC['lut'] = (255 * (np.arange(256) / 255) ** 0.88).astype(np.float32)
    rows = np.where(al[::8, ::8, 0].max(1) > 0.5)[0]; top = rows.min() * 8 if len(rows) else 400
    yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
    key = 1 + 0.16 * np.exp(-((xx - W / 2) / 330) ** 2) * np.exp(-((yy - (top + 260)) / 380) ** 2)
    fgl = _IC['lut'][np.clip(fg, 0, 255).astype(np.uint8)] * key[..., None]
    small = cv2.resize(al[..., 0], (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    ab = cv2.resize(cv2.GaussianBlur(small, (0, 0), 2.5), (W, H))[..., None]
    wrap = np.clip((1 - ab) * al, 0, 1) * 0.4
    out = fgl * al + _IC['b'] * (1 - al)
    return out * (1 - wrap) + _IC['bb'] * wrap

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--bg', required=True); p.add_argument('--w', type=int, default=1080)
    p.add_argument('--h', type=int, default=1920); p.add_argument('--lo', type=float, default=14)
    p.add_argument('--hi', type=float, default=42)
    p.add_argument('--alpha-out', help='write RGBA instead of compositing', action='store_true')
    p.add_argument('--ranges', help='JSON [[f0,f1],...] of frame indices to key; other frames are written black (fast)')
    p.add_argument('--look', choices=['plain', 'interior'], default='plain',
                   help='interior: subject midtone lift + soft key light on the head, background -10%%, light wrap')
    a = p.parse_args()
    W, H = a.w, a.h
    bg = np.asarray(Image.open(a.bg).convert('RGB').resize((W, H))).astype(np.float32)
    n = W * H * 3
    inp, out = sys.stdin.buffer, sys.stdout.buffer
    import json
    R = json.load(open(a.ranges)) if a.ranges else None
    black = bytes(n); idx = -1
    while True:
        buf = inp.read(n)
        if len(buf) < n: break
        idx += 1
        if R is not None and not any(f0 <= idx <= f1 for f0, f1 in R):
            out.write(black); continue
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        fg, al = key_frame(fr, a.lo, a.hi)
        if a.look == 'interior' and not a.alpha_out:
            out.write(interior_comp(fg, al, bg).clip(0, 255).astype(np.uint8).tobytes()); continue
        if a.alpha_out:
            out.write(np.concatenate([fg, al * 255], -1).clip(0, 255).astype(np.uint8).tobytes())
        else:
            out.write((fg * al + bg * (1 - al)).clip(0, 255).astype(np.uint8).tobytes())

if __name__ == '__main__':
    main()
