"""thumbnail for YouTube: python3 slika.py [variant]  ->  thumb.jpg"""
from svet import *
lik.G.END=5;lik.G.CH=[];VR=int(sys.argv[1]) if len(sys.argv)>1 else 2
def sc(c,i,t):
    B(c,"vtent")
    for j,x in((3,1810),(1,1610),(0,1400)):P(c,x,VK[j],t,ex("laugh" if j==1 else "grin",look=(1.3,.6)),s=.98,y=1330,fl=-1,seed=j)
    a=[dict(ra=(150,150),la=(-150,150),rh="mah",lh="mah"),dict(ra=(196,120),rh="mah"),dict(ra=(100,40),la=(-104,40),rh="mah",lh="mah"),dict(ra=(190,250),la=(-190,250),rh="mah",lh="mah")][VR]
    P(c,400,AH,t,ex("shock",look=(.8,.6),mo=.4,sho=1),s=1.36,y=1420,blink=False,lean=-.05,**a);wood(c,640,925,520,44,hx("8a5a34"),0,3);c.rectangle(640,925,520,44);c.set_source_rgb(*LN);c.set_line_width(8);c.stroke()
    for x in(690,1072):wood(c,x,969,38,200,hx("7a4e2c"),1,3);c.rectangle(x,969,38,200);c.set_source_rgb(*LN);c.set_line_width(8);c.stroke()
    zdela(c,900,768,1.42,1.3,1.0)
    lik.TX.append(("12 VIKINGS",1240,130,190,t,-1,YL,0));lik.TX.append(("1 WASHING BOWL",1240,300,128,t,-1,RED,0));return LT((.92,.82,.80),[(960,600,1000,(.40,.28,.14),0)],.30)
CAM[0]=lambda i,t,u,d:(1,960,540,0,0,0);SCENE[0]=sc;SH[:]=[0.]
cv2.imwrite("thumb.jpg",cv2.resize(frame(1.3),(1280,720),interpolation=3),[1,93])
