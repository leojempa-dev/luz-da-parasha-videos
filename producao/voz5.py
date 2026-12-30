# narração + trilha + tempos
import os,hashlib,json,re,sys,numpy as np,soundfile as sf
from vozbr import Voz,limpa
from heb import marca
d=json.load(open(sys.argv[1]));out=sys.argv[2];SR=44100
if len(sys.argv)>3: d['voice']=sys.argv[3]
if len(sys.argv)>4: d['speed']=float(sys.argv[4])
k=Voz(d['voice'])
PZ=float(os.environ.get('PAUSA','1'));t=0.35;A=[np.zeros(int(t*SR))];cues=[];scenes=[]
for s in d['scenes']:
    st=t;lines=[];s['it']=[]
    for line in s['say']:
        show=re.sub(r'\{([^|]*)\|([^}]*)\}',r'\1',line);say=marca(line)
        say=re.sub('[“”]','',say).replace('’Ele','êle')
        say=''.join(q if q[:1]=='\u27e6' else limpa(q) for q in re.split(r'(\u27e6[^\u27e7]*\u27e7)',say))
        # leitura humana: uma frase por vez, com respiros; listas de letras e contas, item por item
        NUM=r'\b(quarenta|trezentos|quatrocentos|vinte e um|cinco|dez|Total)\b'
        lista=s['type']in('finais','sum','product')and(len(re.findall(NUM,line))>1 or line.count('{')>2)
        pt=re.split(r'(?<=[.?!:…])\s+',say);ac=[]
        for i_,p_ in enumerate(pt):
            sp=round((d['speed']*(.8 if s['type']=='finais' else .95) if lista else d['speed']*(.95 if s.get('abre') else 1))*(1+.02*((len(p_)*7)%5-2)/2),3)
            f='cache/'+hashlib.md5(f"{p_}{d['voice']}{sp}n2".encode()).hexdigest()+'.npy';os.makedirs('cache',exist_ok=True)
            if not os.path.exists(f): np.save(f,k(p_,sp))
            z=np.load(f);j_=np.where(abs(z)>.01)[0];z=z[max(0,j_[0]-600):j_[-1]+2200].copy();z[:300]*=np.linspace(0,1,300);z[-1800:]*=np.linspace(1,0,1800)
            fim=p_[-1];pa={',':.30,':':.36,'.':.50,'?':.68,'!':.55}.get(fim,.4)*PZ+.07*((len(p_)*3)%4)/3
            ac.append((z,0 if i_==len(pt)-1 else (.14 if lista else pa),p_))
        lines.append(round(t,3));u_=t;it_=[]
        for z,q_,p_ in ac:
            # contas ditas numa frase só: cada parcela aparece quando é falada
            sub=re.split(r'(?<=,)\s+(?=mais )' if s['type']=='sum' else r'(?<=,)\s+',p_) if lista and s['type'] in('sum','finais') else [p_]
            le=[len(re.sub(r'[\u27e6\u27e7ˈˌ]','',y_)) for y_ in sub]
            for j_ in range(len(sub)): it_.append(round(u_+len(z)/SR*sum(le[:j_])/sum(le),3))
            u_+=len(z)/SR+int(q_*SR)/SR
        s.setdefault('it',[]).append(it_);a=np.concatenate([np.concatenate([z,np.zeros(int(q_*SR))]) for z,q_,_p in ac])
        L=len(a)/SR
        # legendas: blocos curtos, tempo proporcional ao nº de letras
        w=show.split();ch=[];c=[]
        for x in w:
            if c and len(' '.join(c+[x]))>38: ch.append(c);c=[]
            c.append(x)
            if re.search(r'[.:?!]$',x) and len(' '.join(c))>10: ch.append(c);c=[]
        if c: ch.append(c)
        for i in range(1,len(ch)): # evita palavra solta no fim da frase
            while len(' '.join(ch[i]))<13 and len(ch[i-1])>3 and not re.search(r'[.:?!]$',ch[i-1][-1]): ch[i].insert(0,ch[i-1].pop())
        env=np.abs(a);tem=np.convolve(env,np.ones(2205)/2205,'same')>.004;cum=np.cumsum(tem);cum=cum/cum[-1]
        tot=sum(len(' '.join(c))+1 for c in ch);u=0
        for c in ch:
            q=(len(' '.join(c))+1)/tot;i0=np.searchsorted(cum,u+.004);i1=np.searchsorted(cum,min(1,u+q));cues.append([round(t+i0/SR,3),round(t+min(L,i1/SR+.12),3),' '.join(c)]);u+=q
        gap=.58*PZ+.12*((len(say)*5)%4)/3
        A+=[a,np.zeros(int(gap*SR))];t+=len(a)/SR+int(gap*SR)/SR
    A.append(np.zeros(int(.35*SR)));t+=int(.35*SR)/SR
    scenes.append([round(st-.2,3),round(t-.2,3),lines])
