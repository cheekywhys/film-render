# base.py — общее: спрайты, камера, голоса, миры, перо, туча
import sys,os,subprocess,json
from things import *
from tiles import gyt,P_,Q_,OY
cv2.setNumThreads(1)
VO='/home/claude/bukv/voice/'; WHO={n:(w,t) for n,w,t in json.load(open('lines.json'))}
PRB={1:'01_GB1',2:'02_PEN2',3:'03_GB1',4:'04_GB1',12:'05_GB1',13:'06_PEN2',14:'07_GB1'}
def vfile(n):
    f=VO+f'{n:03d}_{WHO[n][0]}.mp3'
    if os.path.exists(f): return f
    return '/home/claude/bukv/vo/'+PRB[n]+'.mp3' if n in PRB else None
_L={}
def vload(n):
    if n not in _L:
        f=vfile(n)
        if f: x=np.frombuffer(subprocess.run(['ffmpeg','-v','0','-i',f,'-ac','1','-ar','24000','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
        else:                                        # голоса ещё нет — тянем примерную длину
            import re; k=len(re.sub(r'\[.*?\]','',WHO[n][1]).strip()); m=int(24000*(.35+k/14)); x=np.sin(np.arange(m)*.05)*.2*(.5+.5*np.sin(np.arange(m)/24000*22)); x[:2400]=0
        e=np.array([np.sqrt((x[i:i+480]**2).mean()) for i in range(0,max(1,len(x)-480),480)]); on=np.where(e>.02)[0]; _L[n]=(x,on[0]*.02,(on[-1]+1)*.02)
    return _L[n]
class Voice:
    def __init__(s): s.st={}
    def say(s,n,at): x,a,b=vload(n); s.st[n]=at-a; return at+b-a       # речь начинается ровно в at, вернёт конец речи
    def file(s,n,at): x,a,b=vload(n); s.st[n]=at; return at+b
    def on(s,n): return s.st[n]+vload(n)[1]
    def off(s,n): return s.st[n]+vload(n)[2]
    def bake(s,NF):
        s.E={}
        for n,t in s.st.items():
            w=WHO[n][0]; x=vload(n)[0]; e=np.array([np.sqrt((x[i:i+800]**2).mean()) if i<len(x) else 0 for i in range(0,len(x)+400,400)]); e=e/max(.01,np.percentile(e,92)); A=s.E.setdefault(w,np.zeros(NF+8)); a=int(round(t*60)); b0=max(0,-a); e=e[b0:]; a=max(0,a); e=e[:max(0,len(A)-a)]; A[a:a+len(e)]=np.maximum(A[a:a+len(e)],e)
    def talk(s,w,t):
        if w not in s.E: return 0.
        i=int(t*60); v=s.E[w][max(0,i-1):i+4]; return float(np.clip(v.max() if len(v) else 0,0,1.15))
def ez(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def key(L,t):
    if t<=L[0][0]: return L[0][1]
    for (a,p),(b,q) in zip(L,L[1:]):
        if t<=b: return p+(q-p)*ez((t-a)/max(1e-6,b-a))
    return L[-1][1]
PAPER=np.clip((PAP-128)*1.05+134,0,255).astype(np.uint8)
def two(fn,x0,y0,x1,y1):
    A=np.full((H,W,3),255,np.float32); B=np.zeros((H,W,3),np.float32); fn(A); fn(B); A=A[y0:y1,x0:x1]; B=B[y0:y1,x0:x1]; a=1-np.clip((A-B).mean(2)/255,0,1); return np.dstack([np.clip(B*1.05+5*a[...,None],0,255*a[...,None]),a*255]).astype(np.uint8)
def warp(I,S,cx,cy,x,y,sx,sy,rot):
    c,s=math.cos(rot),math.sin(rot); L=np.float32([[c*sx,-s*sy],[s*sx,c*sy]]); h,w=S.shape[:2]; q=(np.array([(0,0),(w,0),(w,h),(0,h)],float)-[cx,cy])@L.T+[x,y]; X0,Y0=np.maximum(np.floor(q.min(0)).astype(int),0); X1,Y1=np.minimum(np.ceil(q.max(0)).astype(int)+1,[W,H])
    if X1<=X0 or Y1<=Y0: return
    M=np.float32(np.c_[L,np.array([x,y])-L@[cx,cy]-[X0,Y0]]); P=cv2.warpAffine(S,M,(int(X1-X0),int(Y1-Y0)),flags=cv2.INTER_LINEAR if abs(sx)>.6 else cv2.INTER_AREA); R_=I[Y0:Y1,X0:X1]; n_=I.shape[2]; A=cv2.merge([255-P[...,3]]*n_); I[Y0:Y1,X0:X1]=cv2.add(cv2.multiply(R_,A,scale=1/255.),P[...,:n_])
cache={}
def C(k,fn):
    if k not in cache:
        if len(cache)>260: cache.pop(next(iter(cache)))
        cache[k]=fn()
    return cache[k]
# ---------- миры: куски (x0, вид); вид 'open' — разовая картинка начала
IMG={}
def img(k):
    if k not in IMG: IMG[k]=(cv2.imread('far.png' if k=='open' else f'far_{k}.png'),cv2.imread('land.png' if k=='open' else f'land_{k}.png',-1))
    return IMG[k]
EDGE=np.interp(np.arange(-300,1700),np.arange(-300,1700,14),np.random.RandomState(5).randn(143)*13)
class World:
    def __init__(s,segs): s.S=segs                  # [(x0,вид)]
    def seg(s,x):
        q=0
        for i,g in enumerate(s.S):
            if x>=g[0]: q=i
        return q
    def gy(s,x): g=s.S[s.seg(x)]; k=g[1]; a=g[2] if len(g)>2 else g[0]; return 760. if k=='open' else float(gyt(k,x-a))
    def edge(s,sx,z,cy): yy=np.arange(H); return (sx+EDGE[np.clip(((yy-H/2)/z+cy+220).astype(int),0,1999)]*z+18*z*np.sin(yy/60)).astype(np.float32)
    def one(s,i,cx,cy,z,parts=0):
        g_=s.S[i]; k=g_[1]; a=g_[2] if len(g_)>2 else g_[0]; of=g_[3] if len(g_)>3 else i*700; F,L=img(k); zf=1+(z-1)*.45; fy=cy*.75+140+OY
        if k=='open': I=s.one(1,cx,cy,z,1)[0]; x0=max(0,int(cx-W/2/z)-4); x1=min(L.shape[1],int(cx+W/2/z)+6); T_=L[:,x0:x1]; ox=x0
        else:
            fx=(cx-a)*.30+1500+of; f0=int(fx-W/2/zf)-3; f1=int(fx+W/2/zf)+4; ix=np.arange(f0,f1)%Q_; FF=F[:,ix[0]:ix[0]+len(ix)] if ix[0]+len(ix)<=Q_ else np.hstack([F[:,ix[0]:],F[:,:len(ix)-(Q_-ix[0])]]); FF=np.ascontiguousarray(FF); I=cv2.warpAffine(FF,np.float32([[zf,0,W/2-(fx-f0)*zf],[0,zf,H/2-fy*zf]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            x0=int(cx-a-W/2/z)-4; x1=int(cx-a+W/2/z)+6; q=x0%P_; n=x1-x0; T_=L[:,q:q+n] if q+n<=P_ else np.hstack([L[:,q:],L[:,:n-(P_-q)]]); T_=np.ascontiguousarray(T_); ox=x0+a
        LL=cv2.warpAffine(T_,np.float32([[z,0,W/2-(cx-ox)*z],[0,z,H/2-(cy+OY)*z]]),(W,H),flags=cv2.INTER_LINEAR if z>.95 else cv2.INTER_AREA); 
        if parts: return I,LL
        A=cv2.merge([255-LL[...,3]]*3); return cv2.add(cv2.multiply(I,A,scale=1/255.),LL[...,:3])
    def cut(s,I,J,ex,line=True):                    # справа от рваного края — J
        a=np.clip((np.arange(W)[None]-ex[:,None])/3+.5,0,1); m3=cv2.merge([(a*255).astype(np.uint8)]*3); I=cv2.add(cv2.multiply(I,255-m3,scale=1/255.),cv2.multiply(J,m3,scale=1/255.)); return I
    def draw(s,cx,cy,z,rev):
        l,r=cx-W/2/z-40,cx+W/2/z+40; i0,i1=s.seg(l),s.seg(min(r,max(l,rev))); I=s.one(i0,cx,cy,z)
        for i in range(i0+1,i1+1):
            ex=s.edge((s.S[i][0]-cx)*z+W/2,z,cy)
            if s.S[i-1][1]=='open' or s.S[i][1]=='home':
                m=(s.S[i][0]-60-cx)*z+W/2; I,JL=s.one(i,cx,cy,z,1); L0=s.one(i-1,cx,cy,z,1)[1]; hm=s.S[i][1]=='home'; m+=60*z*hm; a=np.clip((np.arange(W)-m)/((26 if hm else 90)*z)+.5,0,1).astype(np.float32)[None,:,None]; LL=(L0*(1-a)+JL*a).astype(np.uint8); A=cv2.merge([255-LL[...,3]]*3); I=cv2.add(cv2.multiply(I,A,scale=1/255.),LL[...,:3]); (cv2.polylines(I,[np.array([(m+9*z*math.sin(q*.9),(760+q*24-cy)*z+H/2) for q in range(26)],np.int32)],False,(44,33,41),max(3,int(12*z)),cv2.LINE_AA) if hm else None); continue
            I=s.cut(I,s.one(i,cx,cy,z),ex); cv2.polylines(I,[np.c_[ex,np.arange(H)][::12].astype(np.int32)],False,(70,60,66),max(2,int(5*z)),cv2.LINE_AA)
        e=(rev-cx)*z+W/2
        if e<W+60: ex=s.edge(e,z,cy); I=s.cut(I,PAPER,ex); cv2.polylines(I,[np.c_[ex,np.arange(H)][::12].astype(np.int32)],False,(200,170,120),max(2,int(4*z)),cv2.LINE_AA)
        return I
# ---------- общие спрайты
KH=.5; RH=R*KH
def mitt_spr(d,rot=0.): return C(('m',d%3,round(rot,1)),lambda:two(lambda I:mitt(I,960,540,34,rot,d%3*7+3),880,460,1040,620))
def hs(d,r,f=1.,pose='open',ph=0.):
    f_=round(f,3) if f<1 else 1.; return C(('hand',r,f_,pose,round(ph,2),d%3 if f>=1 else d),lambda:two(lambda I:hand(I,960,540,r,0,(d%3)*17,f_,pose,ph),max(0,int(960-r*1.75)),max(0,int(540-r*1.95)),int(960+r*1.75),int(min(1080,540+r*1.75))))
def ho(r): return 960-max(0,int(960-r*1.75)),540-max(0,int(540-r*1.95))
def bs(kind,col,pose,d,r=78): q=d%4; return C(('b',kind,col,pose,q,r),lambda:two(lambda I:beast(I,960,540,r,0,col*7+q,kind,col,pose,q*1.571),int(960-r*2),int(540-r*1.6),int(960+r*2),int(540+r*2)))
def bo(r=78): return r*2,int(r*1.6)
def hrs(col,d,pose='run',r=110): q=d%8 if pose=='run' else d%2; return C(('hr',col,q,pose,r),lambda:two(lambda I:horse(I,900,540,r,0,col*5+q,col,q*.785,pose),int(900-r*2.1),int(540-r*1.7),int(900+r*2.0),int(540+r*1.5)))
def hro(r=110): return int(r*2.1),int(r*1.7)
def cl_tip(f):
    m=np.zeros((H,W),np.uint8); [cv2.circle(m,(int(960+a*.95),int(540+b*.95)),int(q*.95),255,-1,cv2.LINE_AA) for a,b,q in CLD]; Z=cont(m); return Z[min(len(Z)-1,int(len(Z)*f))]
def hand_tip(x,y,r,f):
    f_=tr(x,y,r,0); m=np.zeros((H,W),np.uint8); g=lambda a,b,w0,w1:cap(m,f_([a])[0],f_([b])[0],w0*r,w1*r); g((-.10,.02),(.10,.02),.56,.56); g((-.06,.40),(.06,.40),.42,.42); [g(*F_) for F_ in FING['open']]; g((.42,.18),(.98,-.26),.22,.17); Z=cont(m); n=len(Z); Z=np.roll(Z,-int(n*.62),0)
    if f<=.8: return Z[min(n-1,int(n*f/.8))]
    Q=smooth(f_([(-.52,.66),(.52,.66),(.60,1.02),(-.60,1.02),(-.52,.66)]),5); return Q[min(len(Q)-1,int(len(Q)*(f-.8)/.2))]
def dust(I,x,y,u,z,n=3,big=1.):
    if 0<=u<1:
        for sg in (-1,1):
            for q in range(n): px,py=x+sg*(60+q*26+90*u)*z*big,y-(8+(q*12+12)*u)*z*big; rr=(22-q*4)*(1-u)**.8*z*big; cv2.circle(I,(int(px),int(py)),int(rr+4*z),(80,70,76),-1,cv2.LINE_AA); cv2.circle(I,(int(px),int(py)),int(rr),(238,244,250),-1,cv2.LINE_AA)
def branch(I):
    c=Tx(); P=[(300,560),(430,548),(560,540),(640,546)]
    for w,cc in ((46,LK),(28,(.52,.36,.24))): ink(c,P,w,3,.01,.35,3,col=cc)
    for w,cc in ((24,LK),(12,(.52,.36,.24))): ink(c,[(470,546),(520,505),(548,470)],w,5,.02,.3,2,col=cc)
    c.flush(I)
    for x,y,a in ((556,462,.5),(530,486,-1.2),(646,538,.2),(600,528,-1.)): Q=smooth([(x,y),(x+26*math.cos(a)-9*math.sin(a),y+26*math.sin(a)+9*math.cos(a)),(x+48*math.cos(a),y+48*math.sin(a)),(x+26*math.cos(a)+9*math.sin(a),y+26*math.sin(a)-9*math.cos(a)),(x,y)],4); wash(I,mask(Q),(110,170,80),1,.2,.08); ink(c,Q[::4],6,int(x),.1,.1,1,col=LK)
    c.flush(I)
def hud(I,t,t0,mins,lev,d):
    if t<t0: return
    u=ez((t-t0)/.45); dy=-230*(1-u); S=C(('hc',int(mins*4),d//2%3),lambda:two(lambda J:hud_clock(J,300,300,int(mins*4)/4,d//2%3+int(mins)),200,200,560,400)); warp(I,S,0,0,96,54+dy,1,1,0); k=int(lev*40); S=C(('hi',k,d//2%4),lambda:two(lambda J:hud_ink(J,300,300,k/40,d//2%4),220,180,380,390)); warp(I,S,0,0,W-256,54+dy,1,1,0)
