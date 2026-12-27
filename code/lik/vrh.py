"""True-peak limiter for mix.wav that wraps around, so the loop stays seamless. python3 vrh.py mix.wav"""
import sys,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from scipy.ndimage import maximum_filter1d,uniform_filter1d
f=sys.argv[1];sr,a=wavfile.read(f);ty=a.dtype;x=a.astype(float)/(32768 if ty==np.int16 else 1)*10**((float(sys.argv[2]) if len(sys.argv)>2 else 0)/20);x=x[:,None] if x.ndim==1 else x
n=len(x);p=2000;y=np.concatenate([x[-p:],x,x[:p]]);u=np.abs(resample_poly(y,4,1,axis=0)).max(1)[:4*len(y)].reshape(-1,4).max(1)[p:p+n]
L=10**(-1.8/20);k=int(sr*.004);g=np.minimum(1,L/np.maximum(maximum_filter1d(u,2*k+1,mode="wrap"),1e-9));g=uniform_filter1d(g,k,mode="wrap")
z=x*g[:,None];z=z if a.ndim>1 else z[:,0];wavfile.write(f,sr,(z*32767).astype(np.int16) if ty==np.int16 else z.astype(ty));print("peak",round(20*np.log10(u.max()),2),"-> limited, min gain",round(20*np.log10(g.min()),2),"dB")
