# p1.py <от> <до> <папка> — проба «Кто победил?»: спор на площади → снимок → карта
import re,glob
from ass import *
import mapa
VD='/home/claude/ww2/voice/'; WHO={n:(w,t) for n,w,_,t in json.load(open('voice_lines.json')) if n<19}
def vfile(n): g=glob.glob(VD+f'{n:03d}_{WHO[n][0]}.*'); return g[0] if g else None
_L={}
VC_=json.load(open('vcache.json'))
def vload(n):                                                            # голоса заменены огибающей громкости: рты и время те же, звука здесь нет
    if n not in _L: m,a,b,e=VC_[str(n)]; _L[n]=(np.repeat(np.array(e,np.float64)/1e5,400)[:m],a,b)
    return _L[n]
import base; base.vload=vload; base.WHO=WHO
VO_=Voice(); say,on,off=VO_.say,VO_.on,VO_.off
t=say(1,.35); t=say(2,t+.15); t=say(3,t-.05); t=say(4,t+.15); t=say(5,t+.05); t=say(6,t-.05); t=say(7,t+.05); FL=t+.25; PH=FL+.55; t=say(8,PH+1.9); t=say(9,t+.3); t=say(10,t+.5); t=say(11,t+.55); t=say(12,t+.35); t=say(13,t+.3); t=say(14,t-.05); t=say(15,t+.15); t=say(16,t+.45); UN=t+.1; SNZ=UN+3.0; DROP=SNZ+.75; t=say(17,DROP+1.35); t=say(18,t+.45); DK=on(18)+1.5; END=t+1.9
NF=int(END*60); VO_.bake(NF); talk=VO_.talk
I_=lambda t,n,a=.1,b=.1:on(n)-a<=t<off(n)+b
BG=cv2.imread('square.png'); GY=868; KH=.70; RR=KH*292
# ---------- три героя: положение (x, подпрыг, наклон)
XK={'GB':[(0,500),(on(2),500),(on(2)+.5,430),(on(3)+.2,430),(on(4)-.2,470),(on(4)+.4,560),(off(4),560),(on(5)+.2,520),(on(7)-.1,560),(on(7)+.35,860),(FL,900),(FL+3,600),(99,600)],
    'US':[(0,905),(on(2)-.1,905),(on(2)+.35,960),(on(3)+.05,960),(on(3)+.35,790),(on(5),800),(on(6)-.1,800),(on(6)+.3,1030),(on(7),1010),(on(7)+.4,1120),(FL,1080),(FL+3,965),(99,965)],
    'SU':[(0,1330),(on(2)+.2,1350),(on(3)-.15,1350),(on(3)+.25,1130),(on(5),1130),(on(6)-.05,1140),(on(6)+.3,1370),(on(7)+.3,1390),(FL,1330),(FL+3,1330),(99,1330)]}
def pos(w,t):
    x=key(XK[w],t); v=(key(XK[w],t+.04)-key(XK[w],t-.04))/.08; j=16*abs(math.sin(t*(7.5 if w=='US' else 6.6)+ord(w[0])))*min(1,abs(v)/300)
    for n in WHO:
        if WHO[n][0]==w and n<16 and I_(t,n): j+=16*talk(w,t)
    j+=3*math.sin(t*2.1+ord(w[1])); return x,j,max(-.22,min(.22,v*.00034))+.018*math.sin(t*1.8+ord(w[0]))
