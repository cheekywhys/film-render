# c11.py — глава 11 «Конец, который был дважды» (288–328)
from sets11 import *
from fx import *
from c8 import SKN,para
from c10 import B2,BK,ALN,hatspr,dots,leaf10,G10,helmus
from c6 import OCD,FRZ,FRS
ch=Ch(11); mh=lambda t:mitt_spr(int(t*12)%3)
# --- 1. Рождество в том самом лесу
s=ch.stage(forest,ground=930); t0=s.t0; s.wait(.5); s.say(288,gap=.2); b0=s.t+.5; s.wait(1.5); s.say(289,gap=.1); s.say(290,gap=.7); T=s.t+.5; o=[s.on(n) for n in (288,289,290)]
s.put('US',[(t0,620),(o[0]+1.,760),(b0+.6,740),(b0+.9,640),(T,660)],.70,z=2); s.put('DE',[(t0,1300)],.0001,in_=1e9); s.put('FR',[(t0,-200),(o[2]-.4,-200),(o[2],330)],.62,z=1)
def treet(P,t):
    u=ez((t-b0)/1.1); sh=6*math.sin(t*30)*(b0-.3<t<b0+1.3); y=890-250*u; x=1290
    if u>0:                                                             # из-под сугроба поднимается танк, ёлка у него на башне
        p,bb=face(s,'DE',t); P(ball('DE',p,bb),OX,OY_,x-120+sh,1180-625*u-10*ch.talk('DE',t),.44,.44,.05*math.sin(t*9)); B=C(('tank','de',True),lambda:np.ascontiguousarray(two(S.tankside(),660,380,1360,720)[:,::-1])); P(B,350,325,x+sh,1290-330*u,1.35,1.35,.012*math.sin(t*11)); wash_=None
    pr(P,fir11,x+190*u+sh,y+(-14*u),1.02*(1-.35*u),.05*math.sin(t*14)*u)
    n=int(max(0,min(6,(t-t0-.2)/.62+1)))
    for i in range(n): dx,dy=((-70,-90),(80,-110),(-20,-190),(60,-220),(-110,-20),(10,-40))[i]; k=1.02*(1-.35*u); pr(P,can11,x+190*u+sh+dx*k,y-14*u+dy*k+40,.62*k,.14*math.sin(t*4+i),mid=1)
    if t<b0-.2: v=((t-t0-.2)/.62)%1; q=math.sin(v*3.14); P(mh(t),80,80,xof(s,'US',t)+RR*.6+260*q,790-60*q,1.3,1.3); pr(P,can11,xof(s,'US',t)+RR*.6+275*q,770-60*q,.62,mid=1) if v<.5 else None
    P.I[:]=P.I; P(prop(snowb)[0],prop(snowb)[1],prop(snowb)[2],x,1010+60*u,1.,1.)
def snowb(I): c=Tx(); shape(I,c,smooth([(560,700),(700,630),(960,600),(1220,630),(1360,700),(1360,800),(560,800),(560,700)],8).tolist(),(242,245,250),0,3)
def camp11(P,t): pr(P,fire11,110,990,.8); flame(P.I,*P.xy(110,955),3.4*P.c[2],t,1); smoke(P.I,*P.xy(110,850),1.4*P.c[2],t*.6,1,5,(150,150,156))
s.do(camp11,0); s.do(treet,0); s.do(snow(110,.8),2); s.shake=[(b0,20),(b0+.5,16),(o[2],14)]; s.feel('US',t0,b0,px=.6,mc=34); s.feel('US',b0,o[1]-.1,px=.8,py=-.3,eo=1.3,eo2=1.3,ba=-.6,mc=-6,mw=50.); s.feel('US',o[1]-.1,99,px=.85,py=-.2,eo=1.35,eo2=1.35,ba=-.9,mc=-14,mo=40.); s.feel('DE',t0,99,px=-.6,mc=36); s.cam=[(t0,960,600,1.1),(b0-.1,1100,640,1.25),(b0+1.1,1080,560,1.1),(o[1],1260,560,1.35),(o[2]-.2,1200,560,1.3),(o[2]+.15,480,640,1.4),(s.off(290),480,640,1.5),(T,700,600,1.1)]; s.t=T; s.end(.1)
# --- 2. Выступ и Бастонь
m=ch.map([(0,7,50,3.)]); t0=m.t0; m.say(291,gap=.2); a=m.on(291); T=m.t
W0=[(3.6,51.6),(6,51.6),(6.2,50.4),(6.3,49.6),(7.6,48.8),(7.6,47.6),(14,47.6),(14,55),(6.8,53.6),(3.6,51.6)]; W1=[(3.6,51.6),(6,51.4),(5.0,50.4),(5.1,49.8),(7.6,48.8),(7.6,47.6),(14,47.6),(14,55),(6.8,53.6),(3.6,51.6)]
AL11=[(-6,43),(8,43),(7.6,48.8),(6.3,49.6),(6.2,50.4),(6,51.5),(2,51.6),(-6,49)]
m.OC=[('p','AL',[(t0-1,AL11),(a+2.,AL11),(a+4.4,[(-6,43),(8,43),(7.6,48.8),(5.2,49.7),(4.9,50.3),(6,51.4),(2,51.6),(-6,49)])],['United Kingdom','Switzerland','Italy','Spain'])]+[('c','DE',['Poland','Czechoslovakia'],-9,.01)]
m.put('DE',[(t0,(11,51.4)),(a+2.4,(10.6,51.3)),(a+4.2,(9.4,51.2))],.24); m.put('US',[(t0,(5.75,50.02))],.15,z=2); m.AR=[('DE',[(7.4,50.8),(6.4,50.6),(5.3,50.5)],a+2.2,1.6,22),('DE',[(7.4,49.6),(6.4,49.6),(5.3,49.72)],a+2.7,1.6,20)]
def ring(P,t):
    u=ez((t-a-5.2)/1.); X=P.xy(*ll(5.75,50.1)); 
    if u>0: [cv2.ellipse(P.I,(int(X[0]),int(X[1]-50)),(int(165*(1+.03*math.sin(t*9))),int(135*(1+.03*math.sin(t*9)))),-90,0,360*u,cc,w,cv2.LINE_AA) for cc,w in (((40,30,36),20),((60,60,214),11))]
    for i in range(6): an=i*1.05+.3; v=ez((t-a-5.4-i*.12)/.4); (tank(Pt(P.I,960,540,1.),X[0]+math.cos(an)*330,X[1]-40+math.sin(an)*230,.24*v,t+i,'de',.5,math.cos(an)>0) if v>.05 else None)
m.do(ring,0); m.do(snow(100,1.),2); m.feel('US',a+2.4,99,ba=-.4,eo=1.2,eo2=1.2,mc=-8); m.feel('DE',t0,99,ba=.9,px=-.7,mc=20); m.mc=[(t0,7.4,50.8,3.4),(a+4.4,6.9,50.4,4.6),(T,6.3,50.2,5.2)]; m.end(.2)
# --- 3. «Орехи!»
s=ch.stage(forest,ground=940); t0=s.t0; s.say(292,gap=.5); s.say(293,gap=.45); T=s.t+1.5; o=[s.on(292),s.on(293)]; f=[s.off(292),s.off(293)]; h=f[1]+.55; s.put('DE',[(t0,1360),(h,1360),(h+.35,1480),(T,1500)],.68,z=1); s.put('US',[(t0,520)],.70,z=0,y=1000)
def nuts(P,t):
    pr(P,foxh,520,1000,.92); x,j,r,_=pose(s,'DE',t)
    if t<h: pr(P,note11,x-RR*.5,900-10*math.sin(t*3),.80*min(1,ez((t-t0)/.3)),.05*math.sin(t*5),mid=1); [P(mh(t),80,80,x-RR*.5+sg*118,910-10*math.sin(t*3),1.2,1.2) for sg in (-1,1)]
    else: v=t-h; pr(P,note11,x-150-120*v,860-160*v+260*v*v,.8,v*2.4,mid=1) if v<1.4 else None
    v=(t-h+.45)/.45
    if t<h-.45: P(mh(t),80,80,520+RR*.62,820-30*(t>o[1]),1.3,1.3); pr(P,nut11,520+RR*.62,770-30*(t>o[1]),.7,.2*math.sin(t*6),mid=1)
    elif v<1: P(mh(t),80,80,520+RR*.9,740,1.4,1.4); pr(P,nut11,650+620*v,740-240*math.sin(v*3.1)-60*v,.7,v*12,mid=1)
    elif v<2.6: q=v-1; pr(P,nut11,1270-240*q,650-150*math.sin(min(1,q)*3.1)+260*q*q,.7,-q*9,mid=1); dots(P,t,[(1290+math.cos(i)*170*q,660+math.sin(i)*110*q,10*max(0,1-q)) for i in range(7)],(90,220,255)) if q<1 else None
