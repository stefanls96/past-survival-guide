"""big pictures of shots: python3 vel.py out.jpg i:fraction ..."""
import sys;ARG=sys.argv[:];sys.argv=["render.py","s"]
from render import *
SCENE[0]=scene;SH[:]=SHT;CAM[0]=cam;R=[]
for a in ARG[2:]:
    i,q=a.split(":");i=int(i);e=(SHT+[END])[i+1];t=SHT[i]+(e-SHT[i])*float(q);im=cv2.resize(frame(t),(960,540),interpolation=3);cv2.putText(im,f"{i} {t:.2f}",(8,26),0,.8,(0,0,0),4);cv2.putText(im,f"{i} {t:.2f}",(8,26),0,.8,(255,255,255),2);R.append(im)
while len(R)%2:R.append(R[0]*0)
cv2.imwrite(ARG[1],np.vstack([np.hstack(R[j:j+2]) for j in range(0,len(R),2)]),[1,90])
