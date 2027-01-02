BT=.40;S=lambda i:M[i]["s"];Z=lambda i:M[i]["e"];g_=lambda i,w,k=0,d=0:W(i,w,k)+d
for z in E["W"]:noise(500,5200,.26,.10,z-.08)
def noga(t,g=.16):sfx(th(130,62,.11,30),t,g);noise(300,2200,.035,g*.5,t,70)                 # a shoe on stone
def daska(t,g=.18):sfx(modes([(150,1),(262,.5),(410,.3)],.16,26),t,g);noise(300,1800,.03,g*.5,t,80)  # a shoe on the boards
def koraci(t0,t1,bt,g=.16,f_=noga):
    z=np.ceil(t0/bt-1e-6)*bt
    while z<t1:f_(z+.01*r.random(),g*(.8+.4*r.random()));z+=bt
def gomila_(t0,t1,g=.05,f_=daska,n=3):
    for k in range(n):koraci(t0+.03*k,t1,BT,g,lambda t,a,k=k:f_(t+.02+.045*k*r.random(),a))
def tup(t,g=.6):sfx(th(120,42,.32,12),t,g);noise(200,1800,.10,g*.5,t,35)
def zlato(t,g=.06):sfx(modes([(1450,1),(2310,.7),(3720,.45),(5200,.2)],.9,6),t,g)
def ekser(t,g=.3):sfx(modes([(820,1),(1310,.6),(2140,.4)],.14,34),t,g*.3);sfx(th(210,120,.10,34),t,g)
def zvono_(t,g=.10):sfx(modes([(262,1),(523,.6),(660,.5),(786,.35),(1046,.2)],3.0,1.6),t,g)
def cvrcak(t,d,g=.016):q=np.arange(int(d*SR))/SR;sfx(np.sin(2*np.pi*4300*q)*(.5+.5*np.sign(np.sin(2*np.pi*27*q)))*(np.sin(2*np.pi*1.4*q)>0)*np.hanning(len(q))**.2,t,g)
def plac(t,g=.05):
    for k in range(3):q=np.arange(int(.22*SR))/SR;fr=520-160*q/.22+18*np.sin(2*np.pi*7*q);sfx(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.hanning(len(q)),t+k*.30,g)
