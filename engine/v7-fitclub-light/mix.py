import json, subprocess, numpy as np, soundfile as sf, re, sys, os
WD = os.environ['WD']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from synth import build_bgm, sfx, SR, add
D = WD + '/audio/'
cues = json.load(open(D + 'cues.json')); total = cues['total']
run = lambda c: subprocess.run(c, shell=True, check=True, capture_output=True, text=True)
# 1. voice: jump cuts with 6 ms crossfades
run(f'ffmpeg -v error -y -i {WD}/src.mkv -vn -ac 1 -ar {SR} {D}src48.wav')
a, _ = sf.read(D + 'src48.wav', dtype='float32')
xf = int(0.006 * SR); out = np.zeros(int((total + 1) * SR), np.float32); pos = 0
for s, e in cues['keep']:
    seg = a[int(s * SR):int(e * SR)].copy()
    seg[:xf] *= np.linspace(0, 1, xf); seg[-xf:] *= np.linspace(1, 0, xf)
    out[pos:pos + len(seg)] += seg; pos += len(seg)
sf.write(D + 'voice_cut.wav', out[:int(total * SR)], SR)
# 2. voice chain + two-pass loudnorm
# VOICE=studio (default): light denoise, mud/box cut, presence lift, harmonic exciter + air shelf for crisp consonants,
# 3.5:1 compression and de-essing. VOICE=basic: the earlier chain.
chain = ('afftdn=nf=-40:nr=6,highpass=f=85,equalizer=f=220:t=q:w=1.0:g=-2.5,equalizer=f=480:t=q:w=1.2:g=-1.5,'
         'equalizer=f=3200:t=q:w=1.4:g=3,aexciter=amount=2.5:drive=7:freq=3500:blend=0,highshelf=f=7500:g=5,'
         'acompressor=threshold=-20dB:ratio=3.5:attack=5:release=80:makeup=3dB,deesser=i=0.5:m=0.5:f=0.5')
if os.environ.get('VOICE') == 'basic':
    chain = 'highpass=f=80,acompressor=threshold=0.1:ratio=3:attack=10:release=120:makeup=2,deesser=i=0.4,equalizer=f=4000:t=q:w=1.2:g=2.5'
r = subprocess.run(f'ffmpeg -y -i {D}voice_cut.wav -af "{chain},loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null -', shell=True, capture_output=True, text=True).stderr
m = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
run(f'ffmpeg -v error -y -i {D}voice_cut.wav -af "{chain},{ln}" -ar {SR} {D}voice.wav')
# 3. SFX bus
fx = np.zeros(int((total + 2) * SR))
lvl = {'hit': 0.55, 'cash': 0.5, 'thud': 0.6, 'riser': 0.45, 'whoosh': 0.35, 'swipe': 0.25, 'pop': 0.35, 'ding': 0.3, 'tick': 0.3, 'click': 0.3}
for t, n in cues['sfx']: add(fx, sfx('tick' if n == 'click' else n) * lvl[n], max(0, t - (1.55 if n == 'riser' else 0)))
sf.write(D + 'sfx.wav', fx[:int(total * SR)].astype(np.float32), SR)
# 4. BGM: author tempo = target / SPEED (whole mix is sped up afterwards)
SPD = float(os.environ.get('SPEED', '1.3'))
bpm = {k: v / SPD for k, v in {'pulse': 104, 'tech': 118, 'warm': 92, 'dark': 80, 'uplift': 124}.items()}
bg = build_bgm([tuple(c) for c in cues['music']], total, bpm)
if os.environ.get('BGM_FILE'): bg = np.zeros_like(bg) + 1e-6      # client BGM is added after the speed-up (speed.sh)
bg = bg / (np.max(np.abs(bg)) + 1e-9) * 0.7
sf.write(D + 'bgm_raw.wav', bg.astype(np.float32), SR)
# loudness of BGM alone -> set to about -33 LUFS (19 dB under the voice) before ducking
r = subprocess.run(f'ffmpeg -i {D}bgm_raw.wav -af ebur128 -f null -', shell=True, capture_output=True, text=True).stderr
bi = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]) if not os.environ.get('BGM_FILE') else 0
g = -33 - bi if not os.environ.get('BGM_FILE') else -90
# 5. mix: EQ'd BGM sidechain-ducked by voice, + SFX, limiter
fc = (f'[1:a]highpass=f=60,equalizer=f=2800:t=q:w=1.5:g=-4,volume={g:.2f}dB[m];'
      f'[0:a]asplit=2[v][vk];[m][vk]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[md];'
      f'[2:a]volume=-3dB[fx];[v][md][fx]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.84:level=false[o]')
run(f'ffmpeg -v error -y -i {D}voice.wav -i {D}bgm_raw.wav -i {D}sfx.wav -filter_complex "{fc}" -map "[o]" -ar {SR} -ac 2 {D}mix.wav')
r = subprocess.run(f'ffmpeg -i {D}mix.wav -af ebur128=peak=true -f null -', shell=True, capture_output=True, text=True).stderr
print('BGM gain', round(g, 1), r[r.rfind('Summary'):])
