# fx.py — общие эффекты фильма: взрывы, огонь, дым, снег, снежки, танки и самолёты строем, гудок карты
from film import *
import sets as S
def flame(I,X,Y,k,t,sd=0):
    for j in range(3): h=(34+12*math.sin(t*13+sd*2+j))*k; x=X+(j-1)*11*k; [cv2.ellipse(I,(int(x),int(Y-h*a)),(max(1,int(b*k)),max(1,int(h*c))),0,0,360,cc,-1,cv2.LINE_AA) for a,b,c,cc in ((.5,9,.62,(40,34,60)),(.5,6.4,.52,(48,112+30*(j%2),246)),(.3,3,.26,(120,220,255)))]
def smoke(I,X,Y,k,t,sd=0,n=4,cc=(74,70,80)):
    for j in range(n):
        v=(t*.45+j/n+sd*.13)%1; a=min(1,(1-v)*2.4); r=(10+22*v)*k*a
        if r>1: cv2.circle(I,(int(X+math.sin(j*2+t)*8*k+v*30*k),int(Y-v*130*k)),int(r+2.5*k),(48,42,50),-1,cv2.LINE_AA)
        if r>1: cv2.circle(I,(int(X+math.sin(j*2+t)*8*k+v*30*k),int(Y-v*130*k)),int(r),tuple(int(c+40*v) for c in cc),-1,cv2.LINE_AA)
def burn(lst,t0,step=.3,k=1.):                                           # огни на карте
    def f(P,t):
        for i,(lo,la) in enumerate(lst):
            u=t-t0-i*step
            if u>0: X,Y=P.xy(*ll(lo,la)); q=min(1,u*2)*k*(P.c[2]/.8)**.7; flame(P.I,X,Y,q,t,i); smoke(P.I,X,Y-34*q,q*.8,t,i)
    return f
def booms(lst,k=1.,mp=0):                                                # [(t,x,y)] вспышки взрывов
    def f(P,t):
        for i,(a,x,y) in enumerate(lst):
            u=(t-a)/.42
            if 0<=u<1: B=spr('boom',S.boom,700,300,1220,780); q=k*(.35+.85*ez(u*2.2))*(1-max(0,u-.6)/.4)**.6; X,Y=(P.xy(*ll(x,y)) if mp else P.xy(x,y)); z=(P.c[2] if not mp else (P.c[2]/.8)**.7); warp(P.I,B,260,240,X,Y,q*z,q*z,i*.8)
            if .5<=u<4: X,Y=(P.xy(*ll(x,y)) if mp else P.xy(x,y)); smoke(P.I,X,Y,k*(1.6 if not mp else .7)*(1-(u-.5)/3.5),t,i,3)
    return f
def snow(n=120,v=1.,z0=0):
    r=np.random.RandomState(6); D=r.rand(n,4)
    def f(P,t):
        for a,b,c,d in D: x=((a+math.sin(t*.8+d*6)*.012-t*.03*v*(.5+c))%1)*W; y=((b+t*.11*v*(.5+c))%1)*H; cv2.circle(P.I,(int(x),int(y)),int(2+4*c),(255,252,250),-1,cv2.LINE_AA)
    return f
def tank(P,x,y,k,t,cc='de',mv=1,flip=0):
    fn={'de':S.tankside(),'su':S.tankside((96,122,84),(96,122,84)),'us':S.tankside((126,130,88),(126,130,88))}[cc]
    if cc!='de':
        g=fn; mk=(206,40,44) if cc=='su' else (250,246,238); fn=lambda I:(g(I),wash(I,mask(el(960,456,44,40)),(96,122,84) if cc=='su' else (126,130,88),1,0,.05),wash(I,mask(star(960,456,34,14,5,-math.pi/2)),mk,1,.05))
    B=C(('tank',cc,flip),lambda:(lambda A:np.ascontiguousarray(A[:,::-1]) if flip else A)(two(fn,660,380,1360,720))); P.sh(x,y,250*k,20*k); P(B,350,325,x,y-3*abs(math.sin(t*15+x*.01))*mv*k,k,k,.012*math.sin(t*11+x*.02)*mv)
