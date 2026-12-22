import cv2,numpy as np,subprocess,sys
from multiprocessing import Pool
W,H=464,832
rd=lambda s,pf,c:np.frombuffer(subprocess.run(f"ffmpeg -v error -threads 2 -i {s} -vf fps=30 -f rawvideo -pix_fmt {pf} -",shell=True,capture_output=True).stdout,np.uint8).reshape(-1,H,W,c)
V=rd('/tmp/f/raw/b.mp4','bgr24',3);A=rd('/tmp/f/m/alpha.mkv','gray',1)[...,0]
P=np.median(V[0:36:3],0).astype(np.float32)
yy=np.mgrid[0:H,0:W][0]
K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def one(i):
    I=V[i].astype(np.float32);a=A[i].astype(np.float32)/255
    bg=(a<.03)&(yy<700); g=np.median((I[bg]+4)/(P[bg]+4),0); p=np.clip(P*g,0,255)
    d=cv2.GaussianBlur(np.abs(I-p),(0,0),1.3).max(2)
    core=cv2.erode((a>.9).astype(np.uint8),K(25))>0
    cand=((d<13)|(a<.4))&~core&((yy<430)|(a<.6))
    cand=cv2.morphologyEx(cand.astype(np.uint8),cv2.MORPH_OPEN,K(3))
    n,l=cv2.connectedComponents(cand); out=np.unique(l[(a<.03)&(cand>0)]); out=out[out>0]
    b=np.isin(l,out)
    a2=np.where(b,0,np.clip((a-.2)/.65,0,1)).astype(np.float32)
    m=(a2>.5).astype(np.uint8);mm=cv2.morphologyEx(m,cv2.MORPH_OPEN,K(9));mh=cv2.morphologyEx(m[:470],cv2.MORPH_OPEN,K(31));m=mm;m[:400]=mh[:400]
    n,l,s,_=cv2.connectedComponentsWithStats(m)
    if n>1: m=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
    s2=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.2)
    s2=np.clip((s2-.42)/.38,0,1)
    # hands and sleeves keep the network alpha
    e=np.clip(s2,.3,1)[...,None];F=np.clip((I-(1-e)*p)/e,0,255);F=np.where((s2>.98)[...,None],I,F)
    return np.dstack([F,s2*255]).astype(np.uint8)
if __name__=='__main__':
    N=[int(x) for x in sys.argv[1:]]
    if N:
        bgi=cv2.resize(cv2.imread('/tmp/f/w/bg.png')[60:1980,60:1140],(464,825));Z=[]
        for i in N:
            r=one(i)[:825];q=r[...,3:]/255.;Z.append((r[...,:3]*q+bgi*(1-q)).astype(np.uint8)[130:480])
        h=len(Z)//2;cv2.imwrite('/tmp/f/w/z.jpg',np.vstack([np.hstack(Z[:h]),np.hstack(Z[h:2*h])]));sys.exit()
    o=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r 30 -i - -c:v ffv1 -pix_fmt bgra /tmp/f/m/fg2.mkv',shell=True,stdin=subprocess.PIPE)
    with Pool(4) as p:
        for r in p.imap(one,range(len(V)),16):o.stdin.write(r.tobytes())
    o.stdin.close();o.wait()