def face_of(w,t):
    d=int(t*12+1e-6); T_=d/12; v=talk(w,T_); p={**BASE,'k':KH,'x':960,'y':540}; ix={k:pos(k,t)[0] for k in XK}; sp=[WHO[n][0] for n in WHO if n<16 and I_(t,n,.15,.25)]; sp=sp[-1] if sp else 'NAR'; bl=(d+ord(w[0])*7)%47 in (0,1)
    look=0. if sp in ('NAR',w) else max(-.85,min(.85,(ix.get(sp,960)-ix[w])/380)); p.update(px=look,py=-.05,eo=1.,eo2=1.,mw=78,mc=8,ba=.25)
    if w=='US': p.update(mw=100,mc=30,ba=-.1)
    if w=='SU': p.update(ba=.6,mc=-6)
    if w=='GB': p.update(eo=.72,eo2=.78,ba=-.35,mc=0,mw=62)
    if on(3)-.1<t<FL: 
        if w!='GB': p.update(ba=1.,eo=1.1,eo2=1.05,mc=-14,teeth=1.,mw=96)
        elif t>on(7)-.2: p.update(ba=-.7,eo=1.15,eo2=1.1,mc=-10)
    if FL-.1<=t<FL+.9: p.update(eo=0 if t>FL+.05 else 1.2,eo2=0 if t>FL+.05 else 1.2,mw=110,mc=36,mo=26,teeth=1.,ba=0)
    if t>PH+1.2:
        p.update(ba=-.6,eo=1.12,eo2=1.12,py=.35,mw=60,mc=-6)
        if w=='SU': p.update(ba=.8,eo=.8,eo2=.95,px=.3)
        if w=='GB' and I_(t,9): p.update(eo=.55,eo2=.75,ba=.2,py=0)
        if on(13)-.1<t<on(16)-.2: p.update(eo=1.2,eo2=1.2,ba=0,py=-.1,mc=30)
        if w=='GB' and I_(t,15): p.update(eo=.6,eo2=.6,mc=26,cheek=.5)
    if bl: p.update(eo=0,eo2=0)
    if v>.14: p['mo']=24+(118 if w!='GB' else 82)*v; p['mw']=max(p['mw'],84) if w!='GB' else 70; p['teeth']=1. if v>.4 else .6
    return d,p
def spr(w,t):
    d,p=face_of(w,t); f,h=HAT[w]
    def fn(I): hero(I,p,3000+d%5*31+ord(w[0]),f,ground=9000,over=h); monocle(I,p,70+d%3) if w=='GB' else None
    return C(('s',w,d),lambda:two(fn,560,90,1360,800))
def arms(w,t,x,y):
    """руки только в деле: (dx,dy)"""
    s=math.sin(t*9); q={'US':[(2,[(-1,-10),(1,-150-18*s)]),(6,[(-1,-120-20*s),(1,60)]),(8,[(1,-90)]),(13,[(-1,-150-20*s),(1,-150+20*s)])],'SU':[(3,[(-1,60),(1,-150-22*s)]),(5,[(1,-170-20*s)]),(14,[(-1,-150+20*s),(1,-150-20*s)])],'GB':[(4,[(-1,-90-10*s)]),(7,[(-1,-70),(1,-120-8*s)]),(9,[(1,-60)])]}[w]
    for n,L in q:
        if I_(t,n,.1,.25): return [(x+sg*RR*1.04,y+dy) for sg,dy in L]
    if FL-.12<t<FL+1.0: return [(x+RR*1.02,y-110)]
    return []
# ---------- фотограф: рука и лоток со вспышкой
def tray(I):
    c=Tx(); wash(I,mask([(948,520),(972,520),(976,900),(944,900)]),(120,92,72),1,.2,.1); ink(c,[(948,520),(944,900)],9,1,.05,.05,1.5,col=LK); ink(c,[(972,520),(976,900)],10,2,.05,.05,1.5,col=LK); Q=[(840,482),(1080,482),(1066,524),(854,524)]; wash(I,mask(Q),(150,152,160),1,.2,.08); ink(c,Q+Q[:1],12,3,.05,.05,1.5,col=LK); wash(I,mask(smooth([(862,484),(910,466),(960,460),(1010,466),(1058,484),(862,484)],4)),(240,236,226),1,.1,.05); ink(c,smooth([(862,484),(910,466),(960,460),(1010,466),(1058,484)],4),7,4,.1,.1,1.5,col=LK); c.flush(I)
def vig():
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); a=np.maximum(np.abs(xx-W/2)/(W/2),0)**5+np.maximum(np.abs(yy-H/2)/(H/2),0)**5; return np.repeat(np.clip(255*(1-np.clip((a-.62)*1.0,0,.62)),0,255).astype(np.uint8)[...,None],3,2)
VIG=vig()
CAM=[(0,960,560,1.0),(on(2),950,560,1.03),(on(2)+.7,960,560,1.16),(on(3),960,560,1.16),(on(3)+.5,1040,560,1.2),(on(4)-.05,980,560,1.14),(on(4)+.5,700,560,1.34),(off(4),690,560,1.38),(on(5)+.3,1040,560,1.2),(on(6)+.4,1100,560,1.2),(on(7)-.05,1000,560,1.12),(on(7)+.5,930,555,1.26),(FL-.05,950,560,1.06),(FL+.1,960,560,1.),(PH+1.6,960,560,1.),(on(11)-.35,1240,560,1.35),(off(11),1260,560,1.5),(on(12)+.1,960,560,1.05),(off(12),960,565,1.12),(on(13)-.02,970,565,1.2),(on(15)-.1,900,565,1.2),(on(15)+.3,610,565,1.5),(off(15),600,565,1.55),(on(16),950,560,1.1),(99,960,560,1.)]
def cam(t):
    x,y,z=[key([(k[0],k[i]) for k in CAM],t) for i in (1,2,3)]
    for a,q in ((on(3)+.2,14),(on(6)+.2,14),(on(7)+.25,8),(FL,10)):
        if a<=t<a+.7: y+=q*math.exp(-(t-a)*7)*math.sin((t-a)*60)
    hw,hh=W/2/z,H/2/z; return min(W-hw,max(hw,x)),min(H-hh,max(hh,y)),z
