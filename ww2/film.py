# film.py — движок фильма «Кто победил?»: сцены (stage), карта (map), голоса, лица по подаче, камера.
import re,glob,types
from cast import *
import base,mapa
VD='/home/claude/ww2/voice/'; LN=json.load(open('voice_lines.json')); WHO={n:(w,t,s) for n,w,s,t in LN}
def vfile(n): g=glob.glob(VD+f'{n:03d}_{WHO[n][0]}.*'); return g[0] if g else None
_L={}
VC_=json.load(open('vcache.json'))
def vload(n):                                                            # голоса заменены огибающей громкости: рты и время те же, звука здесь нет
    if n not in _L: m,a,b,e=VC_[str(n)]; _L[n]=(np.repeat(np.array(e,np.float64)/1e5,400)[:m],a,b)
    return _L[n]
base.vload=vload; base.WHO=WHO
SPK={'GB':'US'}                                                          # маленькие рты
# ---------- подача → лицо
EM=[('outraged furious annoyed shouting screaming angry bossy insisting stubborn urgent defiant',dict(ba=1.,eo=1.08,eo2=1.05,mc=-14,mw=92)),
    ('panicking worried nervous terrified scared horrified desperate pleading calling help shivering heartbroken',dict(ba=-.95,eo=1.26,eo2=1.26,ps=.72,mc=-14,mw=74)),
    ('sad ashamed crushed hurt tired exhausted broken resigned heavy guilty weak pathetic bitter undefined',dict(ba=-.8,eo=.66,eo2=.66,py=.45,mc=-12,mw=62)),
    ('sly smug cunning teasing greedy sweet ironic playful condescending charming casual snobbish mocking',dict(ba=.35,eo=.62,eo2=.66,mc=26,mw=80)),
    ('cheerful happy overexcited gleeful proud triumphant excited laughing hopeful boasting confident heroic innocent friendly',dict(ba=-.15,eo=1.12,eo2=1.12,mc=36,mw=104)),
    ('amazed stunned shocked surprised confused doubtful curious suspicious embarrassed sheepish',dict(ba=-.45,eo=1.22,eo2=1.12,mc=-4,mw=60)),
    ('dry flat cold calm bored quiet dismissive deadpan thoughtful serious firm softly warm dignified careless',dict(ba=.05,eo=.74,eo2=.78,mc=2,mw=70))]
NEU_={'US':dict(mw=100,mc=30,ba=-.1),'SU':dict(ba=.5,mc=-4),'GB':dict(eo=.74,eo2=.8,ba=-.3,mc=2,mw=62),'DE':dict(ba=.75,mc=4),'FR':dict(eo=.8,eo2=.8,mc=8,ba=-.2),'CN':dict(eo=.72,eo2=.72,ba=-.6,mc=-6),'PL':dict(ba=.55,mc=4),'IT':dict(mc=30,mw=100),'JP':dict(ba=.7,mc=-6)}
def emo(s):
    s=str(s).lower()
    for w,p in EM:
        if any(k in s for k in w.split()): return p
    return {}
LOUD=re.compile('shout|scream|outrag|furi|panick|triumph|overexc|calling|heroic|boast')
KH=.70; RR=KH*292
def q_(v,s): return round(v/s)*s
def ball(w,p,b,hat=1,x_=None):                                           # спрайт шара; p округлён → кэш работает
    f,h=HAT[w]; P={k:(round(v,3) if isinstance(v,float) else v) for k,v in p.items()}
    def fn(I): hero(I,{**BASE,**P,'k':KH,'x':960,'y':560},3000+b*31+ord(w[0])*3+ord(w[1]),f,ground=9000,over=hat if callable(hat) else h if hat else None); extra(w,I,{**BASE,**P,'k':KH,'x':960,'y':560},b)
    return C(('b',w,b,getattr(hat,'__name__',hat),tuple(sorted(P.items()))),lambda:two(fn,560,60,1360,840))
