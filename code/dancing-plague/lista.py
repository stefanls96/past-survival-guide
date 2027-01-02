"""contact sheets of all shots, errors do not stop it: python3 lista.py a b out.jpg [fractions]"""
import sys,traceback;ARG=sys.argv[:];sys.argv=["render.py","s"]
from render import *
SCENE[0]=scene;SH[:]=SHT;CAM[0]=cam;a,b=int(ARG[1]),min(int(ARG[2]),len(SHT));Q=[float(x) for x in ARG[4:]] or [.3,.85];R=[];w_,h_=640,360
for i in range(a,b):
    e=(SHT+[END])[i+1];d=e-SHT[i]
    if d<.5:print("SHORT",i,round(SHT[i],2),round(d,2))
    for q in Q:
        t=SHT[i]+d*q
        try:im=cv2.resize(frame(t),(w_,h_),interpolation=3)
        except Exception:
            im=np.zeros((h_,w_,3),np.uint8);z=traceback.extract_tb(sys.exc_info()[2]);print("ERR",i,[(y.name,y.lineno) for y in z if "r1" in y.filename or "r2" in y.filename or "stvari" in y.filename][-2:],repr(sys.exc_info()[1])[:120])
            lik3.mx.LW=3.4
        cv2.putText(im,f"{i} {t:.1f}",(8,24),0,.7,(0,0,0),4);cv2.putText(im,f"{i} {t:.1f}",(8,24),0,.7,(255,255,255),2);R.append(im)
n=3 if len(Q)!=2 else 4
while len(R)%n:R.append(R[0]*0)
cv2.imwrite(ARG[3],np.vstack([np.hstack(R[j:j+n]) for j in range(0,len(R),n)]),[1,86]);print(len(SHT),"shots")
