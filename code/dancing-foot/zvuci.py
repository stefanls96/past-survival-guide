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
# a step on every .46, also over the seam
for q in range(40):
    t=(q+.5)*.46
    if t<S(2)-.2:noga(t,.24)
    if D-t>E["PR"]:noga(D-t,.24)
sw(300,520,.20,.06,g_(0,"1518")-.1);tup(g_(0,"four")-.05,.3);pop(g_(1,"music"),.07);pop(g_(1,"party"),.07)
[noga(g_(2,"footsteps",0,-.15)+.17*q,.12+.03*q) for q in range(5)];k=g_(2,"open",0,-.05);skripa(k,.35,.05);drvo(k+.24,.4)
koraci(S(3)-.05,Z(3)+.15,.46,.22);gomila_(S(3)-.05,Z(3)+.15,.10,noga,4);tup(g_(3,"thirty"),.5);drvo(Z(3)+.16+.55,.6)
[sw(180,150,.30,.05,g_(4,"think")+.4*q) for q in range(3)];ljudi("ooh",g_(5,"dance"),.25);pop(g_(5,"day"),.1);pop(g_(5,"night"),.1);zv4(g_(5,"until"),.05)
sw(200,1200,.3,.10,g_(6,"band")-.35);ljudi("ooh",g_(6,"band")+.1,.2);gomila_(g_(6,"band"),S(8),.05)
k=g_(7,"drops",0,-.05);sw(700,300,.3,.05,k);tup(k+.62,.3);sw(300,700,.3,.06,g_(7,"climbs"));plac(g_(7,"mother")+.1,.035);plac(g_(7,"stranger")+.2,.04)
koraci(S(9)-.05,g_(10,"you")-.15,BT,.42);tup(g_(10,"stop"),.35);K0=Z(10)
for q,z in enumerate(E["RIB"]):sw(420,1300,.16,.08,z-.02);pop(z+.30,.15);sfx(modes([((1046,1318,1568)[q],1),((2093,2637,3136)[q],.4)],.35,9),z+.31,.06)
[srce(K0+.5+.85*q,.20+.05*q) for q in range(3)];[noga(K0+2.05+.045*q,.05) for q in range(20)];koraci(S(11)-.05,E["PR"]-.05,BT/2,.34)