OX,OY_=400,500
class Shot:
    def __init__(s,ch,kind,t0): s.c=ch; s.kind=kind; s.t0=t0; s.t=t0; s.t1=None; s.n=[]; s.A={}; s.fx=[]; s.cam=[]; s.shake=[]; s.auto=True; s.look={}; s.mood=[]; s.OC=[]; s.AR=[]; s.dark=0; s.post=[]
    def say(s,*ns,gap=.28,lead=0.):
        s.t+=lead
        for n in ns: s.t=s.c.V.say(n,s.t+gap); s.n.append(n)
        return s.t
    def wait(s,d): s.t+=d; return s.t
    def put(s,w,x,k=1.,y=None,**kw): s.A[w]=dict(X=x if isinstance(x,list) else [(s.t0,x)],k=k,y=y,z=kw.pop('z',0),**kw); return s
    def do(s,fn,z=1): s.fx.append((z,fn)); return s                      # z=0 за шариками, 1 перед ними, 2 поверх всего
    def feel(s,w,a,b,**p): s.mood.append((w,a,1e9 if b==99 else b,p)); return s
    def on(s,n): return s.c.V.on(n)
    def off(s,n): return s.c.V.off(n)
    def end(s,hold=.45):
        s.t+=hold; s.t1=s.t; s.c.t=s.t; M={}
        def fix(f):                                                      # заморозить переменные главы на момент конца сцены
            if not isinstance(f,types.FunctionType) or 'ch' not in f.__globals__: return f
            g=M.setdefault(id(f.__globals__),dict(f.__globals__)); return types.FunctionType(f.__code__,g,f.__name__,f.__defaults__,f.__closure__)
        s.fx=[(z,fix(f)) for z,f in s.fx]; s.post=[fix(f) for f in s.post]
        if hasattr(s,'after'): s.after={k:fix(f) for k,f in s.after.items()}
        return s
class Ch:
    def __init__(s,n): s.n=n; s.V=base.Voice(); s.S=[]; s.t=0.
    def stage(s,bg,ground=868,**kw): q=Shot(s,'stage',s.t); q.bg=bg; q.gy=ground; s.S.append(q); q.__dict__.update(kw); return q
    def map(s,cam=None,**kw): q=Shot(s,'map',s.t); q.mc=[(q.t0+a,*b) for a,*b in (cam or [])]; s.S.append(q); q.__dict__.update(kw); return q
    def done(s): s.NF=int(s.t*60); s.V.bake(s.NF); s.talk=s.V.talk; return s
    def shot(s,t):
        for q in s.S:
            if t<q.t1: return q
        return s.S[-1]
# ---------- лицо и поза
def said(q,t,a=.12,b=.22):
    r=None
    for n in q.n:
        if q.on(n)-a<=t<q.off(n)+b: r=n
    return r
def xof(q,w,t): return key(q.A[w]['X'],t)
def face(q,w,t):
    d=int(t*12+1e-6); T_=d/12; v=q.c.talk(w,T_); p=dict(eo=1.,eo2=1.,mw=78.,mc=8.,ba=.2,px=0.,py=0.,**{}); p.update(NEU_.get(w,{})); n=said(q,T_)
    if n:
        sp=WHO[n][0]
        if sp==w: p.update(emo(WHO[n][2]))
        elif sp in q.A: p['px']=max(-.85,min(.85,(xof(q,sp,t)-xof(q,w,t))/420)); p['ba']-=.25*bool(LOUD.search(str(WHO[n][2]))); p['eo']*=1.+.12*bool(LOUD.search(str(WHO[n][2])))
    for a,x,y,e in q.mood:
        if a==w and x<=t<y: p.update(e)
    if 'px' in q.A[w]: p['px']=q.A[w]['px']
    if (d+ord(w[0])*7+ord(w[1])*3)%53 in (0,1) and v<.5: p.update(eo=0.,eo2=0.)
    if v>.14: m=.82 if w=='GB' else 1.; p['mo']=q_((26+118*v)*m,18.); p['mw']=max(p['mw'],86) if w!='GB' else 72; p['teeth']=1. if v>.4 else .6
    for k,s in (('px',.17),('py',.15),('eo',.08),('eo2',.08),('ba',.15),('mc',6.),('mw',6.)): p[k]=float(q_(p[k],s))
    if p['eo']<.1: p['px']=p['py']=0.
    return p,d%3 if v<.14 else d%4