MK={'de':((120,130,120),S.mk_cross),'pl':((170,150,110),S.mk_pl),'su':((110,136,96),S.mk_star),'gb':((140,130,96),S.mk_rnd),'us':((130,140,110),S.mk_us),'jp':((190,186,150),S.mk_jp)}
def spin(P,x,y,k,r,flip,sd=0):                                          # крутящийся винт: полупрозрачный круг и мелькающая лопасть
    c_,s_=math.cos(r),math.sin(r); dx,dy=(-286 if flip else 286)*k,10*k; X,Y=P.xy(x+dx*c_-dy*s_,y+dx*s_+dy*c_); z=P.c[2]*k; L=96*z
    if L<3: return
    x0,x1,y0,y1=[int(v) for v in (X-L-3,X+L+3,Y-L-3,Y+L+3)]; 
    if x1<0 or y1<0 or x0>W or y0>H: return
    J=P.I.copy() if L>30 else P.I; cv2.ellipse(J,(int(X),int(Y)),(max(1,int(15*z)),int(L)),math.degrees(r),0,360,(236,232,226),-1,cv2.LINE_AA); (P.I.__setitem__(slice(None),cv2.addWeighted(J,.42,P.I,.58,0)) if L>30 else None); tt=int(sd*97+cv2.getTickCount()*0)
    for q in (0,1): l=L*math.cos(P.t*47+q*1.57+sd); a=(X+math.sin(r)*l,Y-math.cos(r)*l); b=(X-math.sin(r)*l,Y+math.cos(r)*l); cv2.line(P.I,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(60,48,56),max(1,int(9*z)),cv2.LINE_AA)
def fly(P,x,y,k,r=0.,who='de',flip=0): B=C(('pl',who,flip),lambda:(lambda A:np.ascontiguousarray(A[:,::-1]) if flip else A)(two(S.plane(*MK[who],1,0),650,390,1250,680))); P(B,(300-15*1) if flip else 295,140,x,y,k,k,r); spin(P,x,y,k,r,flip,x*.01)
def pilot(P,w,x,y,k,t,q,who='gb',flip=0,r=0.,p=None,sy=1.):                      # герой в кабине
    pp,b=face(q,w,t) if w in q.A else (dict(eo=1.,eo2=1.,ba=.9,mc=-8.,mw=80.,px=0.,py=0.),int(t*12)%3); pp.update(p or {}); c_,s_=math.cos(r),math.sin(r); dx,dy=(-50 if flip else 50)*k,-92*k*sy; P(ball(w,pp,b),OX,OY_,x+dx*c_-dy*s_,y+dx*s_+dy*c_-8*q.c.talk(w,t),.33*k,.33*k*sy,r); B=C(('plc',who,flip),lambda:(lambda A:np.ascontiguousarray(A[:,::-1]) if flip else A)(two(S.plane(*MK[who],0,0),650,390,1250,680))); P(B,285 if flip else 295,140,x,y,k,k*sy,r); spin(P,x,y,k,r,flip)
def tracer(P,x0,y0,x1,y1,t,n=5):
    for i in range(n):
        v=(t*2.6+i/n)%1; a=P.xy(x0+(x1-x0)*v,y0+(y1-y0)*v); b=P.xy(x0+(x1-x0)*min(1,v+.05),y0+(y1-y0)*min(1,v+.05)); cv2.line(P.I,tuple(int(q) for q in a),tuple(int(q) for q in b),(90,220,255),max(2,int(6*P.c[2])),cv2.LINE_AA)
