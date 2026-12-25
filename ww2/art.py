from pero import *
import pero as Q
_ink=Q.ink; LWK=[1.]
def ink(c,P,w=9,seed=0,t0=.15,t1=.1,amp=1.8,frac=1,col=INK,a=1,press=None): return _ink(c,P,w*LWK[0],seed,t0,t1,amp*min(1,LWK[0]+.2),frac,col,a,press)
BASE.update(k=1.,shape=0.,frot=0.,fs=1.,fx=0.,fy=0.,steam=0.,red=0.)
# --- форма: круг -> вымпел Непала (в долях R)
PEN=np.array([(-.66,-1.22),(.98,-.12),(-.02,-.05),(1.05,.98),(-.66,.98)])*R
def shp(s,n=72):
    t=np.linspace(0,2*np.pi,n,endpoint=False); C=np.c_[np.cos(t)*R,np.sin(t)*R]; f=np.clip((C[:,1]-R*.86)/(R*.14),0,1); C[:,1]-=f*R*.05
    if s<=0: return C
    Z=np.vstack([PEN,PEN[:1]]); o=np.zeros_like(C); ct=np.array([-.2*R,.1*R])
    for i,a in enumerate(t):                         # луч из центра до края вымпела
        d=np.array([math.cos(a),math.sin(a)]); b=0
        for p,q in zip(Z,Z[1:]):
            e=q-p; D=d[0]*e[1]-d[1]*e[0]
            if abs(D)<1e-9: continue
            w=p-ct; u=(w[0]*e[1]-w[1]*e[0])/D; v=(w[0]*d[1]-w[1]*d[0])/D
            if u>0 and -1e-6<=v<=1+1e-6: b=max(b,u)
        o[i]=ct+d*b
    return C*(1-s)+o*s
def T(p,P):
    a=p['rot']; c,s=math.cos(a),math.sin(a); P=np.asarray(P,float)*p['k']; return np.c_[P[:,0]*c-P[:,1]*s+p['x'],P[:,0]*s+P[:,1]*c+p['y']]
def SQ(p,P): P=np.asarray(P,float); return T(p,np.c_[P[:,0]*p['sx']*(1+.10*(1-p['sy'])*P[:,1]/R)+p['sh']*(-P[:,1]),P[:,1]*p['sy']])
def outline(p,exact=False):
    if p['shape']>=.99: return SQ(p,smooth(np.vstack([np.linspace(a,b,7)[:-1] for a,b in zip(PEN,np.roll(PEN,-1,0))]+[PEN[:1]]),10))
    B=SQ(p,shp(p['shape'])); return smooth(np.vstack([B,B[:1]]),9)
def F(p,P):
    P=np.asarray(P,float)*p['fs']+[p['fx'],p['fy']]; x=P[:,0]+p['lx']; y=P[:,1]+p['ly']; k=np.sqrt(np.clip(1-(x/R)**2*.35-(y/R)**2*.2,.3,1)); return SQ(p,np.c_[p['lx']+P[:,0]*k,y])
def G(p,P): # флаг: крутится отдельно от лица
    a=p['frot']; c,s=math.cos(a),math.sin(a); P=np.asarray(P,float); return SQ(p,np.c_[P[:,0]*c-P[:,1]*s+p['lx']*.5,P[:,0]*s+P[:,1]*c+p['ly']*.5])
class Tx:
    def __init__(s): s._s,s._c=surf()
    def clear(s): c=s._c; c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.restore()
    def flush(s,I): put(I,s._s); s.clear()
    def __getattr__(s,k): return getattr(s._c,k)
band=lambda m,a:cv2.bitwise_and(m,a)
# --- флаги
def f_none(I,m,p,sd,c): pass
def f_jp(gr=1,sq=0):
    def f(I,m,p,sd,c):
        t=np.linspace(0,6.283,60); r=np.random.RandomState(4); q=168*gr*(1+sq*(.35*np.sin(t*7+1)*r.rand(60)+.22*np.sin(t*11))); wash(I,band(m,mask(G(p,np.c_[np.cos(t)*q,24+np.sin(t)*q]))),(207,46,52),.97,.22,.1)
    return f
