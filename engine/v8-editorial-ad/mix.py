import json, subprocess, re, sys, numpy as np, soundfile as sf
sys.path.insert(0, '/home/user/m/audio'); sys.path.insert(0, '/home/user/b/audio')
from groove import groove
from synth import sfx, SR, add
M = '/home/user/m/'; D = M + 'audio/'
cues = json.load(open(M + 'cues.json')); total = cues['total']
run = lambda c: subprocess.run(c, shell=True, check=True, capture_output=True, text=True)
a, _ = sf.read(M + 'vo48.wav', dtype='float32')
xf = int(.008*SR); out = np.zeros(int((total+1)*SR), np.float32); pos = 0
for s, e in cues['keep']:
    seg = a[int(s*SR):int(e*SR)].copy(); seg[:xf] *= np.linspace(0,1,xf); seg[-xf:] *= np.linspace(1,0,xf)
    out[pos:pos+len(seg)] += seg; pos += len(seg)
sf.write(D + 'voice_cut.wav', out[:int(total*SR)], SR)
chain = 'highpass=f=80,acompressor=threshold=0.1:ratio=3:attack=10:release=120:makeup=2,deesser=i=0.4,equalizer=f=3500:t=q:w=1.2:g=2'
r = subprocess.run(f'ffmpeg -y -i {D}voice_cut.wav -af "{chain},loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null -', shell=True, capture_output=True, text=True).stderr
m = json.loads(r[r.rfind('{'):r.rfind('}')+1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
run(f'ffmpeg -v error -y -i {D}voice_cut.wav -af "{chain},{ln}" -ar {SR} {D}voice.wav')
# SFX: soft whoosh on each wipe, soft pop on scene entries
fx = np.zeros(int((total+2)*SR))
for w in cues['wipes']: add(fx, sfx('whoosh')*.22, max(0, w-.2))
for p in cues['pops']: add(fx, sfx('pop')*.18, p+.05)
sf.write(D + 'sfx.wav', fx[:int(total*SR)].astype(np.float32), SR)
bg = groove(total); bg = bg/(np.max(np.abs(bg))+1e-9)*.7
sf.write(D + 'bgm_raw.wav', bg.astype(np.float32), SR)
r = subprocess.run(f'ffmpeg -i {D}bgm_raw.wav -af ebur128 -f null -', shell=True, capture_output=True, text=True).stderr
g = -35 - float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])        # BGM alone ~21 dB under the voice, then ducked further
fc = (f'[1:a]highpass=f=70,equalizer=f=2500:t=q:w=1.6:g=-5,volume={g:.2f}dB[m];'
      f'[0:a]asplit=2[v][vk];[m][vk]sidechaincompress=threshold=0.025:ratio=6:attack=15:release=300[md];'
      f'[2:a]volume=-4dB[fx];[v][md][fx]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.84:level=false[o]')
run(f'ffmpeg -v error -y -i {D}voice.wav -i {D}bgm_raw.wav -i {D}sfx.wav -filter_complex "{fc}" -map "[o]" -ar {SR} -ac 2 {D}mix.wav')
r = subprocess.run(f'ffmpeg -i {D}mix.wav -af ebur128=peak=true -f null -', shell=True, capture_output=True, text=True).stderr
print('BGM gain', round(g,1), re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
