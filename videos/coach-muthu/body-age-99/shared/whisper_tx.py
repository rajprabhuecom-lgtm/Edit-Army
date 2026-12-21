import sys, json, numpy as np, soundfile as sf, sherpa_onnx
M='/tmp/models/sherpa-onnx-whisper-large-v3/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'large-v3-encoder.int8.onnx',decoder=M+'large-v3-decoder.int8.onnx',tokens=M+'large-v3-tokens.txt',language='ta',task='transcribe',num_threads=4)
for wav in sys.argv[1:]:
    a,sr=sf.read(wav,dtype='float32')
    # chunk at quiet points ~ every 20-28s
    hop=int(0.02*sr); e=np.array([np.sqrt(np.mean(a[i:i+hop]**2)) for i in range(0,len(a)-hop,hop)])
    segs=[];s=0
    while s<len(a):
        lo=s+20*sr; hi=min(s+28*sr,len(a))
        if hi>=len(a): segs.append((s,len(a))); break
        i0,i1=lo//hop,hi//hop; cut=(i0+int(np.argmin(e[i0:i1])))*hop
        segs.append((s,cut)); s=cut
    out=[]
    for (b,c) in segs:
        st=rec.create_stream(); st.accept_waveform(sr,a[b:c]); rec.decode_stream(st)
        out.append({'start':round(b/sr,2),'end':round(c/sr,2),'text':st.result.text})
        print(wav.split('/')[-1],out[-1],flush=True)
    name=wav.split('/')[-1].replace('_16k.wav','')
    json.dump(out,open(f'/tmp/cm/tx/{name}.json','w'),ensure_ascii=False,indent=1)