def f_half(u=1):
    def f(I,m,p,sd,c):
        h=mask(G(p,[(-420,-420),(420,-420),(420,8),(-420,4)]))
        if u<1:
            Z=[]; 
            for i in range(5): Z+=[(-330,-280+i*66),(330,-250+i*66)] if i%2==0 else [(330,-280+i*66),(-330,-250+i*66)]
            Z=smooth(G(p,Z),6); n=max(2,int(len(Z)*u)); q=np.zeros((H,W),np.uint8); cv2.polylines(q,[Z[:n].astype(np.int32)],False,255,int(92*p['k']),cv2.LINE_AA); h=band(h,q)
        wash(I,band(m,h),(212,38,52),.97,.2,.1)
    return f
def half_tip(p,u):
    Z=[]
    for i in range(5): Z+=[(-330,-280+i*66),(330,-250+i*66)] if i%2==0 else [(330,-280+i*66),(-330,-250+i*66)]
    Z=smooth(G(p,Z),6); return Z[min(len(Z)-1,int(len(Z)*u))]
def star(cx,cy,r1,r2,n,ph=0): t=np.arange(2*n+1)*math.pi/n+ph; q=np.where(np.arange(2*n+1)%2==0,r1,r2); return np.c_[cx+np.cos(t)*q,cy+np.sin(t)*q]
def f_np(u=1):
    def f(I,m,p,sd,c):
        w=int(30*p['k'])*2+1; e=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w))); mm=m
        if u<1: mm=band(m,mask([(0,0),(W,0),(W,p['y']-R+2*R*u),(0,p['y']-R+2*R*u+40)])); 
        wash(I,band(mm,e),(205,28,62),.97,.16,.1); wash(I,cv2.subtract(mm,e),(28,62,158),.97,.1,.1)
        s=p['shape']
        if u>=1:
            mx,my,sx,sy=(-.02*R*(1-s)-.22*R*s,-.70*R*(1-s)-.62*R*s,0*(1-s)-.12*R*s,.70*R*(1-s)+.72*R*s); q=1-.12*s
            t=np.linspace(.15,2.99,14); mo=np.r_[np.c_[mx+np.cos(t)*58*q,my-14+np.sin(t)*46*q],np.c_[mx+np.cos(t[::-1])*52*q,my-26+np.sin(t[::-1])*22*q]]
            wash(I,band(m,mask(G(p,mo))),(252,248,238),1,.1,.02); wash(I,band(m,mask(G(p,star(mx,my-10,26*q,17*q,8)))),(252,248,238),1,.1,.02); wash(I,band(m,mask(G(p,star(sx,sy,46*q,27*q,12)))),(252,248,238),1,.1,.02)
    return f
def f_bt(u=1):
    def f(I,m,p,sd,c):
        a=mask(G(p,[(-420,-420),(420,-420),(420,-330),(-420,330)])); b=mask(G(p,[(420,420),(-420,420),(-420,330),(420,-330)]))
        if u<1: q=mask([(0,0),(p['x']-R+2*R*u+80,0),(p['x']-R+2*R*u-80,H),(0,H)]); a=band(a,q); b=band(b,q)
        wash(I,band(m,a),(252,204,58),.97,.18,.09); wash(I,band(m,b),(240,112,40),.97,.18,.09)
    return f
# --- лицо и тело
def eye(p,I,c,s,sd,fx,op,big):
    a=66*p['es']*big; b=82*p['es']*big*max(.05,min(op,1.35)); cx=fx; cy=-58; ks=p['fs']
    if op<.16:
        if p['pinch']>.5:
            d=-s; ink(c,F(p,[(cx-d*a*.8,cy-34),(cx+d*a*.7,cy+4)]),14,sd,.2,.3,1.5); ink(c,F(p,[(cx+d*a*.75,cy+2),(cx-d*a*.85,cy+36)]),13,sd+1,.2,.4,1.5)
        else: q=1 if p['mc']>=0 else -1; ink(c,F(p,[(cx-a*.95,cy+10),(cx-a*.3,cy-12*q),(cx+a*.4,cy-13*q),(cx+a,cy+8)]),14,sd,.2,.3,1.5)
        return
    E=F(p,smooth(el(cx,cy,a,b,ph=.4,sq=.05*s),9)); c.flush(I); wash(I,mask(E),(253,250,242),1,.10,.02); m=mask(E); pr=25*p['ps']*p['es']; dx=p['px']*a*.5; dy=p['py']*b*.5
    wash(I,band(m,mask(F(p,el(cx+dx,cy+dy,pr,pr*1.15)))),(30,22,32),1,0,.02); wash(I,mask(F(p,el(cx+dx-pr*.3,cy+dy-pr*.45,pr*.3,pr*.33))),(255,255,250),1,0,0)
    wash(I,cv2.subtract(m,mask(E+[0,16*p['k']*ks])),(150,160,190),.5,0,.05); n=len(E); ro=lambda u,v:E[(np.linspace(u,v,12)*n).astype(int)%n]
    ink(c,ro(.40,.97),12,sd,.25,.2,1.6,press=[.7,1.1,1]); ink(c,ro(.92,1.46),7,sd+1,.3,.35,1.6)
