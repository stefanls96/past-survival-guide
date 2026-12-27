"""places, things and people of the Viking diary"""
import sys;sys.path.insert(0,"../lik")
from siroko import *
import lik
GY=950;INKK=hx("2a2028");LN=hx("3a2618")
# ---------------------------------------------------------------- people
AHS=hx("cf9a6c");CRN=hx("2c2222")
AH=folk(AHS,CRN,hx("2f7d7a"),top="tunic",hem=716,hat="turban",hcol=hx("f2e8d2"),beard=CRN,trous=1,leg=hx("d8cbb0"),boot=hx("6a4228"),belt=hx("a8622e"),iris=hx("5a3420"),collar=hx("e8c87a"))
AHW=dict(AH,fat=1.62,col=hx("8a6242"),mantle=hx("6e4a34"),hat="krzno",hcol=hx("9a6a44"),krzcol=hx("d8c4a4"),clk=430)
AHN=dict(AH,col=hx("f0e8d8"),hem=690,collar=hx("d8ccb4"))
STAR=folk(AHS,hx("c8c0b8"),hx("8a5a9a"),hem=720,hat="turban",hcol=hx("e8d8a8"),beard=hx("d8d0c8"),trous=1,leg=hx("d8cbb0"),boot=hx("6a4228"),iris=hx("5a3420"),long=.8,fat=1.1)
HAL=folk(hx("d8a478"),CRN,hx("b8862e"),hem=740,hat="turban",hcol=hx("f8f2e2"),dragulj=1,beard=CRN,mantle=hx("7a2a3a"),clk=520,trous=1,leg=hx("d8cbb0"),boot=hx("8a5a28"),iris=hx("4a3020"))
DV=[folk((AHS,hx("d8a478"),hx("b88458"))[j%3],CRN,hx(("4a6a9a","9a4a42","5a8a5a","b8904a")[j%4]),hem=716,hat="turban",hcol=hx(("e8e0d0","d8b878","c8d8e0","e8c8b8")[j%4]),beard=CRN if j!=1 else hx("8a8078"),trous=1,leg=hx("d8cbb0"),boot=hx("6a4228"),iris=hx("5a3420"),bulb=j==2) for j in range(4)]
VOD=folk(hx("dba878"),hx("3a2a20"),hx("b5713a"),hem=650,hat="krzno",hcol=hx("8a4a34"),krzcol=hx("5a4030"),must=hx("3a2a20"),mw=1.6,trous=1,leg=hx("6a5040"),boot=hx("4a3224"),iris=hx("5a3a20"))
KR=folk(S1,hx("a8522a"),hx("a83238"),hem=700,hat="krzno",hcol=hx("8a2a34"),kruna=1,krzcol=hx("f0e8dc"),beard=hx("b0582c"),long=1.0,fat=1.5,mantle=hx("5a3a6a"),clk=500,trous=1,leg=hx("6a4a3a"),boot=hx("4a3224"),bulb=1,belt=hx("d8a840"),iris=hx("4a7a5a"))
_vk=lambda s,h,col,**k:folk(s,hx(h),hx(col),hem=560,hat="short",pletenice=1,beard=hx(h),long=.9,trous=1,leg=hx("5a4c40"),boot=hx("4a3424"),fat=1.16,must=hx(h),mw=1.4,iris=hx("5a90b8"),**k)
VK=[_vk(S1,"e0b458","6a7a4a"),_vk(S3,"c8602c","4a6a86",bulb=1),_vk(S1,"d89a48","8a4a3a",freck=1),_vk(S3,"ecd08a","6a5a7a"),_vk(S2,"a8582a","7a6a3c"),_vk(S1,"c8a050","3f6a62",bulb=1)]
ZEN=folk(S3,hx("e4bc68"),hx("7a4a62"),top="dress",fem=1,hat="short",pletenice=1,w=.94,iris=hx("5a90b8"),boot=hx("4a3424"))
DEV=folk(S3,hx("d8b070"),hx("e4dccb"),top="dress",fem=1,hat="short",pletenice=1,w=.92,iris=hx("6a8a9a"),boot=hx("6a5040"),es=1.06)
ROB=dict(DEV,col=hx("9a8a70"),hair=hx("8a5a34"))
BAB=folk(S2,hx("b8b0ac"),hx("3a3440"),top="dress",fem=1,hat="hood",hcol=hx("2e2a36"),mantle=hx("2e2a36"),iris=hx("8a9aa4"),boot=hx("2a2028"))
NOM=[folk(hx("d8a070"),hx("2c2220"),hx(("8a5a3a","6a6a4a","9a7a4a")[j]),hem=640,hat="krzno",hcol=hx(("6a4a34","5a5a44","7a4a34")[j]),krzcol=hx(("4a3428","8a7a60","3a2c24")[j]),must=hx("2c2220"),mw=1.5,trous=1,leg=hx("5a4636"),boot=hx("3a2a20"),fat=1.1) for j in range(3)]
IRA=folk(S2,hx("4a3a32"),hx("5a5248"),top="suit",hat="fedora",hcol=hx("4a4440"),must=hx("4a3a32"),glass=1,trous=1,leg=hx("4a4440"),boot=hx("2a2228"),tie=hx("7a3a32"))
def P(c,x,who,t,F,s=.76,y=GY,**k):person(c,x if callable(x) or isinstance(x,tuple) else (x,y),s,who,t,F,**k)
hd=lambda x,s=.76,y=GY:(x,y-800*s)                     # middle of the head
# ---------------------------------------------------------------- things
def zdela(c,x,y,s,t,mut=.5,bubl=1):
    """the bowl: clean water at 0, very bad at 1"""
    c.save();c.translate(x,y);c.scale(s,s);w=hx("a8703c");wt_=mix(hx("a8dcea"),hx("8a9a4a"),mut)
    obj(c,lambda:(path(c,[(-150,0),(-140,70,-80,112,0,112),(80,112,140,70,150,0)]),c.close_path()),w,LN,6,lambda:(soft(c,-90,70,90,50,shc(w,.6),.95),soft(c,60,40,60,20,lic(w,.6),.7),tap(c,[(-140,34),(0,56),(140,34)],7,shc(w,.6),.7,1,1)));obj(c,lambda:E(c,0,0,152,40),lic(w,.2),LN,6);c.save();c.new_path();E(c,0,2,134,31);c.clip();c.rectangle(-150,-40,300,80);c.set_source_rgb(*wt_);c.fill();soft(c,40,14,90,16,shc(wt_,.4),.8);soft(c,-50,-10,60,8,(1,1,1),.6)
    if mut>.2:
        for j in range(int(26*mut)):r_=random.Random(j);X=r_.uniform(-118,118)+8*sin(t*1.3+j);Y=r_.uniform(-20,22);k=3+7*r_.random();c.new_path();E(c,X,Y,k*1.5,k*.7);c.set_source_rgba(*hx(("e4e4a8","c8d490","6a6a34","f0ecc8")[j%4]),.85);c.fill()
        [tap(c,[(a+6*sin(t+a),b),(a+20,b+6),(a+42,b-2)],3,hx("e0b458"),.9,1,1) for a,b in((-90,4),(-10,-10),(50,10),(-50,16))]
    c.restore()
    if bubl and mut>.5:
        for j in range(4):h=(t*.7+j/4)%1;c.new_path();E(c,-90+j*58,-6-26*h,9*(1-h*.4),9*(1-h*.4));c.set_source_rgba(*lic(wt_,.4),.8*(1-h));c.fill_preserve();c.set_source_rgba(*shc(wt_,.6),.8*(1-h));c.set_line_width(3);c.stroke()
        for j in range(3):h=(t*.4+j/3)%1;tap(c,[(-60+j*60,-30-90*h),(-46+j*60+14*sin(t*3),-60-90*h),(-64+j*60,-92-90*h)],8,hx("9aa84a"),.55*sin(pi*h),.2,.2)
    c.restore()
