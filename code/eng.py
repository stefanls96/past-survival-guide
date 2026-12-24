import film as f,json,sys,subprocess,random,math,cv2,numpy as np,cairocffi as C
from film import *
W,H=1080,1920;f.W,f.H=W,H;M=json.load(open("vo.json"))
END=M[-1]["e"]+1.0;N=int(END*30)
def setup(TXT,merges=()):
    for i,a,b,n in merges:
        W_=M[i]["w"]
        for q in range(len(W_)-1):
            if W_[q][0]==a and W_[q+1][0]==b:W_[q:q+2]=[[n,W_[q][1]]];break
    f.M=M;CH.clear()
    for m,T in zip(M,TXT):
        ws=T.split();assert len(ws)==len(m["w"]),(T,m["w"]);q=[]
        for i,(a,(_,ts)) in enumerate(zip(ws,m["w"])):
            q.append((a.upper(),ts));last=i+1==len(ws);n=len(" ".join(x for x,_ in q))
            if last or a[-1] in ".?!:" or a[-1]=="," and n>7 or n+1+len(ws[i+1])>(26 if i+2==len(ws) else 19):CH.append([q[0][1],m["e"]+.25 if last else m["w"][i+1][1],q]);q=[]
CH=[];w=wt
r0=random.Random(4);f.STAR[:]=[(r0.random()*W,r0.random()*900,r0.random()*2.6+1.2,r0.random()*6) for _ in range(110)]
def grad(c,st,x0=0,y0=0,x1=0,y1=1920,rect=(-60,-60,1200,2040)):
    g=C.LinearGradient(x0,y0,x1,y1);[g.add_color_stop_rgba(p,*k,1) for p,k in st];c.set_source(g);c.rectangle(*rect);c.fill()
YL=hx("ffdf7a");OR=(1,.82,.45);RED=hx("ef5b43");GR=hx("7fcf7f");CR=(1,.95,.82)
HOOD=hx("3f5a7a");HB=hx("6b4a2f");TUN=hx("9a4a3a")
TX=[];L=lambda s,x,y,z,t,t0,col=CR,t1=99,rot=0:TX.append((s,x,y,z,t,t0,col,rot)) if t0<t<t1 else None
def shadow(c,x,y,rx,ry=26,a=.35):
    c.save();c.translate(x,y);c.scale(rx,ry);g=C.RadialGradient(0,0,.2,0,0,1);g.add_color_stop_rgba(0,0,0,.05,a);g.add_color_stop_rgba(1,0,0,.05,0);c.set_source(g);c.arc(0,0,1,0,2*pi);c.fill();c.restore()
def mk_room(fl,win,seed,wall=("4a3b4a","7a5748"),beams=True):
    s,c=surf();grad(c,[(0,hx(wall[0])),(1,hx(wall[1]))],0,0,0,fl);r=random.Random(seed)
    for _ in range(60):
        x,y=r.random()*W,r.random()*fl;c.set_source_rgba(0,0,0,.05);c.rectangle(x,y,60+r.random()*170,6+r.random()*9);c.fill()
    if beams:
        for x in(60,1020):rr(c,x-36,-20,72,fl+20,6,hx("5b3a2c"));[line(c,[(x-14+q*13,60+q*90),(x-14+q*13,fl-120-q*70)],4,hx("472c22")) for q in range(3)]
        rr(c,-20,150,W+40,70,6,hx("6b4532"));[line(c,[(80+q*330,172+q*8),(300+q*330,174+q*8)],4,hx("4c2f24")) for q in range(3)]
        for q in(-1,1):poly(c,[(540+q*444,222),(540+q*444,400),(540+q*404,400),(540+q*290,222)],hx("5b3a2c"))
    if win:
        x,y,w,h=win;rr(c,x-24,y-24,w+48,h+48,10,hx("5b3a2c"));grad(c,[(0,hx("16204a")),(1,hx("4a5a96"))],0,y,0,y+h,(x,y,w,h))
        for _ in range(12):c.set_source_rgba(1,1,.9,.9);c.arc(x+r.random()*w,y+r.random()*h*.7,2+r.random()*2,0,2*pi);c.fill()
        ell(c,x+w*.68,y+h*.32,38,38,hx("f6efcf"),0);line(c,[(x+w/2,y),(x+w/2,y+h)],14,hx("4b3029"));line(c,[(x,y+h/2),(x+w,y+h/2)],14,hx("4b3029"))
    grad(c,[(0,hx("7a5a3e")),(1,hx("4d3628"))],0,fl,0,H,(0,fl,W,H-fl));line(c,[(-9,fl),(W+9,fl)],9)
    for _ in range(int((H-fl)/3)):
        y=fl+14+r.random()**.8*(H-fl);x=r.random()*W;k=.6+1.1*(y-fl)/(H-fl);line(c,[(x,y),(x+r.randint(-60,60)*k,y+r.randint(-10,10)*k)],5*k,r.choice([hx("b89657"),hx("a07d4e"),hx("c9ab6a"),hx("8a6c40")]))
    s.flush();return s