def pose(q,w,t):
    x=xof(q,w,t); v=(xof(q,w,t+.04)-xof(q,w,t-.04))/.08; j=16*abs(math.sin(t*7+ord(w[0])))*min(1,abs(v)/260); n=said(q,t); tk=q.c.talk(w,t); r=max(-.2,min(.2,v*.0003))+.02*math.sin(t*1.8+ord(w[1])); j+=3*math.sin(t*2.1+ord(w[1]))
    if n and WHO[n][0]!=w and WHO[n][0] in q.A and q.kind=='stage':
        u=t-q.on(n); d_=xof(q,WHO[n][0],t)-x; r+=(.055 if d_>0 else -.055)*ez(u/.4)*ez((q.off(n)+.2-t)/.4); j+=(14*math.sin(min(1,max(0,(u-.15)/.3))*math.pi) if LOUD.search(str(WHO[n][2])) else 0)
    if n and WHO[n][0]==w:
        L=bool(LOUD.search(str(WHO[n][2]))); u=t-q.on(n); j+=(34 if L else 16)*max(0,math.sin(min(1,max(0,u/.32))*math.pi))+(20 if L else 9)*tk; r+=(.05 if L else .02)*math.sin(t*(11 if L else 5))*tk
    return x,j,r,1+.04*tk
def act(q,I,w,t,P):
    a=q.A[w]; x,j,r,st=pose(q,w,t); k=a['k']; g=a['y'] if a['y'] is not None else q.gy
    if isinstance(g,list): g=key(g,t)
    if isinstance(k,list): k=key(k,t)
    hp=a['hop'](t) if 'hop' in a else 0; j+=hp
    if 'in_' in a and t<a['in_']: return
    if 'out' in a and t>a['out']: return
    p,b=face(q,w,t); S=ball(a.get('skin',w),p,b,a.get('hat',1)); r+=a['rot'](t) if callable(a.get('rot')) else a.get('rot',0)
    if a.get('sh',1): P.sh(x+8*k,g+3,RR*.88*k*max(.5,1-hp/700),17*k)
    P(S,OX,OY_,x,g-RR*.95*k-j*k,k/st**.6,k*st,r)
class Pt:                                                                # рисовальщик в координатах сцены
    t=0.
    def __init__(s,I,cx,cy,z): s.I=I; s.c=(cx,cy,z)
    def xy(s,x,y): cx,cy,z=s.c; return (x-cx)*z+W/2,(y-cy)*z+H/2
    def __call__(s,S,ax,ay,x,y,a=1.,b=None,r=0.): X,Y=s.xy(x,y); z=s.c[2]; warp(s.I,S,ax,ay,X,Y,z*a,z*(a if b is None else b),r)
    def sh(s,x,y,a,b): X,Y=s.xy(x,y); z=s.c[2]; J=s.I; x0,x1,y0,y1=int(X-a*z)-2,int(X+a*z)+3,int(Y-b*z)-2,int(Y+b*z)+3; x0,x1,y0,y1=max(0,x0),min(W,x1),max(0,y0),min(H,y1); \
        (lambda R_:cv2.ellipse(R_,(int(X)-x0,int(Y)-y0),(max(1,int(a*z)),max(1,int(b*z))),0,0,360,(62,52,58),-1,cv2.LINE_AA) if 0 else J.__setitem__((slice(y0,y1),slice(x0,x1)),mulell(R_,X-x0,Y-y0,a*z,b*z)))(J[y0:y1,x0:x1]) if x1>x0 and y1>y0 else None
