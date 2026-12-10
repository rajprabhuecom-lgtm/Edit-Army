"""Light studio backdrop for keyed green-screen shots (1080x1920). python3 studio_bg.py out.png [seed]"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
W, H = 1080, 1920
out = sys.argv[1]; rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
top, bot = np.array([244, 240, 234.]), np.array([214, 207, 198.])
t = (y / H)[..., None] ** 1.2
img = top * (1 - t) + bot * t
# softbox key glow behind the head
g = np.exp(-(((x - 560) / 520) ** 2 + ((y - 760) / 640) ** 2))[..., None]
img = img * (1 - 0.55 * g) + np.array([253, 251, 247.]) * 0.55 * g
# warm rim from the right, cool fill from the left
img += (np.clip((x - 700) / 380, 0, 1) ** 2)[..., None] * np.array([6, 2, -6.]) * 1.5
img += (np.clip((380 - x) / 380, 0, 1) ** 2)[..., None] * np.array([-5, -1, 4.])
# window light falling across the wall (soft diagonal bands)
L = Image.new('L', (W, H), 0); d = ImageDraw.Draw(L)
for k in range(4):
    x0 = -250 + k * 150
    d.polygon([(x0, 0), (x0 + 95, 0), (x0 + 95 + 620, H), (x0 + 620, H)], fill=255)
L = np.asarray(L.filter(ImageFilter.GaussianBlur(38))).astype(np.float32)[..., None] / 255
L *= np.clip(1 - y / 1500, 0, 1)[..., None]
img = img * (1 - 0.10 * L) + np.array([255, 252, 244.]) * 0.10 * L
def blob_layer(draw_fn, blur, color, alpha):
    m = Image.new('L', (W, H), 0); draw_fn(ImageDraw.Draw(m))
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(blur))).astype(np.float32)[..., None] / 255 * alpha
    return m, np.array(color, np.float32)
# out-of-focus plant (right edge): pot + leaves
def plant(d):
    d.polygon([(915, 1420), (1075, 1420), (1055, 1920), (935, 1920)], fill=255)
    for k in range(26):
        a = rng.uniform(-2.6, -0.5); r = rng.uniform(220, 520); cx, cy = 985, 1380
        ex, ey = cx + np.cos(a) * r, cy + np.sin(a) * r
        d.line([(cx, cy), (ex, ey)], fill=255, width=10)
        d.ellipse([ex - 70, ey - 34, ex + 70, ey + 34], fill=255)
m, c = blob_layer(plant, 16, [128, 152, 116], 0.30); img = img * (1 - m) + c * m
# light stand + softbox edge (left), very soft
def stand(d):
    d.rectangle([92, 700, 104, 1920], fill=255); d.polygon([(30, 330), (230, 380), (230, 720), (30, 760)], fill=255)
m, c = blob_layer(stand, 22, [160, 155, 148], 0.16); img = img * (1 - m) + c * m
m, c = blob_layer(lambda d: d.polygon([(40, 345), (215, 390), (215, 705), (40, 745)], fill=255), 30, [255, 255, 252], 0.55); img = img * (1 - m) + c * m
# bokeh
def bok(d):
    for _ in range(14):
        bx, by, r = rng.uniform(0, W), rng.uniform(80, 900), rng.uniform(14, 40)
        if 300 < bx < 800: continue
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=255)
m, c = blob_layer(bok, 6, [255, 248, 232], 0.35); img = img * (1 - m) + c * m
# vignette + grain
v = np.clip(np.sqrt(((x - 540) / 760) ** 2 + ((y - 900) / 1150) ** 2), 0, 1.4)[..., None] ** 2.4
img *= 1 - 0.16 * v
img += rng.normal(0, 1.4, img.shape)
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(out)
