import onnxruntime as ort, numpy as np, cv2, sys, subprocess
s=ort.InferenceSession('/tmp/f/models/rvm/rvm.onnx',providers=['CPUExecutionProvider'])
W,H=464,832
p=subprocess.Popen('ffmpeg -v error -i /tmp/f/raw/b.mp4 -vf fps=30 -f rawvideo -pix_fmt rgb24 -',shell=True,stdout=subprocess.PIPE)
o=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt gray -s {W}x{H} -r 30 -i - -c:v ffv1 /tmp/f/m/alpha.mkv',shell=True,stdin=subprocess.PIPE)
r=[np.zeros((1,1,1,1),np.float32)]*4; d=np.array([.6],np.float32); n=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    x=np.frombuffer(b,np.uint8).reshape(1,H,W,3).transpose(0,3,1,2).astype(np.float32)/255
    f,a,*r=s.run(None,dict(src=x,r1i=r[0],r2i=r[1],r3i=r[2],r4i=r[3],downsample_ratio=d))
    o.stdin.write((a[0,0]*255).astype(np.uint8).tobytes()); n+=1
o.stdin.close(); o.wait(); print(n)
