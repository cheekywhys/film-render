# c9.py — глава 9 «То, о чём не шутят» (240–251). Без героев, без шуток, без музыки. Всё движение — медленное.
from sets8 import *
from fx import *
ch=Ch(9)
def drift(q,x0,y0,z0,x1,y1,z1): q.cam=[(q.t0,x0,y0,z0),(q.t0+.001,x0,y0,z0)]; q._d=(x1,y1,z1)
def slow(q): n=24; x0,y0,z0=q.cam[0][1:]; x1,y1,z1=q._d; q.cam=[(q.t0+(q.t1-q.t0)*i/n,*(a+(b-a)*(i/n) for a,b in ((x0,x1),(y0,y1),(z0,z1)))) for i in range(n+1)]
def cross(q,d=.7):                                                       # мягкий вход и выход из темноты
    a,b=q.t0,q.t1; q.post.append(lambda I,t:cv2.multiply(I,(ez((t-a)/d)*ez((b-t)/d),)*3+(0,)) if t<a+d or t>b-d else I)
def leaf(P,x,y,k,r,cc): X,Y=P.xy(x,y); z=P.c[2]*k; c_,s_=math.cos(r),math.sin(r); Q=np.array([(-14,0),(0,-7),(14,0),(0,7)])*z; Q=np.c_[Q[:,0]*c_-Q[:,1]*s_+X,Q[:,0]*s_+Q[:,1]*c_+Y]; cv2.fillPoly(P.I,[np.int32(Q*8)],cc[::-1],cv2.LINE_AA,3)
def leaves(n,y0,y1,v=1.,cols=((196,130,70),(170,100,64),(200,160,90))):
    r=np.random.RandomState(4); D=r.rand(n,4)
    def f(P,t):
        for i,(a,b,c,d) in enumerate(D): u=((t*.055*v*(.7+.6*c)+b)%1); leaf(P,(a*2300-200+u*260+60*math.sin(t*.9+d*6)),y0+(y1-y0)*u,.7+.7*c,math.sin(t*1.3+d*6)*1.4,cols[i%3])
    return f
# --- 1. Пустая улица
s=ch.stage(street9); t0=s.t0; s.wait(1.6); s.say(240,gap=.2); s.wait(1.6); drift(s,960,560,1.0,1010,600,1.32)
def doors(P,t):                                                         # бумаги несёт ветром по мостовой
    r=np.random.RandomState(3)
    for i in range(9):
        a,b,c=r.rand(3); x=((a*2400+t*(70+60*b))%2400)-240; y=820+200*c-abs(math.sin(t*1.6+i))*34; X,Y=P.xy(x,y); z=P.c[2]; an=t*(1.+b)+i; Q=np.array([(-26,-17),(26,-17),(26,17),(-26,17)])*z*(.6+.5*c); Q[:,1]*=abs(math.sin(an*.9))*.8+.2; Q=np.c_[Q[:,0]*math.cos(an*.3)-Q[:,1]*math.sin(an*.3)+X,Q[:,0]*math.sin(an*.3)+Q[:,1]*math.cos(an*.3)+Y]; cv2.fillPoly(P.I,[np.int32(Q*8)],(206,216,222),cv2.LINE_AA,3); cv2.polylines(P.I,[np.int32(Q*8)],True,(70,62,66),2,cv2.LINE_AA,3)
s.do(doors,0); tint(s,(.92,.88,.86)); s.end(.3); slow(s); cross(s,1.0)
# --- 2. Накрытый стол
s=ch.stage(table9); t0=s.t0; s.wait(.7); s.say(241,gap=.2); s.wait(.6); drift(s,980,560,1.02,900,640,1.42); T=s.t
def steam(P,t):                                                         # пар над тарелками редеет: ужин остывает
    k=1-ez((t-t0-1.)/(T-t0-2.))
    if k<.02: return
    J=P.I.copy()
    for x in (640,960,1280):
        for j in range(3): Z=np.array([(x-26+j*26+12*math.sin(v*5+t*1.6+j),676-150*v) for v in np.linspace(0,1,14)]); Q=np.int32([P.xy(*q) for q in Z]); cv2.polylines(J,[Q],False,(214,214,220),int(7*P.c[2]),cv2.LINE_AA)
    P.I[:]=cv2.addWeighted(J,.42*k,P.I,1-.42*k,0)
