import cv2,numpy as np,sys,os
B=cv2.imread('/home/user/parasha-shorts/perfil-novo.png').astype('f4')/255;H=W=1024
yy,xx=np.mgrid[0:H,0:W].astype('f4')
def sil(f,w,cx,top,thr=128):
    s=cv2.imread(f,0);m=(255-s).astype('f4')/255;ys,xs=np.where(m>.5);m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
    k=w/m.shape[1];m=cv2.resize(m,(w,int(m.shape[0]*k)),interpolation=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA)
    m=np.clip((cv2.GaussianBlur(m,(0,0),1.2)-.5)*3+.5,0,1)
    o=np.zeros((H,W),'f4');x=int(cx-w/2);y=int(top);hh=min(m.shape[0],H-y);o[y:y+hh,x:x+w]=m[:hh];return o
def glow(cx,cy,rx,ry,p=2): return np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2)**(p/2))
def cor(b,g,r): return np.array([b,g,r],'f4')/255
scr=lambda a,b:1-(1-np.clip(a,0,1))*(1-np.clip(b,0,1))
def A():
    V=np.array([[492,125],[470,165],[432,200],[415,250],[400,360],[385,500],[370,610],[374,660],[400,700],[415,760],[432,790],[602,790],[622,750],[640,690],[661,650],[662,605],[645,480],[632,340],[622,240],[604,195],[565,160],[546,125]],'i4')
    m=np.zeros((H,W),'f4');cv2.fillPoly(m,[V],1.);m=cv2.GaussianBlur(m,(0,0),9)[...,None]
    base=cv2.GaussianBlur(B,(0,0),26)
    g=glow(517,440,125,265,3)[...,None]
    luz=base*.45+g*cor(150,214,255)*.95+glow(517,390,70,150)[...,None]*cor(215,240,255)*.5
    # reflexos do vidro continuam por cima
    det=np.clip(B-cv2.GaussianBlur(B,(0,0),6),0,1)
    borda=1-np.clip(glow(517,450,95,250,6),0,1)[...,None]
    o=B*(1-m)+m*np.clip(luz+det*borda*.8,0,1)
    s=sil(S+'jesA.png',262,517,246)
    aura=cv2.GaussianBlur(s,(0,0),16)[...,None]*cor(190,232,255)*.55*m
    o=scr(o,aura)
    hal=glow(517,440,330,360)[...,None]*cor(70,130,200)*.20
    ins=(((xx-512)**2+(yy-512)**2)<418**2).astype('f4');ins=cv2.GaussianBlur(ins,(0,0),6)[...,None]
    o=scr(o,hal*ins)
    s=cv2.GaussianBlur(s,(0,0),1.6)
    dark=cor(10,18,30)[None,None]+((yy-268)/420)[...,None]*cor(8,18,32)
    o=o*(1-s[...,None]*.97)+dark*s[...,None]*.97
    rim=np.clip(s-cv2.GaussianBlur(np.roll(s,0,0),(0,0),3),0,1)[...,None]
    o=scr(o,rim*cor(120,190,255)*.7)
    return o
def Bb():
    ins=(((xx-512)**2+(yy-516)**2)<415**2).astype('f4');ins=cv2.GaussianBlur(ins,(0,0),3)[...,None]
    s=sil(S+'jesB.png',560,520,205);s=np.maximum(s,cv2.erode(cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((31,31))),np.ones((3,3)))*(yy<460))
    g=glow(500,470,400,400,2.6)[...,None]*cor(128,190,236)*.95
    fundo=np.clip(g+.03,0,1);d=s[...,None]
    fundo=fundo*(1-d)+cor(16,20,26)*d
    rim=np.clip(s-cv2.GaussianBlur(s,(0,0),5),0,1)[...,None];fundo=scr(fundo,rim*cor(150,205,255)*.5)
    lamp=np.clip(B-.10,0,1)*1.1
    k=.46;M=np.float32([[k,0,512*(1-k)+XB],[0,k,470*(1-k)+YB]])
    q=np.zeros((H,W),'f4');cv2.fillPoly(q,[np.array([[480,112],[395,230],[350,620],[395,790],[410,912],[620,912],[640,790],[680,620],[640,230],[550,112]],'i4')],1.);q=cv2.GaussianBlur(q,(0,0),8)[...,None]
    L=cv2.warpAffine(lamp*q,M,(W,H),flags=cv2.INTER_AREA)
    gl=glow(517+XB,420+YB,110,170)[...,None]*cor(70,135,210)*.45
    r=np.hypot(xx-512,yy-512);an=cv2.GaussianBlur((r>417).astype('f4'),(0,0),2)[...,None]
    return B*an+(1-an)*scr(scr(fundo,gl),L)
S='../zi/img/';XB=30;YB=-30
fs=[A]+([Bb] if os.path.exists(S+'jesB.png') else [])
ims=[]
for n,f in zip('12',fs):
    o=(np.clip(f(),0,1)*255).astype('u1');cv2.imwrite(f'../out/logo{n}.png',o);ims.append(o)
pg=np.full((1330,1080*len(ims)+40,3),22,'u1')
for i,o in enumerate(ims):
    X=20+i*1080+18;pg[20:1044,X:X+1024]=o
    for j,d in enumerate((170,96,56)):
        t=cv2.resize(o,(d,d),interpolation=cv2.INTER_AREA);mm=np.zeros((d,d,1),'f4');cv2.circle(mm,(d//2,d//2),d//2-1,1.,-1,cv2.LINE_AA);x=X+300+[0,230,390][j];y=1190-d//2;pg[y:y+d,x:x+d]=(t*mm+pg[y:y+d,x:x+d]*(1-mm)).astype('u1')
    cv2.putText(pg,str(i+1),(X+60,1235),cv2.FONT_HERSHEY_DUPLEX,4,(215,235,245),7,cv2.LINE_AA)
cv2.imwrite('../out/logos.png',pg)