def mulell(R_,x,y,a,b): m=np.zeros(R_.shape[:2],np.uint8); cv2.ellipse(m,(int(x),int(y)),(max(1,int(a)),max(1,int(b))),0,0,360,255,-1,cv2.LINE_AA); m3=cv2.merge([m]*3); return cv2.subtract(R_,cv2.multiply(R_,m3,scale=.46/255))
SPR={}
def spr(name,fn,x0,y0,x1,y1): return C(('S',name),lambda:two(fn,x0,y0,x1,y1))
# ---------- камера сцены: по говорящему
def cam(q,t):
    if q.cam: x,y,z=[key([(k[0],k[i]) for k in q.cam],t) for i in (1,2,3)]
    else:
        def tgt(u):
            n=None
            for m in q.n:
                if q.on(m)-.22<=u: n=m
            u0=q.on(n)-.22 if n else q.t0
            if n and WHO[n][0] in q.A and q.off(n)-q.on(n)>.0: a=q.A[WHO[n][0]]; k=a['k'] if not isinstance(a['k'],list) else 1.; X=xof(q,WHO[n][0],u); return X*.62+960*.38,560.,1.17+.02*min(3,u-u0)+(.10 if k<.8 else 0),u0
            return 960.,560.,1.03+.016*min(5,u-u0),u0
        a=tgt(t); u=ez((t-a[3])/.5); b=tgt(a[3]-.01) if a[3]>q.t0 else a; x,y,z=[b[i]+(a[i]-b[i])*u for i in range(3)]
    for a,m in q.shake:
        if a<=t<a+.8: y+=m*math.exp(-(t-a)*6)*math.sin((t-a)*56)
    for n in q.n:
        if q.on(n)<=t<q.off(n) and re.search('shout|scream|furi',str(WHO[n][2])): y+=2.2*math.sin(t*47)*q.c.talk(WHO[n][0],t)
    z=max(1.,z); hw,hh=W/2/z,H/2/z; return min(W-hw,max(hw,x)),min(H-hh,max(hh,y)),z
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=np.repeat(np.clip(255*(1-np.clip((np.maximum(abs(xx-W/2)/(W/2),0)**5+np.maximum(abs(yy-H/2)/(H/2),0)**5-.62),0,.62)),0,255).astype(np.uint8)[...,None],3,2)
BGS={}
def bgimg(f):
    if f not in BGS:
        n=f if isinstance(f,str) else 'bg_'+f.__name__+'.png'
        if not os.path.exists(n): T_=f'{n[:-4]}_{os.getpid()}.png'; cv2.imwrite(T_,f()); os.replace(T_,n)
        BGS[f]=cv2.imread(n)
    return BGS[f]
def draw_stage(q,t):
    cx,cy,z=cam(q,t); I=cv2.warpAffine(bgimg(q.bg),np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); P=Pt(I,cx,cy,z); P.t=t
    for a,f in q.fx:
        if a==0: f(P,t)
    n=said(q,t); sp=WHO[n][0] if n else None
    for w in sorted(q.A,key=lambda w:(q.A[w]['z'],w==sp)):
        act(q,I,w,t,P)
        if w in getattr(q,'after',{}): q.after[w](P,t)
    for a,f in q.fx:
        if a==1: f(P,t)
    I=P.I=cv2.multiply(I,VIG,scale=1/255.)
    for a,f in q.fx:
        if a==2: f(P,t)
    return P.I
