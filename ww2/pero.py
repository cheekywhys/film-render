import cairocffi as cairo, numpy as np, cv2, math, sys, subprocess
W,H=1920,1080
INK=(.13,.10,.14)
def n1(seed,n,step,wl):
    r=np.random.RandomState(seed%(2**31)); k=max(4,int(n*step/wl)+4); v=r.randn(k)*.6
    x=np.linspace(0,k-1.001,n); i=x.astype(int); f=x-i; f=f*f*(3-2*f); return v[i]*(1-f)+v[np.minimum(i+1,k-1)]*f
def smooth(P,step=4):
    P=np.asarray(P,float)
    if len(P)>2:
        Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
        for i in range(1,len(Q)-2):
            t=np.linspace(0,1,14,endpoint=False)[:,None]; a,b,c,d=Q[i-1:i+3]
            o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(-a+3*b-3*c+d)*t**3))
        P=np.vstack(o+[P[-1:]])
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(5,int(d[-1]/step)); s=np.linspace(0,d[-1],n)
    return np.c_[np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]
def ink(c,P,w=9,seed=0,t0=.15,t1=.1,amp=1.8,frac=1,col=INK,a=1,press=None):
    P=smooth(P); n=len(P); T=np.gradient(P,axis=0); T/=np.hypot(*T.T)[:,None]+1e-9; N=np.c_[-T[:,1],T[:,0]]
    P=P+N*(n1(seed,n,4,85)*amp+n1(seed+5,n,4,22)*amp*.22)[:,None]
    u=np.linspace(0,1,n); pr=np.minimum(1,np.minimum((u+.004)/max(t0,.01),(1.004-u)/max(t1,.01)))**.65
    if press is not None: pr=pr*np.interp(u,np.linspace(0,1,len(press)),press)
    hw=np.maximum(.5,w/2*pr*(1+.22*n1(seed+9,n,4,60)+.1*n1(seed+11,n,4,12)))
    m=max(2,int(n*frac)); L=P[:m]+N[:m]*hw[:m,None]; R=P[:m]-N[:m]*hw[:m,None]; Z=np.vstack([L,R[::-1]])
    c.set_source_rgba(*col,a); c.move_to(*Z[0]); [c.line_to(*z) for z in Z[1:]]; c.close_path(); c.fill()
    return P[m-1]
