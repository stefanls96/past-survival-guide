import sys;sys.path.insert(0,"..")
from eng import *
SUIT=hx("3f4f6b");HAT=hx("6a5140");HAIR=hx("2b2024")
def hat(c,x,y,s,col=HAT,band="2b2024"):
    c.save();c.translate(x,y);c.scale(s,s)
    c.new_path();c.move_to(-70,-50);c.curve_to(-72,-130,-40,-142,0,-122);c.curve_to(40,-142,72,-130,70,-50);c.close_path();fs(c,col,8)
    poly(c,[(-71,-76),(71,-76),(71,-50),(-71,-50)],hx(band),6)
    c.new_path();c.move_to(-118,-44);c.curve_to(-60,-70,60,-70,118,-44);c.curve_to(60,-22,-60,-22,-118,-44);c.close_path();fs(c,col,8);c.restore()
def glasses(c,x,y,s,look=0):
    c.save();c.translate(x,y);c.scale(s,s)
    for q in(-1,1):c.new_path();c.arc(q*28+look*9,-13,25,0,2*pi);c.set_source_rgba(.8,.93,1,.22);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    line(c,[(-4+look*9,-14),(4+look*9,-14)],6);c.restore()
def tash(c,x,y,s,look=0):
    c.save();c.translate(x+look*8*s,y);c.scale(s,s);c.new_path();c.move_to(0,27);c.curve_to(-12,20,-36,26,-40,38);c.curve_to(-26,40,-10,38,0,33);c.curve_to(10,38,26,40,40,38);c.curve_to(36,26,12,20,0,27);c.close_path();fs(c,HAIR,4);c.restore()
def spy(c,x,y,s,t,look=0,mouth="smile",brow=0,arm=None,arm2=None):
    c.save();c.translate(x,y);c.scale(s,s);c.translate(0,3*sin(t*2))
    poly(c,[(-62,-10),(62,-10),(100,40),(120,250),(-120,250),(-100,40)],SUIT,9)
    poly(c,[(-26,-12),(26,-12),(0,96)],hx("f4efe4"),6);poly(c,[(-9,4),(9,4),(14,70),(0,92),(-14,70)],hx("b5423a"),5)
    for q in(-1,1):poly(c,[(q*26,-14),(q*58,-8),(q*44,48),(q*2,104)],hx("4d6083"),6)
    for a,q in((arm,1),(arm2,-1)):
        if a:limb(c,[(q*84,46),(q*128,130),a],34,SUIT);ell(c,*a,24,22,SK,6)
    c.restore()
    head(c,x,y-88*s+3*sin(t*2),s,t,hood=HAIR,look=look,mouth="flat" if mouth=="smile" else mouth,brow=brow,seed=1,cap=True)
    yy_=y-88*s+3*sin(t*2)
    c.save();c.translate(x,yy_);c.scale(s,s)
    for q in(-1,1):ell(c,q*72,2,12,18,SK,6);rr(c,q*70-7,-34,14,32,4,HAIR,5)
    c.restore();glasses(c,x,yy_,s,look);tash(c,x,yy_,s,look);hat(c,x,yy_,s)
