# mapa de profundidade de cada cena (branco = perto)
import onnxruntime as o,numpy as np,cv2,sys
s=o.InferenceSession('depth.onnx')
for n in sys.argv[1:]:
    im=cv2.imread(f'img/{n}.png');h,w=im.shape[:2]
    a=cv2.resize(im,(518,518),interpolation=cv2.INTER_AREA)[:,:,::-1]/255.
    a=((a-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f4')
    d=np.squeeze(s.run(None,{s.get_inputs()[0].name:a})[0])
    lo,hi=np.percentile(d,[1,99]);d=np.clip((d-lo)/(hi-lo),0,1).astype('f4')
    d=cv2.resize(d,(w,h),interpolation=cv2.INTER_CUBIC)
    d=cv2.dilate(d,np.ones((7,7)));d=cv2.GaussianBlur(d,(0,0),2.5)  # alarga as bordas: evita rasgões
    cv2.imwrite(f'img/{n}_d.png',(np.clip(d,0,1)*255).astype('u1'));print(n,'ok')