def oci(c,x,y,s,q,t,lx=0,ly=0,bl=0):
    """two eyes that come up out of the dirty water; call right after zdela with the same x,y,s. q 0-1 how far up, bl 0-1 closed"""
    if q<=0:return
    c.save();c.translate(x,y);c.scale(s,s);g=hx("8a9a4a");dk=hx("2c3214")
    for j in(1,.6):c.new_path();E(c,0,6,(74+26*sin(t*2)*.3)*q/j*.9,13*q/j*.9);c.set_source_rgba(*lic(g,.45),.7);c.set_line_width(3);c.stroke()
    for h in(-1,1):
        c.save();c.new_path();c.rectangle(-150,-140,300,140+8);c.clip();X,Y=h*31,34-52*q+1.5*sin(t*3+h)
        obj(c,lambda:E(c,X,Y,29,31),hx("fbf6da"),dk,5,lambda:soft(c,X-14,Y+20,34,14,hx("b8b878"),.8))
        c.new_path();E(c,X+10*lx,Y+10*ly,11,13);c.set_source_rgb(*hx("a83a2a"));c.fill();c.new_path();E(c,X+10*lx,Y+10*ly,6,9);c.set_source_rgb(.06,.04,.05);c.fill();c.new_path();E(c,X+10*lx-4,Y+10*ly-6,3.4,3.4);c.set_source_rgb(1,1,1);c.fill()
        c.save();c.new_path();E(c,X,Y,29,31);c.clip();c.rectangle(X-40,Y-40,80,16+62*bl);c.set_source_rgb(*g);c.fill();tap(c,[(X-32,Y-24+62*bl),(X,Y-20+62*bl),(X+32,Y-24+62*bl)],5,dk,1,1,1);c.restore();c.new_path();E(c,X,Y,29,31);c.set_source_rgb(*dk);c.set_line_width(5);c.stroke();c.restore()
        for m in range(3):h_=(t*.5+m/3+h*.2)%1;tap(c,[(X-20+m*18,Y-26),(X-20+m*18,Y-20+14*h_)],6,lic(g,.2),.9*q,1,.6)
        c.new_path();E(c,X,9,34*q,6*q);c.set_source_rgba(*mix(g,(1,1,.8),.2),.95);c.fill()
    c.restore()
def brod(c,x,y,s,t,jed=1,st=1,fl=1,rot=0,senk=0):
    """a Viking ship; y is the water line"""
    c.save();c.translate(x,y);c.scale(fl*s,s);c.rotate(rot);w=hx("8a5a34");ln=hx("2e1c12")
    if jed:
        obj(c,lambda:c.rectangle(-9,-520,18,440),hx("7a4e2c"),ln,5);bl=18*sin(t*1.4)
        obj(c,lambda:(path(c,[(-210,-500),(210,-500),(236+bl,-360,226+bl,-240,206,-150),(70,-120-bl*.4,-70,-120-bl*.4,-206,-150),(-186+bl,-260,-190+bl,-380,-210,-500)]),c.close_path()),hx("e8dcc0"),ln,6,lambda:([(c.new_path(),path(c,[(-210+q*105,-500),(-157+q*105,-500),(-140+q*108+bl,-330,-150+q*106,-200,-154+q*103,-110),(-206+q*103,-110),(-200+q*106,-200,-190+q*108+bl,-330,-210+q*105,-500)]),c.set_source_rgb(*hx("b83a32")),c.fill()) for q in range(4)],soft(c,-160,-300,110,240,hx("8a7a6a"),.4)));obj(c,lambda:c.rectangle(-226,-512,452,16),hx("7a4e2c"),ln,5)
    def hull():path(c,[(-560,-250),(-540,-120,-420,-46,-300,-40),(-100,-34,120,-34,300,-40),(420,-46,520,-110,560,-210),(556,-60,470,46,320,60),(100,72,-140,72,-330,58),(-480,40,-580,-90,-560,-250)]);c.close_path()
    obj(c,hull,w,ln,7,lambda:([tap(c,[(-540,-90+q*34),(-300,-8+q*26),(0,-4+q*26),(320,-8+q*26),(540,-80+q*34)],5,shc(w,.6),.8,1,1) for q in range(3)],soft(c,0,70,500,50,shc(w,.7),.9),soft(c,-300,-20,260,14,lic(w,.5),.6)))
    obj(c,lambda:(path(c,[(-560,-240),(-590,-300,-586,-360,-548,-392),(-520,-420,-480,-404,-470,-380),(-456,-366,-430,-364,-424,-350),(-440,-330,-476,-332,-492,-330),(-520,-316,-520,-280,-528,-230)]),c.close_path()),w,ln,6,lambda:soft(c,-570,-300,30,80,shc(w,.6),.9));c.new_path();E(c,-506,-372,8,8);c.set_source_rgb(1,.95,.7);c.fill()
    obj(c,lambda:(path(c,[(556,-200),(590,-270,580,-330,540,-340),(510,-342,500,-310,524,-300),(546,-296,540,-250,520,-190)]),c.close_path()),w,ln,6)
    if st:[stit(c,-300+q*100,-52,.42,q) for q in range(7)]
    c.restore()