def kisa_(t,d,g=.06):q=int(d*SR);w=sosfilt(butter(2,[900,7000],"band",fs=SR,output="sos"),r.normal(size=q));sfx(w*np.hanning(q)**.25,t,g);[noise(1500,6000,.012,g*.9*r.random(),t+d*r.random()) for _ in range(int(d*26))]
def uzdah(t,g=.06):noise(500,2200,.34,g,t);noise(700,2600,.30,g*.7,t+.42)
def dogadjaj(t,g=.10):pop(t,g)
# 1 the neighbour: only her feet can be heard
koraci(0,S(2)-.1,.46,.24);sw(300,520,.20,.06,g_(0,"1518")-.1);tup(g_(0,"four")-.05,.3)
pop(g_(2,"hans")-.05,.10);ekser(g_(2,"carpenter"),.22);ekser(g_(2,"carpenter")+.22,.22);koraci(g_(2,"frau")-.9,Z(2)+.2,.46,.12)
drvo(S(3)+.05,.3);koraci(g_(3,"walked"),g_(3,"started"),.23,.12);koraci(g_(3,"started"),S(4),.46,.16);tup(g_(3,"she",1),.35)
tup(g_(4,"collapsed",0,.16),.7);sw(300,900,.20,.07,g_(4,"woke")-.1);koraci(g_(4,"woke")+.2,S(5),.46,.18);koraci(S(5)-.05,Z(5)+.3,.46,.30);[noise(900,3000,.06,.05,z) for z in np.arange(S(5)+.2,Z(5),.46)]
[cipela(z,.07) for z in np.arange(S(6),Z(6),.20)];[drvo(z,.06,.7) for z in np.arange(S(6),Z(6),.43)];skripa(S(6)+.2,.6,.018);skripa(S(6)+2.3,.6,.018)
cvrcak(S(7)-.1,Z(7)-S(7)+.5,.018);mis(g_(7,"quiet")+.3,.02)
[noga(g_(8,"footsteps",0,-.15)+.17*q,.10+.03*q) for q in range(5)];k=g_(8,"open",0,-.05);skripa(k,.35,.05);drvo(k+.24,.4)
koraci(S(9)-.05,Z(9)+.15,.46,.22);gomila_(S(9)-.05,Z(9)+.15,.10,noga,4);tup(g_(9,"thirty"),.5);k=Z(9)+.16;koraci(k,k+.65,.46,.10);drvo(k+.80,.6)
# 2 the doctors
vetar(g_(10,"harvest")-.3,2.4,.05);tup(g_(10,"failed"),.35);tup(g_(10,"failed",1),.45);kisa_(g_(10,"then"),Z(10)-g_(10,"then")+.3,.04);novac(g_(11,"fortune"),3,.05);[noise(300,1500,.12,.10,g_(11,"people")+.25*q,20) for q in range(2)];noise(2500,7000,.30,.05,g_(11,"everyone"))
zvono_(S(12)-.05,.10);tup(g_(12,"forever"),.7);zvono_(g_(12,"forever"),.07);ljudi("gasp",S(13)+.05,.30);tup(g_(13,"saint"),.25);noise(900,4200,.18,.10,g_(13,"saint")+.3);zv4(g_(13,"doctor"),.05)
[sw(180,150,.30,.05,g_(14,"think")+.5*q) for q in range(3)];plamen(g_(14,"hot",0,-.05),1.6,.35);tup(g_(14,"hot"),.5);sw(1700,2600,.14,.05,g_(15,"cut"));ljudi("gasp",g_(15,"cut")+.15,.2);sw(500,1400,.18,.08,g_(16,"better"));zv4(g_(16,"better")+.05,.06);plamen(g_(16,"better"),.5,.14)
ljudi("ooh",g_(17,"dance"),.25);pop(g_(17,"day"),.1);pop(g_(17,"night"),.1);zv4(g_(17,"until"),.05)
# 3 before
plamen(S(18),Z(18)-S(18),.05);tup(g_(18,"before"),.4);[pop(S(19)+.16*q,.07) for q in range(11)];koraci(g_(19,"whole"),g_(19,"fell"),BT,.12);[tup(g_(19,"fell")+.08*q+.15,.3) for q in range(5)]
gomila_(S(88),g_(88,"fell"),.10,noga,3);k=g_(88,"until",0,.3);noise(300,1500,.25,.25,k,14);drvo(k,.5,.6);k=g_(88,"fell",0,-.15);noise(80,700,.9,.5,k,4);ljudi("gasp",k,.3);[pljus(k+.35+.12*q,.30) for q in range(3)]
koraci(S(89),g_(89,"died"),BT,.16);tup(g_(89,"died")+.18,.6);zvono_(g_(89,"died")+.3,.06);pop(g_(20,"nobody"),.12);[pop(g_(20,"nobody")+.12*q,.08) for q in(1,2)];ljudi("cheer",g_(21,"cure"),.25);sw(400,700,.2,.05,g_(21,"nobody"));mis(Z(22)+.2,.02)
papir(g_(23,"build")-.1,.3,.10);[sw(300,420,.10,.04,g_(24,"looks")+.05*q) for q in range(4)];tup(g_(24,"carpenter"),.5)
# 4 the stage
novac(g_(25,"pays"),6,.06);k=g_(26,"out",0,-.05);[drvo(k+.11*q,.35) for q in range(5)];[sw(300,800,.2,.05,k+.11*q) for q in range(5)];gomila_(g_(26,"in")-.2,S(27),.08);gomila_(S(27),g_(27,"so"),.11,daska,4);tup(g_(27,"fills"),.4)
z=np.ceil(g_(27,"so")/.24)*.24
while z<S(28)-.3:ekser(z,.26);z+=.24
sw(200,1200,.3,.10,g_(28,"band")-.35);ljudi("ooh",g_(28,"band")+.1,.2);novac(g_(29,"pays"),8,.05);gomila_(S(29),S(31),.05);tup(g_(31,"falling")+.28,.6);ljudi("gasp",g_(31,"falling")+.2,.2);[tup(g_(31,"so",1,.1)+.16*q,.3) for q in range(4)];tup(g_(32,"large"),.45);sw(200,500,.35,.06,g_(32,"moves"));gomila_(S(33),S(34),.06);skripa(g_(33,"nobody"),.4,.03)
# 5 the foot
pop(g_(35,"fifty"),.12);tup(g_(35,"hundred"),.4);k=g_(36,"drops",0,-.05);sw(700,300,.3,.05,k);tup(k+.62,.3);sw(300,700,.3,.06,g_(36,"climbs"));plac(g_(36,"mother")+.1,.035);plac(g_(36,"stranger")+.2,.04)
koraci(S(38)-.05,g_(39,"you")-.15,BT,.42);tup(g_(39,"stop"),.35)
K0=Z(39)
for q,z in enumerate(E["RIB"]):sw(420,1300,.16,.08,z-.02);pop(z+.30,.15);sfx(modes([((1046,1318,1568)[q],1),((2093,2637,3136)[q],.4)],.35,9),z+.31,.06)
[srce(K0+.5+.85*q,.20+.05*q) for q in range(4)];[noga(K0+2.25+.045*q,.05) for q in range(20)];koraci(S(40)-.05,S(41),BT/2,.34)
# 6 on the stage
gomila_(S(41),S(42),.05);k=g_(42,"burn");plamen(k,1.0,.30);cvrcak(S(42),1.4,.01);sw(500,900,.2,.05,g_(42,"can't"));voda(S(43),1.4,.04);k=g_(43,"hold");sw(800,300,.3,.06,k);drvo(k+.62,.4);pljus(k+.62,.12);sw(200,900,.18,.10,g_(43,"otto")-.05);lanac(g_(43,"otto"),.02);pop(S(44)+.1,.08)
k=g_(45,"rains",0,-.1);kisa_(k,Z(46)+.4-k,.07);top_(k,.25);ljudi("cheer",g_(45,"finally"),.16);tup(g_(46,"they"),.4);[pljus(z,.05) for z in np.arange(g_(46,"you"),Z(46)+.3,BT)]
[cipela(z,.10) for z in np.arange(S(47),g_(47,"soup"),.28)];[pljus(g_(48,"spoon",q)+.02,.14) for q in(0,1)];[daska(g_(48,a,q),.3) for q in(0,1) for a in("left","right")];sw(500,160,.4,.07,g_(48,"most")+.2);pljus(g_(48,"most"),.08);uzdah(g_(49,"then")+.15,.05);plac(g_(49,"then")+.1,.014)
[uzdah(z,.09) for z in np.arange(S(50),Z(50),.9)];koraci(S(50),Z(50),BT,.10,daska)
koraci(S(92),S(51)-.2,BT,.14,daska);[tup(z,.32) for z in np.arange(np.ceil(g_(92,"baker")/.8)*.8,Z(92),.8)];[noise(800,3000,.25,.05,z) for z in np.arange(g_(92,"old"),Z(92),.4)]
# 7 four hundred
ljudi("gasp",S(51)+.1,.4);ljudi("gasp",S(51)+1.6,.35);ljudi("ooh",S(51)+.8,.25);gomila_(S(51),S(53),.13,daska,6);tup(g_(52,"four"),.5);[drvo(g_(53,w_),.4,.8) for w_ in("good","strong")];[tup(g_(54,"fifteen")+.05*q,.10) for q in range(15)];papir(g_(54,"city's"),.3,.08);tup(g_(54,"never"),.3);[srce(z,.35) for z in np.arange(S(55),Z(55),.8)]
# 8 the plan
k=g_(56,"stop");vetar(k+.2,1.6,.03);tup(g_(57,"cure"),.3);sw(300,1100,.7,.06,g_(57,"cure"));tup(g_(57,"worse"),.4);pop(g_(58,"change"),.1);k=g_(58,"tear");[drvo(k+.16*q,.5) for q in range(9)];[noise(300,1600,.2,.16,k+.16*q,16) for q in range(9)];[cipela(z,.10) for z in np.arange(g_(58,"they",2),S(59),.36)]
pecat(g_(59,"ban"),.6);tup(g_(59,"music"),.25);tup(g_(59,"dancing"),.25);zv4(g_(60,"wedding"),.05);k=g_(60,"no",0,-.1);[sfx(th(160,90,.2,16),k-.15+.11*q,.4) for q in range(4)];tup(k+.28,.5);[noise(2200,6800,.05,.10*(.5+r.random()),z) for z in np.arange(S(61),Z(61),.13)];ljudi("cheer",g_(62,"brilliant"),.14)
koraci(S(63)-.1,S(65)-.2,BT,.30);tup(g_(64,"illegal"),.7);lanac(g_(64,"illegal"),.05)
# 9 the wagon
zvono_(S(65),.05);k=g_(66,"throw",0,.05);sw(260,900,.5,.10,k);tup(k+.62,.7);[cipela(z,.08) for z in np.arange(g_(66,"the",2),S(68)+1.1,.20)];[drvo(z,.07,.7) for z in np.arange(g_(66,"the",2),S(68)+1.,.43)];skripa(S(67)+.3,.6,.02);cvrcak(S(67),Z(93)-S(67),.008);koraci(S(67),Z(67),BT,.18,daska)
for k in(g_(93,"kicks"),g_(93,"kick",1)):sw(300,900,.12,.08,k-.08);tup(k+.10,.7)
skripa(S(68)+1.0,.5,.05);mis(g_(68,"looks",1)+.3,.0);k=g_(68,"locks",0,-.05);tup(k+.12,.9);drvo(k+.12,.7,.7);[lanac(k+.45+.2*q,.06) for q in range(2)]
vetar(S(69)-.1,Z(70)-S(69)+.8,.05);zvono_(S(69)+.2,.05);koraci(S(70),g_(70,"nobody")+.4,.46,.05)
# 10 the chapel
vetar(S(71),Z(71)-S(71),.02);koraci(S(71),S(72)-.2,BT,.16);koraci(S(72),S(73)-.2,BT,.09);zv4(g_(72,"cross"),.04);zv4(g_(73,"red"),.06);sw(300,800,.2,.06,g_(73,"cross",1)-.2);zvono_(g_(73,"cross",1),.06);pljus(g_(74,"splashes"),.22);k=g_(74,"pushes");tup(k+.1,.35);koraci(k+.3,S(75),BT,.20);koraci(S(75),g_(76,"stops")-.15,BT,.24);zvono_(g_(75,"once"),.05);zvono_(g_(75,"twice"),.05);koraci(g_(76,"stops"),g_(77,"right")+.02,2*BT,.26);noga(g_(77,"right")+.5,.12)
zvono_(S(78)-.3,.08);zvono_(g_(78,"most"),.06)
# 11 why
[noise(1500,5200,.16,.08,S(79)+.8*q) for q in range(3)];pop(g_(79,"nobody"),.12);sw(300,140,.5,.05,g_(80,"mold"));[sw(500+80*q,900+60*q,.25,.03,g_(80,"see")+.1*q-.3,1) for q in range(6)];skripa(g_(81,"cramps"),.4,.07);tup(g_(81,"you"),.4);[cipela(S(94)-.1+.33*q,.12) for q in range(5)];zv4(g_(94,"own"),.05);pop(g_(95,"annoy"),.14);ljudi("ooh",g_(95,"annoy")+.3,.14)
[noise(1800,6000,.14,.07,S(82)+.5*q+.05) for q in range(3)];[noise(900,4200,.16,.09,S(82)+.5*q+.95) for q in range(3)];tup(g_(82,"fear"),.9);zvono_(g_(83,"saint"),.06);ljudi("gasp",g_(83,"bodies"),.3);gomila_(g_(83,"bodies"),S(84),.10,noga,3);[pop(g_(84,a),.14) for a in("stage","band","showed")]
# 12 home
[cipela(S(85)+.42*q,.10) for q in range(6)];z=np.ceil(g_(85,"you",2)/.62)*.62
while z<g_(85,"nice")-.05:ekser(z,.16);z+=.62
cvrcak(S(86),Z(86)-S(86)+.6,.006);srce(Z(87)+.5,.16);srce(Z(87)+1.25,.2);noga(E["TAP"]+.27,1.1);daska(E["TAP"]+.27,.7)