def face(I,p,sd,c):
    k0=LWK[0]; LWK[0]=k0*(p['fs']*.75+.25)
    eye(p,I,c,-1,sd+20,-96,p['eo'],1.); eye(p,I,c,1,sd+30,96,p['eo2'],.93)
    for sg in (-1,1):
        y=-168-p['bh']*46-(6 if sg>0 else 0)+(0 if min(p['eo'],p['eo2'])>.16 else 40); a=p['ba']*28; ink(c,F(p,[(sg*48,y+a),(sg*80,y-12+a*.35),(sg*116,y-14-a*.2),(sg*150,y+6-a*.5)]),16,sd+60+sg,.3,.6,1,press=[.8,1.05,.6])
    w,o,cu=p['mw'],p['mo'],p['mc']; mt=p['mt']; y=74
    up=[(-w,y-cu*.55+mt),(-w*.5,y+cu*.28+mt*.5),(0,y+cu*.55),(w*.5,y+cu*.28-mt*.5),(w,y-cu*.55-mt)]
    if o>6:
        lo=[(w*.94,y-cu*.4+o*.42-mt),(w*.55,y+cu*.4+o*.92),(0,y+cu*.55+o*1.06),(-w*.55,y+cu*.4+o*.92),(-w*.94,y-cu*.4+o*.42+mt)]
        S=smooth(F(p,up+lo+up[:1]),6); mm=mask(S); c.flush(I); wash(I,mm,(96,22,38),1,.25,.05)
        if o>40: wash(I,band(mm,mask(F(p,el(4,y+o*1.05,w*.62,o*.42)))),(232,112,112),1,.15,.05)
        if p['teeth']>0: wash(I,band(mm,mask(F(p,up+[(w,y+cu*.2+17),(0,y+cu*.55+24*p['teeth']),(-w,y+cu*.2+17)]))),(252,248,236),1,.1,.02)
        n=len(S); st=max(1,int(4*p['k'])); ink(c,S[:n//2+3:st],12,sd+80,.2,.2,1.5); ink(c,S[max(0,n//2-2)::st],8,sd+81,.2,.2,1.5)
    else: ink(c,F(p,up),12,sd+80,.12,.3,1.8,press=[.7,1.1,.8]); ink(c,F(p,[(w-6,y-cu*.55-16-mt),(w+9,y-cu*.55-2-mt),(w+3,y-cu*.55+15-mt)]),7,sd+82,.3,.5,1)
    if p['sweat']>0:
        q=F(p,[(196,-150+60*p['sweat'])])[0]; D=smooth([q+[0,-34],q+[17,2],q+[0,20],q+[-17,2],q+[0,-34]],5); c.flush(I); wash(I,mask(D),(120,200,226),1,.25); ink(c,D[::3],6,sd+90,.1,.1,1)
    LWK[0]=k0
def hero(I,p,sd,flag=f_none,ground=1362,over=None):
    LWK[0]=max(.5,p['k']); c=Tx(); k=p['k']; B=outline(p); m=mask(B+[3*k,2*k]); gy=ground; bot=B[:,1].max(); up=max(0,(gy-bot)/300); q=max(.35,1-up); x0,x1=B[:,0].min(),B[:,0].max(); gx=(x0+x1)/2; hw=(x1-x0)/2*q
    wash(I,mask(smooth(el(gx+34*k,gy+6*k,hw*.98,36*q*k),9)),(110,104,140),.62*max(.4,1-up),.05,.1,True)
    for i in range(13): x=gx-hw*.75+i*hw*.145; ink(c,[(x,gy+18*k+abs(i-6)*-1.6*k),(x+44*k,gy+27*k-abs(i-6)*2.4*k)],4.5,sd+i+700,.2,.6,1,a=.7)
    c.flush(I); wash(I,m,(250,246,236),1,.07,.025); flag(I,m,p,sd,c)
    if p['red']>0: wash(I,m,(230,40,30),.45*p['red'],0,.1,True)
    ce=np.array([gx,(B[:,1].min()+bot)/2]); sh=cv2.subtract(m,mask((B-ce)*.94+ce+[-17*k,-22*k])); wash(I,sh,(150,140,186),.62,.1,.12,True)
    c.save(); c.move_to(*B[0]); [c.line_to(*z) for z in B[1:]]; c.clip(); r=np.random.RandomState(sd); n=len(B)
    if p['shape']<.5: idx=[(math.radians(4+i*5.6)) for i in range(17)]; pts=[SQ(p,[(math.cos(a)*(R-7),math.sin(a)*(R-12))])[0] for a in idx]
    else: pts=[SQ(p,[(PEN[3]*(1-u)+PEN[4]*u)+[0,-6]])[0] for u in np.linspace(.12,.9,17)]
    for i,q0 in enumerate(pts): l=(62+44*math.sin(i/16*3.14)+r.randint(-10,14))*k; ink(c,[q0,q0+[-l*.52,-l*.18],q0+[-l*.92,-l*.56]],5.2,sd+i+500,.05,.85,1.2,a=.82)
    c.restore()
    if p['cheek']>0:
        c.flush(I)
        for sg in (-1,1): wash(I,mask(F(p,el(sg*172,58,40,24))),(240,120,110),.55*p['cheek'],0,.1)
        for sg in (-1,1):
            for j in range(3): x=sg*172-20+j*17; ink(c,F(p,[(x+8,46),(x-6,70)]),4.5,sd+40+j,.2,.4,.6,col=(.7,.2,.2))
    st=max(2,int(26*k/2)) if p['shape']<.99 else 3
    for a,b,w,j,pr in (((.54,1.04,11,0,[.6,.8,1]),(.97,1.34,17,3,[.7,1.1,1.1,.8]),(.28,.6,13,6,[1,.9,.7])) if p['shape']<.99 else ((0,.36,12,0,[.8,1]),(.35,.62,14,3,[1,1]),(.61,.86,17,6,[1.1,.9]),(.85,1.01,12,9,[.9,.8]))): ink(c,B[(np.linspace(a,b,max(5,int(n*(b-a)/st)))*n).astype(int)%n],w,sd+j,.2,.2,2.4*k,press=pr)
    if over: over(I,c,p,sd)
    face(I,p,sd,c)
    if p['steam']>0:
        for sg in (-1,1):
            for j in range(3): b=SQ(p,[(sg*(R*.75+j*34),-R*.72-j*46*p['steam'])])[0]; c.flush(I); S=smooth(el(b[0],b[1],(30+j*13)*k,(24+j*11)*k,12)+r.randn(12,2)*4,6); wash(I,mask(S),(240,236,230),.95,.15,.03); ink(c,S[::5],7,sd+j*7+sg,.2,.4,2)
    c.flush(I); LWK[0]=1.
def mitt(I,x,y,r,rot,sd,k=1.):
    LWK[0]=max(.6,k); c=Tx(); a,b=math.cos(rot),math.sin(rot); f=lambda P:np.array([(x+(u*a-v*b)*r,y+(u*b+v*a)*r) for u,v in P])
    B=smooth(f([(-.9,.2),(-.75,-.6),(-.1,-1),(.6,-.8),(.95,-.1),(.7,.7),(0,.95),(-.7,.75),(-.9,.2)]),5); th=smooth(f([(-.5,.1),(-.9,-.5),(-1.35,-.55),(-1.35,-.05),(-.8,.45)]),5)
    for S in (th,B): c.flush(I); wash(I,mask(S),(252,250,244),1,.12,.02); wash(I,cv2.subtract(mask(S),mask(S+[-.14*r,-.18*r])),(150,150,190),.5,.1,.05,True); ink(c,S[::5],9,sd,.2,.2,1.6)
    for j in (0,.32): ink(c,f([(.3+j,-.55+j*.3),(.45+j,-.05)]),6,sd+3,.1,.5,.6)
    c.flush(I); LWK[0]=1.
# --- перо-художник
def pen(I,tip,ang=-62,bend=0.,burnt=0.,sd=0,eo=1.,px=0.,py=.6,ps=1.,ba=0.,mo=0.,mc=12.,sweat=0.,k=1.,drop=0.,ln=1250,col=(238,152,50)):
    c=Tx(); a0=math.radians(ang); x,y=tip; N=60; U=np.linspace(0,ln,N); A=a0+bend*np.clip((U-340)/400,0,1)**1.2; X=x+np.r_[0,np.cumsum(np.cos(A[:-1])*np.diff(U))]*k; Y=y+np.r_[0,np.cumsum(np.sin(A[:-1])*np.diff(U))]*k
    def f(u,v): i=np.interp(u,U,np.arange(N)); q=np.interp(i,np.arange(N),A); return np.array([np.interp(u,U,X)-math.sin(q)*v*k,np.interp(u,U,Y)+math.cos(q)*v*k])
    w=lambda u:np.interp(u,[104,200,340,ln],[30,66,72,58]); us=np.linspace(104,ln,26); L=np.array([f(u,-w(u)) for u in us]); Rr=np.array([f(u,w(u)) for u in us])
    cl=(66,54,58) if burnt>.5 else col; wash(I,mask(np.vstack([L,Rr[::-1]])),cl,1,.22,.12); s=1 if math.cos(a0)>0 else -1
    wash(I,mask(np.vstack([[f(u,w(u)*.35) for u in us],Rr[::-1]])),(150,96,130),.55,.1,.1,True); wash(I,mask([f(104,-31),f(152,-52),f(152,52),f(104,31)]),(120,110,120) if burnt>.5 else (226,190,96),1,.25,.1)
    nib=[f(0,0),f(46,-24),f(104,-26),f(104,26),f(46,24)]; wash(I,mask(nib),(70,62,70) if burnt>.5 else (206,212,222),1,.35,.08); wash(I,mask([f(0,0),f(26,-12),f(34,0),f(26,12)]),(30,24,34),1,0,0)
    for i,(P,ww) in enumerate((([f(0,0),f(46,-24),f(104,-28)],9),([f(0,0),f(46,24),f(104,28)],11),([f(12,0),f(62,0)],5),([f(104,-30),f(108,0),f(104,30)],8),([f(152,-50),f(158,0),f(152,50)],8),(np.vstack([[f(104,-30)],L[1::3]]),12),(np.vstack([[f(104,30)],Rr[1::3]]),15))): ink(c,P,ww,sd+i,.05,.05,1.8)
    wash(I,mask(smooth(np.array([f(62+math.cos(t)*7,math.sin(t)*7) for t in np.linspace(0,6.28,8)]))),(30,24,34),1,0,0); c.flush(I)
    # торец: золотое кольцо и скруглённый колпачок
    w1=w(ln)*1.0; rg=[f(ln-150,-w(ln-150)*1.06),f(ln-112,-w(ln-112)*1.06),f(ln-112,w(ln-112)*1.06),f(ln-150,w(ln-150)*1.06)]; cp=smooth(np.array([f(ln-112,-w1*.98),f(ln-30,-w1),f(ln+34,-w1*.72),f(ln+56,0),f(ln+34,w1*.72),f(ln-30,w1),f(ln-112,w1*.98)]),5)
    wash(I,mask(cp),(66,54,58) if burnt>.5 else (206,74,66),1,.2,.1); wash(I,mask(rg),(226,190,96),1,.25,.1); ink(c,cp[::6],13,sd+60,.05,.05,2); ink(c,rg+rg[:1],8,sd+61,.05,.05,1); c.flush(I)
    ce=f(290,0); r=np.random.RandomState(sd)
    for sg in (-1,1):
        e=ce+np.array([sg*45,sg*3.])*k; a,b=42*k,(50*max(.1,eo))*k
        if eo<.16: ink(c,[e+[-34,4],e+[0,-8],e+[34,4]],11,sd+30+sg,.2,.3,1); continue
        E=smooth(el(e[0],e[1],a,b,20,.4),6); m=mask(E); c.flush(I); wash(I,m,(253,250,242),1,.1,.02); pr=17*ps*k; pp=e+[px*a*.5,py*b*.5]; wash(I,band(m,mask(el(pp[0],pp[1],pr,pr*1.15))),(30,22,32),1,0,0); wash(I,mask(el(pp[0]-pr*.3,pp[1]-pr*.4,pr*.32,pr*.32)),(255,255,250),1,0,0); ink(c,E[::4],9,sd+20+sg,.2,.25,1.2)
    for sg in (-1,1): e=ce+np.array([sg*45,-66-(eo-1)*26])*k; q=ba*16; ink(c,[e+[-sg*30,q],e+[0,-8],e+[sg*32,-q]],12,sd+40+sg,.3,.5,1)
    mm=ce+np.array([0,72])*k; ww=30
    if mo>5: S=smooth([mm+[-ww,0],mm+[0,-6],mm+[ww,0],mm+[ww*.7,mo*.8],mm+[0,mo],mm+[-ww*.7,mo*.8],mm+[-ww,0]],5); c.flush(I); wash(I,mask(S),(96,22,38),1,.2,.05); ink(c,S[::4],8,sd+50,.2,.2,1)
    else: ink(c,[mm+[-ww,-mc*.5],mm+[0,mc*.5],mm+[ww,-mc*.5]],9,sd+50,.2,.3,1)
    for i in range(int(sweat*5)):
        t=(sd*.37+i*.21)%1; q=ce+np.array([(-1)**i*(100+t*90),-90-t*50+t*t*150]); D=smooth([q+[0,-24],q+[12,2],q+[0,14],q+[-12,2],q+[0,-24]],4); c.flush(I); wash(I,mask(D),(120,200,226),1,.25); ink(c,D[::3],5,sd+i,.1,.1,.8)
    if burnt>.5:
        for i in range(3):
            q=f(420+i*170,0); ink(c,[q+[0,-40],q+[26,-90],q+[-14,-140],q+[20,-200]],12,sd*3+i,.1,.8,5,col=(.42,.40,.44),a=.8)
    c.flush(I)
# --- дракон Бутана
DP=np.array([(-222,120),(-165,190),(-95,165),(-40,95),(30,120),(75,185),(140,150),(168,50),(150,-50),(190,-130)])*1.
def dragon_lines(p):
    S=smooth(DP,8); n=len(S); TT=np.gradient(S,axis=0); TT/=np.hypot(*TT.T)[:,None]; NN=np.c_[-TT[:,1],TT[:,0]]; u=np.linspace(0,1,n); w=np.interp(u,[0,.15,.5,.85,1],[3,20,32,34,30])
    A,B=S-NN*w[:,None],S+NN*w[:,None]; L=[(G(p,A[::6]),9),(G(p,B[::6]),10)]
    for i in range(8,n-6,9): L.append((G(p,[A[i],A[i]-NN[i]*24-TT[i]*10,A[min(n-1,i+7)]]),6))
    for i in range(12,n-4,11): L.append((G(p,[S[i]-NN[i]*w[i]*.6,S[i]+TT[i]*11,S[i]+NN[i]*w[i]*.6]),5))
    for i,sg in ((int(n*.25),-1),(int(n*.42),1),(int(n*.62),1),(int(n*.78),-1)):
        o=(B if sg>0 else A)[i]; d=NN[i]*sg; L.append((G(p,[o,o+d*30+TT[i]*6,o+d*42+TT[i]*30]),10)); L+= [(G(p,[o+d*42+TT[i]*28,o+d*(46+j*9)+TT[i]*(50-j*7)]),5) for j in (-1,0,1)]
    return np.vstack([A,B[::-1]]),L
def head(I,c,x,y,k,rot,jaw,sd,frac=1.,eo=1.,flip=1):
    a,b=math.cos(rot),math.sin(rot); f=lambda P:np.array([(x+(u*flip*a-v*b)*k,y+(u*flip*b+v*a)*k) for u,v in P]); LWK[0]=max(.5,min(1.,k*.8))
    up=[(-64,10),(-58,-30),(-20,-54),(26,-36),(72,-48),(102,-22),(96,6),(44,8),(-4,12)]; lo=[(-4,12),(36,26+jaw),(80,14+jaw),(84,32+jaw),(30,50+jaw),(-40,40),(-64,10)]
    c.flush(I); M=mask(smooth(f(up+lo[1:]),5))
    if frac>=1:
        wash(I,mask(f([(-4,8),(90,4),(80,20+jaw),(30,34+jaw)])),(150,30,40),1,.1,.05); 
        for q in range(5): u=f([(-50,-20+q*12),(-88-q%2*16,-34+q*20),(-104,-20+q*24),(-60,4+q*9)]); wash(I,mask(u),(74,170,150),1,.2,.1); ink(c,u[:3],7,sd+q,.1,.5,1)
        c.flush(I); wash(I,mask(smooth(f(up+[(-40,40),(-64,10)]),5)),(252,250,240),1,.14,.04); wash(I,mask(smooth(f(lo+[(-40,10)]),5)),(252,250,240),1,.14,.04)
        for hx in (-24,2): u=f([(hx,-48),(hx-34,-84),(hx-74,-104),(hx-26,-60),(hx+14,-46)]); wash(I,mask(u),(240,196,96),1,.2,.08); ink(c,u[:4],7,sd+hx,.1,.1,1)
        for tx in (30,52,74): wash(I,mask(f([(tx,6),(tx+12,5),(tx+6,24)])),(255,255,248),1,.1,.02)
    for i,(P,w) in enumerate(((up,11),(lo,11),([(76,-26),(86,-20),(92,-26)],7),([(98,-14),(128,-34),(150,-10)],5),([(60,34+jaw),(54,54+jaw),(64,66+jaw)],6))): ink(c,f(P),w,sd+10+i,.1,.3,1.4,frac=frac)
    e=f([(10,-22)])[0]
    if eo>.2 and frac>=1: c.flush(I); E=smooth(el(e[0],e[1],17*k,17*k*eo,14),4); wash(I,mask(E),(255,252,236),1,.1,.02); wash(I,mask(el(e[0]+5*k*flip,e[1],7*k,8*k*eo)),(30,22,32),1,0,0); ink(c,E[::3],6,sd+20,.2,.2,.8)
    else: ink(c,f([(-8,-22),(10,-17),(28,-24)]),7,sd+20,.2,.2,1)
    ink(c,f([(-10,-42),(12,-42),(34,-32)]),9,sd+21,.2,.4,1); LWK[0]=1.
def fire(I,o,ang,L,wd,sd):
    c=Tx(); r=np.random.RandomState(sd); D=np.array([math.cos(ang),math.sin(ang)]); N=np.array([-D[1],D[0]])
    for j,(cl,s) in enumerate((((226,60,34),1.),((248,150,40),.74),((255,226,110),.48),((255,250,220),.24))):
        A=[];B=[]; n=9
        for i in range(n+1): u=i/n; w=wd*s*(.12+.88*math.sin(min(1,u*1.12)*2.35)); t=1 if i%2 else .72; A.append(o+D*(L*s**.4*u+(26 if i%2 else -10))-N*w*t*(1+.2*r.randn())); B.append(o+D*(L*s**.4*u+(26 if i%2==0 else -10))+N*w*(1.72-t)*(1+.2*r.randn()))
        S=smooth([o]+A+[o+D*L*s**.4*1.1]+B[::-1]+[o],7); c.flush(I); wash(I,mask(S),cl,1,.12,.1)
        if j<2: ink(c,S[::5],13-j*6,sd+j,.1,.1,3,col=INK if j==0 else (.7,.2,.1))
    c.flush(I)
def label(I,txt,y,sz,sd,frac=1.,strike=0.,x=540,rot=-.02,col=INK):
    s,c=surf(); c.select_font_face('Comic Relief',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(sz); e=c.text_extents(txt); r=np.random.RandomState(sd); X=x-e[2]/2-e[0]; tot=len(txt)
    for i,ch in enumerate(txt):
        if i/tot>=frac: break
        c.save(); c.translate(X+r.randn()*1.2,y+(i-tot/2)*rot*sz*.6+r.randn()*2.2); c.rotate(rot+r.randn()*.018); c.move_to(0,0); c.text_path(ch); c.set_source_rgba(*col,1); c.set_line_width(5); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.fill(); c.restore(); X+=c.text_extents(ch)[4]
    if strike>0:
        P=[]; w=e[2]/2+30
        for i in range(5): P+=[(x-w+i*w*.4,y-sz*.62),(x-w+(i+.5)*w*.4+20,y-sz*.02)]
        ink(c,P,20,sd,.05,.1,3,frac=strike,col=(.75,.12,.14))
    put(I,s)