def curt(P,t):                                                          # занавеска шевелится
    x0=1330
    for sg,x in ((1,1322),(-1,1598)): Z=[(x,104)]+[(x+sg*(70+16*math.sin(t*1.1+v*4)+10*v),104+v*430) for v in np.linspace(0,1,9)]+[(x-sg*6,534)]; Q=np.int32([P.xy(*q) for q in Z]); cv2.fillPoly(P.I,[Q],(150,164,176),cv2.LINE_AA); cv2.polylines(P.I,[Q],True,(44,34,42),int(6*P.c[2]),cv2.LINE_AA)
s.do(steam,0); s.do(curt,0); s.end(.2); slow(s); cross(s)
# --- 3. Отметки роста
s=ch.stage(marks); t0=s.t0; s.wait(.5); s.say(242,gap=.2); s.wait(1.3); s.cam=[(t0,780,800,1.9),(s.on(242)+1.6,780,760,1.9),(s.off(242)-1.2,780,600,1.9),(s.t,780,330,1.9)]; s.cam=[(a,b,c,d) for a,b,c,d in s.cam]
s.do(lambda P,t:[cv2.circle(P.I,tuple(int(q) for q in P.xy(600+((i*137+t*14*(1+i%3))%760),((i*211-t*11*(1+i%2))%1080))),2+i%2,(196,214,226),-1,cv2.LINE_AA) for i in range(36)],1); s.do(lambda P,t:(lambda J,a:(cv2.fillPoly(J,[np.int32([P.xy(1300+a,-50),P.xy(1900+a,-50),P.xy(1400+a,1130),P.xy(700+a,1130)])],(210,236,250)),P.I.__setitem__(slice(None),cv2.addWeighted(J,.16,P.I,.84,0))))(P.I.copy(),(t-t0)*22),0); s.end(.2); cross(s)
# --- 4. Бабий Яр
s=ch.stage(ravine); t0=s.t0; s.wait(1.5); s.say(243,gap=.2); s.wait(3.); drift(s,960,470,1.35,960,580,1.0); s.do(leaves(46,120,1080),1); fog(s,t0,s.t,.35,.62,(196,198,200)); s.end(.2); slow(s); cross(s,1.1)
# --- 5. Рельсы и чемоданы
s=ch.stage(tracks); t0=s.t0; s.wait(.8); s.say(244,gap=.2); s.wait(1.4)
def cases(P,t):
    z0=(t-t0)*.16; r=np.random.RandomState(9); L=[]
    for i in range(130):
        sd=-1 if i%2 else 1; a,b,c=r.rand(3); Z=((i*.27+a*.12)-z0)
        if Z<.62: continue
        L.append((Z,sd,b,c,i))
    for Z,sd,b,c,i in sorted(L,reverse=True)[:]:
        u=1/Z; 
        if Z>34: continue
        y=524+330*u; x=960+sd*(330+150*b)*u; k=.86*u; f=case9(i); pr(P,f,x,y,k,(c-.5)*.16,0,name='case9_%d'%(i%4))
s.do(cases,0); fog(s,t0-1,s.t,.30,.5,(186,184,186)); s.cam=[(t0,960,600,1.0),(s.t+1,960,570,1.12)]; s.end(.2); slow_=None; cross(s,1.)
# --- 6. Свечи
GX=np.random.RandomState(21); N9=5200; Zc=np.sort(GX.rand(N9)**.62*58+3.4); Xc=(GX.rand(N9)*2-1)*(Zc*1.12+1.2); Zc[0],Xc[0]=2.6,0.; Dc=np.hypot(Xc,Zc-2.6)
RANK=np.argsort(np.argsort(Dc+GX.rand(N9)*3*(Dc>0)))
def glow(P,X,Y,r,k,cc=(70,150,255)):                                     # мягкое пятно света
    G_=C(('glw',),lambda:np.clip(1-np.hypot(*np.meshgrid(np.linspace(-1,1,128),np.linspace(-1,1,128))),0,1).astype(np.float32)**2); r=int(r)
    if r<2: return
    x0,y0=int(X-r),int(Y-r); a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x0+2*r),min(H,y0+2*r)
    if a1<=a0 or b1<=b0: return
    g=cv2.resize(G_,(2*r,2*r))[b0-y0:b1-y0,a0-x0:a1-x0]; R_=P.I[b0:b1,a0:a1]; R_[:]=cv2.add(R_,cv2.merge([(g*c*k).astype(np.uint8) for c in cc]))
