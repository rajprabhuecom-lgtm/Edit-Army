"""Original 'viral reels' style groove, generated from scratch (no samples, no third-party licence).
102 bpm dembow-style drums, finger snaps, marimba hook, warm sub, F-C-Dm-Bb progression."""
import sys; sys.path.insert(0, '/home/user/b/audio')
import numpy as np
from synth import SR, add, kick, clap, hat, shaker, sub, pad, pluck, bell, reverb, lp, hp, t_, env, midi, rng

def snap(amp=0.35):
    t = t_(0.12); n = rng.standard_normal(len(t))
    from synth import bp
    return (bp(n, 1800, 5200) * np.exp(-t / 0.018) + np.sin(2*np.pi*1350*t) * np.exp(-t/0.01) * .3) * amp

def marimba(m, d=0.35, amp=0.2):
    t = t_(d); f = midi(m)
    x = (np.sin(2*np.pi*f*t) + .35*np.sin(2*np.pi*4*f*t)*np.exp(-t/.03) + .15*np.sin(2*np.pi*10*f*t)*np.exp(-t/.008))
    return x * np.exp(-t / 0.13) * amp

def groove(total, bpm=102, lift=None):
    b = 60/bpm; s16 = b/4; buf = np.zeros(int((total+2)*SR))
    prog = [53, 48, 50, 46]                      # F C Dm Bb
    chords = {53:[65,69,72], 48:[64,67,72], 50:[62,65,69], 46:[62,65,70]}
    hook = [72,None,69,None,72,74,None,72, 69,None,67,None,65,None,67,None]   # 1-bar marimba hook
    nbars = int(total/(16*s16)) + 2
    for bar in range(nbars):
        r = prog[bar % 4]; ch = chords[r]; T = bar*16*s16
        intro = bar == 0
        for st in range(16):
            t0 = T + st*s16
            if st in (0, 8) or (st in (6, 14) and not intro): add(buf, kick(amp=.85 if st in (0,8) else .5), t0)
            if st in (3, 6, 11, 14) and not intro: add(buf, snap(.32 if st in (6,14) else .22), t0)
            if st % 2 == 1: add(buf, hat(amp=.07), t0)
            if st % 4 == 2: add(buf, shaker(.05), t0)
            if lift and lift[0] <= t0 < lift[1] and st % 4 == 2: add(buf, hat(amp=.08, open_=True), t0)
            n = hook[st] if bar % 2 == 0 else ([None,72,None,69,None,67,65,None]*2)[st]
            if n: add(buf, marimba(n + (0 if r != 46 else -2), .35, .16), t0)
        add(buf, pad(ch, 16*s16, .05, 1600, .4), T)
        for st in (0, 3, 6, 10, 12):
            add(buf, sub(r-24, s16*2.2, .34), T + st*s16)
    buf = reverb(buf, .16, 1.3)
    # gentle fade in/out
    n = int(total*SR); buf = buf[:n]; f = int(.6*SR); buf[:f] *= np.linspace(.2, 1, f); g = int(1.2*SR); buf[-g:] *= np.linspace(1, 0, g)
    return buf
