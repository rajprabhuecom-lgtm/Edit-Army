"""Tamil AI Powerhouse sonic branding, synthesized from scratch (no licensed audio).
python3 sounds.py <outdir>  ->  intro_sting.wav (3.2 s), title.wav (3.0 s), outro.wav (3.5 s), pop.wav"""
import sys, os, numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'base', 'audio'))
from synth import SR, t_, add, bell, pad, riser, boom, reverb, sfx, hp, bp, lp, rng, midi

def zap(d=0.35, amp=0.4):
    """electric crackle for the bolt slam"""
    t = t_(d); n = rng.standard_normal(len(t))
    crackle = bp(n, 2500, 9000) * (rng.random(len(t)) < 0.08) * 3
    tone = np.sign(np.sin(2*np.pi*(1800 - 1500*t/d)*t)) * 0.25
    return (crackle + tone) * np.exp(-t/0.09) * amp

def finish(x, peak=0.89, fade=0.08):
    x = np.asarray(x, np.float64); f = int(fade*SR); x[-f:] *= np.linspace(1, 0, f)
    return (x / (np.max(np.abs(x)) + 1e-9) * peak).astype(np.float32)

MOTIF = [(74, 1.36), (81, 1.52), (78, 1.68), (86, 1.86)]   # D5 A5 F#5 D6: the 'Powerhouse' signature

def intro(D=3.2):
    x = np.zeros(int(D*SR))
    add(x, riser(0.95, 0.42), 0.0)
    add(x, boom(1.0), 0.86); add(x, zap(0.4, 0.45), 0.86)
    add(x, pad([62, 66, 69, 74], 2.3, 0.16, 2600, 0.25), 0.95)
    for m, at in MOTIF: add(x, bell(m, 1.3, 0.24), at); add(x, bell(m+12, 0.9, 0.06), at)
    sh = hp(rng.standard_normal(int(0.7*SR)), 6000) * np.sin(np.pi*np.linspace(0, 1, int(0.7*SR)))**2 * 0.06
    add(x, sh, 2.1)
    x = reverb(x, 0.28, 1.8)
    e = np.ones(len(x)); a, b = int(2.85*SR), len(x); e[a:b] = np.linspace(1, 0, b-a)**1.5
    return finish(x*e)

def title(D=3.0):
    x = np.zeros(int(D*SR))
    add(x, sfx('whoosh')*1.4, 0.05); add(x, bell(86, 1.0, 0.16), 0.32); add(x, bell(93, 0.8, 0.07), 0.32)
    add(x, pad([62, 69, 74], 2.6, 0.07, 1800, 0.4), 0.2)
    add(x, sfx('swipe'), D-0.4)
    return finish(reverb(x, 0.22, 1.4), 0.6)

def outro(D=3.5):
    x = np.zeros(int(D*SR))
    add(x, sfx('whoosh'), 0.0)
    for m, at in MOTIF: add(x, bell(m, 1.4, 0.2), at - 1.1)
    add(x, pad([62, 66, 69, 74], 3.0, 0.12, 2200, 0.3), 0.2)
    e = np.ones(len(x)); a = int((D-0.6)*SR); e[a:] = np.linspace(1, 0, len(x)-a)
    return finish(reverb(x, 0.3, 1.8)*e, 0.65)

if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for name, x in (('intro_sting', intro()), ('title', title()), ('outro', outro())):
        sf.write(f'{o}/{name}.wav', np.stack([x, x], 1), SR); print('wrote', name, len(x)/SR)
    p = np.zeros(int(0.4*SR)); add(p, sfx('pop')*0.9, 0); add(p, bell(93, 0.3, 0.05), 0.02)
    sf.write(f'{o}/pop.wav', np.stack([p, p], 1).astype(np.float32), SR)
