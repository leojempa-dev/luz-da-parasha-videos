import numpy as np,re,soundfile as sf,sys
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve,iirpeak,lfilter,resample
from vozbr import fon
SR=44100
def neutro(p):
    # r em fim de sílaba: vibrante simples (padrão neutro), nunca o retroflexo; tira a vogal parasita do espeak
    p=p.replace('ɹ','ɾ').replace('ɻ','ɾ')
    return re.sub('ɾə(?=[bdfgklmnpstvzʃʒ])','ɾ',p)
def shelf(x,f,g): return x+(10**(g/20)-1)*sosfilt(butter(1,f,'low',fs=SR,output='sos'),x)
def pres(x,f,q,g): b,a=iirpeak(f,q,SR);return x+(10**(g/20)-1)*lfilter(b,a,x)
def mestre(a,st):
    """a já gravado mais rápido; reproduz mais lento => tom e corpo descem juntos (como uma voz maior)"""
    x=resample(a,int(len(a)*2**(st/12)))
    x=sosfilt(butter(2,55,'high',fs=SR,output='sos'),x);x=shelf(x,170,4.5);x=pres(x,330,1.2,-2.5);x=pres(x,3300,.8,4);x=pres(x,9000,.8,3)
    x/=np.sqrt((x**2).mean())+1e-9;x*=.1
    n=int(.03*SR);e=np.sqrt(fftconvolve(x**2,np.ones(n)/n,'same').clip(1e-9));g=np.minimum(1,(.11/e)**.55);x=x*g*1.35
    x=np.tanh(x*1.6)/1.6
    r=np.random.default_rng(1);k=int(.9*SR);ir=r.normal(size=k)*np.exp(-np.arange(k)/SR*7);ir=sosfilt(butter(1,[200,3500],'band',fs=SR,output='sos'),ir);ir/=np.sqrt((ir**2).sum())
    x=np.concatenate([x,np.zeros(int(.25*SR))]);return (x+fftconvolve(x,ir)[:len(x)]*.07).astype('f4')
_k=None
def koko():
    global _k
    from kokoro_onnx import Kokoro;_k=_k or Kokoro('../kokoro-v1.0.onnx','../voices-v1.0.bin');return _k
def estilo(mix):
    k=koko();return sum(w*k.get_voice_style(v) for v,w in mix)
def fala(x,mix,st,sp=.92):
    a=koko().create(neutro(fon(x)),voice=estilo(mix),speed=sp*2**(st/12),lang='pt-br',is_phonemes=True)[0]
    return mestre(resample_poly(a,147,80),st)
def tom(a):
    o=[]
    for i in range(0,len(a)-4096,4096):
        w=a[i:i+4096]
        if abs(w).max()<.08: continue
        c=np.correlate(w,w,'full')[4095:];lo,hi=SR//300,SR//50;k=lo+c[lo:hi].argmax()
        if c[k]>.5*c[0]: o.append(SR/k)
    return round(float(np.median(o)))
OP={'A':([('pm_alex',1.)],2.5),'B':([('pm_alex',.7),('am_onyx',.3)],2.5),'C':([('pm_alex',.5),('pm_santa',.5)],3.5)}
L=['Um arbusto pega fogo no deserto, e não queima.','Parashá Shemot, quarta aliá.','Moshé cresceu no palácio do Egito, e agora cuida das ovelhas do sogro.','Só depois de parar, a voz fala. A porta certa se abre por dentro.']