def fl9(I,X,Y,h,t,sd):                                                  # язычок свечи
    h2=h*(1+.10*math.sin(t*7+sd)+.05*math.sin(t*13+sd*2)); dx=h*.10*math.sin(t*2.3+sd)
    for q,cc in ((1.,(40,120,250)),(.72,(90,200,255)),(.42,(210,246,255))): w=h2*.30*q; Q=[(X-w,Y),(X-w*.8,Y-h2*.35*q),(X+dx*q,Y-h2*q),(X+w*.8,Y-h2*.35*q),(X+w,Y),(X,Y+w*.7)]; cv2.fillPoly(I,[np.int32(smooth(np.array(Q+Q[:1]),6)*8)],cc,cv2.LINE_AA,3)
def field9(P,t,n,h,hz,lit0=1.):                                         # n — сколько горит, h — высота камеры, hz — горизонт на экране
    I=P.I; F_=1500.; on=RANK<n; fr=n-np.floor(n); idx=np.where(on)[0][::-1]
    X=960+F_*Xc/Zc; Y=hz+F_*h/Zc; S_=F_*.36/Zc; L=np.zeros((H//4,W//4,3),np.uint8); Bb=[]
    DK9=1/(1+(n/140.)**.62)
    for i in idx:
        x,y,q=X[i],Y[i],S_[i]
        if x<-200 or x>W+200 or y>H+300: continue
        if q>34: Bb.append(i); continue
        f_=.86+.14*math.sin(t*5+i); fy=y-q*.9; cv2.circle(L,(int(x/4),int(fy/4)),max(1,int(q/6)),tuple(int(v*f_*max(DK9,.16)*(1 if q>5 else .7)) for v in (26,84,185)),-1)
        if q>7: cv2.rectangle(I,(int(x-q*.13),int(fy)),(int(x+q*.13),int(y)),(120,150,170),-1); cv2.ellipse(I,(int(x),int(fy-q*.16)),(max(1,int(q*.10)),max(2,int(q*.24))),0,0,360,(130,214,255),-1,cv2.LINE_AA)
        else: cv2.circle(I,(int(x),int(fy)),1 if q<4 else 2,(150,216,255),-1,cv2.LINE_AA)
    g=cv2.resize(cv2.GaussianBlur(L,(0,0),5),(W,H)); g2=cv2.resize(cv2.GaussianBlur(L,(0,0),1.6),(W,H)); I[:]=cv2.add(cv2.add(I,g),g2)
    for i in Bb: k=S_[i]/330.; kk=lit0 if i==0 else 1.; big9(P,X[i],Y[i],k,t,i,kk,max(.10,DK9*1.1) if i else max(.3,min(1,DK9*1.3)))
def big9(P,x,y,k,t,sd,lit=1.,g=1.):
    fy=y-372*k; glow(P,x,fy-20*k,820*k,(.42+.03*math.sin(t*6+sd))*lit*g); J,ax,ay=prop(candle); warp(P.I,J,ax,ay,x,y,k,k,0)
    if lit>.05: fl9(P.I,x,fy+8*k,104*k*lit,t,sd)
    glow(P,x,fy-40*k,190*k,.55*lit*max(g,.35),(60,120,200))
s=ch.stage(dark9); t0=s.t0; s.wait(1.2); s.say(245,gap=.2); s.say(246,gap=1.0); s.wait(1.6); a,b,T=s.on(245),s.on(246),s.t
def cand(P,t):
    n=1+(ez((t-a+.4)/1.2))*3+max(0,t-a-1.)**2.2*7+max(0,t-b)**2.6*26; u=ez((t-a-.6)/(T-a-.6)*.92+.04) if t>a+.6 else 0; u=(max(0,t-a)/(T-a))**1.5; field9(P,t,min(N9,n),.42+3.1*u,560-330*u-(0)+0)
s.do(cand,0); s.cam=[(t0,960,540,1.0)]; s.end(.2); cross(s,1.1)
# --- 7. Чердак: окно, которое гаснет, когда идут сапоги
s=ch.stage(street9); t0=s.t0; s.wait(.7); s.say(247,gap=.2); s.wait(1.); a=s.on(247); T=s.t; s.post.append(lambda I,t:I)
def night9(P,t):
    P.I[:]=cv2.multiply(P.I,(.42,.27,.22,0)); k=1-ez((t-a-1.6)/.4)+ez((t-a-4.4)/.8); k=min(1,max(.0,k)); X,Y=P.xy(810,304); z=P.c[2]; q=30*z; 
    cv2.rectangle(P.I,(int(X-q),int(Y-q*.8)),(int(X+q),int(Y+q*.9)),(30,24,30),-1); cv2.rectangle(P.I,(int(X-q*.8),int(Y-q*.62)),(int(X+q*.8),int(Y+q*.72)),(int(40+50*k),int(40+160*k),int(46+204*k)),-1); cv2.line(P.I,(int(X),int(Y-q*.7)),(int(X),int(Y+q*.8)),(30,24,30),max(2,int(4*z))); glow(P,X,Y,230*z,.5*k)
    if k>.2:                                                            # трое маленьких за стеклом
        for i,dx in enumerate((-13,1,14)): cv2.circle(P.I,(int(X+dx*z),int(Y+(10+2*(i%2)+math.sin(t*2+i))*z)),int(8*z),(36,50,70),-1,cv2.LINE_AA)
    v=(t-a-1.2)/3.6                                                     # луч фонаря проходит по улице
    if 0<v<1: J=P.I.copy(); x=300+1400*v; cv2.ellipse(J,tuple(int(q) for q in P.xy(x+20,790)),(int(130*z),int(74*z)),0,0,360,(200,236,250),-1,cv2.LINE_AA); P.I[:]=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(cv2.resize(J,(W//4,H//4)),(0,0),2),(W,H)),.30,P.I,.70,0) if 0 else cv2.addWeighted(J,.26,P.I,.74,0); glow(P,*P.xy(x+20,790),260*z,.30,(120,190,230))
s.do(night9,0); s.cam=[(t0,900,520,1.15),(a+1.2,840,470,1.35),(T,810,380,2.0)]; s.end(.2); cross(s)
# --- 8. Дания
s=ch.stage(nightsea); t0=s.t0; s.wait(.8); s.say(248,gap=.2); a=s.on(248); s.say(249,gap=1.0); s.wait(1.4); T=s.t
def shore(P,t):                                                         # огни берега растут
    u=(t-t0)/(T-t0); r=np.random.RandomState(5); X0=1500-240*u
    for i in range(34): x=X0+(i-17)*(38+34*u)+r.uniform(-9,9); y=552-(i%5)*(5+7*u); X,Y=P.xy(x,y); f_=.8+.2*math.sin(t*3+i); glow(P,X,Y,(10+22*u)*P.c[2],.6*f_); cv2.circle(P.I,(int(X),int(Y)),max(1,int((2+2.4*u)*P.c[2])),(150,226,255),-1,cv2.LINE_AA); cv2.line(P.I,(int(X),int(P.xy(0,572)[1])),(int(X+4*math.sin(t*2+i)),int(P.xy(0,572+24+36*u)[1])),(60,110,150),1,cv2.LINE_AA)
def boats9(P,t):
    for i,(x,y,k,v) in enumerate(((1360,640,.26,16),(980,670,.34,20),(1700,625,.20,13))): b=5*math.sin(t*1.3+i*2); pr(P,netboat,x+(t-t0)*v-120,y+b,k,.05*math.sin(t*1.3+i)); X,Y=P.xy(x+(t-t0)*v-120+90*k*2.2,y+b-190*k); glow(P,X,Y,90*k*P.c[2]*2,.5)
    sea(P,t,690,(28,40,70),9,300,.7,1.); x=520+(t-t0)*22; b=16*math.sin(t*1.25); r_=.05*math.sin(t*1.25+1); 
    for i,dx in enumerate((-180,-110,-40,24)):                          # под сетями — глаза
        X,Y=x+dx,808+b-120+(i%2)*10
    pr(P,netboat,x,860+b,1.12,r_)
    for i,(dx,dy) in enumerate(((-178,-214),(-100,-232),(-24,-226),(46,-206))):
        bl=(int(t*12)+i*17)%49 in (0,1); up=ez((t-a-1.5-i*.5)/.8); X,Y=P.xy(x+dx+dy*-r_,860+b+dy+dx*r_); z=P.c[2]
        if up>.1 and not bl: [ (cv2.ellipse(P.I,(int(X+sg*13*z),int(Y)),(int(9*z),max(1,int(12*z*up))),0,0,360,(240,246,250),-1,cv2.LINE_AA),cv2.circle(P.I,(int(X+sg*13*z+3*z),int(Y)),int(5*z),(36,28,34),-1,cv2.LINE_AA)) for sg in (-1,1)]
    # рыбак у руля
    p=dict(eo=.9,eo2=.9,ba=-.2,mc=4.,mw=56.,px=.7,py=-.1); P(ball('DK',p,int(t*4)%3,S.flat((60,70,100))),OX,OY_,x+330+r_*200,860+b-236,.30,.30,r_)
    X,Y=P.xy(x+262,860+b-190); glow(P,X,Y,190*P.c[2],.45); sea(P,t,846,(20,30,56),15,420,.9,2.)
s.do(shore,0); s.do(boats9,0); s.cam=[(t0,620,720,1.45),(a+4,640,720,1.4),(a+9,900,640,1.05),(T,1020,620,1.12)]; s.end(.2); cross(s,1.)
# --- 9. Списки → свечи; тишина
s=ch.stage(dark9); t0=s.t0; s.wait(.9); s.say(250,gap=.2); s.wait(1.5); e=s.t; a=s.on(250); s.wait(8.6); s.say(251,gap=.2); s.wait(1.4); T=s.t
def paper9(P,t):                                                        # машинопись: строка за строкой, лист за листом
    def fn(I):
        c=Tx(); r=np.random.RandomState(2); rect(I,c,560,-40,800,1160,(226,216,190),9,3)
        for j in range(24): x=620; y=60+j*44; [ink(c,[(x0,y),(x0+w_,y)],10,j,.1,.25,1,a=.8) for x0,w_ in ((620,40),(690,r.uniform(130,230)),(960,r.uniform(90,170)),(1190,70))]; 
        c.flush(I)
    for q in range(2):
        y=((q*1160-(t-t0)*190)%2320)-1160+0; warp(P.I,C('pg9',lambda:two(fn,540,0,1380,1080)),0,0,*P.xy(540,y+80),P.c[2],P.c[2]*1.07,0)
def last(P,t):
    if t<e: paper9(P,t); return
    P.I[:]=bgimg(dark9); L=[(-560,1010,.92,3),(560,1010,.92,4),(-250,1040,1.02,1),(250,1040,1.02,2)]; g=e+3.4; r2=e+6.2; out=1-ez((t-g)/.35)+ez((t-r2-.35)/.6)
    lean=ez((t-r2+1.1)/1.)*(1-ez((t-r2-.9)/1.))                          # соседняя свеча наклоняется и зажигает
    for dx,y,k,i in L:
        if i==2 and lean>.001: J,ax,ay=prop(candle); rr=-.52*lean; bx,by=960+250-10*lean,1040-150*lean; tx,ty=bx+math.sin(rr)*372*k,by-math.cos(rr)*372*k; glow(P,tx,ty,820*k,.42); warp(P.I,J,ax,ay,bx,by,k,k,rr); fl9(P.I,tx,ty+8,104*k,t,i); glow(P,tx,ty-30,190,.5,(60,120,200)); continue
        big9(P,960+dx,y,k,t,i)
    big9(P,960,1000,1.0,t,0,max(0,min(1,out)))
    if out<.6 and t<r2+.5: [cv2.circle(P.I,(int(960+18*math.sin(v*6+t)+0),int(626-240*v)),int(5+16*v),(74,72,78),2,cv2.LINE_AA) for v in [((t-g)*.45+j*.25)%1 for j in range(4)] if (t-g)*.45>0]
s.do(last,0); s.cam=[(t0,960,500,1.35),(e-.01,960,560,1.12),(e,960,540,1.0),(T,960,540,1.0)]
s.post.append(lambda I,t:cv2.multiply(I,(ez(abs(t-e)/.8),)*3+(0,)) if abs(t-e)<.8 else I); s.end(.3); cross(s,1.1)
ch.done()
if __name__=='__main__': main(ch)