sw(400,700,.2,.05,g_(96,"raises"));tup(g_(96,"they"),.3);koraci(g_(96,"dance")+.2,Z(96)+.3,BT,.2)
[noise(900,3200,.07,.10,z) for z in np.arange(S(97),Z(97)+.3,.35)];sw(300,500,.4,.03,g_(97,"smell"))
koraci(S(98),Z(98)+.4,BT,.24);gomila_(S(99),Z(99)+.4,.07,noga,4);pop(g_(99,"even"),.12)
[noise(2500,7000,.28,.14,g_(100,"underlined")+.5*q) for q in(0,1)];pop(S(100),.06)

z=np.ceil(S(101)/.62)*.62
while z<Z(101)+.3:ekser(z,.30);z+=.62
k=g_(102,"slips",0,-.05);sw(900,300,.25,.08,k);pljus(k+.22,.25);tup(k+.22,.4);sw(300,700,.3,.06,g_(102,"pick"));sw(500,800,.15,.06,g_(102,"turn"));kisa_(S(102)-.2,Z(102)-S(102)+.7,.06)
[cipela(z,.08) for z in np.arange(g_(103,"change"),g_(103,"change")+.9,.15)];zv4(g_(103,"fresh"),.05);tup(g_(103,"nobody"),.35);mis(Z(104)+.2,.02);pop(g_(105,"you",1),.06);novac(g_(106,"couldn't")+.2,4,.03)
k=g_(107,"whistles",0,-.5);sw(1500,1900,.18,.04,k);sw(1900,1500,.2,.04,k+.2);noise(2500,7500,.35,.10,g_(107,"whistles",0,.05))