def buzz(t0,q):                                                          # карта гудит «неправильно»: красный крест и дрожь
    q.shake.append((t0,46)); q.shake.append((t0+.35,40))
    def f(P,t):
        u=(t-t0)/.9
        if 0<=u<1:
            k=1+.5*max(0,1-u*6); a=min(1,(1-u)*4); J=P.I.copy(); warp(J,spr('no',lambda I:(lambda c:([ink(c,Z,46,3+i,.05,.05,2,col=LK) for i,Z in enumerate(([(840,420),(1080,660)],[(1080,420),(840,660)]))],[ink(c,Z,30,3+i,.05,.05,2,col=(.84,.14,.18)) for i,Z in enumerate(([(840,420),(1080,660)],[(1080,420),(840,660)]))],c.flush(I)))(Tx()),780,360,1140,720),180,180,960,430,k,k,.05*math.sin(t*50)); P.I[:]=cv2.addWeighted(J,a,P.I,1-a,0)
    q.do(f,2)
def ding(t0,q):                                                          # «верно»
    def f(P,t):
        u=(t-t0)/1.1
        if 0<=u<1: k=1+.5*max(0,1-u*6); a=min(1,(1-u)*4); J=P.I.copy(); warp(J,spr('yes',lambda I:(lambda c:(ink(c,[(830,560),(920,650),(1100,420)],46,3,.05,.05,1,col=LK),ink(c,[(830,560),(920,650),(1100,420)],30,3,.05,.05,1,col=(.22,.66,.34)),c.flush(I)))(Tx()),780,360,1160,720),180,180,960,430,k,k,0); P.I[:]=cv2.addWeighted(J,a,P.I,1-a,0)
    q.do(f,2)
def fade(q,a,b,out=1):                                                   # затемнение
    q.post.append(lambda I,t:cv2.multiply(I,(max(0,1-(t-a)/(b-a)) if out else min(1,max(0,(t-a)/(b-a))),)*3+(0,)) if (t>a if out else t<b) else I)
def tint(q,m,k=1.): q.post.append(lambda I,t:cv2.multiply(I,tuple(m)+(0,)))
_PR={}
def prop(fn,name=None):                                                  # спрайт целиком; якорь — низ по центру
    n=name or fn.__name__
    if n not in _PR:
        A=two(fn,0,0,W,H); ys,xs=np.where(A[...,3]>8); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; _PR[n]=(np.ascontiguousarray(A[y0:y1,x0:x1]),(x1-x0)/2,y1-y0)
    return _PR[n]
def pr(P,fn,x,y,k=1.,r=0.,flip=0,ky=None,name=None,mid=0):
    S_,ax,ay=prop(fn,name)
    if flip: S_=C(('flip',name or fn.__name__),lambda:np.ascontiguousarray(S_[:,::-1]))
    P(S_,ax,ay/2 if mid else ay,x,y,k,ky if ky is not None else k,r)
def fog(q,a,b,c0=.0,c1=.75,cc=(214,216,214)):                            # туман поверх кадра: доля от c0 к c1 и обратно
    N_=cv2.GaussianBlur(cv2.resize(np.random.RandomState(11).rand(9,30).astype(np.float32),(W*2,H),interpolation=cv2.INTER_CUBIC),(0,0),30)
    def f(I,t):
        k=c0+(c1-c0)*ez((t-a)/(b-a))
        if k<=.01: return I
        x=int(t*40)%W; m=np.clip(k*(.55+.75*N_[:,x:x+W]),0,1)[...,None]; return (I*(1-m)+np.array(cc,np.float32)*m).astype(np.uint8)
    q.post.append(f)
def crowd(P,t,L,flags,k=.22,hat=None,emo_=None,wob=1.):                   # толпа шариков одной командой: L=[(x,y)], flags=[коды стран]
    for i,(x,y) in enumerate(L):
        w=flags[i%len(flags)]; p=dict(eo=1.,eo2=1.,mw=70.,mc=0.,ba=-.3,px=0.,py=0.); p.update(emo_ or {}); B=ball(w,p,(int(t*6)+i)%3,1 if hat is None else hat); kk=k[i] if isinstance(k,list) else k
        P.sh(x,y+2,RR*.86*kk,16*kk); P(B,OX,OY_,x,y-RR*.95*kk-abs(math.sin(t*4*wob+i*1.7))*9*kk*wob,kk,kk,.03*math.sin(t*2+i))
