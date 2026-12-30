import sys,soundfile as sf,sherpa_onnx as so
m='/tmp/claude-0/s/454762153227/scratchpad/sherpa-onnx-whisper-small/small-'
v,_=sf.read(sys.argv[1],dtype='float32')
r=so.OfflineRecognizer.from_whisper(encoder=m+'encoder.int8.onnx',decoder=m+'decoder.int8.onnx',tokens=m+'tokens.txt',language='pt',num_threads=3)
for i in range(0,len(v),25*16000):
    s=r.create_stream();s.accept_waveform(16000,v[i:i+25*16000]);r.decode_stream(s);print(i//16000,s.result.text)