s.do(nuts,1); s.do(snow(120,.9),2); s.shake=[(h,24)]; s.feel('DE',t0,o[0],py=.5,px=-.4); s.feel('DE',h-.4,h,px=-.8,py=-.3,eo=1.3,eo2=1.3); s.feel('DE',h,99,eo=1.35,eo2=1.35,ps=.5,ba=-.9,mc=-14,mw=56.); s.feel('US',o[1],99,ba=.6,px=.7,mc=16); s.cam=[(t0,1240,680,1.35),(f[0],1220,680,1.45),(o[1]-.1,620,700,1.45),(f[1],640,700,1.5),(h,960,620,1.05),(T,1200,680,1.35)]; s.t=T; s.end(.1)
# --- 4. Фронты бегут навстречу
m=ch.map([(0,14,51,2.)]); t0=m.t0; m.say(294,gap=.2); m.say(295,gap=.5); m.say(296,gap=.4); m.say(297,gap=.4); T=m.t+.3; o=[m.on(n) for n in range(294,298)]; f=[m.off(n) for n in range(294,298)]
R0=[(3.6,51.6),(6,51.4),(5.,50.1),(7.6,48.8),(9.4,45),(13,43.8),(17,43),(21,45.6),(21.2,49.6),(21.2,52.4),(21.6,55.2),(14,54.6),(9,55.6),(6.8,53.6)]
R1=[(5.6,52.6),(6.2,51.6),(6.8,50.4),(8,49),(9.6,46.4),(12,45.6),(15,46.2),(16.8,47.4),(17,49.8),(15,51.6),(14.6,53.8),(13,54.5),(10,55),(7.4,53.6)]
R2=[(11.4,53.2),(11.2,52.4),(11.6,51.4),(12,50.4),(12.4,49.8),(13.4,49.6),(14,49.8),(14.4,50.4),(14.2,51.2),(14.3,52),(14,52.8),(13.6,53.4),(13,53.7),(12,53.6)]
m.OC=[('p',(196,186,160),[(t0-9,[(2,42),(24,42),(24,56),(4,56)]),(T+9,[(2,42),(24,42),(24,56),(4,56)])],['United Kingdom','Switzerland','Spain','Sweden','Denmark','USSR','Lithuania','Latvia']),('p','DE',[(t0-1,R0),(o[1]+.4,R0),(f[1],R1),(f[2]-.5,R2),(T+9,R2)],['Switzerland','Sweden'])]
m.put('DE',[(t0,(12.6,50.4)),(f[1],(12.6,50.6)),(o[2],(12.8,51.2)),(T,(12.8,51.2))],[(t0,.50),(o[1],.48),(f[1],.36),(f[2],.24),(T,.20)],z=2); m.put('US',[(t0,(1.6,48.8)),(o[1]+.4,(2,49)),(f[1],(7,50)),(f[2]-.4,(10.0,50.9)),(T,(10.2,51))],.38); m.put('GB',[(t0,(3.4,53)),(o[1]+.4,(3.6,53)),(f[1],(7,53.4)),(f[2]-.4,(10.4,53.4))],.32); m.put('SU',[(t0,(26,53)),(o[1]+.4,(25.4,53)),(f[1],(18.8,52.2)),(f[2]-.4,(15.8,51.8)),(T,(15.7,51.8))],.50,z=1)
m.AR=[('US',[(3.6,48.8),(6,49.6),(8.6,50.4)],o[1]+.5,2.4,60),('SU',[(23.6,53),(20.4,52.8),(17.6,52.6)],o[1]+.5,2.4,72),('SU',[(23.6,49.6),(20.6,49.6),(17.6,50)],o[1]+.8,2.4,60)]
m.feel('DE',o[1]+.3,o[2],ba=-1.,eo=1.35,eo2=1.35,mo=36.,teeth=1.); m.feel('DE',f[2],99,ba=-1.,eo=1.1,eo2=1.1,mc=-16,mw=48.); m.feel('US',o[1],99,ba=.9,px=.8); m.feel('SU',o[1],99,ba=1.,px=-.8); m.do(burn([(16,51),(18,50),(9,51.4),(13.4,52.5),(8,50.4),(14.4,48.4)],o[1]+1.2,.35,.8),0); m.shake=[(o[1]+.6+i*.5,12) for i in range(9)]
m.mc=[(t0,11,50.2,1.9),(f[0],12,50.4,1.7),(f[1],12.6,51,2.1),(o[2]+.4,12.9,51.5,3.0),(T,12.8,51.5,3.8)]; m.t=T; m.end(.3)
# --- 5. Ялта
s=ch.stage(yalta,ground=900); t0=s.t0; s.say(298,gap=.4); s.say(299,gap=.7); T=s.t+.5; o=[s.on(298),s.on(299)]
s.put('US',[(t0,960)],.64,z=0,y=700); s.put('GB',[(t0,480)],.62,z=0,y=770); s.put('SU',[(t0,1440)],.70,z=0,y=780); s.put('PL',[(t0,2100),(o[1]-1.,2100),(o[1]-.3,1740)],.60,z=2,y=980)
def pens(P,t):
    pr(P,rtable,960,1250,1.12); z=P.c[2]
    for w,x,hx,hy,cc,ph in (('GB',480,700,880,(170,80,40),0.),('US',960,960,820,(200,110,50),2.),('SU',1440,1200,884,(40,44,214),4.)):
        dx,dy=46*math.sin(t*3.+ph),14*math.sin(t*4.4+ph); n=12+int(max(0,t-t0)*8)
        Q=[P.xy(hx+(46+i*.4)*math.sin((t-i*.08)*3.+ph)*(1-.02*i)+((i*.08*18)%60-30)*.6,hy+14*math.sin((t-i*.08)*4.4+ph)) for i in range(min(n,34))]; cv2.polylines(P.I,[np.int32(Q)],False,cc,max(2,int(5*z)),cv2.LINE_AA); pr(P,pen11,hx+dx+14,hy+dy,.62,.3+.1*math.sin(t*4+ph)); P(mh(t),80,80,hx+dx+22,hy+dy-86,1.2,1.2)
def belly(P,t):                                                         # черта через живот Польши
    x,j,r,_=pose(s,'PL',t); u=ez((t-o[1]+.5)/.5); y=980-RR*.60*.62-j*.6
    if u>0: c_=RR*.60; Q=[P.xy(x+c_*(-1+2*v*u),y+34*math.sin(v*3.14)+5*math.sin(v*22)) for v in np.linspace(0,1,26)]; [cv2.polylines(P.I,[np.int32(Q)],False,cc,int(w*P.c[2]),cv2.LINE_AA) for cc,w in (((40,30,36),17),((50,170,250),9))]
    if t>o[1]-.1: [P(mh(t),80,80,x+sg*RR*.60*.95,y-20-26*abs(math.sin(t*8)),1.2,1.2) for sg in (-1,1)]
