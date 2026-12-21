import librosa, numpy as np, json
res={}
for i in (1,2):
    y,sr=librosa.load(f"/tmp/cm/ref/ref{i}.wav",sr=22050)
    hop=441  # 20ms
    S=np.abs(librosa.stft(y,n_fft=2048,hop_length=hop))**2
    f=librosa.fft_frequencies(sr=sr,n_fft=2048)
    def band(a,b): return 10*np.log10(S[(f>=a)&(f<b)].sum(0)+1e-10)
    hi=band(6500,11000); lo=band(25,120); mid=band(300,3000)
    flat=librosa.feature.spectral_flatness(S=S[(f>=4500)&(f<10000)])[0]
    t=np.arange(len(hi))*hop/sr
    def z(x): 
        m=np.median(x); s=np.median(np.abs(x-m))*1.48+1e-6; return (x-m)/s
    zh,zl=z(hi),z(lo); zr=z(hi-mid)
    ev=[]
    # whoosh: hi band elevated & high relative to voice for >=0.15s
    k=0
    while k<len(t):
        if zr[k]>2.2 and zh[k]>2.0:
            j=k
            while j<len(t) and zr[j]>1.2: j+=1
            d=(j-k)*hop/sr
            typ='whoosh' if d>=0.16 else ('ding' if flat[k:j].mean()<0.02 else 'pop')
            if d>=0.04: ev.append((round(t[k],2),typ,round(d,2)))
            k=j+3
        else: k+=1
    k=0
    while k<len(t):
        if zl[k]>4.0:
            j=k
            while j<len(t) and zl[j]>2.0: j+=1
            ev.append((round(t[k],2),'hit',round((j-k)*hop/sr,2))); k=j+10
        else: k+=1
    ev.sort()
    # BGM tempo from low band
    tempo,_=librosa.beat.beat_track(y=librosa.effects.percussive(y),sr=sr)
    res[f"ref{i}"]={"dur":round(len(y)/sr,2),"tempo":float(np.atleast_1d(tempo)[0]),"events":ev}
    from collections import Counter
    print(i,res[f"ref{i}"]["dur"],"tempo",res[f"ref{i}"]["tempo"],Counter(e[1] for e in ev))
    print(ev)
json.dump(res,open("/tmp/cm/ref/sfx_events.json","w"),indent=1)
