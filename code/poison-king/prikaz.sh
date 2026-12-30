#!/bin/bash
# full-size frames side by side, half scale: prikaz.sh out.jpg t1 t2 ...
o=$1;shift;python3 render.py b "$@" && python3 -c "
import cv2,numpy as np,sys
a=cv2.imread('big.jpg');n=a.shape[0]//1920;cv2.imwrite('$o',np.hstack([cv2.resize(a[i*1920:(i+1)*1920],(648,1152),interpolation=3) for i in range(n)]),[1,90])"