A.append(np.zeros(int(2.8*SR)));t+=2.8
v=np.concatenate(A);v=v/abs(v).max()*.9
n=len(v);T=np.arange(n)/SR;rng=np.random.default_rng(3)
m=np.zeros(n)
def tone(f,t0,dur,amp,att):
    i=int(t0*SR);j=min(n,int((t0+dur)*SR))
    if i>=n:return
    x=np.arange(j-i)/SR;e=np.minimum(1,x/att)*np.minimum(1,(dur-x)/(dur*.45)).clip(0)
    m[i:j]+=amp*e*sum(np.sin(2*np.pi*f*h*x*(1+.0008*(h-2)))/h**2 for h in(1,2,3))
# acordes lentos em ré (modo freygish)
ch=[(73.4,146.8,220,293.7),(73.4,155.6,196,311.1),(65.4,146.8,196,261.6),(73.4,146.8,185,293.7)]
for i in range(int(t/8)+1):
    for f in ch[i%4]: tone(f,i*8,11,.05,3)
sc=[293.7,311.1,370,392,440,466.2,523.3,587.3];p=0
x=2.
while x<t-4:
    p=int(np.clip(p+rng.integers(-2,3),0,7));tone(sc[p]/2,x,4.6,.04,.7);x+=rng.choice([1,2,2,3])
# ---------- momentos de descoberta (imagem e som usam a mesma lista) ----------
hits=[];cod=[];pings=[]
for s,(a,b,l) in zip(d['scenes'],scenes):
    y=s['type'];lb=s.get('label') or ''
    q=re.match(r'Código (\d)',lb)
    if q and not any(c[1]==int(q[1]) for c in cod): cod.append([round(a+.05,3),int(q[1])])
    if y=='finais':
        hits.append(s['it'][2][-1]-1.2 if len(s['it'][2])>1 else l[2]+1.3);pings+=s['it'][1][:5]
    if y=='split': hits.append(s['it'][1][1]+.1)
    if y=='sum':
        n_=len(s['letters']);q9=next(z for z in s['it'] if len(z)>=n_+1);hits.append(q9[-1]+.1);pings+=q9[:n_]
    if y=='product': hits+=[s['it'][1][-1]+.1,l[2]+.9]
    if y=='missing': hits+=[l[1]+3.2,l[2]+1.2]
    if y=='mirror': k0=s.get('at',0);hits.append(l[k0]+(1.6 if k0 else 3.2))
    if y=='count': pings+=[l[1]+1.8+i*.38 for i in range(s['n'])];hits.append(l[2]+3.1)
    if y=='name': hits.append(l[1]+1.7)
    if y=='verse' and q: hits.append(l[min(len(l)-1,1)]+.15)
for s,(a,b,l) in zip(d['scenes'],scenes):
    if s.get('abre'): hits.append(a+.35)
hits=sorted(round(float(h),3) for h in hits)
def add(i0,s_):
    i=int(max(0,i0)*SR);e=min(n,i+len(s_));fx[i:e]+=s_[:e-i]
fx=np.zeros(n)
from scipy.signal import butter as _b,sosfilt as _s
def faixa(x,lo,hi): return _s(_b(2,[lo,hi],'band',fs=SR,output='sos'),x)
def metal(f,dur,g):
    """metais graves de trailer: som que abre e fecha devagar"""
    x=np.arange(int(dur*SR))/SR;e=np.minimum(1,x/.09)*np.exp(-x*1.25)*np.clip((dur-x)/.5,0,1);y=0
    for dt in (.994,1,1.007,1.5,2.003):
        for k in range(1,13): y=y+np.sin(2*np.pi*f*dt*k*x+k*dt*9)/k**1.15*np.exp(-k*.16*(1+x*1.6))*(1 if dt<1.4 else .45)
    return g*np.tanh(y*.55)*e
def shofar(dur,g):
    """chamado grave e distante, subindo uma quinta"""
    x=np.arange(int(dur*SR))/SR;f=146.8*(1+.5/(1+np.exp(-(x-.75)*16)))*(1+.006*np.sin(2*np.pi*5*x)*np.clip(x-1,0,1));p=2*np.pi*np.cumsum(f)/SR
    y=sum(np.sin(p*k)*a for k,a in zip(range(1,8),(1,.7,.5,.28,.16,.08,.04)));y=y+faixa(rng.normal(size=len(x)),300,1200)*.25
    return g*y*np.minimum(1,x/.25)*np.clip((dur-x)/1.3,0,1)**1.4*.5
