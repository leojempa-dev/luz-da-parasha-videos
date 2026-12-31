# vozes naturais e íntimas (pedido de 31/12): sem rouquidão, entoação mais viva, ritmo de conversa
import sys,numpy as np,pyworld as pw,soundfile as sf
from trailer import koko,neutro,fon,Piper,resample_poly,butter,sosfilt
SR=44100
def natural(a,alvo,viva=1.18,form=.4):
    a=resample_poly(a,1,2).astype('f8');fs=22050
    f,t=pw.harvest(a,fs,f0_floor=60,f0_ceil=320);f=pw.stonemask(a,f,t,fs);S=pw.cheaptrick(a,f,t,fs);A=pw.d4c(a,f,t,fs)
    v=f>0;med=np.median(f[v]);g=np.where(v,np.clip(alvo*(np.maximum(f,1)/med)**viva,62,300),0)
    n=S.shape[1];q=np.arange(n);w=2**(form/12);S=np.array([np.exp(np.interp(q*w,q,np.log(s+1e-16))) for s in S])
    y=resample_poly(pw.synthesize(np.ascontiguousarray(g),np.ascontiguousarray(S),A,fs,5.0),2,1)
    y=sosfilt(butter(2,65,'high',fs=SR,output='sos'),y);y=y+.22*sosfilt(butter(1,[110,260],'band',fs=SR,output='sos'),y) # calor de microfone perto
    y=y/abs(y).max();return (np.tanh(1.5*y)/np.tanh(1.5)*.8).astype('f4'),med
F=[('Dois irmãos passaram muitos anos separados.',.55),('E o reencontro deles muda a história de um povo.',.8),
('Moisés achava que ninguém ia acreditar nele. Mas o texto diz: e o povo acreditou.',.6),
('Ou seja: dizer amém não é só terminar uma oração.',.35),('É dizer: eu acredito, eu confio.',.8),('E você? Quem você gostaria de reencontrar?',.6)]
OP={'1':('kokoro',116,'um'),'2':('cadu-medium',114,'dois'),'3':('faber-medium',112,'três')}
def fala(v,x,P=None):
    return P(x,1.04,.6,.8) if P else resample_poly(koko().create(neutro(fon(x)),voice='pm_alex',speed=1.0,lang='pt-br',is_phonemes=True)[0],147,80)
if __name__=='__main__':
    o=sys.argv[1];v,al,nm=OP[o];P=None if v=='kokoro' else Piper(v,1);r=[]
    for x,p in [(f'Voz {nm}.',.5)]+F:
        y,m=natural(fala(v,x,P),al);r+=[y,np.zeros(int(p*SR),'f4')]
    c=np.concatenate(r+[np.zeros(SR//2,'f4')]);sf.write(f'../out/int{o}.wav',c,SR);print(o,'orig',round(m),round(len(c)/SR,1),'s')