ROOM=mk_room(1130,(650,330,240,280),2);HALL=mk_room(1180,None,5,("6a4634","a06a45"))
def pt(c,s):c.set_source_surface(s,0,0);c.paint()
def flea(c,x,y,s,t,seed=0,look=0,sm_=1,rot=0,arms=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);B=hx("8a4a2a");k=sin(t*9+seed)*6
    for q,(a,b) in enumerate(((-34,26),(-4,34),(26,30))):limb(c,[(a,b),(a-26,b+34+k*(q-1)*.4),(a+2,b+62)],7,hx("5e2f1b"))
    if arms:[limb(c,[(44,4),(74,-18-10*sin(t*8+q)-q*26),(96,-44-14*sin(t*8+q)-q*26)],7,hx("5e2f1b")) for q in(0,1)]
    ell(c,0,0,74,54,B,8)
    c.save();c.new_path();c.save();c.scale(70,50);c.arc(0,0,1,0,2*pi);c.restore();c.clip()
    for q in(-46,-22,2):c.new_path();c.arc(q-40,0,62,-1.1,1.1);c.set_source_rgba(*hx("5e2f1b"),.8);c.set_line_width(7);c.stroke()
    ell(c,-14,-34,40,12,(1,1,1),0,.22);c.restore()
    ell(c,56,-16,36,34,hx("a35a35"),7);[line(c,[(58+q*14,-46),(66+q*24,-78+5*sin(t*7+q+seed))],6) for q in(-1,1)]
    for q in(-1,1):ell(c,56+q*14,-22,12,14,(1,1,1),4);ell(c,56+q*14+look*4,-20,5,7,INK,0)
    if sm_:c.new_path();c.arc(58,-8,13,.15*pi,.85*pi);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
    c.restore()
def rat(c,x,y,s,t,fl=1,col="8b8794",cheese=0,seed=0):
    c.save();c.translate(x,y);c.scale(s*fl,s);K=hx(col);q=sin(t*8+seed)
    c.new_path();c.move_to(-110,20);c.curve_to(-190,40,-200,-40,-250-10*q,-20+22*q);c.set_source_rgb(*INK);c.set_line_width(20);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke_preserve();c.set_source_rgb(*hx("e0a09a"));c.set_line_width(10);c.stroke()
    c.new_path();c.move_to(-125,50);c.curve_to(-150,-70,-20,-110,50,-60);c.curve_to(110,-40,150,0,160,24);c.curve_to(130,54,60,56,-125,50);c.close_path();fs(c,K,8)
    ell(c,22,-68,32,36,K,8);ell(c,22,-66,17,20,hx("e0a09a"),0);ell(c,78,-22,13,15,(1,1,1),5);ell(c,82,-20,6,8,INK,0);ell(c,160,20+2*q,11,9,hx("e88f8f"),5)
    [line(c,[(142,26+j*7),(190,14+j*15+3*q)],3) for j in(0,1,2)];[ell(c,z,54,20,9,hx("e0a09a"),5) for z in(-70,40)]
    if cheese:poly(c,[(128,20),(212,-6),(212,52),(128,52)],hx("ffd257"),7);[ell(c,a,b,7,7,hx("d9a52f"),0) for a,b in((160,36),(192,18),(188,42))]
    c.restore()
def candle(c,x,y,t,s=1):
    glow(c,x,y-40*s,300*s,hx("ffa23a"),.5);rr(c,x-13*s,y-30*s,26*s,72*s,6,hx("f4ead0"),6);flame(c,x,y-32*s,.62*s,t);ell(c,x,y+44*s,40*s,12*s,hx("7c8592"),6)
def bump(c,xs,y,h,col,w=880,x0=540,t=0):
    c.new_path();c.move_to(x0-w/2,y+300);c.line_to(x0-w/2,y+20)
    for i in range(45):
        x=x0-w/2+w*i/44;c.line_to(x,y+20-sum(k*math.exp(-((x-a)/95)**2) for a,k in xs)*(1+.05*sin(t*2)))
    c.line_to(x0+w/2,y+300);c.close_path();fs(c,col,9)
