g_=lambda i,w,k=0,d=0:W(i,w,k)+d
S=lambda i:M[i]["s"];Z=lambda i:M[i]["e"]
for z in E["W"]:noise(500,5200,.26,.12,z-.08)
def tup(t,g=.6):sfx(th(120,42,.32,12),t,g);noise(200,1800,.10,g*.5,t,35)
def njam(t,g=.12):noise(400,2200,.09,g,t,30);noise(900,3600,.06,g*.7,t+.10,40)
def gut(t,g=.16):sw(420,190,.13,g,t);sfx(th(170,90,.10,30),t+.02,g*1.2)
def zlato(t,g=.08):sfx(modes([(1450,1),(2310,.7),(3720,.45),(5200,.2)],.9,6),t,g)
def mehur(t,k=5,g=.05):[sw(260+90*r.random(),620+200*r.random(),.07,g,t+.11*q+.04*r.random()) for q in range(k)]
def andjeo(t,g=.10):[sfx(modes([(h,1),(h*2,.4),(h*3,.12)],1.3,2.6),t+.05*q,g*.5) for q,h in enumerate((523,659,784,1046,1318))]
def sova(t,g=.10):[sw(430,360,.26,g,t),sw(400,330,.42,g,t+.36)]
def cvrcak(t,d,g=.02):
    q=np.arange(int(d*SR))/SR;sfx(np.sin(2*np.pi*4300*q)*(.5+.5*np.sign(np.sin(2*np.pi*27*q)))*(np.sin(2*np.pi*1.4*q)>0)*np.hanning(len(q))**.2,t,g)
