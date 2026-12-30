import json,numpy as np,onnxruntime as ort
from kokoro_onnx.tokenizer import Tokenizer
from scipy.signal import resample_poly
import re
SR=44100;_tk=None
def ph(x):
    global _tk;_tk=_tk or Tokenizer();return _tk
def ipa(x):
    import phonemizer
    ph(0)
    out=[]
    for p in re.findall(r'[^,.:;?!]+|[,.:;?!]+',x):
        if re.match(r'[,.:;?!]',p): out.append(p[0]+' ')
        elif p.strip(): out.append(phonemizer.phonemize(p.strip(),'pt-br',backend='espeak',preserve_punctuation=False,with_stress=True).strip())
    return re.sub(r'\([a-z-]+\)','',''.join(out)).strip()
class Piper:
    def __init__(s,v,th=1):
        B=f'../br/{v}/vits-piper-pt_BR-{v}/pt_BR-{v}.onnx';o=ort.SessionOptions();o.intra_op_num_threads=th
        s.s=ort.InferenceSession(B,o,providers=['CPUExecutionProvider']);s.c=json.load(open(B+'.json'));assert s.c['audio']['sample_rate']==22050
    def __call__(s,x,ls=1.08,ns=.6,nw=.75):
        import unicodedata;M=s.c['phoneme_id_map'];q=unicodedata.normalize('NFD',__import__('vozbr').fon(x));I=M['^']+M['_']
        for c in q:
            if c in M: I=I+M[c]+M['_']
        I=I+M['$'];a=s.s.run(None,{'input':np.array([I],'int64'),'input_lengths':np.array([len(I)],'int64'),'scales':np.array([ns,ls,nw],'f4')})[0].squeeze()
        return resample_poly(a,2,1).astype('f4')
