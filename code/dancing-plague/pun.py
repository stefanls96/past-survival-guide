"""full size: python3 pun.py out.jpg t1 t2"""
import sys;ARG=sys.argv[:];sys.argv=["render.py","s"]
from render import *
SCENE[0]=scene;SH[:]=SHT;CAM[0]=cam
cv2.imwrite(ARG[1],np.vstack([cv2.resize(frame(eval(a)),(1600,900),interpolation=3) for a in ARG[2:]]),[1,92])
