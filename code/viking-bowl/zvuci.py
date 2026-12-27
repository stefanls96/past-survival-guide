S=lambda i:M[i]["s"]
g_=lambda i,w,k=0,d=0:W(i,w,k)+d
for z in E["W"]:noise(500,5200,.26,.13,z-.08)
def frk(t,g=.3):noise(180,1400,.35,g,t,6);sfx(modes([(150,1),(210,.6)],.3,9),t,g*.4);noise(900,3000,.12,g*.6,t+.05,20)
def pljuv(t,g=.25):noise(1200,6000,.07,g,t,40);pljus(t+.22,.12)
def lavor(t,g=.4):drvo(t,g,1.3);pljus(t+.03,g*.25)
def blub(t,g=.2):sw(140,420,.16,g,t);sw(180,520,.10,g*.7,t+.13)
voda(.1,S(4),.035);lavor(g_(0,"one"),.5)
for k in range(5):pljus(S(1)+.2+k*.42,.16)
for k in range(5):pljus(g_(1,"then")+.1+k*.28,.14)
frk(g_(1,"blows")+.02,.42);pljuv(g_(1,"spits")-.05,.35);lavor(g_(2,"passes")+.6)
for q,z in enumerate(np.arange(S(3),g_(3,"in"),.42)):(pljus(z,.14) if q%4<2 else frk(z,.26) if q%4==2 else pljuv(z,.25))
blub(g_(3,"in")+.2,.18)
for k in range(12):pop(S(4)+.075*k,.07)
sfx(modes([(311,1),(294,.6)],.5,6),g_(4,"number")+.1,.16);sfx(th(120,40,.5,8),g_(4,"number")+.1,.55)
frk(g_(5,"cold")-.35,.18);noise(300,5000,.40,.9,g_(5,"cold"),8);sfx(th(300,120,.25,12),g_(5,"cold"),.5);pljus(g_(5,"cold")+.12,.4)
for k in range(8):srce(S(6)+k*.5,.18) if S(6)+k*.5<S(7)-.1 else 0
pop(S(7),.1);pop(g_(7,"i've",1),.1);vetar(g_(7,"i've",1),1.5,.2);[srce(g_(7,"and")+k*.46,.26) for k in range(4)]
frk(S(8)+.65,.35);[cipela(S(9)+.05+k*.26,.13) for k in range(4)];lavor(g_(9,"holds"),.6);[srce(S(9)+k*.5,.22) for k in range(8)]
pljus(S(10)+.3,.10);blub(g_(10,"something"),.24);blub(g_(10,"looks"),.28);[pop(M[10]["e"]+k,.14) for k in(.38,.66)];ljudi("gasp",M[10]["e"]+.02,.30);sfx(modes([(98,1),(104,.8)],.9,3),g_(10,"something"),.18)
zv4(g_(11,"youtube"),.05)
for k,z_ in enumerate((g_(11,"like"),g_(11,"share"),g_(11,"subscribe"))):sw(420,1300,.16,.09,z_-.02);pop(z_+.30,.16);sfx(modes([((1046,1318,1568)[k],1),((2093,2637,3136)[k],.4)],.35,9),z_+.31,.07)