s.do(pens,0); s.fx=[(1,pens)]; s.do(belly,1); [s.feel(w,t0,o[1]-.5,py=.6,px=p_) for w,p_ in (('US',0.),('GB',.5),('SU',-.5))]; s.feel('PL',o[1]-1,o[1],py=.5,eo=1.3,eo2=1.3,px=-.4); s.feel('SU',o[1],99,px=.7,mc=16); s.feel('US',o[1],99,px=.6,py=.2,eo=1.1,ba=-.4); s.feel('GB',o[1],99,px=.7,py=.5,ba=-.7,eo=.7,eo2=.7); s.cam=[(t0,960,560,1.0),(o[0]+2.4,960,700,1.3),(s.off(298),960,640,1.1),(o[1]-.2,1480,720,1.45),(s.off(299),1500,720,1.6),(T,1300,680,1.25)]; s.t=T; s.end(.1)
# --- 6. Польшу двигают
m=ch.map([(0,21,51.6,2.6)]); t0=m.t0; m.say(300,gap=.4); m.say(301,gap=.3); g=m.t+.1; m.say(302,gap=.9); T=m.t+.2; o=[m.on(n) for n in (300,301,302)]; f=[m.off(n) for n in (300,301,302)]
PA=[(18.4,54.8),(23,54.2),(26,55.4),(27.4,52.4),(26.6,50),(24.8,48.6),(19,49.4),(16.6,50.6),(16,52.4),(17,54)]; PB=[(14.4,53.9),(18.6,54.6),(22.6,54.3),(23.6,52.6),(23.8,51),(22.4,49.3),(19,49.4),(15,51),(14.8,52.4),(14.3,53)]
m.OC=[('p',(236,180,190),[(t0-1,PA),(f[1]-.6,PA),(o[2]+2.2,PB),(T+9,PB)],['Sweden','Denmark'])]
m.put('PL',[(t0,(22.6,52)),(o[1],(22.6,52)),(f[1]-.5,(22.6,52)),(o[2]+1.8,(19,52)),(T,(19,52))],.44,z=2); m.put('SU',[(t0,(30.4,52.6)),(f[1]-.6,(29.,52.6)),(f[1]-.4,(26.,52.2)),(o[2]+1.8,(22.4,52.2)),(o[2]+3,(25.6,52.4)),(T,(25.8,52.4))],.52)
def stnd(P,t): X=P.xy(*ll(*(key([(k[0],k[1][i]) for k in PLX],t) for i in (0,1)))); q=(P.c[2]/.5)**.55*.86*.44; mv=f[1]-.5<t<o[2]+1.8; Q=Pt(P.I,960,540,1.); pr(Q,stand11,X[0],X[1]+34*q,1.15*q,.02*math.sin(t*40)*mv,mid=1); [dust(P.I,X[0]+190*q,X[1]+30*q,(t*2.5+i*.5)%1,1.4) for i in (0,1)] if mv else None
PLX=[(t0,(22.6,52)),(f[1]-.5,(22.6,52)),(o[2]+1.8,(19,52)),(T,(19,52))]
def exod(P,t):                                                          # люди с чемоданами идут на запад
    if t<o[2]+2.6: return
    for i in range(22):
        v=(t-o[2]-2.6-i*.24)*.34
        if v<0 or v>12: continue
        lo=27.6-v*3.2; la=50.6+.26*math.sin(i*2.4)+(i%3)*.32; X,Y=P.xy(*ll(lo,la)); k=.13*(P.c[2]/2)**.6; Q=Pt(P.I,960,540,1.); Q.sh(X,Y,RR*k*.9,4); Q(ball(('WM1','PL','WM2','PL','GIRL','PL')[i%6],dict(eo=.8,eo2=.8,ba=-.8,mc=-10.,mw=50.,px=-.6,py=.2),(int(t*6)+i)%3),OX,OY_,X,Y-RR*k-8*abs(math.sin(t*6+i)),k,k,.09*math.sin(t*6+i)); pr(Q,case9(i),X+RR*k*1.2,Y+4,.17*(P.c[2]/2)**.6,.1*math.sin(t*6+i),name='case9_%d'%(i%4))
m.do(stnd,0); m.do(exod,1); m.shake=[(f[1]-.4+i*.3,14) for i in range(9)]; m.feel('PL',t0,o[1],px=.8,eo=1.2,eo2=1.2,ba=-.4); m.feel('PL',f[1]-.4,o[2]+1.8,ba=1.,eo=1.25,eo2=1.25,mo=50.,teeth=1.,mw=96.,mc=-14,px=.7); m.feel('PL',o[2]+1.8,99,ba=-.7,eo=.7,eo2=.7,mc=-14,py=.3); m.feel('SU',t0,99,ba=.9,px=-.8,mc=8)
m.mc=[(t0,25.6,52.6,2.5),(f[0],25.4,52.6,2.6),(o[1]+.2,22.6,52.8,3.1),(f[1]-.3,22.8,52.6,2.8),(o[2]+2,20.6,52.2,2.5),(T,21.4,51.8,2.8)]; m.t=T; m.end(.2)
# --- 7. «Я там был»
s=ch.stage(dusk11,ground=920); t0=s.t0; s.wait(1.6); s.say(303,gap=.2); s.say(304,gap=.9); T=s.t+1.4; o=[s.on(303),s.on(304)]; s.put('PL',[(t0,1130)],.62,y=790,z=1,sh=0); s.put('GB',[(t0,200),(t0+1.5,690)],.66,z=2)
def seat(P,t): P.sh(1130,925,240,16); pr(P,case9(0),1130,925,1.10,name='case9_0')
def cupg(P,t):
    s.A['GB']['hat']=0 if t>t0+1.7 else 1; x=xof(s,'GB',t)
    if t>t0+1.5: u=ez((t-t0-1.6)/.5); pr(P,hatspr('GB'),x-RR*.55-20*u,920-RR*.66*2.2+190*u,.66,-.5*u,mid=1) if t>t0+1.7 else None; P(mh(t),80,80,x-RR*.6,920-RR*.66*2.0+170*u,1.2,1.2)
