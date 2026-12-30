import sys,numpy as np,pyworld as pw,soundfile as sf
from cine import *
from piper import Piper
from scipy.ndimage import gaussian_filter1d
def grave(a,alvo,form,rouco=.35,lento=1.12):
    """tom para 'alvo' Hz e corpo (formantes) desce 'form' semitons, independentes"""
    a=resample_poly(a,1,2).astype('f8');fs=22050
    f,t=pw.harvest(a,fs,f0_floor=60,f0_ceil=320);f=pw.stonemask(a,f,t,fs);S=pw.cheaptrick(a,f,t,fs);A=pw.d4c(a,f,t,fs)
    v=f>0;med=np.median(f[v]);g=np.where(v,alvo*(np.maximum(f,1)/med)**.85,0)
    r=np.random.default_rng(2);j=gaussian_filter1d(r.normal(size=len(g)),1.2);j/=j.std();g=np.where(v,g*(1+.012*rouco/.35*j),0)
    n=S.shape[1];q=np.arange(n);w=2**(form/12);S2=np.array([np.exp(np.interp(q*w,q,np.log(s+1e-16))) for s in S])
    A2=np.clip(A+rouco*.35*np.linspace(.25,1,n),0,1)*v[:,None]+A*(~v[:,None])
    y=pw.synthesize(np.ascontiguousarray(g),np.ascontiguousarray(S2),np.ascontiguousarray(A2),fs,5.0*lento)
    y=resample_poly(y,2,1);y=y/abs(y).max()*.8
    sub=sosfilt(butter(2,[45,170],'band',fs=SR,output='sos'),y);y=y+.5*np.tanh(sub*3)/3
    return mestre(y,0),med
F=[('Um arbusto… pega fogo.',.75),('Mas não queima.',.9),('Três palavras. Uma conta. E um segredo de três mil anos.',.8),('Parashá Shemot, quarta aliá.',.6)]
OP={'1':('faber-medium',78,2.2),'2':('cadu-medium',76,2.2),'3':('kokoro',80,2.6)}
if __name__=='__main__':
    o=sys.argv[1];v,al,fm=OP[o];P=None if v=='kokoro' else Piper(v,1);o_=[]
    for x,p in [(f"Opção {dict(zip('123',['um','dois','três']))[o]}.",.5)]+F:
        a=P(x,1.12,.5,.6) if P else resample_poly(koko().create(neutro(fon(x)),voice='pm_alex',speed=.92,lang='pt-br',is_phonemes=True)[0],147,80)
        y,med=grave(a,al,fm);o_+=[y,np.zeros(int(p*SR),'f4')]
    c=np.concatenate(o_+[np.zeros(SR//2,'f4')]).astype('f4');sf.write(f'../out/tr{o}.wav',c,SR);print(o,'original',round(med),'agora',tom(c),round(len(c)/SR,1))