def zlo(t,g=.14):sfx(modes([(156,1),(165,.8),(233,.5)],1.0,4),t,g)
def krc(t,g=.2):noise(300,900,.35,g*.4,t);q=np.arange(int(.6*SR))/SR;w=np.sin(2*np.pi*np.cumsum(70+26*np.sin(2*np.pi*3.1*q)+18*np.sin(2*np.pi*11*q))/SR);sfx(w*np.hanning(len(q))**.6,t,g)
# first dinner
k=g_(0,"poisoned",0,-.02);pop(g_(0,"120")-.12,.12);[gut(k-.32+.17*q,.10) for q in range(2)];sfx(modes([(196,1),(185,.8),(139,.5)],.8,5),k,.22);ljudi("gasp",k+.10,.36);zlato(k+.52,.05);sw(300,900,.28,.07,k+.72);sw(700,160,.4,.10,k+.85);zlato(k+1.66,.11);tup(k+1.30,.45);zlato(k+1.86,.05)
k=g_(0,"party",0,-.02);[noise(900,6500,.16,.13,k+.05*q,14) for q in range(4)]
# boy, mother
sw(260,520,.25,.07,S(1)+.08);pop(g_(1,"son")-.05,.10);sw(300,420,.18,.05,g_(1,"good"));sw(420,340,.18,.05,g_(1,"good")+.22);k=g_(1,"mother");zlato(k+.02,.13);tup(k+.02,.35);zlo(k+.10,.18)
k=g_(2,"charge");noise(500,2600,.30,.10,k,8);mehur(k+.1,5,.05);k=g_(2,"dinner")-.1;mehur(k,8,.06);zlo(k+.05,.14)
# away
[cipela(S(3)+.02+.155*q,.15) for q in range(int((g_(3,"hid")-S(3))/.155))];vetar(g_(3,"hid")-.1,Z(3)-g_(3,"hid")+.4,.05);sova(g_(3,"hid")+.45,.09);cvrcak(g_(3,"hid"),S(4)-g_(3,"hid"),.015)
plamen(S(4)-.05,g_(4,"would")-S(4),.10);cvrcak(S(4),Z(4)-S(4),.012);k=g_(4,"one");sw(300,1000,.35,.09,k-.05);zv4(k,.05);pop(g_(4,"home")-.08,.16);krc(g_(4,"eat")-.02,.26)
# a little poison
[sw(1700+200*q,2300+200*q,.10,.035,S(5)+.12*q) for q in range(4)];pop(g_(5,"morning")-.05,.12);k=g_(5,"bit",0,-.05);gut(k,.20);zlo(g_(5,"sick")-.10,.12);krc(g_(5,"sick")-.05,.16);mehur(g_(5,"just"),6,.04)
pop(g_(6,"next")-.05,.12);k=g_(6,"more",0,-.05);[gut(k-.18+.17*q,.15) for q in range(2)];sw(200,900,.12,.10,k+.32)
for q,z in enumerate((S(7)+.02,g_(7,"years")-.02)):tup(z,.5+.2*q);[sfx(modes([(2100+400*r.random(),1),(3700,.6)],.18,26),z+.03*j,.035) for j in range(5+4*q)]
k=g_(7,"used",0,.05);[gut(z,.15) for z in np.arange(g_(7,"his")+.12,k-.08,.19)];zv4(k,.09);andjeo(k,.10)
# home
[cipela(S(8)+.02+.33*q,.18) for q in range(4)];ljudi("gasp",g_(8,"home")-.1,.24);k=g_(8,"locked")+.16;tup(k,.7);lanac(k,.09);sfx(modes([(410,1),(690,.7),(1130,.5)],.7,8),k,.14);k=g_(8,"throne",0,-.1);zlato(k,.13);zv4(k+.04,.09,(587,740,880,1174));ljudi("cheer",k,.16)
# enemies, the poison show
cvrcak(S(9)-.05,g_(9,"he")-S(9),.013);[noise(3000,8000,.12,.05,S(9)+.18+.21*q) for q in range(4)];k=g_(9,"poison")+.45;[gut(z,.16) for z in np.arange(g_(9,"drank")+.18,k-.06,.18)];ljudi("gasp",g_(9,"front")-.08,.42);k=g_(9,"finished");njam(k+.24,.22);[njam(k+.50+.24*q,.12) for q in range(4)];z=g_(9,"dinner",0,-.02);sw(700,150,.36,.09,z);tup(z+.42,.6)
k=g_(10,"even",0,-.1);[cipela(S(10)-.05+.2*q,.05) for q in range(4)];voda(S(10),max(.6,k+.5-S(10)),.09);mehur(S(10)+.4,7,.04);sw(500,900,.12,.09,k-.12);[cipela(k+.38+.13*q,.13) for q in range(5)]
# fifty years
for q,z in enumerate(np.linspace(S(11)+.1,g_(11,"he")-.15,7)):sfx(modes([(880,1),(1760,.4)],.10,40),z,.07)
pop(g_(11,"years"),.10);[njam(g_(11,"was")+.30*q,.10) for q in range(6)]
# his son
k=g_(12,"wanted");zlato(k+.05,.05);zlato(k+.35,.05);zlo(k+.1,.12);[gut(z,.14) for z in np.arange(S(13)+.05,g_(13,"useless")-.1,.24)];k=g_(13,"useless",0,-.05);sw(300,1100,.25,.10,k);staklo(k+.92,.20);sfx(modes([(233,1),(196,.8)],.45,7),k+.05,.10)
k=g_(14,"army",0,-.08);[tup(k+.07*q+.08,.45) for q in range(4)];[lanac(k+.10+.09*q,.05) for q in range(3)];ljudi("ooh",k+.05,.22);sfx(modes([(147,1),(156,.8),(220,.5)],1.2,3),k+.1,.20)
for q,z in enumerate((Z(14)+.12,Z(14)+.36,Z(14)+.60)):sw(420,1300,.16,.09,z-.02);pop(z+.30,.16);sfx(modes([((1046,1318,1568)[q],1),((2093,2637,3136)[q],.4)],.35,9),z+.31,.07)
