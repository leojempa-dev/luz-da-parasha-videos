import re,numpy as np
from piper import ipa,Piper
from scipy.signal import resample_poly
FIX=[('ʃemˈotʃ','ʃemˈɔt'),('exilˈiŋ','exilˈim'),('tawmˈudʒy','tawmˈud'),('tawmˈudʒ','tawmˈud')]
def limpa(s):
    s=s.replace('Shemot','Chemôt').replace('Moshé','Mochê').replace('Moché','Mochê').replace('Rashi','Rachi').replace('Rashém','Rachêm').replace('ashér','achér')
    return re.sub('Sh','Ch',re.sub('sh','ch',s))
def fon(s):
    o=''
    for q in re.split(r'(\u27e6[^\u27e7]*\u27e7)',s):
        if q[:1]=='\u27e6': o=o.rstrip()+' '+q[1:-1]+' ';continue
        if not re.search(r'\w',q): o=(o.rstrip() if q.strip() else o)+q;continue
        m=re.match(r'\s*([,.:;!?]?)',q)[1]
        if m: o=o.rstrip()+m
        o+=' '+fon0(q.lstrip(' ,.:;!?'))+' '
    return re.sub(r'\s+',' ',o).strip()
def fon0(s):
    p=ipa(limpa(s))
    for a,b in FIX: p=p.replace(a,b)
    p=re.sub(r'([ũĩ])ŋ(?=\W|$)',r'\1',p) # NASAL: 'um' no fim da palavra sem g final
    return p
class Voz:
    def __init__(s,v):
        s.m,s.v=v.split(':')
        if s.m in('trailer','trailer3'):
            import trailer as T;s.T=T;return
        if s.m=='intima': # voz íntima 1 (31/12): pm_alex ~116 Hz, entoação viva, sem rouquidão
            import trailer as T,intima as N;s.T=T;s.N=N;return
        if s.m=='kokoro':
            from kokoro_onnx import Kokoro;s.k=Kokoro('../kokoro-v1.0.onnx','../voices-v1.0.bin')
        else: s.k=Piper(s.v,4)
    def __call__(s,x,sp):
        if s.m=='intima':
            T=s.T;a=T.koko().create(T.neutro(fon(x)),voice='pm_alex',speed=sp,lang='pt-br',is_phonemes=True)[0];return s.N.natural(resample_poly(a,147,80),116)[0]
        if s.m=='trailer3': # opção 3 de vozes-trailer: 80 Hz, corpo 2.6, rouquidão .35
            T=s.T;a=T.koko().create(T.neutro(fon(x)),voice='pm_alex',speed=sp,lang='pt-br',is_phonemes=True)[0];return T.grave(resample_poly(a,147,80),80,2.6,.35,1.0)[0]
        if s.m=='trailer':
            T=s.T;a=T.koko().create(T.neutro(fon(x)),voice='pm_alex',speed=sp,lang='pt-br',is_phonemes=True)[0];return T.grave(resample_poly(a,147,80),84,2.4,.14,1.03)[0]
        if s.m=='kokoro': return resample_poly(s.k.create(fon(x),voice=s.v,speed=sp,lang='pt-br',is_phonemes=True)[0],147,80).astype('f4')
        return s.k(x,ls=1/sp)