def bed(c,y,t,P,x0=540,w=900,col="8c3f3f"):
    shadow(c,x0,y+345,w*.62,46,.5);rr(c,x0-w/2,y-330,w,330,34,hx("7b5236"),9);rr(c,x0-w/2+34,y-296,w-68,250,22,hx("65422c"),6)
    for q in(-1,1):rr(c,x0+q*(w/2-6)-30,y-380,60,720,16,hx("8a5d3d"),9);ell(c,x0+q*(w/2-6),y-392,36,34,hx("9a6b46"),8)
    for q in(-1,0,1):rr(c,x0+q*w*.3-w*.145,y-150,w*.29,150,46,hx("efe3c8"),8)
    for j,p in enumerate(P):
        o=dict(p);x=o.pop("x");s=o.pop("s",1.15);dy=o.pop("dy",0);head(c,x,y-85+dy+4*sin(t*2+j),s,t,seed=j*3+1,cap=True,**o)
    bump(c,[(p["x"],70) for p in P],y+40,0,hx(col),w-50,x0,t)
    c.save();c.rectangle(x0-w/2+30,y+90,w-60,250);c.clip()
    for q in range(-4,5):line(c,[(x0+q*105,y+80),(x0+q*118,y+345)],9,hx("a65a4c"))
    for q in(150,235):line(c,[(x0-w/2,y+q),(x0+w/2,y+q)],9,hx("a65a4c"))
    c.restore()
    c.new_path();n=45
    for i in range(n):
        x=x0-(w-50)/2+(w-50)*i/(n-1);c.line_to(x,y+34-sum(62*math.exp(-((x-p["x"])/95)**2) for p in P))
    c.set_source_rgb(*INK);c.set_line_width(52);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(*hx("f4ead4"));c.set_line_width(38);c.stroke()
    rr(c,x0-w/2-6,y+318,w+12,50,14,hx("8a5d3d"),9)
A1=dict(hood=hx("3f6a5a"),beard=hx("2f2624"),skin=hx("e3b088"));A2=dict(hood=hx("a8762f"),skin=hx("f0cfae"));HE=dict(hood=HOOD,beard=HB)
def hero(c,x,y,s,t,**k):
    shadow(c,x,y+222*s,130*s,24*s,.5);body(c,x,y,s,t,TUN,**{**dict(hood=HOOD,beard=HB),**k})
def keeper(c,x,y,s,t,arm,mouth="smile",look=-.6,brow=0):
    shadow(c,x,y+222*s,160*s,26*s,.5);body(c,x,y,s,t,hx("5f7a5c"),0,arm,seed=2,hood=hx("d9c9a4"),beard=hx("b0703a"),mouth=mouth,look=look,cap=True,brow=brow)
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-40,20),(40,20),(62,140),(-62,140)],hx("efe6d2"),6);line(c,[(-40,20),(-30,-24)],8,hx("efe6d2"));line(c,[(40,20),(30,-24)],8,hx("efe6d2"));c.restore()
def horse(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);K=hx("a5673f");b=5*sin(t*2);c.translate(0,b)
    poly(c,[(-60,175),(-90,20),(20,-60),(170,60),(190,175)],K,9)
    c.new_path();c.move_to(30,-190);c.curve_to(130,-150,200,-40,190,120);c.line_to(120,90);c.curve_to(110,0,70,-60,20,-100);c.close_path();fs(c,hx("4a2a1e"),8)
    [poly(c,[(q-24,-150),(q-6,-225),(q+22,-150)],K,8) for q in(-28,42)]
    c.new_path();c.move_to(-60,-150);c.curve_to(-20,-190,60,-180,72,-120);c.curve_to(76,-40,50,40,20,96);c.curve_to(-10,140,-90,140,-108,90);c.curve_to(-110,20,-80,-80,-60,-150);c.close_path();fs(c,K,9)
    ell(c,-50,92,58,44,hx("d9a47c"),7);[ell(c,-50+q*24,84,8,11,INK,0) for q in(-1,1)]
    line(c,[(-80,112+4*sin(t*7)),(-22,112-4*sin(t*7))],6)
    for q in(-36,38):
        o=(t*.8)%2.9>.14
        ell(c,q,-88,18,21,(1,1,1),6) if o else line(c,[(q-16,-86),(q+16,-86)],7)
        if o:ell(c,q-6,-84,8,11,INK,0)
    poly(c,[(-20,-196),(40,-190),(20,-110),(4,-130),(-8,-104)],hx("4a2a1e"),7);c.restore()