def tea11(P,t): v=ez((t-s.off(304)-.2)/.8); x=xof(s,'GB',t)+RR*.6+130*v; y=800+3*math.sin(t*2)-30*v; pr(P,teacup,x+30,y+44,.62); P(mh(t),80,80,x,y+14,1.2,1.2); [cv2.polylines(P.I,[np.int32([P.xy(x+20+j*22+8*math.sin(q*5+t*2+j),y-20-80*q) for q in np.linspace(0,1,8)])],False,(226,222,226),max(1,int(4*P.c[2])),cv2.LINE_AA) for j in (0,1)]
def walkers(P,t): [ (lambda x,k,i:P(ball(('WM1','PL','WM3')[i%3],dict(eo=.7,eo2=.7,ba=-.8,mc=-8.,mw=46.,px=-.5),(int(t*5)+i)%3),OX,OY_,x,672-RR*k-5*abs(math.sin(t*5+i)),k,k,.08*math.sin(t*5+i)))((2000+i*110-(t-t0)*52)%2300-150,.12,i) for i in range(17)]
s.do(walkers,0); s.do(seat,0); s.do(cupg,0); s.do(tea11,1); s.feel('PL',t0,o[1],px=-.1,py=.5,ba=-.7,eo=.6,eo2=.6,mc=-10); s.feel('PL',s.off(304),99,px=-.6,py=.1,ba=-.6,eo=.7,eo2=.7,mc=0); s.feel('GB',t0+1.7,99,px=.5,py=.4,ba=-.9,eo=.7,eo2=.7); s.cam=[(t0,960,580,1.0),(o[0],820,680,1.35),(s.off(303),840,680,1.4),(o[1]-.1,1080,660,1.5),(T,980,640,1.25)]; s.t=T; s.end(.3)
# --- 8. Эльба
s=ch.stage(bridge11); t0=s.t0; s.wait(.9); s.say(305,gap=.2); s.say(306,gap=.15); hg=s.t+.35; s.say(307,gap=.9); s.say(308,gap=.6); T=s.t+.5; o=[s.on(n) for n in range(305,309)]
s.put('US',[(t0,-200),(o[0]+.4,560),(o[1]+.6,610),(hg-.45,650)],.0001,in_=1e9); s.put('SU',[(t0,2100),(o[1],1330),(hg-.45,1270)],.0001,in_=1e9)
def hug(P,t):
    v=(t-hg+.45)/.45; a_,b_=xof(s,'US',t),xof(s,'SU',t); pu,qu=face(s,'US',t); ps,qs=face(s,'SU',t); pa,qa=pose(s,'US',t),pose(s,'SU',t); k=.60; w=RR*k; sw=t>o[2]+1.1; HU=(ball('US',pu,qu,0),ball('SU',ps,qs,0)) if sw else (ball('US',pu,qu),ball('SU',ps,qs))
    pr(P,plank11,960,802,1.0) if t>hg-.5 else None
    if v<=0: P.sh(a_,796,w*.9,12); P.sh(b_,796,w*.9,12); P(HU[0],OX,OY_,a_,792-w-pa[1]-(40*abs(math.sin(t*8)) if t<o[0]+.4 else 0),k,k,pa[2]+.1); P(HU[1],OX,OY_,b_,792-w-qa[1]-(40*abs(math.sin(t*8+1)) if t<o[1] else 0),k,k,qa[2]-.1); [P(mh(t),80,80,x,792-w*1.5-40*abs(math.sin(t*10)),1.3,1.3) for x in (a_+w*.9,b_-w*.9)]; return
    v=min(1,v); X=960; u=t-hg; bob=60*abs(math.sin(u*5.5))*(t<o[3]+1); sp=.16*math.sin(u*5.5); d=(320*(1-v)+w*.80); sq=1-.12*math.exp(-u*5)*math.cos(u*22) if u>0 else 1
    P.sh(X,796,w*1.8,14); [P(HU[i],OX,OY_,X+sg*d+30*sp,792-w-bob-120*math.sin(v*3.14)*(v<1)+sg*30*sp*3,k*sq,k,sg*-.10+sp) for i,sg in ((1,1),(0,-1))]
    if u>-.05: P(mh(t),80,80,X-d-0+w*1.0+30*sp,792-w*.9-bob+60*sp,1.3,1.3); P(mh(t),80,80,X+d-w*1.0+30*sp,792-w*1.2-bob-60*sp,1.3,1.3)
    if t>o[2]+.7:                                                       # меняются шапками
        q=ez((t-o[2]-1.1)/.6); A=[(X-d,792-w*2.15-bob),(X+d,792-w*2.05-bob)]
        for i,(wh,sg) in enumerate((('US',1),('SU',-1))):
            if sw: x=A[i][0]+(A[1-i][0]-A[i][0])*q; y=A[i][1]+(A[1-i][1]-A[i][1])*q-(150 if i==0 else 60)*math.sin(q*3.14); pr(P,hatspr(wh),x+30*sp,y+(26 if wh=='SU' else -6),k*(1 if wh=='US' else 1.),sp+sg*q*6.28*(q<1),mid=1)
def plank11(I): c=Tx(); shape(I,c,[(700,540),(1220,540),(1220,566),(700,566)],(176,130,90),10,3); [ink(c,[(x,542),(x,564)],5,x,.02,.02,1,a=.6) for x in range(780,1200,80)]; c.flush(I)
def conf11(P,t):
    if t>hg: r=np.random.RandomState(8); [leaf10(P.I,(a*1960+50*math.sin(t*1.4+i))%1960-20,((b+(t-hg)*(.16+.12*c))%1)*1130-30,8+7*c,t*3+i,((190,90,50),(248,248,250),(60,50,214),(80,210,250))[i%4]) for i in range(70) for a,b,c in (r.rand(3),) if (t-hg)*(.16+.12*c)>(1-b) or 1 and t>hg+b*2]
s.do(hug,0); s.do(conf11,2); s.feel('US',t0,99,mc=38,px=.6); s.feel('SU',t0,99,mc=36,px=-.6,ba=-.1,eo=1.1,eo2=1.1); s.feel('SU',o[3]+1.4,99,px=-.9,eo=.6,eo2=.7,ba=.5,mc=4); s.feel('US',o[3]+1.8,99,px=.9,eo=.7,eo2=.6,ba=.4,mc=2)
s.cam=[(t0,960,560,1.0),(o[0]+.2,640,620,1.3),(o[1]-.1,1240,620,1.3),(hg-.2,960,620,1.2),(o[2]+.1,960,640,1.55),(s.off(307)+.3,960,620,1.4),(T,960,640,1.75)]; s.shake=[(hg,18)]; s.t=T; s.end(.1)
# --- 9. Берлин
s=ch.stage(reich); t0=s.t0; s.wait(.6); s.say(309,gap=.2); T=s.t+1.2
s.do(lambda P,t:[smoke(P.I,*P.xy(x,y),k*P.c[2],t*.5,i,7,(66,60,68)) for i,(x,y,k) in enumerate(((560,470,4.),(960,260,5.),(1420,440,4.4),(130,520,3.6),(1800,500,4.2)))]+[flame(P.I,*P.xy(x,y),2.2*P.c[2],t,i) for i,(x,y) in enumerate(((440,600),(1230,610),(1500,480)))],0)
def ash(P,t): [leaf10(P.I,(i*173+t*24*(1+i%3)+40*math.sin(t*.8+i))%1980-30,(i*97+t*(40+16*(i%4)))%1120-20,6+4*(i%4),t*1.2+i,((236,240,242),(190,196,200),(110,106,112))[i%3]) for i in range(70)]
s.do(ash,2); s.cam=[(t0,960,440,1.35),(T,960,600,1.0)]; tint(s,(.92,.90,.92)); s.t=T; s.end(.2)
# --- 10. Капитуляция раз
s=ch.stage(reims,ground=900); t0=s.t0; s.wait(1.6); in_=s.t; s.say(310,gap=.15); s.say(311,gap=.4); s.say(312,gap=.3); T=s.t+.5; o=[s.on(n) for n in (310,311,312)]; f=[s.off(n) for n in (310,311,312)]
s.put('DE',[(t0,900)],.62,y=730,z=1); s.after={'DE':lambda P,t:pr(P,desk11,900,1030,.98)}; s.put('US',[(t0,330)],.60,y=900,z=0); s.put('GB',[(t0,110)],.54,y=860,z=0); s.put('SU',[(t0,1570),(in_-.12,1570),(o[0]+.4,1290),(o[2],1250),(T,1270)],.68,y=[(t0,800),(o[0]+.4,960)],z=2,in_=in_-.12)
def sign(P,t):
    0
    if t<in_: u=(t-t0)*5; pr(P,pen11,900+30*math.sin(u),742+8*math.sin(u*1.7),.6,.3); P(mh(t),80,80,908+30*math.sin(u),658+8*math.sin(u*1.7),1.2,1.2); Q=[P.xy(840+q*70+6*math.sin(q*30),744+10*math.sin(q*24)) for q in np.linspace(0,min(1,(t-t0)/1.5),30)]; cv2.polylines(P.I,[np.int32(Q)],False,(90,40,30),max(2,int(4*P.c[2])),cv2.LINE_AA)
    else:
        g=t-o[0]-.6; x=xof(s,'SU',t); 
        if g<0: P(mh(t),80,80,980,730,1.2,1.2)
        elif g<.9: [pr(P,ppr,1040+sg*(60+240*g),700-90*math.sin(g*3)+140*g*g,.55,sg*g*3,mid=1) for sg in (-1,1)]
        if t>o[0]: [P(mh(t),80,80,x+sg*RR*.62,780-70*abs(math.sin(t*9+sg)),1.4,1.4) for sg in (-1,1)] if t<f[0] else P(mh(t),80,80,x-RR*.7-60*math.sin((t-o[2])*2.2)*(t>o[2]),760+50*math.sin((t-o[2])*2.2)*(t>o[2]),1.5,1.5)
        if t>o[1]-.1: [P(mh(t),80,80,900+sg*(RR*.62),740-(40 if t<f[1] else 0),1.2,1.2) for sg in (-1,1)]
