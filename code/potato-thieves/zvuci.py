g_=lambda i,w,k=0,d=0:W(i,w,k)+d
S=lambda i:M[i]["s"];Z=lambda i:M[i]["e"]
for z in E["W"]:noise(500,5200,.26,.12,z-.08)
def tup(t,g=.6):sfx(th(120,42,.32,12),t,g);noise(200,1800,.10,g*.5,t,35);noise(1500,5000,.05,g*.25,t,60)
def groktanje(t,g=.3):
    q=np.arange(int(.22*SR))/SR;fr=95+30*np.sin(2*np.pi*4*q);p=np.cumsum(fr)/SR;w=sosfilt(butter(2,[180,1500],"band",fs=SR,output="sos"),(2*(p%1)-1)*(.5+.5*np.sin(2*np.pi*31*q))+.4*r.normal(size=len(q)));sfx(w*np.hanning(len(q))**.5,t,g)
def njam(t,g=.12):noise(400,2200,.09,g,t,30);noise(900,3600,.06,g*.7,t+.10,40)
def andjeo(t,g=.10):[sfx(modes([(h,1),(h*2,.4),(h*3,.12)],1.3,2.6),t+.05*q,g*.5) for q,h in enumerate((523,659,784,1046,1318))]
def sova(t,g=.10):[sw(430,360,.26,g,t),sw(400,330,.42,g,t+.36)]
def cvrcak(t,d,g=.02):
    q=np.arange(int(d*SR))/SR;sfx(np.sin(2*np.pi*4300*q)*(.5+.5*np.sign(np.sin(2*np.pi*27*q)))*(np.sin(2*np.pi*1.4*q)>0)*np.hanning(len(q))**.2,t,g)
def zvizduk(t,N,g=.05):
    for m,d in N:q=np.arange(int(d*SR))/SR;sfx(np.sin(2*np.pi*f(m)*q+.25*np.sin(2*np.pi*5.5*q))*np.minimum(1,np.minimum(q,d-q)/.02),t,g);t+=d+.02
# arrest, stamp
k=g_(0,"illegal");[cipela(D-.92+q*.15,.20) for q in range(6)];tup(.02,.35);lanac(.05,.02);sw(300,900,.35,.10,k+.02);pecat(k-.01,.75)
k=g_(1,"leprosy");ljudi("gasp",k-.04,.34);sw(420,1100,.25,.10,k);tup(k+.95,.30)
k=g_(1,"so",0,-.1);[(lopta(k+.47+.18*q,.16,1.3)) for q in range(5)];[njam(k+.25+.35*q) for q in range(5)];groktanje(g_(1,"pigs"),.40);groktanje(g_(1,"pigs")+.40,.30)
# war, prison
[top_(z,.45) for z in(S(2)+.29,S(2)+1.44,S(2)+2.54) if z<g_(2,"captured")];[cipela(g_(2,"captured")-.45+.12*q,.16) for q in range(4)];lanac(g_(2,"captured"),.05);sfx(modes([(311,1),(294,.7)],.5,6),g_(2,"captured")+.05,.14)
[cipela(S(3)+.05+.27*q,.14) for q in range(4)];skripa(S(3)+.2,.5,.03)
for q,z in enumerate((g_(3,"every"),g_(3,"single"),g_(3,"day"))):tup(z,.55+.12*q);[lopta(z+.05+.05*j,.10,1.4) for j in range(2+2*q)]
[srce(S(4)+.1+q*.42,.22) for q in range(int((g_(4,"but")-S(4))/.42))];sw(600,300,.4,.08,g_(4,"sick"))
zv4(g_(4,"perfectly"),.08);andjeo(g_(5,"potatoes")-.05,.16);zv4(g_(5,"safe"),.07,(784,988,1175,1568))
# home
sw(130,90,.5,.10,S(6)+.5,.3);sw(120,80,.6,.10,S(6)+1.2,.3);pop(g_(6,"potatoes")-.05,.16);tup(g_(7,"rather"),.35);sfx(modes([(196,1),(185,.8)],.4,8),g_(7,"rather"),.16);groktanje(g_(7,"food")+.12,.45)
zv4(g_(8,"realized"),.09);[cipela(g_(8,"they")+q*.30,.11) for q in range(4)];[cipela(g_(8,"they")+1.0+q*.15,.13) for q in range(8)];sfx(modes([(220,1),(277,.6),(330,.5)],1.1,4),g_(9,"want"),.08)
# field
k=g_(10,"1787")+.33;[pop(k+.16*q+.05*j,.07) for q in range(6) for j in range(3)]
for q in range(3):z=g_(10,"and")-.02+.40*q;sw(1200,300,.16,.08,z-.17);tup(z,.6+.08*q);lanac(z+.03,.03)
[(sw(200,420,.12,.05,S(11)+.10*q)) for q in range(3)];k=g_(11,"whatever")-.1;pop(k,.18);novac(k+.15,7,.05);novac(g_(11,"fortune"),5,.05);ljudi("ooh" if "ooh" in CR.files else CR.files[0],g_(11,"fortune")-.05,.22)
cvrcak(S(12)-.05,Z(12)-S(12)+.2,.018);sova(S(12)+.15,.10);[cipela(S(12)+.1+.33*q,.05) for q in range(5)];k=g_(12,"stole")-.12;lisce(k-.05,.20,.22);sw(260,1100,.18,.14,k+.02);pop(k+.18,.16)
# food
plamen(S(13)-.05,g_(13,"and")-S(13),.10);[voda(S(13),1.0,.05)];k=g_(13,"and")+.24;noise(1200,6000,.10,.28,k,28);[njam(k+.28+.26*q,.14) for q in range(3) if k+.28+.26*q<g_(13,"liked")];zv4(g_(13,"liked"),.09)
ljudi([q for q in CR.files if "cheer" in q or "ura" in q or "hura" in q][0] if [q for q in CR.files if "cheer" in q or "ura" in q or "hura" in q] else CR.files[-1],S(14)+.05,.30);[pop(S(14)+.2+.22*q,.08) for q in range(7)]
# the guard
cvrcak(S(15)-.05,Z(16)-S(15)+2.0,.016);[cipela(S(15)+.1+.36*q,.05) for q in range(10)];zvizduk(g_(15,"single")+.05,((79,.16),(76,.12),(79,.12),(84,.34)),.035)
skripa(S(16)+.05,.5,.05);[cipela(S(16)+.8+.34*q,.06) for q in range(9)]
for q,z in enumerate((Z(16)+.10,Z(16)+.32,Z(16)+.54)):sw(420,1300,.16,.09,z-.02);pop(z+.30,.16);sfx(modes([((1046,1318,1568)[q],1),((2093,2637,3136)[q],.4)],.35,9),z+.31,.07)