Q=4;yy,xx=np.mgrid[0:H//Q,0:W//Q].astype(np.float32)*Q
def light(Ls,amb,t):
    m=np.full(yy.shape,amb,np.float32)
    for j,(x,y,r,k) in enumerate(Ls):d=np.sqrt((xx-x)**2+(yy-y)**2)/r;m+=(k*(1+.035*sin(t*11+j)+.025*sin(t*23)))*np.exp(-(d*1.45)**2)
    m=np.clip(m,0,1.12);b=np.dstack([np.minimum(1.1,m*.80+.20*np.minimum(1,amb+.25)),m*.95+.02,m]);return cv2.resize((np.clip(b,0,1.15)*200).astype(np.uint8),(W,H),interpolation=1)
sf,cx=surf()
def words(c,q,t,y=1465):
    c.select_font_face("Lilita One");z=88;c.set_font_size(z);s=" ".join(a for a,_ in q);tw=c.text_extents(s)[4]+.09*z*(len(q)-1)
    if tw>960:z*=960/tw;c.set_font_size(z);tw=960
    x=W/2-tw/2;sp=c.text_extents(" ")[4]+.09*z
    for j,(a,ts) in enumerate(q):
        on=ts-.05<=t and (j+1==len(q) or t<q[j+1][1]-.05);wd=c.text_extents(a)[4];k=1+(.09*(1-cl((t-ts)/.18)) if on else 0);txt(c,a,x+wd/2,y,z,YL if on else (1,1,1),k=k);c.set_font_size(z);x+=wd+sp
SH=[];scene=None
def frame(t):
    i=sum(t>=k for k in SH)-1;u=t-SH[i];d=(SH+[END])[i+1]-SH[i];TX.clear()
    pz=(.07*(1-ez(u/.22)) if i else 0);z=1.01+.05*u/d+pz
    cx.identity_matrix();cx.translate(W/2,900);cx.scale(z,z);cx.translate(-W/2,-900);Ls,amb=scene(cx,i,t);sf.flush()
    a=arr(sf);b=cv2.multiply(a[:,:,:3].copy(),light(Ls,amb,t),scale=1/200.);a[:,:,:3]=b;sf.mark_dirty();cx.identity_matrix()
    for s,x,y,zz,tt,t0,col,rot in TX:
        if s=="SNOW":snow(cx,tt,.85);continue
        if s=="LINE":line(cx,[(x,y),(zz,y-10)],52);line(cx,[(x,y),(zz,y-10)],32,col);continue
        if s=="X":
            k=bk(cl((tt-t0)/.3)) if tt>t0 else 0
            if k>0:
                cx.save();cx.translate(x,y);cx.scale(zz*k,zz*k)
                for w_,cc in((56,INK),(34,RED)):line(cx,[(-120,-120),(120,120)],w_,cc);line(cx,[(120,-120),(-120,120)],w_,cc)
                cx.restore()
            continue
        if s=="✓":
            px,py=col;k=bk((tt-t0)/.3)
            if k>0:cx.save();cx.translate(px,py);cx.scale(k,k);line(cx,[(-34,2),(-8,30),(40,-34)],36);line(cx,[(-34,2),(-8,30),(40,-34)],19,GR);cx.restore()
            continue
        cx.save();cx.translate(x,y);cx.rotate(rot);txt(cx,s,0,0,zz,col,1,bk((tt-t0)/.3) if t0>=0 else 1);cx.restore()
    for a0,b0,q in CH:
        if a0-.06<=t<b0-.06:words(cx,q,t);break
    sf.flush();return cv2.cvtColor(arr(sf),cv2.COLOR_BGRA2RGB)
def enc(a,b,o):
    p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p tmp_{o}",shell=True,stdin=subprocess.PIPE)
    for i in range(a,min(b,N)):p.stdin.write(frame(i/30).tobytes())
    p.stdin.close();assert p.wait()==0;import os;os.rename("tmp_"+o,o)
def main(sc,sh):
    global scene;scene=sc;SH[:]=sh
    if sys.argv[1]=="s":
        T=[float(x) for x in sys.argv[2:]] or [0]+[SH[i]+((SH+[END])[i+1]-SH[i])*.85 for i in range(len(SH))];r=[cv2.resize(frame(t),(405,720),interpolation=3) for t in T]
        while len(r)%4:r.append(r[0]*0)
        for k in range(0,len(r),8):cv2.imwrite(f"st{k//8}.jpg",cv2.cvtColor(np.vstack([np.hstack(r[j:j+4]) for j in range(k,min(k+8,len(r)),4)]),cv2.COLOR_RGB2BGR))
        print(END,N,[round(x,1) for x in SH])
    else:enc(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