def ppr(I): c=Tx(); shape(I,c,[(860,440),(1060,440),(1040,520),(1066,580),(1036,660),(860,660)],(250,246,232),10,3); [ink(c,[(890,480+i*36),(1010,480+i*36)],6,i,.1,.2,1,a=.7) for i in range(4)]; c.flush(I)
def doorop(P,t): u=ez((t-in_+.2)/.15); (P.I.__setitem__(slice(None),P.I),cv2.fillPoly(P.I,[np.int32([P.xy(1434,214),P.xy(1706,214),P.xy(1706,756),P.xy(1434,756)])],(70,54,50),cv2.LINE_AA),pr(P,door10,1420-10,760,.94*1.0*.25,ky=.99)) if u>.5 else None
s.do(doorop,0); s.do(sign,1); s.shake=[(in_-.12,26),(o[0]+.6,16)]; s.do(lambda P,t:(dust(P.I,*P.xy(1560,790),(t-in_+.12)/.6,3.) if in_-.12<t<in_+.5 else None),1); s.feel('DE',t0,in_,py=.6,ba=-.8,mc=-12); s.feel('DE',in_,o[1],px=.8,eo=1.35,eo2=1.35,ba=-.8,mw=50.,mc=-10); [s.feel(w,in_,99,px=.8,eo=1.2,eo2=1.2,ba=-.3) for w in ('US','GB')]; s.feel('SU',f[2],99,mc=38,px=-.6)
s.cam=[(t0,840,640,1.35),(in_-.3,900,620,1.3),(o[0]+.1,1300,600,1.3),(f[0],1240,640,1.35),(o[1]-.1,920,640,1.5),(f[1],920,640,1.55),(o[2]-.1,1140,640,1.3),(T,1140,640,1.4)]; s.t=T; s.end(.05)
# --- 11. Два часовых пояса
s=ch.stage(yalta); t0=s.t0; s.say(313,gap=.2); a=s.on(313); T=s.t+.5; s.put('DE',[(t0,960)],.60,y=800,z=0)
def clk(P,x,y,k,h_,m_):
    pr(P,clock11,x,y,k,mid=1)
    for an,l,w in ((h_/12*6.283+m_/60*.5236,110,17),(m_/60*6.283,165,10)): cv2.line(P.I,tuple(int(q) for q in P.xy(x,y)),tuple(int(q) for q in P.xy(x+math.sin(an)*l*k,y-math.cos(an)*l*k)),(44,34,42),max(1,int(w*k*P.c[2])),cv2.LINE_AA)
    cv2.circle(P.I,tuple(int(q) for q in P.xy(x,y)),int(12*k*P.c[2]),(44,34,42),-1,cv2.LINE_AA)
def zones(P,t):
    b=a+4.6; c_=a+7.4; u1,u2=ez((t-b+.6)/.35),ez((t-c_+.6)/.35)
    for x,h_,u,fl,n in ((360,11,u1,'DE',8),(1560,1,u2,'SU',9)):
        if u<.03: continue
        clk(P,x,300,.92*u,h_,16+(t-b)*.4); pr(P,cal(n),x,820+0,.78*u*(1+.10*max(0,1-abs(t-(b if n==8 else c_)-.4)*3)),.03*math.sin(t*2+n),name='cal%d'%n); P(ball(fl,dict(eo=1.,eo2=1.,ba=.1 if fl=='SU' else -.6,mc=30. if fl=='SU' else -10.,mw=80.),int(t*6)%3),OX,OY_,x,985+8*math.sin(t*3),.30*u,.30*u,.06*math.sin(t*3))
    pr(P,desk11,960,1020,.80); q=(t-a)*2.; X=900+min(1,(t-a)/6)*90; pr(P,pen11,X+10*math.sin(q*3),782+6*math.sin(q*5),.55,.3); P(mh(t),80,80,X+8+10*math.sin(q*3),708+6*math.sin(q*5),1.1,1.1); Q=[P.xy(896+z_*90+6*math.sin(z_*36),784+9*math.sin(z_*30)) for z_ in np.linspace(0,min(1,max(.02,(t-a)/6)),40)]; cv2.polylines(P.I,[np.int32(Q)],False,(90,40,30),max(2,int(4*P.c[2])),cv2.LINE_AA)
s.do(zones,1); s.feel('DE',t0,99,py=.6,ba=-.9,eo=.7,eo2=.7,mc=-12); s.cam=[(t0,960,760,1.6),(a+3,960,740,1.45),(a+4.6,960,560,1.0),(T,960,560,1.04)]; s.t=T; s.end(.1)
# --- 12. Салют и Китай
s=ch.stage(nightfest,ground=950); t0=s.t0; s.wait(2.6); s.say(314,gap=.1); T=s.t+1.3; o=s.on(314); r_=np.random.RandomState(4); FW=[(t0-.4+i*.27,r_.uniform(150,1780),r_.uniform(110,390),i) for i in range(60) if t0-.4+i*.27<o+.9]
def firew(P,t):
    J=P.I.copy(); z=P.c[2]
    for a,x,y,i in FW:
        v=t-a
        if 0<v<.35: X,Y=P.xy(x,740-(740-y)*v/.35); cv2.line(J,(int(X),int(Y)),(int(X),int(Y+40*z)),(150,220,255),max(2,int(5*z)),cv2.LINE_AA)
        elif .35<=v<1.7: q=(v-.35)/1.35; cc=((90,90,255),(90,220,255),(120,255,150),(255,170,110),(230,130,255))[i%5]; [cv2.circle(J,tuple(int(p) for p in P.xy(x+math.cos(g)*l*190*q**.5,y+math.sin(g)*l*190*q**.5+90*q*q)),max(1,int(9*(1-q)*z*(1 if l==1 else .7))),cc,-1,cv2.LINE_AA) for l in (1.,.62) for g in np.linspace(0,6.283,17)[:-1]+i]
    P.I[:]=J
s.put('US',[(t0,1080)],.68,z=1); s.put('SU',[(t0,1500)],.70,z=1); s.put('GB',[(t0,1790)],.58,z=0,y=890); s.put('FR',[(t0,170)],.58,z=0,y=890); s.put('CN',[(t0,120),(t0+1.4,640),(T,660)],.62,z=2,y=970)
def jump(P,t):
    q=1 if t<o+.9 else max(0,1-(t-o-.9)*2)
    for w,ph,g in (('US',0,950),('SU',1.3,950),('GB',2.2,890),('FR',.7,890)): s.A[w]['y']=g-120*q*abs(math.sin(t*5.2+ph)); s.A[w]['rot']=.16*q*math.sin(t*5.2+ph)
def tap(P,t):
    for a_ in (t0+1.7,t0+2.2,s.off(314)+.1): v=(t-a_)/.36; (P(mh(t),80,80,790+110*math.sin(v*3.14),760,1.3,1.3) if 0<=v<1 else None)
    q=t<o+.9; [P(mh(t),80,80,x+sg*RR*.62,s.A[w]['y']-RR*1.5*.68-30*abs(math.sin(t*9)),1.3,1.3) for w,x in (('US',1080),('SU',1500)) for sg in ((1,) if w=='US' else (-1,1))] if q else None