for h in hits:
    x=np.arange(int(1.5*SR))/SR;u=x/1.5
    ri=(faixa(rng.normal(size=len(x)),400,2500)*(1-u)+faixa(rng.normal(size=len(x)),2500,9000)*u)*u**3*.12
    add(h-1.5,ri)                                             # subida de suspense
    x=np.arange(int(1.8*SR))/SR
    add(h,np.sin(2*np.pi*(42*x+9*(1-np.exp(-x*9))))*np.exp(-x*2.4)*np.minimum(1,x/.03)*.42)
    add(h-.05,metal(73.4,3.6,.17));add(h+.25,shofar(3.2,.10))   # metais graves + shofar distante
for i_,p_ in enumerate(pings):
    x=np.arange(int(.9*SR))/SR;add(p_,np.sin(2*np.pi*(52*x+5*(1-np.exp(-x*18))))*np.exp(-x*6)*.26   # tambor grave
    )
for c_,_ in cod:                                               # carimbo do código: tranca a abrir
    x=np.arange(int(1.1*SR))/SR                                 # pedra pesada a deslizar
    add(c_-.35,faixa(rng.normal(size=len(x)),70,520)*np.exp(-((x-.5)/.26)**2)*(.7+.3*np.sin(x*95))*.4)
    x=np.arange(int(1.4*SR))/SR;add(c_+.22,np.sin(2*np.pi*(36*x+12*(1-np.exp(-x*8))))*np.exp(-x*3)*.6);add(c_+.2,metal(55,2.6,.12))
for s,(a,b,l) in zip(d['scenes'],scenes):                      # sopro em cada troca de imagem
    for j in range(1,len(s['shots'])):
        if s['shots'][j]!=s['shots'][j-1]:
            x=np.arange(int(.7*SR))/SR;add(l[j]-.5,faixa(rng.normal(size=len(x)),300,3500)*np.exp(-((x-.33)/.13)**2)*.05)
hb=scenes[0][2]                                                # batimento cardíaco no gancho
x=np.arange(int(.35*SR))/SR;bt=np.sin(2*np.pi*(48*x+3*(1-np.exp(-x*20))))*np.exp(-x*14)*.6
q=.3
_e=scenes[-1][0]                                            # a marca acende: sopro quente que cresce
x=np.arange(int(4.2*SR))/SR;add(_e+.5,sum(np.sin(2*np.pi*f*x+f)*a for f,a in ((73.4,1),(110,.7),(146.8,.5),(220,.3),(293.7,.12)))*np.minimum(1,x/2.4)**1.6*np.clip((4.2-x)/1.6,0,1)*.13)
add(_e+3.1,metal(73.4,3.4,.12))
while False: add(q,bt);add(q+.24,bt*.6);q+=1.05
# crepitar do fogo
for _ in range(int(t*5)):
    i=rng.integers(0,n-900);m[i:i+900]+=rng.normal(size=900)*np.exp(-np.arange(900)/90)*rng.random()**3*.05
from scipy.signal import fftconvolve,butter,sosfilt
rn=int(2.8*SR);ir=rng.normal(size=rn)*np.exp(-np.arange(rn)/SR*2.2);ir/=np.sqrt((ir**2).sum())
m=m*.7+fftconvolve(m,ir)[:n]*.5
# impacto grave + sopro em cada mudança de cena
for a0,_,_ in scenes:
    i=int(max(0,a0-.1)*SR);x_=np.arange(int(1.6*SR))/SR
    b=np.sin(2*np.pi*(38*x_+22*(1-np.exp(-x_*7))/7*2))*np.exp(-x_*3)*.33
    w=sosfilt(butter(2,[300,1800],'band',fs=SR,output='sos'),rng.normal(size=len(x_)))*np.exp(-((x_-.25)/.16)**2)*.12
    e=min(n,i+len(x_));m[i:e]+=(b+w)[:e-i]
from scipy.ndimage import uniform_filter1d
env=uniform_filter1d(abs(v),int(.5*SR));m*=1.15-.6*np.clip(env/.06,0,1)
m*=np.clip((t-T)/2.5,0,1)
fx=fx*.75+fftconvolve(fx,ir)[:n]*.22;fx*=1-.45*np.clip(env/.06,0,1)
sf.write(out+'.wav',np.clip(v*.92+m*.5+fx*.55,-1,1),SR)
json.dump({'dur':t,'cues':cues,'scenes':scenes,'hits':hits,'cod':cod,'data':d},open(out+'.json','w'),ensure_ascii=False)
print('dur',round(t,1),scenes)
