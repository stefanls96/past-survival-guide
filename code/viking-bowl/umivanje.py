# washing and drops, the same as in viking-diary/render.py
def umiva(c,x,t,j,u,faza):
    """one Viking and what he does with the water: 0 face, 1 hair, 2 nose, 3 spit"""
    N=dict(VK[j],lice=(-1,1))
    if faza==0:q=.5+.5*sin(u*15);person(c,(x,GY),.92,N,t,ex("smile",lid=1),la=(-44,58-62*q),ra=(92,-4+62*q),lh="mah",rh="mah",lean=.05,seed=j,head=.06*sin(u*7.5))
    elif faza==1:person(c,(x,GY),.92,N,t,ex("grin",lid=.8),la=(-104,-34+34*sin(u*13)),ra=(122,-34+34*cos(u*13)),lh="mah",rh="mah",lean=.05,seed=j,head=.10*sin(u*13))
    elif faza==2:q=sm(u/.35);person(c,(x,GY),.92,dict(VK[j],lice=(1,)),t,ex("angry",lid=1,mo=0),ra=(74,64),rh="drz",la=(-120,430),lean=.12*q,head=.16*q,seed=j,sq=1-.04*sin(max(0,u-.35)*30)*(u<.8))
    else:q=dr(u,.0,.25);person(c,(x,GY),.92,VK[j],t,ex("wow",mo=.5) if u<.45 else ex("grin",look=(.8,0)),la=(-150,440),ra=(150,440),lean=.14*q-.10*dr(u,.5,.3),head=.18*q-.1*dr(u,.5,.3),seed=j)
def kapi(c,x,y,u,n,col,vx=300,vy=-300,seed=1):
    r_=random.Random(seed)
    for j in range(n):
        h=u-.03*j*.5
        if 0<h<.8:
            X=x+vx*(.4+.9*r_.random())*h;Y=y+vy*(.3+r_.random())*h+1500*h*h;c.new_path()
            if Y>806:continue                                             # it has reached the water
            E(c,X,Y,5+7*r_.random(),6+7*r_.random());c.set_source_rgba(*col,.9);c.fill()
