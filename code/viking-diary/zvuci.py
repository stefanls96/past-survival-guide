S=lambda i:M[i]["s"]
g_=lambda i,w,k=0,d=0:W(i,w,k)+d
for z in E["W"]:noise(500,5200,.26,.13,z-.08)
def frk(t,g=.3):noise(180,1400,.35,g,t,6);sfx(modes([(150,1),(210,.6)],.3,9),t,g*.4);noise(900,3000,.12,g*.6,t+.05,20)
def pljuv(t,g=.25):noise(1200,6000,.07,g,t,40);pljus(t+.22,.12)
def lavor(t,g=.4):drvo(t,g,1.3);pljus(t+.03,g*.25)
# 1 bowl
voda(S(0),S(5)-S(0),.035);lavor(g_(0,"one"),.5)
for k in range(6):pljus(S(1)+.2+k*.42,.16)
for k in range(5):pljus(g_(1,"then")+.1+k*.28,.14)
frk(g_(1,"blows")+.02,.42);pljuv(g_(1,"spits")-.05,.35);lavor(g_(2,"passes")+.6)
for q,z in enumerate(np.arange(S(3),g_(3,"in"),.42)):(pljus(z,.14) if q%4<2 else frk(z,.26) if q%4==2 else pljuv(z,.25))
for k in range(4):sw(180,340,.12,.07,g_(3,"in")+.1+k*.35)
for k in range(6):pop(S(4)+.17*k,.09)
sfx(modes([(311,1),(294,.6)],.5,6),g_(4,"number")+.1,.16);th_=th(120,40,.5,8);sfx(th_,g_(4,"number")+.1,.5)
for k in range(5):pop(g_(5,"i")+.18*k,.08)
sfx(modes([(196,1),(185,.8)],.4,7),g_(5,"worst"),.13);skripa(S(6)+.02,.18,.07)
for z in("wasn't",):[pecat(g_(6,z,k)+.25,.5) for k in(0,1)]
drvo(g_(6,"somebody"),.6);sw(520,240,.4,.08,g_(6,"somebody")+.35)
# 2 letter
for k in range(9):noise(2400,7000,.07,.05,S(7)+.2+k*.28)
for z in("teachers","mosque","money"):pop(g_(7,z));zv4(g_(7,z)+.05,.04)
novac(g_(7,"money"),5,.05);[sfx(modes([(1900+90*k,1),(3300,.5)],.3,12),g_(7,"because")+.3+.5*k,.06) for k in range(5)]
ljudi("cheer",g_(8,"yes"),.30);[sfx(modes([(4200,1),(4500,.8)],.12,16),g_(8,"looks")+.3+k*.32,.026) for k in range(8)]
sw(300,1200,.18,.09,g_(9,"just"));sfx(modes([(311,1),(277,.7)],.5,5),g_(9,"just")+.1,.13)
for z in("read","hand","make"):pop(g_(10,z))
papir(g_(10,"read"),.3,.09);novac(g_(10,"four"),9,.06);skripa(S(11)+.2,.45,.09);sfx(modes([(196,1),(185,.8)],.6,5),g_(11,"have"),.14);[sw(3400,3700,.05,.02,g_(11,"have")+.3+k*.12) for k in range(4)]
# 3 cold
vetar(S(14),S(15)-S(14),.05)
for q in np.arange(S(14),g_(14,"and"),.38):lopta(q,.12,.8)
sfx(modes([(98,1),(116.5,.8)],1.6,2),g_(15,"winter"),.18)
for a,b,g in((S(15),S(16),.20),(S(17),g_(17,"have"),.13),(S(18),S(20),.14),(S(21),S(22),.17)):vetar(a,b-a,g)
sw(900,300,.2,.08,g_(16,"second"));papir(g_(16,"second"),.3,.1)
for k in range(7):korak(S(17)+.1+k*.32,.18)
staklo(g_(17,"brick")-.1,.20);[drvo(g_(17,"brick")+.02+k*.35,.45,2.2) for k in range(4)];plamen(g_(17,"have"),S(18)-g_(17,"have"),.28);[pljus(g_(17,"have")+.4+k*.7,.05) for k in range(4)]
ljudi("haha",g_(18,"die")+.2,.20)
for q in np.arange(S(19),S(20)-.1,.30):korak(q,.16)
for z,k in(("shirt",0),("coat",0),("another",0),("sheepskin",0),("cloak",0),("trousers",0),("boots",0),("boots",1)):papir(g_(20,z,k),.25,.12);lopta(g_(20,z,k),.2,1)
for k in range(5):skripa(g_(21,"can't")+k*.35,.2,.04)
sw(180,620,.8,.10,g_(21,"lift"));sfx(th(110,45,.4,8),g_(21,"lift")+.9,.6);sfx(modes([(98,1),(104,.8),(147,.5)],.9,2.2)*np.hanning(int(.9*SR)),g_(21,"lift")+1.1,.30)
# 4 nomads
for q in np.arange(S(22),S(23)-.2,.19):lopta(q,.07,1.2)
for a in(S(22)+.5,S(22)+2.6,S(49)+1.2):sfx(nz(200,700,1.3)*(.6+.4*np.sin(2*np.pi*210*np.arange(int(1.3*SR))/SR)),a,.05)
voda(S(23),S(25)-S(23),.05);[korak(S(23)+k*.28,.12) for k in range(6)];pecat(g_(23,"grabs"),.45);sfx(modes([(311,1),(294,.6)],.3,8),g_(23,"grabs")+.05,.1)
[zv4(g_(24,"magic")+k*.2,.035,(1046,1318,1568,2093)) for k in range(3)];sfx(modes([(156,1),(147,.8)],.9,3),g_(24,"if"),.16)
voda(S(25),S(26)-S(25),.09);[sfx(modes([(4200,1),(4500,.8)],.12,16),S(25)+k*.45,.028) for k in range(14)];[pljus(S(25)+.4+k*.7,.07) for k in range(7)];sfx(modes([(196,1),(185,.8)],.5,6),g_(25,"criminal")-.2,.13)
[noise(2400,7000,.07,.04,S(26)+k*.26) for k in range(12)];[pop(g_(26,z)) for z in("rivers","bandits","ice")];[zv4(g_(26,"when")+.6*k,.035) for k in range(4)]
noise(900,6000,.09,.9,g_(27,"slap")+.03,45);sfx(th(240,90,.12,30),g_(27,"slap")+.03,.8);ljudi("ooh",g_(27,"slap")+.12,.32)
# 5 king
sfx(th(70,38,.9,4),S(28)+.05,.8);ljudi("haha",g_(28,"and",2),.25);novac(g_(28,"throws")-.2,16,.055);novac(g_(28,"throws")+.6,12,.045);papir(S(29),.4,.09);[pop(g_(29,z)) for z in("pearls","beautiful")];zv4(g_(29,"perfume"),.05)
[cipela(S(30)+.3+k*.30,.22) for k in range(6)];sfx(modes([(98,1),(104,.6)],1.5,1.6),g_(30,"isn't"),.18);papir(S(31),.3,.10)
for k in range(9):srce(S(33)+.0+k*.62,.18) if S(33)+k*.62<S(35)-.3 else 0
[sfx(modes([(4200,1),(4500,.8)],.12,16),S(34)+k*.4,.024) for k in range(7)];[pop(g_(34,z)) for z in("ways","answer")]
sw(700,250,.3,.05,g_(36,"about"));papir(g_(36,"about")+.1,.5,.07);lopta(g_(36,"about")+.72,.35,1.1);ljudi("gasp",g_(36,"about")+.75,.2)
[korak(g_(37,"i",1)+k*.36,.14) for k in range(12)];ljudi("haha",g_(38,"the")+.5,.30)
# 6 vikings
for a,b in((S(41),S(44)),(g_(44,"i"),S(46)),(S(48),S(49)-.2),(S(59),S(62)),(S(63),S(65)-.3)):more(a,b-a,.06)
[sfx(modes([(196,1),(185,.8)],.35,8),g_(40,z),.10) for z in("money","friends","nowhere")];[cipela(g_(40,"and",1)+k*.18,.2) for k in range(5)]
sfx(modes([(98,1),(147,.7),(196,.5)],1.8,1.0)*np.hanning(int(1.8*SR)),S(41)+.4,.30);sfx(modes([(110,1),(165,.7),(220,.5)],1.6,1.0)*np.hanning(int(1.6*SR)),g_(41,"vikings")-.2,.32);ljudi("cheer",g_(41,"vikings"),.25)
zv4(S(42)+.3,.06);zv4(g_(43,"red"),.05);[kist(g_(43,"they've")+.3+k*.35,.09) for k in range(7)]
for z,f_ in(("axe",1900),("sword",2500),("knife",3300)):sfx(modes([(f_,1),(f_*1.62,.6),(f_*2.3,.4)],.9,5),g_(44,z),.09);noise(2500,8000,.12,.10,g_(44,z),20)
[sfx(nz(120,420,.7),g_(44,"when",1)+k*1.0,.09) for k in range(2)];[cipela(g_(44,"i")+k*.2,.18) for k in range(12)];drvo(g_(44,"toilet"),.5)
for z,k in(("one",0),("two",0)):zvon(g_(45,z,k),.07,1500)
zv4(g_(45,"wife"),.05);zvon(S(46)+.1,.09,2100);zvon(g_(46,"somebody")+.3,.05,2100);sfx(modes([(196,1),(185,.8)],.5,6),g_(47,"arrived"),.10)
[zv4(S(48)+.4+k*1.1,.04) for k in range(4)];[sfx(modes([(523+90*k,1),(1046,.4)],.4,6),g_(49,"morning")-.1+.0*k,.0) for k in range(1)]
for k,f_ in enumerate((760,980,880,600)):sw(f_,f_*1.12,.16,.07,g_(49,"morning")+.15+k*.17,8)
# 7 bowl
lavor(S(50)+.3);frk(g_(51,"cold")-.35,.18);noise(300,5000,.40,.9,g_(51,"cold"),8);sfx(th(300,120,.25,12),g_(51,"cold"),.5);pljus(g_(51,"cold")+.12,.4)
[noise(2600,6500,.12,.05,g_(52,"comb")+k*.25) for k in range(8)];[pljus(g_(52,"into")+k*.3,.08) for k in range(3)]
for k in range(14):srce(S(53)+k*.62,.15+.008*k) if S(53)+k*.62<g_(54,"i've")-.1 else 0
[pop(g_(54,"i've",k),.1) for k in(0,1,2)];vetar(g_(54,"i've",1),1.6,.18)
for k in range(16):srce(g_(54,"and")+k*.52,.22) if g_(54,"and")+k*.52<S(57)-.2 else 0
frk(S(55)+.75,.35);pljuv(S(55)+1.3,.25);[cipela(S(56)+.05+k*.26,.13) for k in range(4)];lavor(g_(56,"holds"),.6);pljus(S(57)+.3,.10)
def blub(t,g=.2):sw(140,420,.16,g,t);sw(180,520,.10,g*.7,t+.13)
blub(g_(57,"something"),.22);blub(g_(57,"looks"),.26);[pop(M[57]["e"]+k,.13) for k in(.42,.72)];ljudi("gasp",M[57]["e"]+.02,.28);sfx(modes([(98,1),(104,.8)],.9,3),g_(57,"something"),.16);blub(M[57]["e"]+1.05,.16)
[noise(2400,7000,.07,.05,S(58)+k*.22) for k in range(13)];noise(1800,6000,.35,.14,g_(58,"underlined"))
# 8 god
ljudi("party",S(59),.10);[korak(S(60)+.4+k*.3,.12) for k in range(7)];drvo(g_(60,"big"),.6,.7);sfx(modes([(98,1),(147,.6)],1.2,2),g_(60,"big")+.1,.14);skripa(g_(60,"bows"),.25,.04)
[lopta(g_(62,"and")+k*.35,.2,1.2) for k in range(4)]
for k in range(12):noise(500,2600,.08,.16,g_(62,"dogs")+k*.21,30)
for k in(0,.5):sw(260,420,.13,.14,g_(62,"dogs")-.3+k,30)
[sfx(modes([(4200,1),(4500,.8)],.12,16),g_(62,"at")+k*.4,.024) for k in range(9)];ljudi("haha",S(63)+.2,.28);[lopta(S(63)+k*.39,.25,.9) for k in range(6)];pop(g_(64,"and",1));sfx(modes([(196,1),(185,.8)],.5,6),g_(64,"and",1)+.1,.09)
# 9-11 funeral: quiet and real
def zvonce(t,g=.14):sfx(modes([(98,1),(196,.5),(294,.3),(392,.15)],3.2,1.1),t,g)
for z in(S(65)-.15,S(70)+.1,S(75),S(82)+1.2,S(91),S(93)+4.2):zvonce(z)
vetar(S(65),S(69)-S(65),.05);plamen(g_(68,"while"),S(69)-g_(68,"while"),.20);ljudi("party",g_(68,"while"),.09);plamen(S(72),S(73)-S(72),.16)
skripa(S(73)+.4,1.6,.05);voda(S(73),2.5,.07);vetar(S(74),S(80)-S(74),.045)
[zvon(g_(80,"gives")+k*.14,.035,2300) for k in(0,1)];plamen(S(80),S(81)-S(80),.10);[korak(g_(80,"and")+k*.55,.10) for k in range(5)]
t_=S(81)
k=0
while t_<S(82)-.25:g__=(.15+.12*min(1,(t_-S(81))/2.2)) if t_<M[81]["e"]-.05 else .75;drvo(t_,g__,.55);sfx(th(120,55,.25,14),t_,g__*.9);drvo(t_+.03,g__*.6,.7);t_+=.50 if k<3 else .42;k+=1
plamen(S(83),S(85)-S(83),.12)
for k in range(5):noise(300,2500,.35,.14,g_(83,"and",1)+.18*k);sfx(th(140,60,.2,16),g_(83,"and",1)+.18*k+.55,.35)
plamen(g_(83,"and",1)+.8,S(84)-g_(83,"and",1)-.8,.35);vetar(g_(83,"wind")-.6,4.2,.34);noise(80,900,2.8,.30,g_(83,"and",2));plamen(g_(83,"and",2),S(84)-g_(83,"and",2),.75)
plamen(S(84),S(91)-S(84),.22);plamen(S(90),S(91)-S(90),.45);vetar(S(90),S(91)-S(90),.16);vetar(S(91),S(94)-S(91),.07);[noise(2500,8000,.03,.06,S(91)+k*.55,60) for k in range(8)]
[skripa(g_(88,"worms")+k*.12,.12,.02) for k in range(5)]
# 12 book
[noise(2400,7000,.07,.04,S(94)+k*.26) for k in range(6)];[pop(g_(94,z)) for z in("wild",)];pop(g_(94,"and"));papir(S(95),.5,.13);[pop(g_(95,z),.09) for z in("faces","silver","door")];lavor(g_(95,"bowl"),.6)
sw(700,120,1.0,.07,g_(96,"lost"));papir(g_(96,"little")-.4,.9,.16);[cipela(g_(96,"until")+k*.22,.13) for k in range(6)];papir(g_(96,"opened"),.5,.16);noise(300,2500,.5,.10,g_(96,"opened"));zv4(g_(96,"there",1),.05)
vetar(S(97),S(98)-S(97),.12);[korak(S(97)+.2+k*.5,.09) for k in range(9)];plamen(S(98),S(99)-S(98),.28);[noise(2400,7000,.07,.05,g_(98,"i'm")+k*.24) for k in range(8)];voda(S(99),S(100)-S(99)+2,.05);lavor(S(99)+.2,.5);frk(S(99)+1.1,.25);zv4(g_(100,"too")+.25,.06)

# like, share, subscribe
def lssz(T3,out):
    for k,z_ in enumerate(T3):sw(420,1300,.16,.09,z_-.02);pop(z_+.30,.16);sfx(modes([((1046,1318,1568)[k],1),((2093,2637,3136)[k],.4)],.35,9),z_+.31,.07)
    sw(1200,380,.22,.08,out)
if len(M)>101:lssz([g_(101,q) for q in("like","share","subscribe")],g_(101,"and",1)+.15);lavor(g_(101,"bowl"),.5);zv4(g_(101,"bowl")+.1,.05);ljudi("haha",M[101]["e"]+.1,.18)
