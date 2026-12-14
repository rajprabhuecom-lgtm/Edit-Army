"""Prepare a client-supplied BGM track: take it from --ss seconds, loop a beat-aligned section with equal-power
crossfades until --len seconds, fade in/out, EQ a pocket for the voice (cut 1-4 kHz, so sung lyrics sit under
speech) and set it to --lufs integrated loudness.
python3 bgm_prep.py <src(audio or video)> <out.wav> --ss 60 --loop 30.37 --len 55 [--lufs -29]"""
import sys, subprocess, json, re, numpy as np, soundfile as sf
src, out = sys.argv[1], sys.argv[2]
arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
SS, LOOP, LEN, LUFS, XF, SR = arg('--ss', 60.0), arg('--loop', 30.0), arg('--len', 60.0), arg('--lufs', -29.0), 1.2, 48000
tmp = out + '.raw.wav'
subprocess.run(f'ffmpeg -v error -y -ss {SS} -i "{src}" -vn -ac 2 -ar {SR} -t {LOOP + XF} "{tmp}"', shell=True, check=True)
a, _ = sf.read(tmp, dtype='float32')
n, x = int(LOOP * SR), int(XF * SR)
fi, fo = np.sqrt(np.linspace(0, 1, x))[:, None], np.sqrt(np.linspace(1, 0, x))[:, None]
y = a[:n + x].copy()
while len(y) < LEN * SR + x:                     # append another pass, crossfading its head over the tail
    y[-x:] = y[-x:] * fo + a[:x] * fi
    y = np.concatenate([y, a[x:n + x]])
y = y[:int(LEN * SR)]
f_in, f_out = int(0.4 * SR), int(1.8 * SR)
y[:f_in] *= np.linspace(0, 1, f_in)[:, None]; y[-f_out:] *= np.linspace(1, 0, f_out)[:, None]
sf.write(tmp, y, SR)
eq = 'highpass=f=50,equalizer=f=2400:t=q:w=1.2:g=-3.5'                # light voice pocket; music stays full
r = subprocess.run(f'ffmpeg -i "{tmp}" -af "{eq},ebur128" -f null -', shell=True, capture_output=True, text=True).stderr
g = LUFS - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
subprocess.run(f'ffmpeg -v error -y -i "{tmp}" -af "{eq},volume={g:.2f}dB" -ar {SR} "{out}"', shell=True, check=True)
print(out, f'{LEN:.1f}s gain {g:+.1f} dB')