# ---------- карта
MAP=cv2.imread('map.png'); MH_,MW_=MAP.shape[:2]; PYR=[MAP]
while PYR[-1].shape[1]>2000: PYR.append(cv2.resize(PYR[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
IDX=cv2.imread('idx.png',0); IDN=json.load(open('idx.json')); ll=mapa.xy
LNAME={v:k for k,v in IDN.items()}; BASEC=np.full((256,3),1.,np.float32)
def _bc():
    s=cv2.resize(MAP,(MW_//4,MH_//4),interpolation=cv2.INTER_AREA); i=IDX[::2,::2][:s.shape[0],:s.shape[1]]
    for v in np.unique(i): m=i[:s.shape[0]]==v; BASEC[v]=np.median(s[:i.shape[0]][m],0)
_bc()
OCC=dict(DE=(112,118,108),SU=(198,98,82),JP=(226,154,84),IT=(134,168,112),AL=(120,160,200),DK_=(70,66,72),HU=(150,148,124))
ARC=dict(DE=(58,60,66),SU=(224,44,40),JP=(240,120,40),IT=(60,140,80),AL=(48,110,200),GB=(48,110,200),US=(48,110,200),FR=(80,90,190),PL=(236,60,80))
def mview(x,y,z):
    l=0
    while z*2**l<.72 and l<len(PYR)-1: l+=1
    k=z*2**l; return cv2.warpAffine(PYR[l],np.float32([[k,0,W/2-x*z],[0,k,H/2-y*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(104,150,150))
def mcam(q,t):
    x,y,z=[key([(k[0],(ll(k[1],k[2])+(k[3],))[i]) for k in q.mc],t) for i in (0,1,2)]
    for a,m in q.shake:
        if a<=t<a+.8: y+=m/z*.5*math.exp(-(t-a)*6)*math.sin((t-a)*52)
    hw,hh=W/2/z,H/2/z; return min(MW_-hw,max(hw,x)),max(min(hh,MH_/2),min(max(hh,MH_-hh),y)),z
EDGN=cv2.resize(np.random.RandomState(9).randn(34,60).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
def occupy(q,I,t,x,y,z):
    """q.OC: ('c',цвет,[страны],t0,длит) — страна целиком; ('p',цвет,[(t,[(долгота,широта)…])…]) — фронт многоугольником"""
    if not q.OC: return I
    ix=cv2.warpAffine(IDX,np.float32([[2*z,0,W/2-x*z],[0,2*z,H/2-y*z]]),(W,H),flags=cv2.INTER_NEAREST); lut=np.ones((256,3),np.float32); hit=False; J=I
    for o in q.OC:
        if o[0]!='c' or t<=o[3]: continue
        a=ez((t-o[3])/max(.01,o[4])); cc=np.array(OCC.get(o[1],o[1])[::-1],np.float32)
        for n in o[2]: i=IDN[n]; lut[i]=lut[i]*(1-a)+(cc/np.maximum(BASEC[i],1))*a; hit=True
    if hit: L=lut[ix]; J=np.clip(J*L,0,255).astype(np.uint8)
    for o in q.OC:
        if o[0]!='p' or t<=o[2][0][0]: continue
        K=o[2]; n=len(K[0][1]); P=np.array([[key([(k[0],ll(*k[1][i])[j]) for k in K],t) for j in (0,1)] for i in range(n)]); P=(P-[x,y])*z+[W/2,H/2]; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(smooth(np.vstack([P,P[:1]]),10))],255)
        f=cv2.GaussianBlur(m,(0,0),6).astype(np.float32)/255+EDGN*.10; m=(f>.5); skip=[IDN[c] for c in (o[3] if len(o)>3 else []) if c in IDN]; m&=ix>0
        for s_ in skip: m&=ix!=s_
        cc=np.array(OCC.get(o[1],o[1])[::-1],np.float32); g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY).astype(np.float32); T_=np.clip(cc[None,None]*(g/195.)[...,None],0,255).astype(np.uint8); M=m.astype(np.uint8)*255; J=J.copy(); J[m]=T_[m]; ed=cv2.morphologyEx(M,cv2.MORPH_GRADIENT,np.ones((5,5),np.uint8)); ed[ix==0]=0; J[ed>0]=(40,34,60)
    return J
def arrow(I,P,u,cc,w,z=1.):                                              # широкая рисованная стрела, растёт по u 0…1; P — точки экрана
    if u<=0: return
    Z=smooth(np.asarray(P,float),8); L=np.r_[0,np.cumsum(np.hypot(*np.diff(Z,axis=0).T))]; T=L[-1]*min(1,u); hd=min(w*1.5,T*.6); U=np.linspace(0,T,40); Q=np.c_[np.interp(U,L,Z[:,0]),np.interp(U,L,Z[:,1])]; e=np.array([np.interp(T-hd,L,Z[:,i]) for i in (0,1)]); tip=Q[-1]; B=Q[U<=T-hd]
    if len(B)<3: return
    d=np.gradient(B,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; n=np.c_[-d[:,1],d[:,0]]; ww=(w*(.20+.18*np.linspace(0,1,len(B))))[:,None]; dh=(tip-e)/(np.linalg.norm(tip-e)+1e-6); nh=np.array([-dh[1],dh[0]])
    G_=np.int32(np.vstack([B+n*ww,[e+nh*w*.82],[tip],[e-nh*w*.82],(B-n*ww)[::-1]])*8); J=I.copy(); cv2.fillPoly(J,[G_+[40,72]],(50,40,48),cv2.LINE_AA,3); I[:]=cv2.addWeighted(J,.45,I,.55,0); cv2.fillPoly(I,[G_],cc[::-1],cv2.LINE_AA,3); cv2.polylines(I,[G_],True,(40,30,36),max(3,int(w*.10)),cv2.LINE_AA,3)
def draw_map(q,t):
    x,y,z=mcam(q,t); I=occupy(q,mview(x,y,z),t,x,y,z); P=Pt(I,x,y,z); P.t=t
    if q.dark: k=q.dark if not callable(q.dark) else q.dark(t); I=P.I=cv2.multiply(I,(1-.52*k,1-.66*k,1-.70*k,0))
    for cc,pts,t0,dur,w in q.AR:
        if t0<t<t0+dur+3.2: arrow(P.I,[P.xy(*ll(*a)) for a in pts],ez((t-t0)/dur),ARC.get(cc,cc),w*(z/.5)**.7)
    for a,f in q.fx:
        if a==0: f(P,t)
    n=said(q,t); sp=WHO[n][0] if n else None
    SV=q.A; q.A={w:{**a,'LL':a['X'],'X':[(k[0],float(P.xy(*ll(*k[1]))[0])) for k in a['X']]} for w,a in SV.items()}
    try:
        for w in sorted(q.A,key=lambda w:(q.A[w]['z'],w==sp)):
            a=q.A[w]
            if ('in_' in a and t<a['in_']-.3) or ('out' in a and t>a['out']): continue
            lo=key([(k[0],k[1][0]) for k in a['LL']],t); la=key([(k[0],k[1][1]) for k in a['LL']],t); X,Y=P.xy(*ll(lo,la)); p,bb=face(q,w,t); _,j,r,st=pose(q,w,t); k=(a['k'] if not isinstance(a['k'],list) else key(a['k'],t))*(z/.5)**.55*.86; dy=0
            if 'in_' in a: u=(t-a['in_']+.3)/.3; dy=-900*(1-min(1,u)**2) if u<1 else -26*abs(math.sin((u-1)*2.1))*math.exp(-(u-1)*1.3)
            Pt(P.I,960,540,1.).sh(X+8*k,Y,RR*.86*k,20*k); warp(P.I,ball(a.get('skin',w),p,bb,a.get('hat',1)),OX,OY_,X,Y+dy-RR*.95*k-j*k,k/st**.6,k*st,r+a.get('rot',0))
    finally: q.A=SV
    for a,f in q.fx:
        if a>=1: f(P,t)
    return P.I
# ---------- кадр и запуск
def frame(ch,i):
    t=i/60; q=ch.shot(t); I=draw_stage(q,t) if q.kind=='stage' else draw_map(q,t)
    for f in q.post: I=f(I,t)
    return I
def sheet(ch,out,ts=None,n=20,wd=480,cols=5):
    ts=ts or [q.t0+(q.t1-q.t0)*f for q in ch.S for f in ((.12,.5,.9) if q.t1-q.t0>5 else (.35,.85))]; T_=[]
    for t in ts: I=cv2.resize(frame(ch,int(t*60)),(wd,wd*9//16),interpolation=3); cv2.putText(I,'%.1f'%t,(6,24),0,.7,(0,0,255),2); T_.append(I)
    while len(T_)%cols: T_.append(T_[-1]*0)
    cv2.imwrite(out,np.vstack([np.hstack(T_[k:k+cols]) for k in range(0,len(T_),cols)]),[1,90]); print(len(ts),'кадров')
def main(ch):
    a=sys.argv[1:]
    if not a or a[0]=='info': print('глава',ch.n,'длина %.1f'%ch.t,[(q.kind,round(q.t0,1),round(q.t1,1)) for q in ch.S]); return
    if a[0]=='sheet': sheet(ch,a[1],[float(x) for x in a[2].split(',')] if len(a)>2 else None); return
    os.makedirs(a[2],exist_ok=True)
    for i in range(int(a[0]),min(int(a[1]),ch.NF)): cv2.imwrite(f'{a[2]}/{i:05d}.jpg',frame(ch,i),[1,94])