def scene(t,who=('SU','US','GB'),ph=False):
    cx,cy,z=cam(t) if not ph else (960,540,1.); M=np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]); I=cv2.warpAffine(BG,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); P=lambda S,ax,ay,x,y,a=1.,b=1.,r=0.:warp(I,S,ax,ay,(x-cx)*z+W/2,(y-cy)*z+H/2,z*a,z*b,r)
    od=sorted(who,key=lambda w:max([on(n) for n in WHO if WHO[n][0]==w and n<16 and on(n)<t+.1],default=-1))
    for w in od:
        x,j,rot=pos(w,t); y=GY-RR*.95-j; cv2.ellipse(I,(int((x+10-cx)*z+W/2),int((GY+4-cy)*z+H/2)),(int(RR*.86*z),int(17*z)),0,0,360,(112,128,150),-1,cv2.LINE_AA); v=talk(w,t); st=1+.035*v-.05*min(1,j/40)*0
        P(spr(w,t),400,450,x,y,1/st**.6,st,rot)
        for a,b in arms(w,t,x,y): P(mitt_spr(int(t*12)%3),80,80,a,b,1.5,1.5)
    return I
# ---------- снимок
def photo():
    J=BG.copy()
    for w,x in (('GB',150),('US',1700),('SU',430)):
        d,p=face_of('US',0) ; f,h=HAT[w]; p={**BASE,'k':KH,'x':960,'y':540,'mw':96,'mc':34,'px':.0,'ba':-.1}
        def fn(I): hero(I,p,900+ord(w[0]),f,ground=9000,over=h); monocle(I,p,70) if w=='GB' else None
        cv2.ellipse(J,(x+10,GY+4),(int(RR*.86),17),0,0,360,(112,128,150),-1,cv2.LINE_AA); warp(J,two(fn,560,90,1360,800),400,450,x,GY-RR*.95,1,1,0)
    g=cv2.cvtColor(J,cv2.COLOR_BGR2GRAY).astype(np.float32); g=np.clip((g-120)*1.08+138,0,255); yy,xx=np.mgrid[0:H,0:W]; g+=34*np.exp(-(((xx-1090)/330.)**2+((yy-640)/330.)**2)); S=np.dstack([g*.72+26,g*.88+18,g*.98+10]).clip(0,255); r=np.random.RandomState(3)
    S=cv2.resize(S[60:1020,120:1826] if 0 else S,(1600,900),interpolation=3); F_=np.full((1010,1710,3),(226,238,244),np.float32); F_[55:955,55:1655]=S
    for i in range(26): a,b=r.randint(60,1640),r.randint(60,940); cv2.line(F_,(a,b),(a+r.randint(-40,40),b+r.randint(-60,60)),(214,226,232),1,cv2.LINE_AA)
    a=np.full(F_.shape[:2],255,np.uint8); return np.dstack([F_.clip(0,255).astype(np.uint8),a])
PHO=None
def pho():
    global PHO
    if PHO is None: PHO=photo()
    return PHO
def dev(t): return ez((t-PH-.75)/1.1)
def draw_photo(I,x,y,z,rot,k):
    S=pho().copy(); 
    if k<1: q=S[55:955,55:1655,:3]; S[55:955,55:1655,:3]=cv2.addWeighted(q,k,np.full_like(q,232),1-k,0)
    sh=np.zeros_like(S); sh[...,3]=90; warp(I,sh,855,505,x+18*z*1.6,y+24*z*1.6,z,z,rot); warp(I,S,855,505,x,y,z,z,rot)