def stit(c,x,y,s,j=0,rot=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(rot);a,b=(("b83a32","e8d8b0"),("3a6a9a","e8c050"),("4a7a4a","e8d8b0"),("e8c050","7a3a2a"))[j%4]
    obj(c,lambda:E(c,0,0,100,100),hx(a),hx("2e1c12"),8,lambda:([fillp(c,[(0,0),(130*cos(q*pi/2),130*sin(q*pi/2)),(130*cos(q*pi/2+pi/4),130*sin(q*pi/2+pi/4))],hx(b)) for q in range(4)],soft(c,-50,50,70,60,hx("2a1810"),.45)));obj(c,lambda:E(c,0,0,26,26),hx("b8bcc4"),hx("2e2a34"),7,lambda:soft(c,-6,-8,10,8,(1,1,1),.9));c.new_path();E(c,0,0,96,96);c.set_source_rgb(*hx("8a8c94"));c.set_line_width(7);c.stroke();c.restore()
def kamila(c,x,y,s,t,fl=1,hod=0,tovar=1):
    """two humps; y = ground, back is about 330 above it"""
    c.save();c.translate(x,y);c.scale(fl*s,s);k=hx("c08a52");ln=hx("4a2c18");dk=shc(k,.55);ph=t*6*hod
    for q,(lx,o) in enumerate(((-150,0),(-110,2),(120,1),(160,3))):sw=24*sin(ph+o*1.6)*(hod>0);limb(c,[(lx,-190),(lx+sw*.6,-90),(lx+sw,-14)],44,dk if q%2 else k,ln,dk,30);obj(c,lambda:E(c,lx+sw+6,-8,26,13),shc(k,.6),ln,5)
    tap(c,[(-215,-250),(-252,-190),(-244+10*sin(t*2),-130)],16,ln,1,1,.6)
    obj(c,lambda:(path(c,[(-220,-230),(-236,-330,-180,-330,-150,-350),(-130,-450,-80,-460,-56,-360),(-40,-330,-10,-330,6,-356),(30,-460,86,-452,104,-352),(150,-330,190,-320,214,-280),(230,-190,140,-150,0,-150),(-140,-150,-210,-160,-220,-230)]),c.close_path()),k,ln,6,lambda:(soft(c,-60,-170,240,50,dk,.95),soft(c,-90,-420,40,40,hx("7a4e2a"),.8),soft(c,56,-420,40,40,hx("7a4e2a"),.8)))
    n_=6*sin(t*1.7);obj(c,lambda:(path(c,[(170,-310),(250,-250,280,-300,276,-400),(272,-450,290,-480,330,-484),(390,-486,420,-460,424,-436),(420,-412,380,-410,346,-412),(338,-360,350,-260,300,-210),(250,-180,200,-190,176,-220)]),c.close_path()),k,ln,6,lambda:(soft(c,230,-230,70,50,dk,.9),soft(c,330,-420,40,20,dk,.5)));obj(c,lambda:(path(c,[(296,-478),(286,-512,306,-520,318,-486)]),c.close_path()),k,ln,5);curls(c,hx("7a4e2a"),[(318,-484),(338,-492),(300,-470)],15)
    c.new_path();E(c,356,-450,7,8);c.set_source_rgb(*ln);c.fill();tap(c,[(342,-464),(356,-468),(372,-462)],5,ln,1,1,1);tap(c,[(392,-424+n_*.3),(408,-420),(422,-428)],4,ln,1,1,1);c.new_path();E(c,414,-444,4,3);c.set_source_rgb(*ln);c.fill()
    if tovar:obj(c,lambda:(path(c,[(-56,-366),(6,-360),(40,-240),(-90,-240)]),c.close_path()),hx("b83a32"),ln,5,lambda:(tap(c,[(-90,-262),(0,-262),(60,-262)],10,hx("e8c050"),1,1,1),soft(c,-70,-250,50,50,hx("6a1a1c"),.7)))
    c.restore()
def jahanje(c,x,y,s,who,t,F=None,fl=1,seed=1):
    """a man on a camel, between the humps: camel, rider, blanket over the cut, a leg on this side, reins. y = ground"""
    c.save();c.translate(x,y);c.scale(fl*s,s);b_=7*abs(sin(t*6));c.translate(0,-b_);kamila(c,0,b_,1.0,t,1,1,0);X=-20;k=.60;HY=-352                      # HY = the seat
    ob=who["mantle"] if who.get("mantle") else who["col"];ln=lin(ob);W2=who.get("fat",1);bl=hx("b83a32")
    c.save();c.rectangle(-600,-1400,1200,1400+HY+34);c.clip();person(c,(X,HY+34+800*k-455*k),k,who,t,F or ex("calm",look=(.8,0)),shad=0,nolegs=1,seed=seed,lean=.03*sin(t*6),**({} if who.get("mantle") else dict(la=(20,392),ra=(150,372),lh="mah",rh="drz")));c.restore()
    obj(c,lambda:(path(c,[(X-104,HY+26),(X-60,HY+4,X+60,HY+4,X+104,HY+26),(X+112,HY+80,X+110,HY+150,X+104,HY+196),(X+40,HY+210,X-40,HY+210,X-104,HY+196),(X-110,HY+150,X-112,HY+80,X-104,HY+26)]),c.close_path()),bl,hx("4a1418"),6,lambda:([tap(c,[(X-106,HY+q),(X,HY+q+10),(X+106,HY+q)],10,hx("e8c050"),1,1,1) for q in(166,)],soft(c,X-90,HY+120,40,90,hx("6a1a1c"),.6)))
    leg=who.get("leg",hx("d8cbb0"));Kx,Ky=X+74,HY+92;Ax,Ay=X+52+5*sin(t*6),HY+226
    limb(c,[(Kx,Ky),(Kx+2,HY+160),(Ax,Ay)],50,leg,lin(leg),shc(leg,.5),36)
    bt=who.get("boot",hx("6a4228"));obj(c,lambda:(path(c,[(Ax-24,Ay-22),(Ax-28,Ay+10,Ax-28,Ay+24,Ax-22,Ay+32),(Ax+50,Ay+32),(Ax+66,Ay+30,Ax+62,Ay+12,Ax+46,Ay+8),(Ax+26,Ay+4,Ax+24,Ay-8,Ax+24,Ay-22)]),c.close_path()),bt,lin(bt),6,lambda:soft(c,Ax-16,Ay+24,40,10,shc(bt,.6),.8))
    w_=62*(.7+.3*W2);obj(c,lambda:(path(c,[(X-w_-34,HY+22),(X-40,HY-26,X+30,HY-30,X+w_+10,HY-14),(X+w_+58,HY+6,X+w_+62,HY+70,X+w_+42,HY+122),(X+w_+10,HY+136,X+w_-24,HY+130,X+w_-40,HY+116),(X+10,HY+84,X-w_-30,HY+84,X-w_-34,HY+22)]),c.close_path()),ob,ln,6,lambda:(soft(c,X-30,HY+76,90,26,shc(ob,.55),.8),[tap(c,[(X+q,HY+2),(X+q+24,HY+50),(X+q+18,HY+110)],5,shc(ob,.55),.7,1,.6) for q in(6,40)]))
    c.restore()
def kovceg(c,x,y,s,otv=0,puno=1,t=0):
    c.save();c.translate(x,y);c.scale(s,s);w=hx("8a5430");ln=hx("2e1c12");g_=hx("d8a840")
    if otv>0:
        c.save();c.translate(0,-150);h=130*otv;obj(c,lambda:(path(c,[(-190,0),(-180,-h,180,-h,190,0)]),c.close_path()),shc(w,.35),ln,6,lambda:soft(c,0,-20,170,60,hx("2a1810"),.8));c.restore();obj(c,lambda:E(c,0,-150,188,26),hx("241610"),ln,6)
        if puno:[coin_(c,-140+(j%8)*40+(j//8)*18,-158-(j//8)*20-10*sin(j),1.1,t,j) for j in range(20)]
        else:
            q=random.Random(3);tap(c,[(60,-152),(90,-170+4*sin(t*9)),(120,-158)],4,hx("8a8078"),.9);c.new_path();E(c,60,-152,8,6);c.set_source_rgb(.1,.08,.1);c.fill()
    obj(c,lambda:c.rectangle(-190,-150,380,150),w,ln,7,lambda:([tap(c,[(-190,-150+q*50),(0,-147+q*50),(190,-150+q*50)],5,shc(w,.6),.8,1,1) for q in(1,2)],soft(c,-160,-70,60,90,shc(w,.6),.8)))
    for q in(-140,140):obj(c,lambda:c.rectangle(q-14,-150,28,150),hx("7a7c86"),ln,5)
    if otv<=0:obj(c,lambda:(path(c,[(-196,-150),(-190,-230,190,-230,196,-150)]),c.close_path()),lic(w,.1),ln,7,lambda:soft(c,-150,-170,70,40,shc(w,.6),.8));obj(c,lambda:c.rectangle(-26,-176,52,56),g_,ln,5)
    c.restore()
def coin_(c,x,y,s,t,j=0,sr=0):
    a=abs(cos(t*4+j*1.3))*.8+.2;g_=hx("d4d8e0") if sr else hx("f0c040");ln=hx("4a4c5a") if sr else hx("7a4e10");c.save();c.translate(x,y);c.scale(s*a,s);obj(c,lambda:E(c,0,0,22,22),g_,ln,4,lambda:(soft(c,-6,-8,8,7,(1,1,1),.9),soft(c,8,10,12,8,shc(g_,.6),.7)));c.new_path();E(c,0,0,14,14);c.set_source_rgb(*ln);c.set_line_width(2);c.stroke();c.restore()
def idol(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);w=hx("9a6a3e");ln=hx("2e1c12");soft(c,0,0,110,20,(.1,.07,.1),.5)
    obj(c,lambda:(path(c,[(-70,6),(-74,-300),(-90,-420,-80,-560,0,-580),(80,-560,90,-420,74,-300),(70,6)]),c.close_path()),w,ln,8,lambda:(soft(c,-70,-250,60,320,shc(w,.6),.9),[tap(c,[(-60+q*30,-250),(-56+q*30,-130),(-62+q*30,0)],6,shc(w,.6),.7,1,1) for q in range(5)]))
    for q in(-34,34):obj(c,lambda:E(c,q,-440,22,28),hx("f4e8c8"),ln,6);c.new_path();E(c,q,-436,9,12);c.set_source_rgb(*ln);c.fill();tap(c,[(q-30,-486),(q,-494-6*(1 if q<0 else 1)),(q+30,-484)],14,ln,1,1,1)
    tap(c,[(0,-430),(-14,-384),(10,-378)],9,ln,1,1,1);obj(c,lambda:(path(c,[(-44,-340),(0,-326),(44,-340),(30,-306),(-30,-306)]),c.close_path()),hx("4a1c18"),ln,6);[c.rectangle(-28+q*20,-334,12,12) or (c.set_source_rgb(*hx("f4e8c8")),c.fill()) for q in range(3)];obj(c,lambda:(path(c,[(-60,-300),(-40,-190,40,-190,60,-300),(20,-280,-20,-280,-60,-300)]),c.close_path()),shc(w,.35),ln,6);c.restore()
def pas(c,x,y,s,t,fl=1,jede=0,col="6a6470"):
    k=hx(col);ln=hx("221c26");c.save();c.translate(x,y);c.scale(fl*s,s);[limb(c,[(q,-70),(q+2,-36),(q+4,-4)],22,shc(k,.3) if j%2 else k,ln,None,15) for j,q in enumerate((-70,-50,44,64))];wg=20*sin(t*14);tap(c,[(-92,-110),(-130,-140),(-150+wg*.4,-176+wg*.3)],20,ln,1,1,.5);tap(c,[(-92,-110),(-130,-140),(-149+wg*.4,-174+wg*.3)],12,k,1,1,.5)
    obj(c,lambda:(path(c,[(-100,-100),(-90,-140,40,-140,80,-134),(100,-110,86,-66,60,-60),(0,-50,-80,-54,-100,-100)]),c.close_path()),k,ln,5,lambda:soft(c,-10,-60,90,26,shc(k,.5),.9));c.save();c.translate(76,-128);c.rotate((.75+.12*sin(t*11)) if jede else .05*sin(t*3));obj(c,lambda:(path(c,[(-20,20),(-30,-40,10,-64,44,-54),(70,-44,110,-34,116,-18),(112,2,60,6,40,18),(20,36,-10,40,-20,20)]),c.close_path()),k,ln,5,lambda:soft(c,40,8,50,14,shc(k,.5),.8));obj(c,lambda:(path(c,[(0,-48),(-14,-90),(26,-58)]),c.close_path()),k,ln,5);c.new_path();E(c,48,-34,6,7);c.set_source_rgb(1,.95,.6);c.fill();c.new_path();E(c,50,-33,3.5,4.5);c.set_source_rgb(*ln);c.fill();obj(c,lambda:E(c,114,-24,9,8),ln,ln,2);c.restore();c.restore()
def vrata_(c,x,y,s,t=0):
    """the door with nothing behind it"""
    c.save();c.translate(x,y);c.scale(s,s);w=hx("8a5c38");ln=hx("2e1c12");[obj(c,lambda:c.rectangle(q-20,-470,40,476),w,ln,7,lambda:(soft(c,q-16,-200,20,300,shc(w,.6),.8),[tap(c,[(q-6+r*9,-460),(q-4+r*9,-230),(q-6+r*9,0)],4,shc(w,.6),.7) for r in(0,1)])) for q in(-130,130)];obj(c,lambda:c.rectangle(-176,-506,352,42),w,ln,7,lambda:soft(c,0,-470,170,16,shc(w,.6),.9));c.restore()
def humka(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);g_=hx("6a7a4a");obj(c,lambda:(path(c,[(-420,10),(-300,-150,-140,-220,0,-220),(140,-220,300,-150,420,10)]),c.close_path()),g_,hx("2a3020"),7,lambda:(soft(c,-200,-20,260,90,shc(g_,.6),.9),soft(c,80,-180,140,40,lic(g_,.4),.7),[tap(c,[(q,-30-abs(q)*-.02),(q+8,-60),(q+20,-40)],5,shc(g_,.6),.6) for q in range(-280,300,56)]));obj(c,lambda:c.rectangle(-22,-480,44,270),hx("e4dccc"),hx("3a3430"),7,lambda:([tap(c,[(-20,-460+q*44),(-4,-456+q*44),(6,-460+q*44)],7,hx("4a4440"),.8) for q in range(6)],soft(c,-22,-340,20,150,hx("9a9088"),.7)))
    [tap(c,Q,6,hx("7a2a22"),1,1,1) for Q in([(-6,-440),(-6,-420),(-6,-396)],[(-6,-440),(4,-430),(12,-420)],[(4,-380),(4,-360),(4,-336)],[(4,-360),(-4,-352),(-10,-344)],[(-8,-320),(6,-300),(-8,-280)])];c.restore()
def vatra(c,x,y,s,t,n=5,w=1):
    soft(c,x,y-60*s,190*s*w,170*s,(1,.6,.2),.55)
    for j in range(n):q=(j-(n-1)/2)/max(1,(n-1)/2) if n>1 else 0;flame(c,x+q*90*s*w,y+6*abs(q),s*(1.7-.7*abs(q))*(1+.15*sin(t*9+j*2)),t+j*1.7)
def logor(c,x,y,s,t):
    [obj(c,lambda:(c.save(),c.translate(x+q*30*s,y),c.rotate(r_),c.rectangle(-80*s,-13*s,160*s,26*s),c.restore()),hx("6a4228"),hx("2a180e"),4) for q,r_ in((-.6,.3),(.6,-.3),(0,0))];vatra(c,x,y-14*s,s,t,4,.8)
def knj(c,x,y,a,b,rot=-.1,s=1):
    c.save();c.translate(x,y-46*s);c.rotate(rot);c.scale(s,s);obj(c,lambda:(path(c,[(-110,-50),(-60,-76,-20,-66,0,-46),(20,-66,60,-76,110,-50),(110,46),(60,24,20,30,0,50),(-20,30,-60,24,-110,46)]),c.close_path()),hx("f6ecd0"),hx("4a3020"),6,lambda:(soft(c,0,0,18,70,hx("b89a6a"),.8),[tap(c,[(-94,-36+q*18),(-60,-46+q*18),(-20,-32+q*18)],4,hx("5a4434"),.8,1,1) for q in range(4)],[tap(c,[(20,-32+q*18),(60,-46+q*18),(94,-36+q*18)],4,hx("5a4434"),.8,1,1) for q in range(3)]));c.restore()
def pero(c,x,y,a,b):
    c.save();c.translate(x-4,y-10);c.rotate(.5);obj(c,lambda:(path(c,[(-3,30),(-16,-20,-18,-80,6,-120),(22,-80,16,-20,3,30)]),c.close_path()),hx("f4f0e6"),hx("4a4454"),4,lambda:tap(c,[(0,28),(0,-40),(4,-112)],3,hx("8a8490"),.9,1,1));c.restore()
def sekira(c,x,y,a,b,s=1):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(.12);tap(c,[(0,150),(0,-40),(0,-170)],22,hx("2e1c12"),1,1,1);tap(c,[(0,148),(0,-40),(0,-168)],13,hx("a87444"),1,1,1);obj(c,lambda:(path(c,[(-10,-168),(40,-172,70,-190,90,-210),(116,-160,112,-90,84,-50),(62,-80,30,-104,-10,-112)]),c.close_path()),hx("b8c0cc"),hx("2e2a34"),6,lambda:(soft(c,10,-120,50,24,hx("6a7080"),.8),soft(c,84,-140,16,50,(1,1,1),.8)));c.restore()
def mac(c,x,y,a,b):
    c.save();c.translate(x,y);c.rotate(.1);obj(c,lambda:(path(c,[(-16,-20),(-14,-300),(0,-336),(14,-300),(16,-20)]),c.close_path()),hx("c4ccd8"),hx("2e2a34"),5,lambda:soft(c,-10,-160,8,140,hx("7a8090"),.9));obj(c,lambda:c.rectangle(-52,-30,104,18),hx("d8a840"),hx("4a3010"),5);obj(c,lambda:c.rectangle(-9,-12,18,62),hx("6a3a24"),hx("2e1c12"),5);obj(c,lambda:E(c,0,58,18,14),hx("d8a840"),hx("4a3010"),5);c.restore()
def baklja(c,x,y,a,b):
    c.save();c.translate(x,y);tap(c,[(0,100),(0,0),(0,-120)],24,hx("2e1c12"),1,1,1);tap(c,[(0,98),(0,0),(0,-118)],15,hx("8a5a34"),1,1,1);flame(c,0,-112,1.5,x*.01+BT[0]);c.restore()
BT=[0]
def rog(c,x,y,a,b):
    c.save();c.translate(x,y);obj(c,lambda:(path(c,[(-26,-70),(26,-70),(34,-10,20,40,-30,70),(-10,20,-18,-20,-26,-70)]),c.close_path()),hx("e4d4b0"),hx("4a3424"),5,lambda:soft(c,16,10,18,50,hx("8a7050"),.7));obj(c,lambda:E(c,0,-70,28,9),hx("d8a840"),hx("4a3010"),5);c.restore()
def pismo(c,x,y,a,b):
    c.save();c.translate(x+6,y-106);obj(c,lambda:c.rectangle(-70,-90,140,190),hx("f8ecca"),hx("5a3a20"),5,lambda:(soft(c,-60,60,60,70,hx("d0b484"),.8),[tap(c,[(-52,-62+q*22),(0,-65+q*22),(52-(q%3)*22,-62+q*22)],5,hx("6a4a34"),.85,1,1) for q in range(6)]));obj(c,lambda:c.rectangle(-80,-104,160,22),hx("a87040"),hx("3a2010"),5);obj(c,lambda:c.rectangle(-80,90,160,22),hx("a87040"),hx("3a2010"),5);obj(c,lambda:E(c,36,70,15,15),hx("b8322e"),hx("4a1014"),4);c.restore()
def zdelaR(c,x,y,a,b):zdela(c,x+30,y-60,.80,BT[0],BT[1] if len(BT)>1 else .6)
BT.append(.6)
def prsten(c,x,y,s,n,k=1):
    """silver rings around a neck; x,y = the ground point of the person"""
    for j in range(n):
        yy_=y-800*s+(150+j*20)*s
        for w_,cc in((13,hx("4a4c5a")),(8,hx("e4e8f0"))):c.new_path();c.save();c.translate(x+4*s,yy_);c.scale(1,.36);c.arc(0,0,(62+j*13)*s,-.15,pi+.15);c.restore();c.set_source_rgb(*cc);c.set_line_width(w_*s);c.stroke()
def sator(c,x,y,s,col="c8a878",ln_="4a3424",vr=1):
    """a round tent seen from outside"""
    k=hx(col);l_=hx(ln_);c.save();c.translate(x,y);c.scale(s,s);soft(c,0,4,330,26,(.1,.08,.12),.5);obj(c,lambda:(path(c,[(-300,0),(-290,-190),(-150,-300,-60,-350,0,-372),(60,-350,150,-300,290,-190),(300,0)]),c.close_path()),k,l_,7,lambda:([tap(c,[(q*.2,-366),(q*.7,-260),(q,0)],7,shc(k,.5),.7,.6,1) for q in(-220,-120,120,220)],soft(c,-240,-80,120,170,shc(k,.55),.8)));tap(c,[(-292,-192),(0,-180),(292,-192)],10,shc(k,.6),1,1,1)
    if vr:obj(c,lambda:(path(c,[(-64,0),(-60,-150),(0,-176),(60,-150),(64,0)]),c.close_path()),hx("3a2820"),l_,6)
    c.restore()
def breza(c,x,y,h,t=0):obj(c,lambda:(path(c,[(x-14,y),(x-9,y-h),(x+9,y-h),(x+14,y)]),c.close_path()),hx("ece6da"),hx("4a4440"),4,lambda:[tap(c,[(x-12,y-20-q*46),(x-2,y-17-q*46),(x+4,y-21-q*46)],6,hx("4a4440"),.8) for q in range(int(h/46))]);curls(c,hx("7a9a4a"),[(x+q*34,y-h-20-abs(q)*-10+18*sin(q*3)) for q in(-2,-1,0,1,2)]+[(x-20,y-h-60),(x+24,y-h-58)],36,int(x))
# ---------------------------------------------------------------- places
def _sator_u(boje,dark,pod,zar=0):
    def fn(c):
        k=hx(boje[0]);grad(c,[(0,shc(k,.35)),(.6,k),(1,shc(k,.2))],(-100,-100,2200,900));q=random.Random(2)
        for j in range(24):x=-100+j*92;tap(c,[(960+(x-960)*.35,-100),(x-6,300),(x,800)],22,shc(k,.45),.5,.5,1);tap(c,[(960+(x+34-960)*.35,-100),(x+28,300),(x+36,800)],14,lic(k,.3),.35,.5,1)
        if len(boje)>1:
            for yy_ in(250,620):c.rectangle(-100,yy_,2200,46);c.set_source_rgb(*hx(boje[1]));c.fill();[fillp(c,[(-90+j*70,yy_+23),(-65+j*70,yy_+4),(-40+j*70,yy_+23),(-65+j*70,yy_+42)],hx(boje[2])) for j in range(31)]
        for x in(210,1710):wood(c,x-20,-100,40,900,hx("7a4e2e"),1,3)
        wood(c,-100,60,2200,34,hx("7a4e2e"),0,3);tlo(c,790,*pod)
        if zar:
            for x,y,w_,h_,cc in((960,900,760,90,zar),):obj(c,lambda:E(c,x,y,w_,h_),hx(cc),shc(hx(cc),.7),8);[obj(c,lambda:E(c,x,y,w_*r_,h_*r_),hx(z_),shc(hx(cc),.7),5) for r_,z_ in((.86,boje[2] if len(boje)>1 else "e8d8b0"),(.74,cc))]
    return fn
def vtent(c):
    _sator_u(("9a7450",),1,("7a5a3e","4a3426"))(c);[stit(c,x,y,s,j) for j,(x,y,s) in enumerate(((430,330,.85),(1500,320,.85),(960,250,.7)))]
    for x,y,r_ in((300,880,170),(1640,890,180),(960,960,260)):c.new_path();E(c,x,y,r_*1.6,r_*.36);c.set_source_rgb(*hx("b89a78"));c.fill();[tap(c,[(x+r_*1.5*cos(a),y+r_*.33*sin(a)),(x+r_*1.6*cos(a),y+r_*.38*sin(a)),(x+r_*1.72*cos(a),y+r_*.42*sin(a))],9,hx("8a6a4a"),.9) for a in np.arange(0,2*pi,.22)]
def dvor(c):
    grad(c,[(0,"e8c890"),(1,"d0a468")],(-100,-100,2200,900))
    for j in range(4):
        x=130+j*553
        c.save();c.new_path();path(c,[(x-170,760),(x-170,340),(x-170,200,x-60,130,x,90),(x+60,130,x+170,200,x+170,340),(x+170,760)]);c.close_path();c.clip();grad(c,[(0,"5aa8d8"),(1,"d8ecec")],(x-200,60,400,720));cloud(c,x-40,330,150)
        q=random.Random(j);[(c.rectangle(x-190+m*76,560+30*q.random(),70,260),c.set_source_rgb(*hx(("e0bc88","d4a870","e8cca0")[m%3])),c.fill()) for m in range(6)];fillp(c,[(x-66,580),(x-70,500,x-40,470,x,430),(x+40,470,x+70,500,x+66,580)],hx("3a9a9a"));tap(c,[(x,436),(x,416),(x,396)],6,hx("e8c050"),1,1,1);c.rectangle(x+100,400,30,300);c.set_source_rgb(*hx("e8cca0"));c.fill();fillp(c,[(x+92,404),(x+115,356),(x+138,404)],hx("3a9a9a"));c.restore()
        c.new_path();path(c,[(x-170,760),(x-170,340),(x-170,200,x-60,130,x,90),(x+60,130,x+170,200,x+170,340),(x+170,760)]);c.set_source_rgb(*hx("2f7a86"));c.set_line_width(26);c.stroke();c.new_path();path(c,[(x-190,760),(x-190,336),(x-190,190,x-66,112,x,66),(x+66,112,x+190,190,x+190,336),(x+190,760)]);c.set_source_rgb(*hx("e8c870"));c.set_line_width(9);c.stroke()
    c.rectangle(-100,30,2200,40);c.set_source_rgb(*hx("2f7a86"));c.fill();[fillp(c,[(-90+j*60,50),(-70+j*60,34),(-50+j*60,50),(-70+j*60,66)],hx("e8d8a8")) for j in range(36)]
    tlo(c,755,"d8b888","a07848");obj(c,lambda:(path(c,[(300,800),(1620,800),(1780,1060),(140,1060)]),c.close_path()),hx("a83a3a"),hx("4a1a1a"),8,lambda:([tap(c,[(330-k*18,830+k*40),(960,830+k*40),(1590+k*18,830+k*40)],10,hx("e8c050"),.9,1,1) for k in(0,5)],[fillp(c,[(500+j*150,930),(545+j*150,890),(590+j*150,930),(545+j*150,970)],hx("2f6a86")) for j in range(7)]))
def pustinja(c):
    nebo(c,[(0,"6ab4dc"),(1,"f4e4bc")],600);[cloud(c,x,y,s) for x,y,s in((300,200,280),(1450,150,340))];brda(c,640,150,hx("e8c890"),3);brda(c,700,110,hx("dcb474"),7,6);tlo(c,690,"dcb070","b07c44")
def zima(c,noc=0):
    if noc:nebo(c,[(0,"121a42"),(1,"3a4a86")],640);zvezde(c);mesec(c,1520,190,54)
    else:nebo(c,[(0,"8aa4c8"),(1,"e8ecf4")],640);[cloud(c,x,y,s,hx("dfe6f0"),hx("a8b6cc")) for x,y,s in((260,180,380),(1000,120,460),(1680,220,360))]
    brda(c,640,130,hx("a8b8d4") if not noc else hx("2e3c70"),4);jele(c,660,hx("4a6070") if not noc else hx("1c2850"),5,46,120);k=("f2f6fc","b4c4dc") if not noc else ("7a8cc0","3a4a80");tlo(c,650,*k)
def grad_z(c):
    zima(c)
    for j,(x,w_,h_) in enumerate(((-60,420,330),(1500,460,360),(420,260,230),(1210,250,220))):
        k=hx(("b08a62","a87c58","9a8468","a08a70")[j]);obj(c,lambda:c.rectangle(x,720-h_,w_,h_),k,shc(k,.8),7,lambda:(soft(c,x+30,720-h_/2,80,h_*.7,shc(k,.6),.7),));fillp(c,[(x-26,724-h_),(x-10,690-h_),(x+w_/2,672-h_),(x+w_+10,690-h_),(x+w_+26,724-h_)],hx("f4f8ff"));[obj(c,lambda:(path(c,[(a-24,720-h_*.28),(a-24,720-h_*.55),(a,720-h_*.66),(a+24,720-h_*.55),(a+24,720-h_*.28)]),c.close_path()),hx("3a2c34"),shc(k,.8),5) for a in(x+w_*.28,x+w_*.7)]
    tlo(c,715,"eef3fb","aebfd8")
def stepa(c,noc=0):
    if noc:nebo(c,[(0,"0e1638"),(1,"2e4078")],600);zvezde(c,170);mesec(c,420,180,58)
    else:nebo(c,[(0,"5aa4dc"),(1,"e4f0e0")],600);[cloud(c,x,y,s) for x,y,s in((420,170,360),(1300,220,300),(1800,120,280))]
    brda(c,610,110,hx("9ab87a") if not noc else hx("1e2e50"),6);tlo(c,590,*(("a8c06a","6a8a44") if not noc else ("2a3c5a","18243e")));fillp(c,[(-100,690),(500,672),(1100,700),(2100,676),(2100,800),(1300,812),(600,790),(-100,816)],hx("5aa8c8") if not noc else hx("34508a"));q=random.Random(3);[tap(c,[(x:=q.random()*1950,y:=700+q.random()*90),(x+50,y-4),(x+110,y)],5,(1,1,1),.4) for _ in range(26)]
    [tap(c,[(x,y),(x+4,y-18),(x+12,y-34)],7,shc(hx("7a9a4a") if not noc else hx("1e3040"),.35),.8) for _ in range(120) for x,y in[(q.random()*1950,840+q.random()*240)]]
def obala(c):
    nebo(c,[(0,"5a9ed0"),(.7,"d4e6e4"),(1,"f0e4c4")],560);[cloud(c,x,y,s) for x,y,s in((300,150,340),(960,220,260),(1600,140,380))];brda(c,540,120,hx("8aa8a0"),8);jele(c,548,hx("4a7058"),9,60,96);grad(c,[(0,"7ab4c8"),(1,"3a7894")],(-100,545,2200,240));q=random.Random(5);[tap(c,[(x:=q.random()*1950,y:=556+q.random()*180),(x+50,y-4),(x+120,y)],5,(1,1,1),.4) for _ in range(44)];c.new_path();c.move_to(-120,770);[c.line_to(x,752+14*sin(x*.009)) for x in range(-120,2120,20)];c.line_to(2120,1200);c.line_to(-120,1200);c.close_path();c.set_source_rgb(*hx("c8b078"));c.fill();c.save();c.new_path();c.move_to(-120,800);[c.line_to(x,790+16*sin(x*.009+.4)) for x in range(-120,2120,20)];c.line_to(2120,1200);c.line_to(-120,1200);c.close_path();c.clip();tlo(c,770,"9ab060","5f7c3e");c.restore();[tap(c,[(x,y),(x+4,y-16),(x+11,y-30)],7,hx("4f6a34"),.8) for _ in range(110) for x,y in[(q.random()*1950,850+q.random()*230)]]
def sumrak(c,noc=0):
    nebo(c,[(0,"3a3460"),(.55,"a8587a"),(1,"f0a868")] if not noc else [(0,"0c1030"),(1,"3a2a4a")],600)
    if noc:zvezde(c,130)
    else:soft(c,1450,560,420,170,(1,.86,.56),.7);[cloud(c,x,y,s,hx("b87088"),hx("6a4468")) for x,y,s in((340,200,380),(1100,150,420),(1750,260,320))]
    brda(c,590,110,hx("5a4468") if not noc else hx("1a1630"),8);jele(c,598,hx("2e2a48") if not noc else hx("100e22"),9,60,100);grad(c,[(0,"c88a78"),(1,"4a3a62")] if not noc else [(0,"2a2646"),(1,"141228")],(-100,595,2200,120));tlo(c,690,*(("6a6a4a","34363a") if not noc else ("2a2c30","121318")));q=random.Random(5);[tap(c,[(x,y),(x+4,y-16),(x+11,y-32)],7,hx("3a4030") if not noc else hx("181a1c"),.8) for _ in range(150) for x,y in[(q.random()*1950,730+q.random()*350)]]
def bibl(c):
    grad(c,[(0,"6a4a34"),(1,"4a3224")],(-100,-100,2200,950));q=random.Random(4)
    for r_ in range(4):
        y=170+r_*190;x=-90
        while x<2000:
            w_=22+q.random()*30;h_=100+q.random()*50;k=hx(q.choice(("8a3a2e","3a5a6a","b8863a","5a6a3e","6a4a6a","c8b088","7a5a3e")));c.rectangle(x,y-h_,w_,h_);c.set_source_rgb(*k);c.fill_preserve();c.set_source_rgb(*shc(k,.7));c.set_line_width(4);c.stroke();tap(c,[(x+5,y-h_+20),(x+w_/2,y-h_+21),(x+w_-5,y-h_+20)],5,hx("e8d090"),.8,1,1);x+=w_+3
            if q.random()<.12:x+=50
        wood(c,-100,y,2200,26,hx("8a5c38"),0,3)
    tlo(c,840,"8a6a4c","5a4230")
def pergament(c):grad(c,[(0,"f0dcae"),(1,"dcbc84")],(-100,-100,2200,1300));q=random.Random(7);[soft(c,q.random()*2000,q.random()*1100,180+q.random()*200,120+q.random()*150,hx(q.choice(("f8ecc8","c8a068","e8cc98"))),.45) for _ in range(40)]
_D=dict(vtent=(vtent,6),dvor=(dvor,5),pust=(pustinja,3),zima=(zima,3),zimaN=(lambda c:zima(c,1),3),grad=(grad_z,4),stepa=(stepa,3),stepaN=(lambda c:stepa(c,1),3),kralj=(_sator_u(("a83a3e","d8a040","5a1c28"),1,("8a5a40","4a2c24"),"2f5a7a"),5),obala=(obala,3),sum=(sumrak,3),noc=(lambda c:sumrak(c,1),3),bibl=(bibl,7),perg=(pergament,0))
_B={}
def B(c,k,fl=0):
    if k not in _B:_B[k]=bg(paint(_D[k][0],"vk_"+k),"vk_"+k,_D[k][1])
    c.set_source_surface(_B[k][fl],-lik.M_,-lik.M_);c.paint()
# ---------------------------------------------------------------- light
DAN=lambda x=960,y=560,R=900:foc(x,y,R,(.86,.85,.90),(.20,.17,.10),.26)
TOP=lambda x=960,y=620,R=900,g=.0:LT((.74,.64,.62),[(x,y,R,(.44,.30,.14),g)],.36)
ZIM=lambda x=960,y=560,R=900:foc(x,y,R,(.80,.86,.98),(.16,.12,.06),.26)
NOC_=lambda x=960,y=620,R=700,k=(.24,.24,.20):foc(x,y,R,(.60,.66,.92),k,.36)
SUM=lambda x=960,y=600,R=850,q=1.:foc(x,y,R,(.78*q,.70*q,.80*q),(.28,.18,.10),.36)
VAT=lambda x=960,y=640,R=1000,g=.5:LT((.56,.42,.46),[(x,y,R,(.66,.36,.10),g)],.34)
