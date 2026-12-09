import sherpa_onnx, soundfile as sf
M='/home/user/w/asr/sherpa-onnx-whisper-large-v3/large-v3-'
a,sr=sf.read('vo16.wav',dtype='float32')
B=[0.9,4.3,8.45,10.3,13.0,16.07,19.6,22.9,25.26,27.05,29.98,33.03,34.56,38.0,41.39,44.42,46.5,48.92,52.4]
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',tokens=M+'tokens.txt',language='ta',task='transcribe',num_threads=4)
for s,e in zip(B,B[1:]):
    st=r.create_stream(); st.set_option('max_tokens_per_second','40'); st.accept_waveform(sr,a[int(s*sr):int(e*sr)]); r.decode_stream(st); print(f'{s:6.2f}-{e:6.2f} | {st.result.text}',flush=True)
