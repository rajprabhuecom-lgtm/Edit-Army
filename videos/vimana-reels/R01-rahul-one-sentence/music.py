# Self-composed futuristic score for this reel (numpy synth, no licence needed). Hits land on the story beats.
import json,numpy as np,wave,sys
T=json.load(open('work/timing.json'));SR=48000;D=T['duration']+1.5;N=int(D*SR);x=np.zeros((N,2),np.float32);rng=np.random.default_rng(5)
def at(sc,w,k=1):
    import re;n=lambda s:re.sub(r'[^\w\u0b80-\u0bff]','',s.lower());L=[l for l in T['lines'] if l['scene']==sc][0];return [ww[1] for ww in L['words'] if n(ww[0])==n(w)][k-1]
def add(sig,t,g=1,pan=0):
    i=int(t*SR);n=min(len(sig),N-i)
    if i<0 or n<=0:return
    x[i:i+n,0]+=sig[:n]*g*(1-pan);x[i:i+n,1]+=sig[:n]*g*(1+pan)
def lp(s,fc):
    X=np.fft.rfft(s);f=np.fft.rfftfreq(len(s),1/SR);return np.fft.irfft(X/np.sqrt(1+(f/fc)**4),len(s)).astype(np.float32)
hz=lambda m:440*2**((m-69)/12);bpm=112;bt=60/bpm;bar=bt*4
def saw(f,d):
    t=np.arange(int(d*SR))/SR;return sum((2*((t*f*dd)%1)-1) for dd in(.995,1.005))/2
def kick():
    t=np.arange(int(.4*SR))/SR;return np.sin(2*np.pi*(45*t+60*(1-np.exp(-t/.04))))*np.exp(-t/.16)
def snare():
    t=np.arange(int(.3*SR))/SR;return (rng.normal(0,1,len(t))*np.exp(-t/.07)*.6+np.sin(2*np.pi*190*t)*np.exp(-t/.05)).astype(np.float32)
def hat():
    n=int(.05*SR);s=rng.normal(0,1,n);return (s-lp(s,7000))*np.exp(-np.arange(n)/SR/.012)
def impact():
    t=np.arange(int(2.2*SR))/SR;b=np.sin(2*np.pi*(30*t+40*(1-np.exp(-t/.08))))*np.exp(-t/.7);n=lp(rng.normal(0,1,len(t)),900)*np.exp(-t/.35);return (b*1.2+n*.6).astype(np.float32)
def riser(d):
    t=np.arange(int(d*SR))/SR;s=rng.normal(0,1,len(t));k=t/d;f=np.sin(2*np.pi*np.cumsum(200+2200*k**2)/SR)*.3
    return ((s-lp(s,300+5000*k.mean()))*.5*k**2.5+f*k**2).astype(np.float32)
CH=[(45,52,57,60),(41,48,53,57),(48,55,60,64),(43,50,55,59)]   # Am F C G
t0=0;b=0;twist=at('twist','opposite');rev=at('reveal','Sort')+.4;nxt=at('next','magic');cta=at('cta','VIMANA')
drop=lambda t:not(rev-2.6<t<rev)  # breakdown before the reveal
while t0<D:
    c=CH[b%4];full=t0>4.4
    pad=sum(lp(saw(hz(m),bar*1.05),900).astype(np.float32) for m in c[1:]);e=np.minimum(1,np.arange(len(pad))/SR/.3)*np.minimum(1,(len(pad)/SR-np.arange(len(pad))/SR)/.3);add(pad*e,t0,.05,-.2);add(pad*e,t0+.01,.05,.2)
    for q in range(16):
        tt=t0+q*bt/4
        if not drop(tt):continue
        m=c[[0,2,3,2,1,3,2,3,0,2,3,1,2,3,2,1][q]]+12+(12 if q%8==7 else 0);n=saw(hz(m),.18)*np.exp(-np.arange(int(.18*SR))/SR/.06);add(lp(n,2600+1800*np.sin(b*.7)),tt,.07,(q%2-.5)*.6)
        if full:
            if q%4==0:add(kick(),tt,.55)
            if q%8==4:add(snare(),tt,.22)
            add(hat(),tt+bt/8,.05 if q%2 else .09)
            bs=saw(hz(c[0]-12),bt/4*.9)*np.exp(-np.arange(int(bt/4*.9*SR))/SR/.1);add(lp(bs,380),tt,.32)
    t0+=bar;b+=1
for t,g in [(0,1),(at('hook','contacts'),.6),(twist,.9),(rev,1.2),(nxt,.8),(cta+.6,.8)]:add(impact(),t,.5*g)
for t,d in [(twist-1.6,1.6),(rev-2.6,2.6),(nxt-1.2,1.2),(cta-1.2,1.2)]:add(riser(d),t,.18)
x/=np.abs(x).max()+1e-9;f=np.minimum(1,np.arange(N)/SR/.05)[:,None]*np.minimum(1,(D-np.arange(N)/SR)/1.5)[:,None];x*=f*.9
w=wave.open('music.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close();print('music',round(D,1))