# ---------- карта
MAP=cv2.imread('map.png'); MH_,MW_=MAP.shape[:2]; SEP=None
def lands(lo,la): return mapa.xy(lo,la)
CTR=(5060,2050)
MC=[(UN,CTR[0]-260,CTR[1]+150,.243),(SNZ+.2,CTR[0]-260,CTR[1]+150,.243),(DROP+.3,CTR[0]-200,CTR[1]+120,.246),(DROP+.95,lands(-98,41)[0]+260,lands(-98,41)[1]-60,.50),(off(17)+.15,lands(-98,41)[0]+260,lands(-98,41)[1]-60,.55),(off(17)+.9,lands(30,44)[0],lands(30,44)[1],.46),(DK,lands(30,44)[0],lands(30,44)[1],.44),(DK+3.2,CTR[0]+60,CTR[1]+190,.2425),(END+.1,CTR[0]+60,CTR[1]+200,.2418)]
def mcam(t):
    x,y,z=[key([(k[0],k[i]) for k in MC],t) for i in (1,2,3)]
    for a,q in ((SNZ,40),(DROP+.12,16),(DROP+.3,20),(DROP+.5,20)):
        if a<=t<a+.8: y+=q/z*.4*math.exp(-(t-a)*6)*math.sin((t-a)*52)
    hw,hh=W/2/z,H/2/z; return min(MW_-hw,max(hw,x)),min(max(hh,MH_-hh),max(min(hh,MH_/2),y)),z