def surf(): 
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_fill_rule(cairo.FILL_RULE_WINDING); return s,c
def arr(s): return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)
def mask(P):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(np.asarray(P)*16).astype(np.int32)],255,cv2.LINE_AA,4); return m
rs=np.random.RandomState(3)
def cloud(sc,seed,o=4):
    r=np.random.RandomState(seed); a=np.zeros((H,W),np.float32)
    for i in range(o):
        k=max(2,int(sc/2**i)); a+=cv2.resize(r.randn(H//k+3,W//k+3).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.55**i
    return a/a.std()
GR=cv2.GaussianBlur(rs.randn(H,W).astype(np.float32),(0,0),1.1); GR/=GR.std()
PAP=np.clip(np.array([222,238,246],np.float32)+GR[...,None]*2.6+cloud(300,1)[...,None]*2,0,255)
r=np.random.RandomState(8); ST=cv2.GaussianBlur(cv2.warpAffine(cv2.GaussianBlur(r.randn(H,W).astype(np.float32),(0,0),sigmaX=46,sigmaY=1.6),cv2.getRotationMatrix2D((960,540),-24,1.5),(W,H),borderMode=cv2.BORDER_REFLECT),(0,0),.7); ST/=ST.std()
BL=cloud(260,4,5); BM=cloud(38,14,3)
def wash(img,m,col,k=1,edge=.3,tex=.07,mult=False,box=None):
    ys,xs=np.where(cv2.resize(m,(W//8,H//8),interpolation=cv2.INTER_AREA)>0)
    if not len(ys): return
    y0,y1,x0,x1=max(0,ys.min()*8-16),min(H,ys.max()*8+24),max(0,xs.min()*8-16),min(W,xs.max()*8+24)
    M=m[y0:y1,x0:x1].astype(np.float32)/255; b=cv2.resize(cv2.GaussianBlur(cv2.resize(M,None,fx=.25,fy=.25),(0,0),3.5),(M.shape[1],M.shape[0]))
    e=np.clip(1-b,0,1)*M; t=ST[y0:y1,x0:x1]*tex*.28+BL[y0:y1,x0:x1]*tex*1.0+BM[y0:y1,x0:x1]*tex*.45+GR[y0:y1,x0:x1]*tex*.35
    A=(M*np.clip(k*(1+t*.5),0,1))[...,None]; C=np.array(col[::-1],np.float32)*(1-edge*e*.9+t)[...,None]; I=img[y0:y1,x0:x1]
    img[y0:y1,x0:x1]=I*(1-A)+(I*C/255 if mult else np.clip(C,0,255))*A
# ---------- фон
def bg():
    I=PAP.copy(); F=np.full((H,W),255,np.uint8)
    sky=mask([(24,30),(1058,22),(1062,1130),(20,1140)]); g=np.linspace(0,1,H)[:,None]
    wash(I,sky,(118,190,205),.92,.12,.09); wash(I,(sky*np.clip((g-.28)*2.6,0,.85)).astype(np.uint8),(250,214,160),.9,0,.05)
    sea=mask([(20,985),(1062,978),(1060,1290),(20,1290)]); wash(I,sea,(58,132,158),.95,.3,.1)
    s,c=surf()
    r=np.random.RandomState(5)
    for i in range(34):
        x=r.randint(40,960);y=1000+r.randint(0,120);l=r.randint(26,90); ink(c,[(x,y),(x+l*.5,y-5),(x+l,y+1)],5,i,.3,.5,1,col=(.93,.95,.86),a=.85)
    def cl(x,y,k,sd):
        B=[(-150,30),(-165,-10),(-110,-48),(-70,-40),(-40,-100),(30,-112),(72,-60),(130,-62),(168,-14),(150,30),(96,52),(30,40),(-34,56),(-96,42),(-150,30)]; P=smooth([(x+a*k,y+b*k) for a,b in B]); m=mask(P)
        wash(I,m,(250,243,226),.97,.05,.04); wash(I,cv2.bitwise_and(m,mask(P+[14*k,46*k])),(178,196,212),.55,.1,.06)
        for a,b in ((0,4),(3,6),(6,9),(10,12),(12,14)): ink(c,[(x+p*k,y+q*k) for p,q in B[a:b+1]],7,sd+a,.25,.3,2.5)
        ink(c,[(x-60*k,y-10*k),(x-20*k,y-34*k),(x+14*k,y-18*k)],4,sd+20,.3,.6)
    cl(262,420,1.05,40); cl(850,620,.8,60); cl(720,250,.55,70)
    # островок с маяком
    P=smooth([(760,992),(800,930),(860,905),(930,925),(990,955),(1060,975)]); wash(I,mask(np.vstack([P,[(1060,1000),(760,1000)]])),(112,142,92),1,.35,.1); ink(c,P[::6],7,81,.2,.1,2.5)
    t=[(842,915),(852,790),(894,790),(906,915)]; wash(I,mask(t),(248,238,220),1,.2); 
    for a in (0,2): wash(I,mask([(844+a*3.2,898-a*32),(904-a*3,898-a*32),(902-a*3,872-a*32),(846+a*3.2,872-a*32)]),(206,66,54),1,.2)
    wash(I,mask([(856,790),(860,756),(887,756),(890,790)]),(250,206,90),1,.2); wash(I,mask([(846,758),(873,726),(900,758)]),(206,66,54),1,.2)
    for i,q in enumerate([[(842,915),(847,850),(853,788)],[(906,917),(900,850),(893,788)],[(838,790),(872,786),(906,791)],[(858,788),(861,756)],[(888,788),(886,756)],[(842,760),(873,722),(905,760)],[(843,759),(872,762),(903,758)]]): ink(c,q,6,90+i,.1,.15,1.2)
    # холм
    hp=smooth([(16,1262),(160,1215),(340,1192),(560,1188),(780,1202),(940,1232),(1064,1275)]); h=mask(np.vstack([hp,[(1062,1896),(18,1900)]])); wash(I,h,(126,170,78),1,.18,.12)
    wash(I,mask(np.vstack([smooth([(16,1560),(250,1500),(560,1530),(820,1470),(1064,1500)]),[(1062,1896),(18,1900)]])),(84,134,70),.85,.12,.14)
    ink(c,hp[::10],10,120,.1,.1,3,press=[.7,1,.6,1,.8])
    for i in range(46):
        x=r.randint(40,1030); y=r.randint(1262,1870); k=.7+(y-1250)/600
        if 210<x<870 and y<1440: continue
        for j in (-1,0,1): ink(c,[(x+j*9*k,y),(x+j*13*k,y-18*k),(x+j*22*k,y-(34-abs(j)*8)*k)],5*k,i*3+j+300,.05,.8,.8,col=(.13,.26,.13),a=.9)
        if i%4==0:
            for q in range(5):
                a=q*1.257; wash(I,mask(smooth([(x+40+math.cos(a)*11*k+math.cos(b)*8*k,y-20+math.sin(a)*11*k+math.sin(b)*8*k) for b in np.linspace(0,6.28,8)])),[(252,244,230),(246,180,90),(236,130,130)][i%3],1,.15)
            wash(I,mask(smooth([(x+40+math.cos(b)*6*k,y-20+math.sin(b)*6*k) for b in np.linspace(0,6.28,8)])),(240,190,60),1,.2)
    put(I,s); return I
def put(I,s,grain=True):
    A=arr(s).astype(np.float32); a=A[...,3:]/255
    if grain: g=np.clip(1.06-.13*np.clip(GR,0,3),0,1)[...,None]; A=A*g; a=a*g
    I[:]=I*(1-a)+A[...,:3]
# ---------- герой
BASE=dict(x=540,y=1085,sx=1.,sy=1.,sh=0.,rot=0.,lx=0.,ly=0.,eo=1.,eo2=1.,es=1.,px=0.,py=0.,ps=1.,ba=0.,bh=0.,mw=78.,mo=0.,mc=22.,mt=0.,teeth=0.,pinch=0.,disc=1.,hat=0.,cheek=0.,sweat=0.)
R=292
def body(p,n=72):
    t=np.linspace(0,2*np.pi,n,endpoint=False); x=np.cos(t)*R; y=np.sin(t)*R
    fl=np.clip((y-R*.86)/(R*.14),0,1); y=y-fl*R*.05                        # присел на траву
    y0=y.copy(); x=x*p['sx']*(1+.10*(1-p['sy'])*y/R); y=y*p['sy']; x=x+p['sh']*(-y0)
    return t,T(p,np.c_[x,y])
def T(p,P):
    a=p['rot']; c,s=math.cos(a),math.sin(a); P=np.asarray(P,float); return np.c_[P[:,0]*c-P[:,1]*s+p['x'],P[:,0]*s+P[:,1]*c+p['y']]
def F(p,P): # точка на лице (в долях шара) -> экран, с заворотом по сфере
    P=np.asarray(P,float); x=P[:,0]+p['lx']; y=P[:,1]+p['ly']; k=np.sqrt(np.clip(1-(x/R)**2*.35-(y/R)**2*.2,.3,1)); x=p['lx']+(P[:,0])*k; 
    return T(p,np.c_[x*p['sx']+p['sh']*(-y),y*p['sy']])
def el(cx,cy,a,b,n=26,ph=0,sq=0): 
    t=np.linspace(0,2*np.pi,n)+ph; return np.c_[cx+np.cos(t)*a,cy+np.sin(t)*b*(1+sq*np.cos(t))]
def strokes(p,sd,sketch=False):
    """список штрихов тушью: (точки, толщина, t0, t1, нажим)"""
    t,B=body(p); g=lambda a,b:B[np.arange(int(a/360*72),int(b/360*72)+1)%72][::5]
    S=[(g(195,375),11,.3,.25,[.6,.8,1]),(g(350,480),17,.25,.3,[.7,1.1,1.1,.8]),(g(100,215),13,.2,.3,[1,.9,.7])]
    return S
def eye(p,I,c,s,sd,fx,op,big):
    a=66*p['es']*big; b=82*p['es']*big*max(.05,min(op,1.35)); cx=fx; cy=-58
    if op<.16:
        q=1 if p['mc']>=0 else -1
        E=F(p,[(cx-a*.95,cy+10),(cx-a*.3,cy-12*q),(cx+a*.4,cy-13*q),(cx+a,cy+8)]) if p['pinch']<.5 else None
        if E is None:
            d=-s; ink(c,F(p,[(cx-d*a*.8,cy-34),(cx+d*a*.7,cy+4)]),14,sd,.2,.3,1.5); ink(c,F(p,[(cx+d*a*.75,cy+2),(cx-d*a*.85,cy+36)]),13,sd+1,.2,.4,1.5)
        else: ink(c,E,14,sd,.2,.3,1.5); ink(c,F(p,[(cx+s*a*.8,cy),(cx+s*a*1.25,cy-14)]),7,sd+4,.1,.7)
        return
    E=F(p,smooth(el(cx,cy,a,b,ph=.4,sq=.05*s),9)); put(I,c._s); c._clear(); wash(I,mask(E),(253,250,242),1,.10,.02)
    m=mask(E); pr=25*p['ps']*p['es']; dx=p['px']*a*.5; dy=p['py']*b*.5
    pu=F(p,el(cx+dx,cy+dy,pr,pr*1.15)); wash(I,cv2.bitwise_and(m,mask(pu)),(30,22,32),1,0,.02); wash(I,mask(F(p,el(cx+dx-pr*.3,cy+dy-pr*.45,pr*.3,pr*.33))),(255,255,250),1,0,0)
    wash(I,cv2.subtract(m,mask(E+[0,16])),(150,160,190),.5,0,.05)
    n=len(E); ro=lambda u,v:E[(np.linspace(u,v,12)*n).astype(int)%n]
    ink(c,ro(.40,.97),12,sd,.25,.2,1.6,press=[.7,1.1,1]); ink(c,ro(.92,1.46),7,sd+1,.3,.35,1.6)
def hero(I,p,sd,fill=True):
    s,c=surf(); 
    def clr(): c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.restore()
    class C:                                     # тонкая обёртка: туш поверх красок по порядку
        _s=s; _clear=staticmethod(clr)
        def __getattr__(self,k): return getattr(c,k)
    c2=C(); t,B=body(p); m=mask(smooth(np.vstack([B,B[:1]]),9)+[3,2]); r=np.random.RandomState(sd)
    # тень на траве
    gx,gy=p['x'],1085+R*.955; up=max(0,(gy-(p['y']+R*p['sy']*.95))/300); q=max(.35,1-up)*p['sx']
    wash(I,mask(smooth(el(gx+34,gy+4,R*.98*q,36*q),9)),(52,78,72),.62*max(.4,1-up),.05,.1,True)
    for i in range(13): x=gx-R*.75*q+i*R*.145*q; ink(c,[(x,gy+16+abs(i-6)*-1.6),(x+44,gy+25-abs(i-6)*2.4)],4.5,sd+i+700,.2,.6,1,a=.7)
    put(I,s); clr()
    wash(I,m,(250,246,236),1,.07,.025)
    if p['disc']>.5:
        D=F(p,el(0,24,168,168,40)) ; wash(I,cv2.bitwise_and(m,mask(smooth(D,9)+[2,-2])),(207,46,52),.97,.22,.10)
    # тень мазком + штриховка пером
    sh=cv2.subtract(m,mask(smooth(np.vstack([B,B[:1]]),9)*[.94,.94]+np.array([p['x']*.06-34,p['y']*.06-44]))); wash(I,sh,(150,140,186),.62,.1,.12,True)
    c.save(); Bp=smooth(np.vstack([B,B[:1]]),9); c.move_to(*Bp[0]); [c.line_to(*z) for z in Bp[1:]]; c.clip()
    for i in range(17):
        a=math.radians(4+i*5.6+r.randn()*1.2); l=62+44*math.sin(i/16*3.14)+r.randint(-10,14); q0=T(p,[(math.cos(a)*(R-7)*p['sx']+p['sh']*-math.sin(a)*R,math.sin(a)*(R-12)*p['sy'])])[0]; ink(c,[q0,q0+[-l*.52,-l*.18],q0+[-l*.92,-l*.56]],5.2,sd+i+500,.05,.85,1.2,a=.82)
    c.restore()
    if p['cheek']>0:
        put(I,s); clr()
        for sg in (-1,1): wash(I,mask(F(p,el(sg*172,58,40,24))),(240,120,110),.55*p['cheek'],0,.1)
        for sg in (-1,1):
            for j in range(3): x=sg*172-20+j*17; ink(c,F(p,[(x+8,46),(x-6,70)]),4.5,sd+40+j,.2,.4,.6,col=(.7,.2,.2))
    for i,S in enumerate(strokes(p,sd)): ink(c,S[0],S[1],sd+i*3,S[2],S[3],2.6,press=S[4])
    ink(c,T(p,[(-R*.70*p['sx']+p['sh']*R*.6,-R*.62*p['sy']),(-R*.52*p['sx']+p['sh']*R*.75,-R*.78*p['sy'])]),6,sd+77,.3,.5,1,a=.0)
    eye(p,I,c2,-1,sd+20,-96,p['eo'],1.0); eye(p,I,c2,1,sd+30,96,p['eo2'],.93)
    for sg in (-1,1):                            # брови: одним быстрым росчерком
        y=-168-p['bh']*46-(6 if sg>0 else 0)+(0 if min(p['eo'],p['eo2'])>.16 else 40); a=p['ba']*28
        ink(c,F(p,[(sg*48,y+a),(sg*80,y-12+a*.35),(sg*116,y-14-a*.2),(sg*150,y+6-a*.5)]),16,sd+60+sg,.3,.6,1,press=[.8,1.05,.6])
    w,o,cu=p['mw'],p['mo'],p['mc']; mt=p['mt']; y=74
    up=[(-w,y-cu*.55+mt),(-w*.5,y+cu*.28+mt*.5),(0,y+cu*.55),(w*.5,y+cu*.28-mt*.5),(w,y-cu*.55-mt)]
    if o>6:
        lo=[(w*.94,y-cu*.4+o*.42-mt),(w*.55,y+cu*.4+o*.92),(0,y+cu*.55+o*1.06),(-w*.55,y+cu*.4+o*.92),(-w*.94,y-cu*.4+o*.42+mt)]
        Q=smooth(F(p,up+lo+up[:1]),6); mm=mask(Q); put(I,s); clr(); wash(I,mm,(96,22,38),1,.25,.05)
        if o>40: wash(I,cv2.bitwise_and(mm,mask(F(p,el(4,y+o*1.05,w*.62,o*.42)))),(232,112,112),1,.15,.05)
        if p['teeth']>0: wash(I,cv2.bitwise_and(mm,mask(F(p,up+[(w,y+cu*.2+17),(0,y+cu*.55+24*p['teeth']),(-w,y+cu*.2+17)]))),(252,248,236),1,.1,.02)
        n=len(Q); ink(c,Q[:n//2+3:4],12,sd+80,.2,.2,1.5); ink(c,Q[n//2-2::4],8,sd+81,.2,.2,1.5)
    else:
        ink(c,F(p,up),12,sd+80,.12,.3,1.8,press=[.7,1.1,.8]); ink(c,F(p,[(w-6,y-cu*.55-16-mt),(w+9,y-cu*.55-2-mt),(w+3,y-cu*.55+15-mt)]),7,sd+82,.3,.5,1)
    if p['sweat']>0:
        k=p['sweat']; q=F(p,[(196,-150+60*k)])[0]; D=smooth([q+[0,-34],q+[17,2],q+[0,20],q+[-17,2],q+[0,-34]],5); put(I,s);clr(); wash(I,mask(D),(120,200,226),1,.25); ink(c,D[::3],6,sd+90,.1,.1,1)
    put(I,s)
def blob(I,x,y,a,b,rot,sd,lines=0,drape=False):
    s,c=surf(); P=el(0,0,a,b,40)
    if drape: P[:,1]+= (np.abs(P[:,0])/a)**2.2*a*.40
    k,q=math.cos(rot),math.sin(rot); P=np.c_[P[:,0]*k-P[:,1]*q+x,P[:,0]*q+P[:,1]*k+y]; S=smooth(P,8); m=mask(S+[2,2]); wash(I,m,(207,46,52),1,.22,.1); wash(I,cv2.subtract(m,mask(S+[-12,-13])),(120,60,110),.5,.1,.1,True)
    n=len(S); ink(c,S[:int(n*.56):5],13,sd,.2,.25,2.4,press=[.8,1.2,1]); ink(c,S[int(n*.5)::5],8,sd+1,.25,.2,2.4)
    if drape: ink(c,[(x-5,y-b+2),(x+3,y-b-20),(x+16,y-b-34)],11,sd+3,.1,.2,1)
    put(I,s)
