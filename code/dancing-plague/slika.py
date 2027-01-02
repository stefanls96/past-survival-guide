"""thumbnail: python3 slika.py -> thumb.jpg"""
from stvari import *
lik.G.END=5;lik.G.CH=[]
def sc(c,i,t):
    B(c,"trgN");c.rectangle(-100,-100,2200,1300);c.set_source_rgba(.10,.0,.10,.45);c.fill();soft(c,700,640,760,330,(.95,.22,.10),.75)
    for m,(x,j,v) in enumerate(((90,7,0),(290,4,4),(490,1,0),(690,2,1),(1150,5,0))):                    # dark dancers against the red light
        c.push_group();igra(c,x,NAR[j],t+m*.31,v=v,s=.56,y=880,seed=m,shad=0);g=c.pop_group();c.set_source_rgb(.07,.02,.09);c.mask(g)
    c.rectangle(-100,800,2200,400);c.set_source_rgba(.04,.01,.06,.55);c.fill()
    igra(c,930,dict(TROF,skin=mix(S1,hx("c8c0c8"),.45)),t,ex("shock",look=(0,0),mo=.35,lid=.05),v=0,s=.86,y=1040,seed=1,blink=False,shad=0)
    P(c,1540,HANS,t,ex("shock",look=(-.9,.5),mo=.9,sho=1),s=1.50,y=1600,blink=False,seed=3,la=(-196,70),ra=(200,70),lh="mah",rh="mah",lean=.03)
    lik.TX.append(("CAN'T",420,170,240,t,-1,(1,1,1),-.03));lik.TX.append(("STOP",420,420,270,t,-1,RED,-.03));return LT((.78,.66,.80),[(1480,480,800,(.34,.20,.12),0),(620,500,500,(.36,.14,.08),0)],.34)
CAM[0]=lambda i,t,u,d:(1,960,540,0,0,0);SCENE[0]=sc;SH[:]=[0.]
cv2.imwrite("thumb.jpg",cv2.resize(frame(1.3),(1280,720),interpolation=3),[1,93])