s.do(firew,0); s.do(jump,0); s.do(tap,1); s.feel('US',t0,o+.95,mc=38,mo=50.,teeth=.6,mw=110.,px=.3); s.feel('SU',t0,o+.95,mc=38,mo=50.,mw=110.); s.feel('GB',t0,o+.95,mc=30); s.feel('FR',t0,o+.95,mc=34); [s.feel(w,o+.95,99,px=p_,eo=1.25,eo2=1.25,ba=-.7,mc=-8,mw=50.) for w,p_ in (('US',-.8),('SU',-.8),('GB',-.8),('FR',.8))]; s.feel('CN',t0,99,px=.7,ba=-.8); s.cam=[(t0,960,540,1.0),(t0+1.5,900,600,1.15),(o,740,680,1.55),(s.off(314),740,690,1.65),(T,900,640,1.2)]
s.post.append(lambda I,t:cv2.multiply(I,(1-.30*ez((t-o-.9)/.8),)*3+(0,)) if t>o+.9 else I); s.t=T; s.end(.1)
# --- 13. Окинава
m=ch.map([(0,130,28,1.4)]); t0=m.t0; m.say(315,gap=.3); m.say(316,gap=.7); T=m.t+.4; a=m.on(315); m.put('JP',[(t0,(137,35.6))],.46); m.put('US',[(t0,(140,21)),(a+1.4,(138,22)),(a+3.,(134.,24.4))],.32)
m.OC=[('p','JP',[(t0-1,[(112,41),(120,41),(122,31.6),(119,25.4),(114,22.6),(108,21.8),(109,26),(111,36)])],['Mongolia','Korea','British Raj','French Indo-China','Tibet','USSR'])]
def oki(P,t):
    X=P.xy(*ll(127.9,26.5)); u=ez((t-a-2.2)/.8); z=(P.c[2]/2)**.7; Q=np.array([(-60,46),(-30,14),(-36,-10),(4,-22),(20,-60),(52,-70),(40,-30),(14,4),(10,40),(-30,66)])*z*1.3+X
    if u>0: [cv2.fillPoly(P.I,[np.int32(smooth(Q,6)*8)],(120,176,150),cv2.LINE_AA,3),cv2.polylines(P.I,[np.int32(smooth(np.vstack([Q,Q[:1]]),6)*8)],True,(40,30,36),int(9*z),cv2.LINE_AA,3)]; [flame(P.I,X[0]+dx*z,X[1]+dy*z,1.5*z*min(1,max(0,t-a-3-i*.4)),t,i) for i,(dx,dy) in enumerate(((-30,40),(16,10),(40,-50),(-16,10))) if t>a+3+i*.4]; [smoke(P.I,X[0]+dx*z,X[1]+dy*z-40,2.*z,t*.6,i,6) for i,(dx,dy) in enumerate(((-30,40),(16,10),(40,-50))) if t>a+3.4+i*.4]
    for i in range(7): sx,sy=P.xy(*ll(131+math.cos(i*.9+.4)*3.2,25.4+math.sin(i*.9+.4)*2.6)); pr(Pt(P.I,960,540,1.),battleship,sx,sy+4*math.sin(t*2+i),.13*z*ez((t-a-1.4-i*.12)/.4)+.001,0,1)
m.do(oki,0); m.feel('US',a+3,99,ba=-.6,mc=-10,eo=1.1); m.feel('JP',t0,99,ba=1.,px=-.4); m.shake=[(a+3+i*.8,10) for i in range(8)]; m.mc=[(t0,130,30,1.3),(a+3,130.2,26.6,3.),(m.off(315),130,26.6,3.3),(m.on(316)+.1,136,34.6,2.6),(T,136.4,35,2.9)]; m.t=T; m.end(.6)
# --- 14. 8:15
s=ch.stage(hiro); t0=s.t0; s.wait(1.4); s.say(317,gap=.2); a=s.on(317); w8=s.t+.5; s.wait(3.8); T=s.t
def morn(P,t):
    clk0=min(t,w8); X,Y=960,370
    for an,l,w in ((8.25/12*6.283,44,11),(15/60*6.283,64,7)): cv2.line(P.I,tuple(int(q) for q in P.xy(X,Y)),tuple(int(q) for q in P.xy(X+math.sin(an)*l,Y-math.cos(an)*l)),(44,34,42),max(2,int(w*P.c[2])),cv2.LINE_AA)
    x=2100-(t-t0)*170; pr(P,bike,x,960,.80,0,1); P.sh(x,962,150,8); P(ball('GIRLJ',dict(eo=1.,eo2=1.,mc=26.,mw=70.,ba=-.2,px=-.5),int(t*6)%3),OX,OY_,x+16,960-250+4*math.sin(t*6),.34,.34,-.05); 
    for i in range(4): bx=300+i*170+(t-t0)*40; by=250+30*math.sin(t*.8+i)+i*22; Xb,Yb=P.xy(bx,by); wv=14*math.sin(t*8+i); [cv2.line(P.I,(int(Xb),int(Yb)),(int(Xb+sg*26),int(Yb-10-wv)),(70,60,66),4,cv2.LINE_AA) for sg in (-1,1)]
    v=(t-a-2.4)/(w8-a-2.4); xx=1700-900*max(0,v); (cv2.line(P.I,tuple(int(q) for q in P.xy(xx+10,96)),tuple(int(q) for q in P.xy(min(1720,xx+260),88)),(250,250,248),max(1,int(5*P.c[2])),cv2.LINE_AA),cv2.circle(P.I,tuple(int(q) for q in P.xy(xx,96)),max(2,int(6*P.c[2])),(190,190,186),-1,cv2.LINE_AA)) if v>0 else None
HAT['GIRLJ']=(HAT['GIRL'][0],S.flat((250,246,238)))
s.do(morn,0); s.cam=[(t0,960,620,1.0),(a+2,960,560,1.1),(w8,960,420,1.8),(T,960,420,1.8)]
def white(I,t):
    if t<w8: return I
    k=1-math.exp(-(t-w8)*26); return cv2.addWeighted(I,1-k,np.full_like(I,250),k,0)
s.post.append(white); s.t=T; s.end(.0)
# --- 15. Тень на ступенях
s=ch.stage(steps11); t0=s.t0; s.wait(1.4); s.say(318,gap=.2); T=s.t+1.8
def left(P,t):
    pr(P,clock11,1330,650,.72,.35,mid=1); X,Y=1330,650
    for an,l,w in ((8.25/12*6.283+.35,80,13),(15/60*6.283+.35,120,8)): cv2.line(P.I,tuple(int(q) for q in P.xy(X,Y)),tuple(int(q) for q in P.xy(X+math.sin(an)*l,Y-math.cos(an)*l)),(44,34,42),max(2,int(w*P.c[2])),cv2.LINE_AA)
    [cv2.polylines(P.I,[np.int32([P.xy(X+a,Y+b) for a,b in Z])],False,(70,60,66),max(1,int(4*P.c[2])),cv2.LINE_AA) for Z in ([(-10,-20),(40,-70),(30,-120),(70,-150)],[(-10,-20),(-60,20),(-110,10)])]
    u=ez((t-t0-2.4)/2.6); x,y=860+70*(1-u)*math.sin(t*1.7),300+520*u+60; pr(P,crane,x-10,y,.62,.22*(1-u)*math.sin(t*1.7),mid=1) if u>0 else None
