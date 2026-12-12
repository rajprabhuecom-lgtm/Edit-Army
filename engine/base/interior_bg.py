"""Warm interior backdrop for keyed talking-head footage (1080x1920).

Look: a warm living-room studio set - peach/beige textured plaster wall, deep arched niches (we see the inner
side wall of each recess in perspective), small recessed downlights in the crown of each arch casting a pool of
light down the niche, ceramic decor on the niche shelves, gentle depth of field, background a touch darker than
the subject, vignette and fine grain.

Usage: python3 interior_bg.py out.png [--seed N] [--blur SIGMA]
"""
import sys, numpy as np, cv2

W, H = 1080, 1920
arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
rng = np.random.default_rng(arg('--seed', 7))
BLUR = arg("--blur", 5.5)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
C = lambda *rgb: np.array(rgb, np.float32) / 255

def blur(a, r): return cv2.GaussianBlur(a.astype(np.float32), (0, 0), r)
def noise(scale, octaves=4):
    out = np.zeros((H, W), np.float32); amp = 1.0
    for o in range(octaves):
        s = max(2, int(scale / 2 ** o))
        g = rng.standard_normal((H // s + 2, W // s + 2)).astype(np.float32)
        out += amp * cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC); amp *= 0.5
    return out / (np.abs(out).max() + 1e-6)
def arch(cx, top, w, h, soft=1.2):
    r = w / 2
    m = ((xx - cx) ** 2 + (yy - (top + r)) ** 2 <= r * r) | ((np.abs(xx - cx) <= r) & (yy >= top + r) & (yy <= top + h))
    return blur(m.astype(np.float32), soft)
def mix(img, m, col): return img * (1 - m[..., None]) + col * m[..., None]

# ---- wall: peach plaster, warm key from the upper right, falling off to the floor
wall = C(226, 192, 160)
light = 0.80 + 0.30 * np.exp(-(((xx - 800) / 650) ** 2 + ((yy - 500) / 850) ** 2))
light *= 0.70 + 0.30 * np.clip(1 - yy / H, 0, 1) ** 0.7
tex = 1 + 0.03 * noise(160) + 0.035 * noise(6, 2)          # plaster texture, fine speckle
img = wall[None, None] * (light * tex)[..., None]

def niche(img, cx, top, w, h, side, lamp=1.0, depth=46):
    """side=+1: niche right of camera (we see its LEFT inner wall); -1: left of camera."""
    outer = arch(cx, top, w, h)
    back = arch(cx + side * depth, top + depth * 0.55, w - depth * 1.1, h - depth * 0.55)
    reveal = np.clip(outer - back, 0, 1)
    # reveal (inner side wall): warm orange, darker deeper in, lit near the crown
    g = np.clip((yy - top) / h, 0, 1)
    rcol = C(214, 156, 108)[None, None] * (0.95 - 0.35 * g)[..., None]
    img = mix(img, reveal, rcol)
    # back panel: cream, pool of light from the downlight, darker towards the shelf
    pool = np.exp(-(((xx - cx - side * depth) / (w * 0.42)) ** 2 + ((yy - (top + w * 0.45)) / (h * 0.45)) ** 2))
    bcol = C(242, 210, 172)[None, None] * (0.72 + 0.42 * lamp * pool)[..., None]
    bcol *= (0.80 + 0.20 * blur(back, 26))[..., None]                 # contact shadow in the corners
    img = mix(img, back, bcol)
    # lit edge of the arch on the light side, soft shadow line on the other
    rim = np.clip(outer - blur(outer, 4), 0, 1)
    img += (rim * 0.25)[..., None] * C(255, 230, 200)
    # recessed downlight in the crown + its glow
    sx, sy = cx + side * depth * 0.6, top + depth * 0.9
    spot = np.exp(-(((xx - sx) / 20) ** 2 + ((yy - sy) / 9) ** 2))
    glow = np.exp(-(((xx - sx) / 80) ** 2 + ((yy - sy - 40) / 90) ** 2))
    img += (spot * 1.8 * lamp + glow * 0.22 * lamp)[..., None] * C(255, 226, 170)
    return img

img = niche(img, 900, 120, 380, 1000, +1, 1.0)        # big niche right of the head (cropped by the frame edge)
img = niche(img, 150, 640, 320, 900, -1, 0.85)        # left niche beside the shoulder
# recessed vertical panel top-left (as in a niche wall)
panel = blur(((np.abs(xx - 150) < 90) & (yy > 0) & (yy < 420)).astype(np.float32), 1.2)
img = mix(img, panel, C(212, 170, 128)[None, None] * (0.95 - 0.2 * (yy / 420))[..., None].clip(0.6, 1))

def shelf(img, cx, y, w):
    m = blur(((np.abs(yy - y) < 9) & (np.abs(xx - cx) < w / 2)).astype(np.float32), 1)
    img = mix(img, m, C(120, 78, 48))
    sh = blur(((yy > y + 9) & (yy < y + 40) & (np.abs(xx - cx) < w / 2)).astype(np.float32), 8) * 0.25
    return img * (1 - sh[..., None])
def vase(img, cx, bottom, w, h, col, neck=0.18):
    body = ((xx - cx) / (w / 2)) ** 2 + ((yy - (bottom - h * 0.38)) / (h * 0.40)) ** 2 <= 1
    nk = (np.abs(xx - cx) < w * neck) & (yy > bottom - h) & (yy < bottom - h * 0.6)
    m = blur((body | nk).astype(np.float32), 1.5)
    shade = 0.62 + 0.45 * np.clip(1 - (xx - (cx - w / 2)) / w, 0, 1)       # lit from the left/top
    return mix(img, m, C(*col)[None, None] * shade[..., None])

img = shelf(img, 920, 1120, 300); img = shelf(img, 120, 1540, 250)
img = vase(img, 960, 1112, 120, 210, (238, 232, 220))       # cream ceramic vase
img = vase(img, 850, 1112, 140, 70, (110, 70, 44), 0.45)    # dark wood bowl
img = vase(img, 120, 1532, 96, 250, (196, 150, 110))        # terracotta vase
img = vase(img, 200, 1532, 70, 120, (232, 226, 214))

# lower frame: dark wood console so the room grounds behind the body
floor = np.clip((yy - 1500) / 260, 0, 1)
img = mix(img, 0.7 * floor, C(64, 42, 28)[None, None] * (1 - 0.3 * floor)[..., None])

# ---- lens: shallow depth of field, darker behind the body (subject separation), vignette, grain
img = blur(np.clip(img, 0, 1.6), BLUR)
img *= (1 - 0.14 * np.exp(-(((xx - 540) / 360) ** 2 + ((yy - 1200) / 650) ** 2)))[..., None]
v = ((xx - W / 2) / (W * 0.72)) ** 2 + ((yy - H * 0.42) / (H * 0.68)) ** 2
img *= (1 - 0.32 * np.clip(v, 0, 1.4))[..., None]
img = img ** 1.05                                              # a little more density, as in a graded plate
img += rng.normal(0, 1.4 / 255, img.shape).astype(np.float32)
out = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'bg_interior.png'
cv2.imwrite(out, (np.clip(img, 0, 1)[..., ::-1] * 255).astype(np.uint8))
print(out)