PYR=[MAP]; 
while PYR[-1].shape[1]>2000: PYR.append(cv2.resize(PYR[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
def mview(t):
    x,y,z=mcam(t); l=0; 
    while z*2**l<.72 and l<len(PYR)-1: l+=1
    k=z*2**l; q=2.**l; return cv2.warpAffine(PYR[l],np.float32([[k,0,W/2-x*z],[0,k,H/2-y*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(104,150,150))
def table_():
    I=np.full((H,W,3),255,np.float32); c=Tx(); wash(I,np.full((H,W),255,np.uint8),(112,76,58),1,0,.16)
    for i in range(6): ink(c,[(0,i*200+40),(960,i*200+46),(1920,i*200+38)],10,i,.01,.01,2,a=.7)
    c.flush(I); return I.clip(0,255).astype(np.uint8)
# огоньки погибших: (долгота, широта, разброс, доля)
CAS=[(34,53,9,27),(45,50,8,5),(28,50,4,6),(114,32,8,16),(112,38,6,4),(20,52,2.6,6),(10.5,51,3.4,7),(137,35.5,2.6,3),(110,-6,5,3.5),(88,23,2.6,2.6),(106,20,2.4,1.5),(20,44,2.2,1.2),(26,45,2.2,.9),(2.5,47.5,2.6,.7),(-1.5,52.5,1.8,.6),(12.5,42.5,2.4,.6),(22.5,39.5,1.4,.7),(19.5,47,1.6,.6),(24.5,55.5,1.6,.8),(122,13,3,1.),(127,37,1.6,.6),(-88,39,9,.6),(-80,44.5,3,.1),(5,52,1,.3),(145,-35,3,.1),(96,20,2,.4),(-43,-16,5,.05),(38,9,2.2,.4)]
_r=np.random.RandomState(12); LMK=(cv2.resize(MAP,None,fx=.25,fy=.25)[...,0].astype(int)-cv2.resize(MAP,None,fx=.25,fy=.25)[...,2]<25); DOT=[]
for lo,la,s_,w_ in CAS:
    n=0; tr_=0
    while n<int(w_*26) and tr_<9000:
        tr_+=1; a,b=lands(lo+_r.randn()*s_*.8,la+_r.randn()*s_*.5); i,j=int(b/4),int(a/4)
        if 0<=i<LMK.shape[0] and 0<=j<LMK.shape[1] and LMK[i,j]: DOT.append((a,b,_r.rand(),_r.uniform(.6,1.25),_r.uniform(0,6.28))); n+=1
DOT=np.array(DOT); print('огоньков',len(DOT)) if __name__=='__main__' else None
def gl(q): a=(np.mgrid[-24:25,-24:25]**2).sum(0); return np.clip(np.exp(-a/(5.2*q)**2)[...,None]*np.array([14,56,120])*.62+np.exp(-a/(1.75*q)**2)[...,None]*np.array([120,200,250]),0,255).astype(np.uint8)
GLS=[gl(.72+.1*i) for i in range(9)]
LAND={'GB':(lands(-1.8,53),DROP+.30,.36),'US':(lands(-97,33),DROP+.12,.56),'SU':(lands(92,56),DROP+.50,.62)}
def lights(I,t,x,y,z):
    GL=GLS[min(8,int(max(0,z-.24)*26))]; u=(t-DK)/max(2.6,off(18)-DK-.5); L=np.zeros((H,W,3),np.uint8)
    for a,b,q,s,f in DOT:
        if q>u: continue
        X,Y=int((a-x)*z+W/2),int((b-y)*z+H/2)
        if not(26<X<W-26 and 26<Y<H-26): continue
        k=min(1,(u-q)*6)*(.82+.18*math.sin(t*5*s+f)); L[Y-24:Y+25,X-24:X+25]=cv2.add(L[Y-24:Y+25,X-24:X+25],cv2.multiply(GL,(k*s,k*s,k*s,0)))
    return cv2.add(I,L)
def puff(I,x,y,u,k,sd):                                      # клуб пыли: общий контур тушью, внутри завитки
    if not 0<=u<1: return
    r=np.random.RandomState(sd); O=[]
    for sg in (-1,1):
        for q in range(4): O.append((x+sg*k*(24+q*36+95*ez(u*1.3)),y-k*(10+(q%2)*20+(34+14*r.rand())*u),k*(36-q*5)*r.uniform(.85,1.15)*(1-u)**.55))
    J=I.copy(); w=max(2,int(4.5*min(1.4,k)))
    for a,b,q in O: cv2.circle(J,(int(a),int(b)),int(q+w),(62,50,58),-1,cv2.LINE_AA)
    for a,b,q in O: cv2.circle(J,(int(a),int(b)),max(1,int(q)),(196,216,228),-1,cv2.LINE_AA)
    for a,b,q in O: cv2.ellipse(J,(int(a-q*.1),int(b+q*.1)),(int(q*.55),int(q*.5)),0,20,150,(150,172,186),max(1,w//2),cv2.LINE_AA)
    al=min(1,(1-u)*3); I[:]=cv2.addWeighted(J,al,I,1-al,0)
def mapscene(t):
    x,y,z=mcam(t); I=mview(t); n=ez((t-DK+.2)/1.3)
    if t>=SNZ and t<SNZ+1.:                                       # карта чихает: волна из середины
        u=t-SNZ; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); dx,dy=xx-960,yy-560; r_=np.sqrt(dx*dx+dy*dy)+1; am=26*math.exp(-u*3.5)*np.sin(r_/70-u*16)*np.exp(-((r_-u*1500)/420)**2); I=cv2.remap(I,np.float32(xx+dx/r_*am),np.float32(yy+dy/r_*am),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if n>0: I=cv2.multiply(I,(1-.52*n,1-.66*n,1-.70*n,0)); I=lights(I,t,x,y,z)
    P=lambda S,ax,ay,X,Y,a,b,r=0.:warp(I,S,ax,ay,(X-x)*z+W/2,(Y-y)*z+H/2,a,b,r)
    if t>DROP-.4:
        for w in ('SU','US','GB'):
            (X,Y),tl,sc=LAND[w]; k=sc*(z/.243)**.9*(.72 if w=='GB' else .66); 
            if t<tl: u=(t-tl+.5)/.5; dy=-1100*(1-u*u) if u>0 else -9999; st=1.12
            else: v=t-tl; dy=-70*abs(math.sin(v*7))*math.exp(-v*4); st=1-.34*math.exp(-v*9)*math.cos(v*22)
            if dy<-2000: continue
            sy=(Y-y)*z+H/2; sx=(X-x)*z+W/2; d=int(t*12+1e-6); v=talk(w,t) if t>DROP else 0; 
            if n<1: cv2.ellipse(I,(int(sx+8*k),int(sy+4)),(int(200*k),int(26*k)),0,0,360,(70,66,70),-1,cv2.LINE_AA) if t>tl-.2 else None
            hatoff=ez((t-DK-.3)/.5); f,h=HAT[w]; p={**BASE,'k':KH,'x':960,'y':540,'px':0,'py':0,'mw':80,'mc':6}
            if t<tl+.6: p.update(eo=1.3,eo2=1.3,ps=.6,mw=80,mo=70,mc=-10,ba=-.8)
            elif t<DK: p.update(eo=1.15,eo2=1.15,py=.4,ba=-.5,mc=14,px=.4*math.sin(t*2+ord(w[0])))
            else: p.update(eo=.62,eo2=.62,py=.7,ba=-.9,mc=-12,mw=52)
            if v>.14: p.update(mo=24+110*v,mw=90,teeth=1.,py=0,eo=1.25,eo2=1.25)
            def fn(J,p=p,f=f,h=h,w=w): hero(J,p,3000+d%5*31+ord(w[0]),f,ground=9000,over=h if hatoff<.5 else None); monocle(J,p,70+d%3) if w=='GB' else None
            S=C(('m',w,d,hatoff<.5),lambda:two(fn,560,90,1360,800)); warp(I,S,400,450,sx,sy+dy*min(1,k*1.6)-RR*.95*k*st,k*st**-.5,k*st,.0)
            if tl<=t<tl+.6: puff(I,sx,sy,(t-tl)/.6,k*.9,ord(w[0]))
            if hatoff>=.5:                                         # шапка в руке у бока
                HS=C(('hat',w),lambda w=w,h=h:two(lambda J:h(J,Tx(),{**BASE,'k':KH,'x':960,'y':740},9),560,90,1360,800)); warp(I,HS,400,450,sx+215*k,sy-10*k,k*.62,k*.62,.5)
    if SNZ<=t<SNZ+.9: u=(t-SNZ)/.9; [puff(I,x_,y_,u,k_,7) for x_,y_,k_ in ((960,640,2.6),(560,470,1.5),(1370,500,1.7),(330,800,1.3),(1560,850,1.4))]
    return I
def frame(i):
    global SEP
    t=i/60
    if t<PH:
        I=scene(t); d=int(t*12); 
        up=ez((t-FL+1.5)/.45)*(1-ez((t-FL-.35)/.3)); q=0
        S=C('tray',lambda:two(tray,820,440,1100,920)); warp(I,S,140,400,215+4*math.sin(t*2),1080+640*(1-up)+14*math.exp(-abs(t-FL)*14),1.15,1.15,-.10)
        h1=ez((t-.15)/.35)*(1-ez((t-off(1)-.1)/.3)); 
        if h1>0: HS=hs(d,150); o=ho(150); warp(I,HS,o[0],o[1],1560-60*math.sin(t*5.2),1010+420*(1-h1),1.,1.,-.25+.12*math.sin(t*5.2))
        I=cv2.multiply(I,VIG,scale=1/255.)
        if t>=FL-.02:
            u=t-FL; k=max(0.,min(1,1.25-u*1.9)) if u>0 else 0; I=cv2.addWeighted(I,1-k,np.full_like(I,255),k,0)
            if 0<=u<.6: r=np.random.RandomState(1); [cv2.circle(I,(int(215+math.cos(a)*(90+600*u)*b),int(560+math.sin(a)*(80+500*u)*b)),int(16*(1-u)),(255,255,255),-1,cv2.LINE_AA) for a,b in zip(r.uniform(0,6.3,26),r.uniform(.4,1.2,26))]
        return I
    if t<UN:
        inph=[(PH,0),(PH+.55,1),(on(11)-.45,1),(on(11)-.05,0),(off(12)+9,0)]; k=key(inph,t); k2=ez((t-on(16)-.4)/.7) if t>on(16) else 0
        I=cv2.multiply(scene(t,() if PH<=t<on(11)-.4 else ('SU','US','GB')),VIG,scale=1/255.)
        kk=max(k,k2)
        if kk>0:
            J=cv2.resize(cv2.GaussianBlur(cv2.resize(I,(W//6,H//6),interpolation=3),(0,0),2.2),(W,H)); I=cv2.addWeighted(J,kk*.8,I,1-kk*.8,-30*kk)
            z=key([(PH,.62),(on(8),.62),(off(9),.66),(on(10),.70),(off(10)+.3,.92),(on(11),.92),(on(16)+.3,.60),(UN,.60)],t); x=key([(PH,960),(on(10),960),(off(10)+.3,930),(on(16)+.3,960)],t); y=545+(1-ez(kk))*1150; rot=-.035*(1-ez((t-on(10))/1.2))+.012*math.sin(t*1.5); 
            if k2>0: rot=.0+.012*math.sin(t*1.5)*(1-ez((t-UN+.5)/.4)); z=.60
            draw_photo(I,x,y,z,rot,dev(t))
            if t>on(10)-.3 and k>.5:                                   # из пустого места поднимаются искры света
                r=np.random.RandomState(5); L=np.zeros_like(I)
                for i in range(46): v=(t*.22+r.rand())%1; X=int(x+(130+(r.rand()-.5)*420+16*math.sin(t*1.7+i))*z); Y=int(y+(360-620*v)*z); q=min(1,(1-v)*2,v*5)*min(1,(t-on(10)+.3)/1.2); cv2.circle(L,(X,Y),2+int(3*r.rand()),(int(120*q),int(200*q),int(255*q)),-1,cv2.LINE_AA)
                I=cv2.add(cv2.add(I,L),cv2.resize(cv2.GaussianBlur(cv2.resize(L,(W//4,H//4)),(0,0),2.4),(W,H)))
            for sg in (-1,1): HS=hs(int(t*12),120,1.,'flat'); o=ho(120); warp(I,HS,o[0],o[1],x+sg*(855*z+62),y+505*z-18+sg*855*z*rot,-sg*.85,.85,-sg*.95+rot)
            # герои заглядывают сверху
            if t<on(10)+.2 and k>.5:
                for w,X,n in (('US',620,8),('GB',1290,9)):
                    u=ez((t-on(n)+.35)/.35)*(1-ez((t-on(10)+.15)/.3)); 
                    if u>0: warp(I,spr(w,t),400,450,X,-190+250*u*(1.)-0,.95,.95,math.pi+(.12 if w=='US' else -.12)) if 0 else warp(I,spr(w,t),400,450,X,1330-300*u-20*talk(w,t),.95,.95,.10 if w=='US' else -.10)
        return I
    if t<UN+1.75:                                                 # снимок раскладывается в карту
        I=C('tbl',table_).copy(); M=mview(t); u=t-UN; w0,h0=int(1710*.6),int(1010*.6); a=ez(u/.55); b=ez((u-.5)/.5); c_=ez((u-.95)/.5); X0,X1=960-w0/2-(960-w0/2)*b,960+w0/2+(960-w0/2)*a; Y0,Y1=545-h0/2-(545-h0/2)*c_,545+h0/2+(H-545-h0/2)*c_
        if SEP is None: g=cv2.cvtColor(M,cv2.COLOR_BGR2GRAY).astype(np.float32); SEP=np.dstack([g*.70+40,g*.84+30,g*.93+22]).clip(0,255).astype(np.uint8)
        col=ez((u-1.0)/.7); N=cv2.addWeighted(M,col,SEP,1-col,0); q0,q1=max(0,int(X0)),min(W,int(X1)); r0,r1=max(0,int(Y0)),min(H,int(Y1)); I[min(H,r0+22):min(H,r1+22),min(W,q0+16):min(W,q1+16)]=(I[min(H,r0+22):min(H,r1+22),min(W,q0+16):min(W,q1+16)]*.6).astype(np.uint8); I[r0:r1,q0:q1]=N[r0:r1,q0:q1]
        for k,x0,x1 in ((a,960+w0/2,X1),(b,X0,960-w0/2)):          # тень сгиба
            if 0<k<1: x0,x1=int(max(0,x0)),int(min(W,x1)); I[r0:r1,x0:x1]=(I[r0:r1,x0:x1]*(.55+.45*k)).astype(np.uint8)
        for x_ in (960-w0/2,960+w0/2): cv2.line(I,(int(x_),r0),(int(x_),r1),(120,140,150),3,cv2.LINE_AA)
        cv2.rectangle(I,(q0,r0),(q1-1,r1-1),(226,238,244),max(1,int(26*(1-c_))))
        if u<.35: k=1-u/.35; J=I.copy(); draw_photo(J,960,545,.60,0,1.); I=cv2.addWeighted(J,k,I,1-k,0)
        return I
    I=mapscene(t); 
    return I
pen_xy=lambda t:None
if __name__=='__main__':
    if sys.argv[1]=='info': print('длина %.1f кадров %d'%(END,NF),{k:round(v,2) for k,v in dict(FL=FL,PH=PH,UN=UN,SNZ=SNZ,DROP=DROP,DK=DK).items()},{n:round(on(n),1) for n in range(1,19)}); sys.exit()
    a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; os.makedirs(o,exist_ok=True)
    for i in range(a,min(b,NF)): cv2.imwrite(f'{o}/{i:05d}.jpg',frame(i),[1,94])