s.do(left,0); s.do(ash,2); s.post.append(lambda I,t:cv2.addWeighted(I,1-math.exp(-max(0,t-t0)*1.6),np.full_like(I,250),math.exp(-max(0,t-t0)*1.6),0) if t<t0+3 else I); s.cam=[(t0,980,600,1.15),(T,900,680,1.45)]; tint(s,(.96,.95,.95)); s.t=T; s.end(.2)
# --- 16. Маньчжурия и спор
m=ch.map([(0,122,46,1.4)]); t0=m.t0; m.say(319,gap=.3); a=m.on(319); T=m.t; m.put('SU',[(t0,(118,55.6)),(a+2.4,(118,55.6)),(a+4.8,(122.6,48.4))],.50); m.put('JP',[(t0,(138,36.6))],.44); MJ=[(117,49.6),(121,53),(126,52.6),(130.6,48.8),(134.6,48),(131,43),(127,41.6),(121,40),(118,42.4)]; MK_=[(123.6,42.6),(124,44),(126,44.6),(128,44),(130,43.6),(130.6,42.8),(127,41.6),(122.6,40.2),(122,41)]
m.OC=[('p','JP',[(t0-1,MJ),(a+3.,MJ),(T+1,MK_)],['USSR','Mongolia','Korea']),('p','JP',[(t0-1,[(112,41),(120,41),(122,31.6),(119,25.4),(114,22.6),(108,21.8),(109,26),(111,36)])],['Mongolia','Korea','British Raj','French Indo-China','Tibet','USSR'])]
m.AR=[('SU',[(115,52),(119,48),(123.6,44.6)],a+3.,1.8,72),('SU',[(131,51),(128.6,47.6),(126.4,45)],a+3.4,1.8,64)]; m.feel('SU',t0,99,ba=1.,mc=6); m.feel('JP',t0,99,ba=-.8,eo=.9,eo2=.9,mc=-10); m.mc=[(t0,124,46,1.3),(a+4.8,124,46,1.6),(T,127,44,1.4)]; m.end(.4)
# --- 17. Мы просто устали хоронить детей
s=ch.stage(dusk11,ground=930); t0=s.t0; s.say(320,gap=.5); s.say(321,gap=.5); s.say(322,gap=1.0); T=s.t+2.6; o=[s.on(n) for n in (320,321,322)]; f=[s.off(n) for n in (320,321,322)]; s.put('US',[(t0,480),(o[1]-.2,480),(o[1]+.3,560)],.68); s.put('SU',[(t0,1440),(o[1]-.2,1440),(o[1]+.1,1330)],.70); s.put('JP',[(t0,960)],.52,z=-1,y=800)
def hands17(P,t):
    x=xof(s,'US',t); y=930-RR*.68*.75; low=ez((t-f[2])/.8); 
    [P(mh(t),80,80,x+sg*70,(y+84-10*math.sin(t*6)*(t<f[0])),1.4,1.4) for sg in (-1,1)] if t<f[0]+.4 or t>o[2]-.6 else P(mh(t),80,80,x+RR*.62+40*abs(math.sin(t*7))*(t<o[2]-.7),760,1.4,1.4)
    X=xof(s,'SU',t); P(mh(t),80,80,X-RR*.62-40*abs(math.sin(t*7+1))*(o[1]-.2<t<o[2]-.7),770+80*(t>o[2]-.6),1.4,1.4); pr(P,crane,960,812+3*math.sin(t*2),.50,mid=1); [P(mh(t),80,80,960+sg*52,828,1.0,1.0) for sg in (-1,1)]
s.do(hands17,1); s.do(lambda P,t:[dots(P,t,[((i*211+t*9)%1980,(500+(i*83+t*-16)%560),2+i%3)],(170,210,240)) for i in range(26)],2); s.feel('JP',t0,o[2],py=.6,ba=-.8,eo=.5,eo2=.5,mc=-8); s.feel('JP',o[2],99,ba=-.9,eo=.7,eo2=.7,py=.2); s.feel('US',t0,o[0]+.2,py=.6,ba=-.8,mc=-10); s.feel('US',o[2]-.3,f[2],px=.7,py=0.,ba=-.8,eo=1.1,eo2=1.1,mc=-8); s.feel('US',f[2],99,py=.75,ba=-.9,eo=.5,eo2=.5,mc=-12); s.feel('SU',o[2]-.3,f[2],px=-.7,ba=-.6,eo=1.1,eo2=1.1,mc=-8); s.feel('SU',f[2],99,py=.75,ba=-.8,eo=.5,eo2=.5,mc=-12)
s.cam=[(t0,560,660,1.35),(f[0],560,660,1.4),(o[1]-.1,1240,660,1.35),(f[1],1240,660,1.4),(o[2]-.4,960,680,1.7),(f[2]+.4,960,680,1.85),(T,960,600,1.1)]; s.t=T; s.end(.4)
# --- 18. Подпись на линкоре
s=ch.stage(deck,ground=900); t0=s.t0; s.wait(.4); s.say(323,gap=.2); a=s.on(323); T=s.t+.7; s.put('JP',[(t0,1650),(a+1.,1330),(a+2.4,1060)],.60,y=750,z=0); s.put('US',[(t0,560)],.66,y=840,z=0,hat=S.flat((214,190,140)))
def crew(P,t):
    for i in range(22): x=60+i*88; y=690+(i%2)*26; w=('US','GB','CN','AU','US','CA','FR','US','NL','NZ')[i%10] if ('US','GB','CN','AU','US','CA','FR','US','NL','NZ')[i%10] in HAT else 'US'; k=.23; P.sh(x,y,RR*k*.85,6); P(ball(w,dict(eo=1.,eo2=1.,mw=56.,mc=2.,ba=0.,px=(960-x)/1200,py=.2),(int(t*3)+i)%3),OX,OY_,x,y-RR*k-3*math.sin(t*2+i),k,k,.02*math.sin(t*1.6+i))
    for i in range(12): fly(P,-300+((t-t0)*260+i*210)%2800,90+(i%3)*50,.16,0,'us')
def dsk(P,t): pr(P,desk11,880,1010,.92); q=min(1,max(0,(t-a-2.8)/2.4)); X=830+q*110; (pr(P,pen11,X+6*math.sin(t*14),738,.55,.3),P(mh(t),80,80,X+8+6*math.sin(t*14),664,1.1,1.1),cv2.polylines(P.I,[np.int32([P.xy(826+z_*110+5*math.sin(z_*40),742+9*math.sin(z_*32)) for z_ in np.linspace(0,max(.02,q),40)])],False,(90,40,30),max(2,int(4*P.c[2])),cv2.LINE_AA)) if t>a+2.4 else None
s.do(crew,0); s.do(dsk,1); s.feel('JP',t0,99,py=.6,ba=-.7,eo=.7,eo2=.7,mc=-8,px=-.4); s.feel('US',t0,99,px=.7,ba=.1,mc=2); s.cam=[(t0,960,560,1.0),(a+2.4,960,620,1.2),(T,900,700,1.7)]; s.t=T; s.end(.1)
# --- 19. Суд
s=ch.stage(court); t0=s.t0; s.say(324,gap=.3); a=s.on(324); T=s.t+.3; kn=[a+.2,a+.7,s.off(324)-.1]
def trial(P,t):
    for i,(w,x) in enumerate((('GB',560),('US',820),('FR',1090),('SU',1360))): P(ball(w,dict(eo=.8,eo2=.8,ba=.5,mc=-4.,mw=56.,py=.4,px=(960-x)/900),(int(t*4)+i)%3),OX,OY_,x,330-3*math.sin(t*2+i),.44,.44,.02*math.sin(t*2+i))
    J=C(('crt',),lambda:bgimg(court)[380:572,320:1600].copy()); 
