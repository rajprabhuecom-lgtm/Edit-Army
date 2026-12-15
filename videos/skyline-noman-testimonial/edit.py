"""Noman Khan testimonial cut-down (from the client's 45 s Skyline Spaces ad).
Testimonial = 0.00-9.25 s (shot changes to the coach at frame 278 = 9.267 s; 'Bahrain.' ends 9.08 s).
Edit: upscale 540x960 -> 1080x1920, gentle warm grade + clarity, studio voice chain + -14 LUFS,
name card and a fresher -> Bahrain journey chip at the top (captions are already burned in lower down).
Every on-screen fact is something he says in the clip. python3 edit.py <src.mp4> <out.mp4>"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]
T_END = 9.25
D = os.path.dirname(os.path.abspath(OUT)) + '/_work'; os.makedirs(D, exist_ok=True)
F = lambda w, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', s)
GREEN, DARK = (57, 255, 20), (10, 14, 12)

def card(lines, path, pad=34, radius=34, accent=True):
    """lines: [(text, font, colour)] stacked; rounded dark glass card with a green accent bar."""
    ws = [ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), t, font=f) for t, f, _ in lines]
    W = max(b[2] - b[0] for b in ws) + pad * 2 + (22 if accent else 0)
    hs = [b[3] - b[1] for b in ws]; H = sum(hs) + pad * 2 + 14 * (len(lines) - 1)
    im = Image.new('RGBA', (W + 40, H + 40), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([20, 26, W + 20, H + 26], radius, fill=(0, 0, 0, 120))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, W + 20, H + 20], radius, fill=DARK + (215,), outline=(255, 255, 255, 40), width=2)
    x0 = 20 + pad
    if accent: d.rounded_rectangle([20 + pad - 4, 20 + pad, 20 + pad + 6, 20 + H - pad], 3, fill=GREEN + (255,)); x0 += 22
    y = 20 + pad
    for (t, f, c), b, h in zip(lines, ws, hs):
        d.text((x0 - b[0], y - b[1]), t, font=f, fill=c); y += h + 14
    im.save(path); return im.size

name = card([('STUDENT STORY', F('Bold', 30), GREEN + (255,)), ('NOMAN KHAN', F('ExtraBold', 76), (255, 255, 255, 255)),
             ('Interior Designer', F('SemiBold', 40), (215, 222, 218, 255))], D + '/name.png')
c1 = card([('STARTED AS A FRESHER', F('Bold', 34), (215, 222, 218, 255)), ('SKYLINE SPACES', F('ExtraBold', 58), GREEN + (255,))], D + '/c1.png')
c2 = card([('NOW WORKING IN', F('Bold', 34), (215, 222, 218, 255)), ('BAHRAIN', F('ExtraBold', 72), GREEN + (255,))], D + '/c2.png')

# overlays: (png, size, t_in, t_out, y)
OV = [(D + '/name.png', name, 0.25, 4.45, 150), (D + '/c1.png', c1, 4.60, 7.70, 150), (D + '/c2.png', c2, 7.85, T_END, 150)]
inputs = ''.join(f' -loop 1 -t {T_END} -i {p}' for p, *_ in OV)
fc = ('[0:v]trim=0:{T},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,'
      'unsharp=5:5:0.6:5:5:0.0,'
      "curves=r='0/0.02 0.5/0.53 1/0.99':g='0/0.01 0.5/0.50 1/0.97':b='0/0.02 0.5/0.47 1/0.93',"
      'eq=contrast=1.06:saturation=1.08,vignette=angle=0.45[b0]').format(T=T_END)
prev = 'b0'
for i, (p, (w, h), t0, t1, y) in enumerate(OV, 1):
    fc += (f';[{i}:v]format=rgba,fade=t=in:st={t0}:d=0.25:alpha=1,fade=t=out:st={t1 - 0.25}:d=0.25:alpha=1[o{i}]'
           f";[{prev}][o{i}]overlay=x='(W-w)/2':y='{y}+max(0,(1-(t-{t0})/0.3))*40':enable='between(t,{t0},{t1})'[b{i}]")
    prev = f'b{i}'
voice = ('afftdn=nf=-38:nr=10:tn=1,highpass=f=80,equalizer=f=230:t=q:w=1.0:g=-2,equalizer=f=2800:t=q:w=1.6:g=1.5,'
         'highshelf=f=8000:g=1.5,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:makeup=2dB,deesser=i=0.5:m=0.6:f=0.5')
fc += f';[0:a]atrim=0:{T_END},asetpts=PTS-STARTPTS,{voice},afade=t=out:st={T_END - 0.08}:d=0.08,loudnorm=I=-14:TP=-1.5:LRA=11[a]'
cmd = (f'ffmpeg -v error -y -i "{SRC}"{inputs} -filter_complex "{fc}" -map "[{prev}]" -map "[a]" -r 30 -t {T_END} '
       f'-c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -movflags +faststart "{OUT}"')
subprocess.run(cmd, shell=True, check=True); print(OUT)