def sea(P,t,y,cc,am=14,wl=260,v=1.,ph=0.,edge=(44,34,42),h=500,foam=1):   # живая волна поверх кадра (от y вниз)
    cx,cy,z=P.c; X=np.linspace(-20,W+20,70); x=(X-W/2)/z+cx; Yw=y+am*np.sin(x/wl*6.28+t*2.1*v+ph)+am*.4*np.sin(x/wl*13.1-t*1.7*v+ph); Y=(Yw-cy)*z+H/2; Q=np.int32(np.r_[np.c_[X,Y],[(W+20,min(H+20,Y.max()+h*z)),(-20,min(H+20,Y.max()+h*z))]]); cv2.fillPoly(P.I,[Q],cc[::-1],cv2.LINE_AA); cv2.polylines(P.I,[np.int32(np.c_[X,Y])],False,edge,int(max(3,7*z)),cv2.LINE_AA)
    if foam: cv2.polylines(P.I,[np.int32(np.c_[X,Y+13*z])],False,tuple(int(min(255,c+60)) for c in cc[::-1]),int(max(2,4*z)),cv2.LINE_AA)

def cloudp(i):
    def f(I): r=np.random.RandomState(i+3); [wash(I,mask(el(960+a*1.7,540+b*1.7,q*2.5,q*1.15)),(252,250,246),.96,.12,.05) for a,b,q in ((-150,8,40),(-90,-6+r.randint(-8,8),56),(-20,-26,70),(60,-14,60),(130,6,44))]
    f.__name__='cloudp%d'%i; return f
def rush(P,t,v=1.,lay=(0,1,2)):                                          # облака несутся мимо: три плана с разной скоростью
    r=np.random.RandomState(12)
    for L_,(n,k,sp,y0,y1) in enumerate(((7,.42,260,80,900),(5,.85,620,160,1000),(2,1.5,1650,930,1110))):
        for i in range(n):
            a,b=r.rand(),r.rand()
            if L_ not in lay: continue
            sX=2900; x=((a+i/n)*sX-t*sp*v)%sX-480; pr(P,cloudp(i%4),x,y0+(y1-y0)*b,k,0,0,k*.9,name='cloudp%d'%(i%4),mid=1)
def streaks(P,t,n=26,v=1.):                                              # свист воздуха
    r=np.random.RandomState(5)
    for i in range(n): a,b,c=r.rand(3); x=((a*2600-t*(2300+1500*c)*v)%2600)-300; y=b*H; cv2.line(P.I,(int(x),int(y)),(int(x+90+150*c),int(y)),(255,252,248),2 if c<.6 else 3,cv2.LINE_AA)

def grip(P,q,w,t,dx,dy,k=1.35,fl=1,m=1):                                 # ладошка у шара w; dx,dy в долях радиуса от центра; вернёт точку
    a=q.A[w]; x,j,r,st=pose(q,w,t); kk=key(a['k'],t) if isinstance(a['k'],list) else a['k']; g=a['y'] if a['y'] is not None else q.gy; g=key(g,t) if isinstance(g,list) else g; j+=a['hop'](t) if 'hop' in a else 0
    X,Y=x+dx*RR*kk,g-RR*.95*kk-j*kk+dy*RR*kk; P(mitt_spr(int(t*12)%3),80,80,X,Y,k*fl,k) if m else None; return X,Y
def hop(L,h=60,d=.34):                                                   # прыжки в моменты L
    return lambda t:sum(h*math.sin((t-a)/d*math.pi) for a in L if a<t<a+d)
def rng(a,b,s): return [a+i*s for i in range(int((b-a)/s))]
def bits(P,t,a,x,y,cc,n=7,sd=0,v=1.):                                    # крошки, пыль: разлёт от удара
    u=t-a
    if 0<u<.6: r=np.random.RandomState(sd+int(a*50)); [cv2.circle(P.I,tuple(int(q) for q in P.xy(x+r.uniform(-1,1)*260*v*u,y-r.uniform(.4,1)*300*v*u+620*v*u*u)),max(1,int(r.uniform(5,12)*(1-u)*P.c[2])),cc,-1,cv2.LINE_AA) for _ in range(n)]