def bench_(P,t):
    z=P.c[2]; x0,y0=P.xy(330,380); D=C('crtS',lambda:two(lambda I:(lambda c:(rect(I,c,360,400,1200,170,(110,76,54),13,4),rect(I,c,330,380,1260,36,(150,106,76),11,5)))(Tx()),300,360,1620,590)); P(D,0,0,300,360,1.,1.)
    hit=max([math.exp(-max(0,t-k)*8)*(t>=k) for k in kn]); up=max([max(0,1-abs(t-k+.12)*7) for k in kn]); pr(P,gavel,900,372-90*up,.62,-.3+.7*up,mid=1); P(mh(t),80,80,1000,392-60*up,1.1,1.1)
    for i in range(9):                                                  # скамья подсудимых: жмутся, показывают вверх друг на друга
        x=330+i*158; b=5*math.sin(t*3+i); P(ball('DE' if i<5 else 'JP',dict(eo=1.1,eo2=1.1,ba=-.9,mc=-10.,mw=50.,px=.6*math.sin(t*1.4+i),py=-.5),(int(t*5)+i)%3,0),OX,OY_,x,800-b,.34,.34,.05*math.sin(t*2+i)); (P(mh(t),80,80,x+70,740-60*abs(math.sin(t*5+i)),.8,.8) if t>s.off(324)-3.6 and i%2 else None)
    F=C('crtF',lambda:two(lambda I:(lambda c:(rect(I,c,180,820,1560,30,(150,106,76),11,6),rect(I,c,200,850,1520,250,(116,80,58),13,7),[ink(c,[(x,856),(x,1078)],6,x,.02,.02,1,a=.6) for x in range(330,1700,130)],c.flush(I)))(Tx()),160,800,1760,1080)); P(F,0,0,160,800,1.,1.)
s.do(trial,0); s.do(bench_,0); s.shake=[(k,14) for k in kn]; s.cam=[(t0,960,360,1.6),(a+1.6,960,420,1.4),(a+5,960,560,1.0),(T,960,760,1.55)]; s.t=T; s.end(.1)
# --- 20. Джунгли
s=ch.stage(jungle,ground=900); t0=s.t0; s.say(325,gap=.3); s.say(326,gap=.4); s.say(327,gap=.4); T=s.t+.9; o=[s.on(n) for n in (325,326,327)]; s.put('JP',[(t0,960)],.60,y=[(t0,1010),(t0+.8,790),(o[1]-.2,790),(o[1]+.1,650),(s.off(326)+.2,790),(o[2]+2.6,790),(o[2]+3.2,700)],z=0,sh=0)
def jun(P,t):
    pr(P,bush,960,1000+3*math.sin(t*3),1.05,.02*math.sin(t*5)*(1+2*(o[1]<t<s.off(326)))); x,j,r,_=pose(s,'JP',t); y=key(s.A['JP']['y'],t)
    if t<o[1]-.2 or s.off(326)+.4<t<o[2]+2.: sw=70*math.sin(t*1.6); pr(P,binoc,960+sw*.4,y-RR*.62,.66,mid=1); [P(mh(t),80,80,960+sw*.4+sg*80,y-RR*.62+14,1.,1.) for sg in (-1,1)]
    elif t<s.off(326)+.4: P(mh(t),80,80,x+RR*.7,y-RR*1.2-50*abs(math.sin(t*10)),1.3,1.3)
YR=[1945,1950,1955,1960,1965,1970,1974]
def years(P,t):
    u=(t-o[0]-2.4)/(s.off(325)-o[0]-2.6); 
    if t<o[0]+1.6: return
    q=max(0,min(5.999,u*6)); i=int(q); v=q-i; k=.95; X,Y=420,560; pr(P,cal(YR[i+1] if v>0 else YR[i],'YEAR'),X,Y,k,.03*math.sin(t*2),name='yr%d'%(YR[min(6,i+1)] if v>0 else YR[i])); (pr(P,cal(YR[i],'YEAR'),X-560*v,Y-160*v+380*v*v,k,-v*2.4,name='yr%d'%YR[i]) if 0<v<.9 else None)
def boss(P,t):                                                          # старый командир прилетает
    v=(t-o[2]+.4)/1.7
    if v<0: return
    if v<1.5: fly(P,-300+1600*v,240+20*math.sin(t*3),.7,0,'jp')
    u=ez((v-.55)/.9); 
    if u>0: x=1500; y=930-900*(1-u); (pr(P,para,x,y-150,1.,.08*math.sin(t*3)) if u<1 else None); P.sh(x,935,RR*.5,10) if u>=1 else None; P(ball('JPO',dict(eo=.8,eo2=.8,ba=.3+.5*ch.talk('NAR',t),mc=-6.,mw=60.,px=-.7),int(t*5)%3),OX,OY_,x,y-RR*.54-4*math.sin(t*3),.56,.56,.04*math.sin(t*3)); pr(P,cane,x-120,y+6,.60); P(mh(t),80,80,x-108,y-100-(60*abs(math.sin(t*6)) if t>o[2]+2.4 and t<T-1 else 0),1.1,1.1)
def beard(I,c,p,sd): from_=__import__('cast'); HAT['JP'][1](I,c,p,sd); c.flush(I); q=from_._q(p,0); from_.pc(I,c,q,[(-110,110),(0,96),(110,110),(70,230),(0,280),(-70,230)],(240,240,238),10,sd+7)
HAT['JPO']=(HAT['JP'][0],beard)
s.do(jun,1); s.do(years,1); s.do(boss,1); s.feel('JP',t0,o[1],ba=.9,mc=-8); s.feel('JP',s.off(326),o[2]+2.4,px=.6,ba=.8); s.feel('JP',o[2]+2.4,99,px=.7,eo=1.25,eo2=1.25,ba=-.8,mc=-4,mw=50.); s.cam=[(t0,960,680,1.35),(o[0]+2.,960,660,1.3),(o[0]+3.,800,600,1.05),(s.off(325),820,600,1.08),(o[1]+.1,960,660,1.6),(o[2]-.1,960,560,1.0),(o[2]+2.4,1160,640,1.2),(T,1180,660,1.35)]; s.shake=[(o[1]+.1,12)]; s.t=T; s.end(.1)
# --- 21. Китай садится
s=ch.stage(dusk11,ground=930); t0=s.t0; s.wait(1.); s.say(328,gap=.2); T=s.t+2.4; o=s.on(328); f=s.off(328); s.put('CN',[(t0,700),(o+.3,860),(f,900)],.72,y=[(t0,930),(f+.3,930),(f+.6,980)])
def corner(P,t):                                                        # держит угол карты и наконец отпускает
    x=xof(s,'CN',t); g=f+.15; v=max(0,t-g); u=1-ez(v/1.1); X,Y=x+RR*.72*.9,(760 if v==0 else 760+260*min(1,(v/.6)**2)); M=C('mapc',lambda:cv2.resize(mview(*ll(112,34),.5),(960,540))); w=1500; q=np.float32([(0,0),(960,0),(0,540)]); d=np.float32([P.xy(X,Y+10*math.sin(t*5)*u),P.xy(X+w,Y+40+210*(1-u)),P.xy(X+30,Y+420)]); A=cv2.getAffineTransform(q,d); J=cv2.warpAffine(M,A,(W,H),flags=cv2.INTER_LINEAR); K=cv2.warpAffine(np.full((540,960),255,np.uint8),A,(W,H)); P.I[K>0]=J[K>0]; Z=np.int32([d[0],d[1],d[1]+d[2]-d[0],d[2]]); cv2.polylines(P.I,[Z],True,(44,34,42),int(10*P.c[2]),cv2.LINE_AA); P(mh(t),80,80,(X+4) if v==0 else x+RR*.72*.8,(Y+20) if v==0 else 900,1.6,1.6)
s.do(corner,1); s.do(lambda P,t:dust(P.I,*P.xy(900,985),(t-f-.6)/.7,3.) if f+.6<t<f+1.3 else None,1); s.feel('CN',t0,o,ba=-.7,eo=.6,eo2=.6,px=.3,mc=-10); s.feel('CN',f+.6,f+1.1,eo=1.,eo2=1.,ba=-.5,mc=0); s.feel('CN',f+1.1,99,eo=0.,eo2=0.,mc=20,ba=-.6); s.cam=[(t0,1040,620,1.1),(o+.4,940,680,1.4),(f,940,680,1.5),(f+.8,940,700,1.35),(T,940,640,1.1)]; s.t=T; s.end(.3)
ch.done()
if __name__=='__main__': main(ch)
