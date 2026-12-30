import json,sys,numpy as np,sherpa_onnx as so
from concurrent.futures import ThreadPoolExecutor as TP
import soundfile as sf
from scipy.signal import resample_poly
b=sys.argv[1];D=json.load(open(b+'.json'));v,_=sf.read(b+'.wav');v=resample_poly(v,160,441).astype('float32')
import glob;m='../sherpa-onnx-whisper-small/small-'
r=so.OfflineRecognizer.from_whisper(encoder=m+'encoder.int8.onnx',decoder=m+'decoder.int8.onnx',tokens=m+'tokens.txt',language='pt',num_threads=3)
for a,z,_ in D['scenes']:
    s=r.create_stream();s.accept_waveform(16000,v[int(a*16000):int(z*16000)]);r.decode_stream(s);print(round(a),s.result.text)