def mk(board=1):
    s,c=surf();grad(c,[(0,hx("e9c27a")),(1,hx("c9824f"))],0,0,0,1250)
    r=random.Random(3)
    for x in range(-20,W,90):c.set_source_rgba(1,1,1,.06);c.rectangle(x,0,45,1250);c.fill()
    # window: Lisbon roofs, sea, sun
    x,y,w,h=70,560,340,430;rr(c,x-26,y-26,w+52,h+52,10,hx("7a4a34"),9);grad(c,[(0,hx("7fd0e8")),(1,hx("fbe3b0"))],0,y,0,y+h,(x,y,w,h))
    c.save();c.rectangle(x,y,w,h);c.clip();ell(c,x+250,y+100,44,44,hx("fff2b8"),0);c.set_source_rgb(*hx("3f8fb5"));c.rectangle(x,y+250,w,200);c.fill()
    for i,(a,b,k) in enumerate([(-20,300,130),(90,260,110),(180,310,120),(280,270,110)]):
        rr(c,x+a,y+b,k,260,2,hx(["f7ead2","f2c9b0","fbf3e2","e9d2a0"][i]),7);poly(c,[(x+a-14,y+b),(x+a+k/2,y+b-52),(x+a+k+14,y+b)],hx("d2603f"),7)
        for q in(0,1):rr(c,x+a+20+q*48,y+b+34,24,38,2,hx("4a6a86"),5)
    c.restore();line(c,[(x+w/2,y),(x+w/2,y+h)],13,hx("7a4a34"));line(c,[(x,y+h/2),(x+w,y+h/2)],13,hx("7a4a34"))
    if not board:s.flush();return s
    # board with invented agents
    bx,by,bw,bh=470,470,560,560;rr(c,bx,by,bw,bh,10,hx("b98a58"),12);[ell(c,bx+20+r.random()*(bw-40),by+20+r.random()*(bh-40),4,3,hx("96693f"),0) for _ in range(70)]
    P=[]
    for i in range(9):
        px=bx+105+(i%3)*175;py=by+100+(i//3)*178;P.append((px,py))
    for a,b in((0,4),(4,2),(4,7),(3,4),(8,4)):line(c,[P[a],P[b]],5,hx("c9402f"))
    for i,(px,py) in enumerate(P):
        c.save();c.translate(px,py);c.rotate(r.uniform(-.09,.09));rr(c,-62,-72,124,144,4,hx("fdf8ea"),6);c.set_source_rgb(*hx(["a9c7d9","e8b8a0","b9d3a4"][i%3]));c.rectangle(-50,-60,100,96);c.fill()
        c.set_dash([9,7]);c.new_path();c.arc(0,-22,22,0,2*pi);c.set_source_rgb(*INK);c.set_line_width(5);c.stroke();c.new_path();c.arc(0,36,36,pi,0);c.stroke();c.set_dash([])
        txt(c,"?",0,-8,40,(1,1,1));line(c,[(-34,52),(34,52)],5,hx("9a8a78"));ell(c,0,-70,9,9,RED,5);c.restore()
    s.flush();return s
BG=mk();BG0=mk(0)
def desk(c,y):
    grad(c,[(0,hx("8a5636")),(1,hx("4b2b20"))],0,y,0,H,(-60,y,1200,H-y+60));rr(c,-60,y-22,1200,56,8,hx("a86c44"),10)
    for q in range(5):line(c,[(-20+q*260,y+90+q%2*70),(170+q*260,y+94+q%2*70)],5,hx("6b3f2a"))
def book(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-104,-140,216,284,8,hx("f4ead4"),9);rr(c,-116,-148,216,284,10,hx("b5342f"),9);line(c,[(-92,-140),(-92,130)],6,hx("7d1f20"))
    txt(c,"VISIT",6,-74,50,YL);txt(c,"ENGLAND",6,-18,44,(1,1,1));rr(c,-52,22,24,74,3,hx("f4ead4"),5);poly(c,[(-58,22),(-40,-2),(-22,22)],hx("f4ead4"),5);ell(c,-40,44,9,9,(1,1,1),4);line(c,[(-18,96),(76,96)],6,hx("f4ead4"));line(c,[(-10,78),(66,78)],6,hx("f4ead4"));c.restore()
def paper(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-120,-80,240,160,4,hx("fffaf0"),7);txt(c,"TOP SECRET",-50,-46,22,RED,al=0)
    for q in range(3):line(c,[(-92,0+q*26),(88-q*40,0+q*26)],5,hx("7f7a86"))
    c.restore()
def shot(c,t):
    pt(c,BG);shadow(c,420,1230,300,40,.4);Y=1215
    spy(c,400,1000,1.45,t,look=.75,mouth="smile",brow=-.7,arm=None,arm2=None);desk(c,Y)
    paper(c,590,1300,1.15,-.05);book(c,190,1300,.95,-.12)
    # writing arm over desk
    limb(c,[(515,1080),(615,1190),(690,1310)],48,SUIT);ell(c,698,1322,34,31,SK,7);line(c,[(690,1332),(755,1237)],20);line(c,[(690,1332),(755,1237)],10,hx("ffd257"))
    ell(c,905,1270,74,22,hx("f4ead4"),7);rr(c,858,1200,94,66,16,hx("f4ead4"),7);ell(c,905,1202,46,13,hx("4a2a1e"),6);c.new_path();c.arc(958,1230,20,-1.3,1.3);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
if __name__=="__main__":
    t=1.0;cx.identity_matrix();shot(cx,t);sf.flush();a=arr(sf);b=cv2.multiply(a[:,:,:3].copy(),light([(330,760,1100,.62),(560,1200,700,.25)],.58,t),scale=1/200.);a[:,:,:3]=b;sf.mark_dirty()
    txt(cx,"27 AGENTS",540,235,150,YL);txt(cx,"ZERO ARE REAL",540,370,104,OR)
    words(cx,[("NOT",0),("ONE",.4),("OF",.7),("THEM",.95),("EXISTS",9)],t,1560);sf.flush()
    cv2.imwrite("Spijun probna slika.png",cv2.cvtColor(arr(sf),cv2.COLOR_BGRA2BGR))
