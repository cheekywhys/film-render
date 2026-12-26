# c8.py — глава 8 «Перелом» (207–239)
from sets8 import *
from fx import *
from c6 import OCD,FRZ,FRS
ch=Ch(8); mh=lambda t:mitt_spr(int(t*12)%3)
SKN=['Turkey','Sweden','Finland','Germany','Greece']; BK=[(20,46),(18,50),(18,54.6)]
E0=[(30.4,59.6),(31.6,57),(34,54.6),(36.6,51.6),(37.4,49.4),(37.6,47.2)]+BK
E1=[(30.4,59.6),(31.6,57),(34,54.6),(38.8,51.6),(43.8,48.8),(43.6,43.6)]+BK
E2=[(30.4,59.6),(31.6,57),(33.6,54),(35.4,51.),(38.2,48.8),(38.6,47)]+BK
E3=[(30.2,59.4),(30.6,56.4),(31.8,53.6),(32,51),(32.4,49),(33.4,46.6)]+BK
def blt(P,x0,y0,x1,y1,t,n=4): tracer(P,x0,y0,x1,y1,t,n)
def scroll(P,bg,off,y0=0):                                              # фон едет: плитка с зеркалом
    B=bgimg(bg); D=C(('mir',bg.__name__),lambda:np.hstack([B,B[:,::-1]])); D=np.hstack([D,D[:,:W]]) if ('w3',bg.__name__) not in SCR else SCR[('w3',bg.__name__)]; SCR[('w3',bg.__name__)]=D; cx,cy,z=P.c; o=off%(2*W); cv2.warpAffine(D,np.float32([[z,0,W/2-(cx+o)*z],[0,z,H/2-cy*z]]),(W,H),dst=P.I,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
SCR={}
def rider(P,q,w,t,x,y,k,r=0.,hat=1): p,b=face(q,w,t); P(ball(w,p,b,hat),OX,OY_,x,y-10*q.c.talk(w,t),k,k,r+.05*math.sin(t*6))
# --- 1. Карта: Германия катится на юг
m=ch.map([(0,34,51,1.5)]); t0=m.t0; m.wait(.5); m.say(207,gap=.3); a=m.on(207); m.say(208,gap=.5); h=m.on(208)
m.OC=[('c','DE',OCD,-9,.01),('p','DE',[(t0-9,FRZ)],FRS),('p','DE',[(t0,E0),(a+1.,E0),(m.off(207),E1),(h+9,E1)],SKN)]
m.put('DE',[(t0,(29,51)),(a,(31,50.6)),(a+1.2,(34,49.6)),(a+2.4,(38,46.4)),(a+4.,(40.6,47.6)),(h,(42.4,48.4))],.44); m.AR=[('DE',[(37,48.6),(39.6,46.6),(43.2,44.4)],a+1.1,1.4,46),('DE',[(37.6,50),(41,49.6),(44,48.8)],a+2.9,1.4,46)]
def oilpr(P,t): X=P.xy(*ll(44.6,43.6)); u=ez((t-a-.8)/.3); (warp(P.I,spr('oilt8',oilb,840,390,1080,820),120,420,X[0],X[1]+10,.42*u,.42*u,.05*math.sin(t*9)) if u>.03 else None); u=ez((t-a-2.7)/.35); X=P.xy(*ll(45.2,48.8)); (warp(P.I,spr('cityb',cityb,760,400,1160,780),200,370,X[0],X[1],.50*u*(1+.25*max(0,1-abs(t-h-.2)*3)),.50*u*(1+.25*max(0,1-abs(t-h-.2)*3)),0) if u>.03 else None)
def oilb(I): c=Tx(); shape(I,c,[(870,560),(1050,560),(1050,800),(870,800)],(64,60,70),12,3); [ink(c,[(870,y),(1050,y)],8,y,.02,.02,1,col=(.6,.55,.6)) for y in (620,740)]; c.flush(I); txt(I,'OIL',960,692,74,3,(.98,.86,.4))
def cityb(I): c=Tx(); [shape(I,c,[(x,760),(x,760-g),(x+66,760-g),(x+66,760)],cc,10,x) for x,g,cc in ((790,190,(214,170,140)),(862,280,(196,190,196)),(934,230,(224,196,150)),(1006,300,(206,160,146)),(1078,170,(190,196,200)))]; [rect(I,c,x+18,760-g+30+j*56,28,28,(70,66,86),5,x+j) for x,g in ((790,190),(862,280),(934,230),(1006,300),(1078,170)) for j in range((g-40)//56)]; c.flush(I)
m.do(oilpr,0); m.feel('DE',a,99,ba=.6,eo=1.1,px=.7,mc=26); m.do(lambda P,t:[tank(P,*[ll(*(q))[i] for i in (0,1)],.12,t,'de') for q in ((33+min(9,max(0,(t-a-1.2)*2.2))*.9,51.4-min(9,max(0,(t-a-1.2)*2.2))*.24),(32+min(9,max(0,(t-a-1.2)*2.2))*.9,49.0-min(9,max(0,(t-a-1.2)*2.2))*.05))],0)
m.mc=[(t0,31,51,1.4),(a+1.2,35,49,1.7),(m.off(207),41.6,48,1.95),(h+.3,44.6,48.9,2.8),(m.t+.6,45,49,3.6)]; m.shake=[(h,30)]; m.end(.5)
# --- 2. Улицы, дома, лестницы
s=ch.stage(stalwide); t0=s.t0; s.say(209,gap=.3); T=s.t; r_=np.random.RandomState(4)
def fight(P,t):
    for i in range(4): x0=(20+i*40,1900-i*40)[i%2]; v=(t-t0)*34; tank(P,(x0+v) if i%2==0 else (x0-v),880+i*30,.42+.05*i,t,('su','de')[i%2],1,i%2==0)
    for i,(x,y,w,f) in enumerate(((420,930,'SU',1),(640,960,'SU',1),(1290,930,'DE',-1),(1500,964,'DE',-1),(240,980,'SU',1),(1690,990,'DE',-1))):
        X=x+f*60*math.sin(t*1.3+i*2); j=60*abs(math.sin(t*4.2+i)); P.sh(X,y+4,RR*.3,8); P(ball(w,dict(eo=1.1,eo2=1.1,ba=1.,mc=-10,mw=80.,px=.7*f),int(t*8+i)%3),OX,OY_,X,y-RR*.33-j,.36,.36,.16*f+.1*math.sin(t*8+i)); (blt(P,X+f*90,y-70-j,X+f*560,y-90,t+i*.1,3) if math.sin(t*3+i*1.7)>.1 else None)
s.do(fight,1); s.do(booms([(t0+.3+i*.42,r_.uniform(120,1800),r_.uniform(640,900)) for i in range(16)],1.2),1); s.shake=[(t0+.3+i*.84,16) for i in range(7)]; s.do(lambda P,t:[smoke(P.I,*P.xy(x,y),3.4*P.c[2],t*.7,i,6) for i,(x,y) in enumerate(((330,520),(980,500),(1610,540)))],0); s.cam=[(t0,960,560,1.0),(s.on(209)+2.4,960,640,1.25),(T,1000,600,2.3)]; s.end(.05)
# --- 3. Кухня и ванная
s=ch.stage(stal,ground=868); t0=s.t0; s.wait(.5); s.say(210,gap=.3); s.say(211,gap=.35); b=s.t; s.wait(1.5); s.say(212,gap=.2); s.say(213,gap=.45); s.wait(.5); T=s.t; o0,o1,o2,o3=[s.on(n) for n in (210,211,212,213)]
s.put('DE',[(t0,980),(t0+.4,700),(o0+1,720),(o1,620),(b,820),(b+.5,640),(b+1.,820),(o2,800),(o2+.5,760),(o2+1.,810),(T,790)],.62); s.put('SU',[(t0,1130),(o1-.2,1130),(o1+.4,1210),(b,1100),(b+.5,1300),(b+1.,1110),(o3-.4,1290)],.62)
def pan(I): c=Tx(); shape(I,c,el(900,560,110,34,28).tolist()[:-1],(70,66,74),12,3,4); ink(c,[(1005,556),(1190,520)],34,3,.02,.02,1,col=LK); ink(c,[(1005,556),(1190,520)],20,3,.02,.02,1,col=(.35,.33,.37)); c.flush(I)
def plunger(I): c=Tx(); ink(c,[(960,760),(960,480)],26,3,.02,.02,1,col=LK); ink(c,[(960,760),(960,480)],14,3,.02,.02,1,col=(.78,.58,.36)); c.flush(I); shape(I,c,smooth([(880,480),(890,410),(960,380),(1030,410),(1040,480),(880,480)],6).tolist(),(206,70,60),12,4)
def plate_(I): c=Tx(); shape(I,c,el(960,540,60,20,28).tolist()[:-1],(250,250,246),9,3,4)
def weap(P,t):
    x=xof(s,'DE',t); j=pose(s,'DE',t)[1]*.6; y=660-90*(o0-.2<t<o0+2.2)-j; P(mh(t),80,80,x+RR*.60,y,1.2,1.2); pr(P,pan,x+RR*.60+40,y-20,.62,-.5+.5*math.sin(t*9)*(t<o2),mid=1)
    x=xof(s,'SU',t); j=pose(s,'SU',t)[1]*.6; y=680-110*(o1-.2<t<o1+2.2)-j; P(mh(t),80,80,x-RR*.60,y,1.2,1.2); pr(P,plunger,x-RR*.60,y-70,.60,.4*math.sin(t*8)*(t<b+1.4),mid=1)
FL=[(b-.1+i*.17,i) for i in range(9)]
def brawl(P,t):                                                         # тарелки и мыло летят через дыру в стене
    for a_,i in FL:
        v=(t-a_)/.55
        if 0<v<1.: L=i%2; x=(820+440*v) if L else (1180-440*v); y=560-180*math.sin(v*3.14)+40*(i%3); pr(P,plate_ if L else soap,x,y,.9,v*9,mid=1)
        if 1<=v<1.7: [cv2.circle(P.I,tuple(int(q) for q in P.xy((1260 if i%2 else 740)+math.cos(k*1.3)*220*(v-1),560+40*(i%3)+math.sin(k*1.3)*120*(v-1)+300*(v-1)**2)),int(8*P.c[2]),(236,246,250),-1,cv2.LINE_AA) for k in range(7)]
def soap(I): c=Tx(); shape(I,c,[(910,510),(1010,510),(1010,570),(910,570)],(250,190,206),9,3,8)
def hole(I): c=Tx(); shape(I,c,[(930,420),(1010,390),(1040,470),(1016,560),(1030,640),(960,690),(910,620),(926,540),(900,480)],(70,56,62),12,3)
s.do(lambda P,t:pr(P,hole,966,700,1.),0); s.do(weap,1); s.do(brawl,1); s.do(lambda P,t:[cv2.circle(P.I,tuple(int(q) for q in P.xy(x,190+((t*1.4+i*.37)%1)**2*660)),int((3+i%4)*P.c[2]),(190,206,214),-1,cv2.LINE_AA) for i,x in enumerate(range(330,1610,90))],0)
s.do(lambda P,t:pr(P,plunger,1,1,.01),0) if 0 else None; s.do(booms([(t0+.05,966,540),(b+.6,300,960),(b+1.2,1660,960)],1.1),1); s.shake=[(t0+.05,30),(b+.1,14),(b+.6,24),(b+1.2,20)]
s.feel('DE',b-.1,o2,ba=1.,mc=-14,eo=1.2,eo2=1.2,px=.8,mo=30.,teeth=1.); s.feel('SU',b-.1,o2,ba=1.,mc=16,eo=1.1,px=-.8); s.feel('DE',o2,99,px=.4,cheek=.5); s.feel('SU',o3-.5,99,px=-.7,eo=.6,eo2=.6,mc=30,ba=.3)
s.cam=[(t0,960,540,1.0),(o0-.1,720,580,1.5),(o0+1.6,720,580,1.55),(o1-.1,1240,580,1.5),(o1+1.5,1240,580,1.55),(b,960,560,1.1),(o2-.2,960,560,1.12),(o2+.1,740,600,1.6),(o3-.2,750,600,1.65),(o3+.1,1240,600,1.6),(T,1240,600,1.8)]; s.end(.9)
# --- 4. Улыбка гаснет
s=ch.stage(stalwide,ground=1000); t0=s.t0; s.wait(.8); s.say(214,gap=.3); T=s.t+.6
def helms(P,t):                                                         # каски на снегу — появляются одна за другой, их заносит
    r=np.random.RandomState(5)
    for i in range(44): y=880+190*(i/44)**1.2; k=.16+.22*(y-880)/190; x=r.uniform(60,1860); u=ez((t-t0-.6-i*.19)/.6); (pr(P,(helmetp,helmde)[i%2],x,y+6,k*u,(r.rand()-.5)*.5) if u>.05 else None)
def helmde(I): c=Tx(); shape(I,c,smooth([(820,640),(810,600),(846,560),(850,500),(900,440),(960,428),(1020,440),(1070,500),(1074,560),(1110,600),(1100,640),(1010,606),(910,606),(820,640)],6).tolist(),(104,110,104),12,3)
s.do(helms,1); s.do(snow(190,1.3),2); s.do(lambda P,t:[smoke(P.I,*P.xy(x,y),2.6*P.c[2],t*.4,i,6,(96,94,104)) for i,(x,y) in enumerate(((330,520),(980,500),(1610,540)))],0); s.cam=[(t0,960,900,1.9),(t0+2.5,960,860,1.7),(T,960,540,1.0)]; tint(s,(1.0,.95,.92)); s.end(.8)
# --- 5. Клещи
m=ch.map([(0,43,49.4,2.2)]); t0=m.t0; m.say(215,gap=.3); a=m.on(215); c_=a+3.6; m.say(216,gap=.7); T=m.t; g=m.on(216)
RG=lambda t:[(39.9,48.7),(42,49.6),(44,49.6),(45,48.8),(44,47.9),(42,47.9)]
m.OC=[('c','DE',OCD,-9,.01),('p','DE',[(t0-9,FRZ)],FRS),('p','DE',[(t0,E1),(a+1.4,E1),(c_+1,E2)],SKN),('p','DE',[(a+.9,[(41.4,48.8),(42.6,49.8),(44.2,49.8),(45.2,48.8),(44,47.7),(42.4,47.7)]),(g-.4,[(42.2,48.8),(42.8,49.5),(44,49.5),(44.9,48.8),(44,48),(42.8,48)]),(T+1,[(42.7,48.8),(43,49.2),(43.9,49.2),(44.5,48.8),(43.9,48.3),(43,48.3)])],SKN)]
m.put('DE',[(t0,(43.6,48.5)),(c_,(43.6,48.5)),(c_+.3,(42.5,48.6)),(c_+.6,(43.9,48.8)),(c_+.9,(43.2,49.)),(g-.2,(43.5,48.45))],.24); m.put('SU',[(t0,(50.6,50.9)),(c_,(49.4,50.4))],.40); m.AR=[('SU',[(43.4,51.6),(42,50.4),(41.6,49.2),(42.1,48.7)],a+1.2,2.3,70),('SU',[(46.6,47.2),(44.6,47.3),(43,47.8),(42.3,48.5)],a+1.5,2.2,70)]
m.shake=[(c_+.2,40)]; m.feel('DE',t0,a+1.,mc=22,ba=.6); m.feel('DE',a+1.,c_,px=-.8,eo=1.2,eo2=1.2,ba=-.4,mc=-4); m.feel('DE',c_,g,ba=-1.,eo=1.3,eo2=1.3,mo=40.,teeth=1.); m.feel('SU',c_,99,mc=26,px=-.8,ba=.8); m.do(snow(120,1.2),2)
m.do(burn([(42,49.9),(44.6,49.9),(44.8,47.7),(42.2,47.6)],c_+.4,.2,.7),0); m.mc=[(t0,44.6,49.4,2.1),(c_,44.8,49.2,2.5),(g-.2,44.4,49,3.0),(T+.5,43.8,48.9,3.6)]; m.end(.6)
# --- 6. Подарок
s=ch.stage(cellar); t0=s.t0; s.say(217,gap=.5); s.say(218,gap=.7); a=s.on(217); T=s.t; g0,g1=a+2.0,a+4.2; e=s.on(218)
def lampc(P,t): an=.16*math.sin(t*1.9); P(prop(lamp)[0],prop(lamp)[1],0,960,-40,1.1,1.1,an)
def desk(P,t):
    pr(P,capgen,700,764,.80,.03*math.sin(t*13)*(t>g0+.75)*(t<g0+1.2))
    v=(t-g0)/.8                                                         # подарок спускается на парашюте
    if v>0: u=min(1,v); y=766-820*(1-u)**1; X=1110+70*math.sin(t*2.4)*(1-u); (pr(P,para,X,y-170,.9,.1*math.sin(t*2.4)*(1-u)) if u<1 else pr(P,para,1240,800+20,.9,1.2,0,.35*max(.3,1-(v-1)*2)) if v<1.8 else None); (pr(P,giftbox,X,y,.86*(1+.12*max(0,math.sin((v-1)*9))*math.exp(-max(0,v-1)*3)*(v>1))) if t<g1 else pr(P,boxop,X,y,.86))
    u=ez((t-g1)/.45)
    if u>0 and t<e+1.: yy_=700-190*u-22*math.sin(min(1,u)*math.pi)+3*math.sin(t*3); K_=P.I[int(P.xy(0,626)[1]):].copy(); pr(P,baton,1022,yy_,.95,-.82+.07*math.sin(t*2.2),mid=1); P.I[int(P.xy(0,626)[1]):]=K_; [cv2.line(P.I,tuple(int(q) for q in P.xy(1030+math.cos(q_)*150,yy_+math.sin(q_)*110)),tuple(int(q) for q in P.xy(1030+math.cos(q_)*(190+20*math.sin(t*8)),yy_+math.sin(q_)*150)),(120,220,255),int(7*P.c[2]),cv2.LINE_AA) for q_ in np.linspace(0,6.283,13)[:-1]+t*.4]
    elif t>=e+1.: pr(P,baton,1022,510+min(1,(t-e-1)/.4)**2*450,.95,-.82+(t-e-1)*5,mid=1) if t<e+1.4 else pr(P,baton,1180,980,.95,.1,mid=1)
    u=ez((t-e+.1)/.5)
    if u>0: pr(P,whiteflag,1000,1230-330*u,1.25,.10*math.sin(t*3.4)*u); P(mh(t),80,80,866,1190-330*u,1.5,1.5)
def para(I): c=Tx(); shape(I,c,smooth([(800,520),(830,400),(960,340),(1090,400),(1120,520),(1040,500),(960,520),(880,500),(800,520)],6).tolist(),(240,236,226),12,3); [ink(c,[(x,512),(960,700)],5,x,.02,.02,1,col=LK) for x in (806,880,1040,1114)]; c.flush(I)
def boxop(I): c=Tx(); rect(I,c,850,520,220,180,(60,70,110),12,3); rect(I,c,940,520,40,180,(220,190,90),8,5); shape(I,c,[(1080,560),(1330,600),(1322,650),(1072,612)],(80,92,140),11,4); shape(I,c,el(960,522,104,14,24).tolist()[:-1],(30,28,40),7,6,3)
s.do(lampc,0); s.do(desk,1); s.do(lambda P,t:[cv2.circle(P.I,tuple(int(q) for q in P.xy(200+i*83,((t*.5+i*.29)%1)**1.6*900)),int((2+i%4)*P.c[2]),(150,160,176),-1,cv2.LINE_AA) for i in range(20)],1); s.shake=[(a+.3,14),(a+3.1,10),(a+7,14)]
s.cam=[(t0,720,680,1.7),(g0-.2,760,660,1.6),(g0+.5,960,560,1.15),(g1-.2,1080,640,1.5),(g1+1.6,1090,520,1.8),(a+9.5,800,640,1.45),(e-.2,820,640,1.5),(e+.6,900,620,1.15),(T,900,620,1.1)]; s.end(.6)
# --- 7. Колонна в снегу
s=ch.stage(snowfield); t0=s.t0; s.wait(.6); s.say(219,gap=.2); s.wait(1.0); T=s.t; v0=s.on(219)+2.2; N_=96; r=np.random.RandomState(12); ord_=r.permutation(N_); L_=[(i,r.rand(),r.rand()) for i in range(N_)]
def column(P,t):
    for i,a_,b_ in L_:                                                  # змейка уходит к горизонту
        d=(i/N_*1.0+.02-(t-t0)*.004)%1; u=d**1.7; y=575+430*u; x=960+(720*math.sin(d*5.2+.4))*(.12+.88*u)+(a_-.5)*120*u; k=.03+.17*u
        q=ord_[i]; go=v0+q*.03; al=1-ez((t-go)/1.2) if q<N_-6 else 1.
        if al<=.03: continue
        S_=ball('GREY',dict(eo=.6,eo2=.6,ba=-.8,mc=-10.,mw=50.,px=0.,py=.5),(int(t*5)+i)%3); yy=y-RR*.9*k-abs(math.sin(t*3+i*1.3))*26*k
        if al>=.98: P.sh(x,y,RR*.8*k,14*k); P(S_,OX,OY_,x,yy,k,k,.10*math.sin(t*3+i*1.3))
        else: J=P.I.copy(); Pt(J,*P.c)(S_,OX,OY_,x,yy,k,k,.1*math.sin(t*3+i*1.3)); X,Y=P.xy(x,yy); R_=int(RR*1.7*k*P.c[2])+4; x0,x1,y0,y1=max(0,int(X)-R_),min(W,int(X)+R_),max(0,int(Y)-R_),min(H,int(Y)+R_); (P.I.__setitem__((slice(y0,y1),slice(x0,x1)),cv2.addWeighted(J[y0:y1,x0:x1],al,P.I[y0:y1,x0:x1],1-al,0)) if x1>x0 and y1>y0 else None)
def f_grey(I,m,p,sd,c): wash(I,m,(172,170,176),1,.14,.1)
HAT['GREY']=(f_grey,S.flat((104,104,112)))
s.do(column,1); s.do(snow(230,1.7),2); s.cam=[(t0,900,820,1.45),(v0,960,640,1.12),(T,960,600,1.0)]; tint(s,(1.0,.94,.90)); s.end(.4)
# --- 8. Пустыня: Британия тоже побеждает
s=ch.stage(desert); t0=s.t0; s.wait(.7); s.say(220,gap=.4); T=s.t; HATC=dict(hat=cork); s.put('GB',[(t0,1100)],.0001,in_=1e9,hat=cork)
def chase(P,t):
    scroll(P,desert2,(t-t0)*520); X_,Y_=P.xy(1620,150); cv2.circle(P.I,(int(X_),int(Y_)),int(88*P.c[2]),(206,248,255),-1,cv2.LINE_AA); bx=640; by=880+9*math.sin(t*9)
    for i in range(3): X=1500+i*150+40*math.sin(t*1.3+i); tank(P,X,740-i*24,.34-.05*i,t,'de',1,0); dust(P.I,*P.xy(X-110,735-i*24),(t*1.7+i*.3)%1,.9)
    p,b=face(s,'GB',t); 
    if t>s.on(220)+1.6: p['px']=-.1
    P(ball('GB',p,b,cork),OX,OY_,bx,by-285-12*ch.talk('GB',t),.56,.56,.05*math.sin(t*9)); tankgb(P,bx,by,.98,t); [dust(P.I,*P.xy(bx-330-i*30,by+20),(t*2.2+i*.33)%1,2.) for i in range(3)]
    X=bx+225; Y=by-300+14*math.sin(t*9+1); P(mh(t),80,80,X-34,Y+16,1.2,1.2); pr(P,teacup,X,Y+40,.40,.10*math.sin(t*9)); [cv2.circle(P.I,tuple(int(q) for q in P.xy(X+10+30*v+k*12,Y-40-90*math.sin(v*3.1)+k*8)),int(6*P.c[2]),(54,96,160),-1,cv2.LINE_AA) for k in range(3) for v in [((t*1.5+k*.1)%1)] ]
    if int((t-t0)/1.1)!=int((t-t0-.09)/1.1) and t>t0+.6: X_,Y_=P.xy(bx+300,by-190); cv2.circle(P.I,(int(X_),int(Y_)),int(60*P.c[2]),(90,200,255),-1,cv2.LINE_AA); cv2.circle(P.I,(int(X_),int(Y_)),int(34*P.c[2]),(220,250,255),-1,cv2.LINE_AA)
def tankgb(P,x,y,k,t): B=C(('tankgb',),lambda:two(lambda I:(S.tankside((222,196,140),(222,196,140))(I),wash(I,mask(el(960,456,46,42)),(222,196,140),1,0),wash(I,mask(el(960,456,36,36,40)),(40,64,140),1,0),wash(I,mask(el(960,456,24,24,40)),(250,246,238),1,0),wash(I,mask(el(960,456,12,12,30)),(206,42,54),1,0)),660,380,1360,720)); P.sh(x,y,250*k,20*k); P(B,350,325,x,y-3*abs(math.sin(t*15))*k,k,k,.014*math.sin(t*11))
s.do(chase,0); s.do(booms([(t0+1.1*i+.45,1500+(-1)**i*190,760) for i in range(1,8)],.9),1); s.cam=[(t0,960,560,1.0),(s.on(220)-.1,900,600,1.1),(s.on(220)+1.4,780,600,1.35),(T,740,600,1.55)]; s.end(.35)
# --- 9. Эль-Аламейн, острова, Волга
m=ch.map([(0,29,31,1.4)]); t0=m.t0; m.say(221,gap=.2); a=m.on(221); T=m.t
m.OC=[('c','DE',OCD,-9,.01),('p','DE',[(t0-9,FRZ)],FRS),('p','DE',[(t0-1,E1),(a+7,E1),(T+1,E2)],SKN)]
m.put('GB',[(t0,(30.6,30.2)),(a+.6,(30.2,30.4)),(a+3.6,(20.6,31.))],.48,hat=cork); m.put('DE',[(t0,(27.4,31.)),(a+.5,(25.4,31)),(a+3.4,(11.4,32.4))],.40); m.put('US',[(t0,(163.4,-11.5))],.46); m.put('JP',[(t0,(158.6,-7.4)),(a+5.6,(158.6,-7.4)),(a+6.4,(153.6,-4.6))],.40); m.put('SU',[(t0,(46.6,49.6)),(a+7.2,(46.4,49.6)),(T,(42.6,49.6))],.52)
m.AR=[('GB',[(29,30.6),(25,31.6),(20,31.4),(16,31)],a+.5,2.2,60),('US',[(166,-14),(163,-11),(160.2,-9)],a+4.9,1.,56),('SU',[(48,49.8),(44,49.6),(40,49)],a+6.9,1.4,66)]
m.feel('DE',a+.8,99,ba=-.9,eo=1.3,eo2=1.3,px=.8,mo=36.,teeth=1.); m.feel('JP',a+5.4,99,ba=-.9,eo=1.3,eo2=1.3,mo=36.); m.feel('GB',t0,99,ba=.5,mc=20,px=-.7); m.feel('US',t0,99,ba=.6,mc=26,px=-.6); m.feel('SU',t0,99,ba=.9,px=-.7)
m.do(burn([(26,31.2),(22,32.2),(18,31),(160.4,-8.8),(157.6,-7.6),(43.6,48.6)],a+1.,.5,.8),0); m.mc=[(t0,29,31,1.7),(a+.8,28,31.4,1.5),(a+3.4,18,32,1.3),(a+4.7,160,-9.4,1.5),(a+6.4,159,-9,1.7),(a+7.6,44.6,49.4,1.9),(T+.4,43.4,49.4,2.3)]; m.end(.4)
# --- 10. Шелест над окопом
s=ch.stage(trench,ground=896); t0=s.t0; s.wait(1.6); s.say(222,gap=.2); T=s.t; s.put('DE',[(t0,960)],.62,sh=1); q0=s.on(222)
def shadow(P,t):                                                        # чёрная тень скользит по звёздам
    for i,(a_,y) in enumerate(((t0+.3,250),(q0+.4,190))):
        v=(t-a_)/2.0
        if 0<v<1: P(sil(),280,175,-300+2500*v,y+30*math.sin(v*5),.72,.72,.05)
def sil(): return C(('bipsil',),lambda:(lambda A:(A.__setitem__((slice(None),slice(None),slice(0,3)),(np.array((40,24,20))*(A[...,3:]/255.)).astype(A.dtype)),A)[1])(two(biplane,640,380,1210,740).copy()))
def zzz(P,t):
    if t<t0+1.: [cv2.putText(P.I,'z',tuple(int(q) for q in P.xy(1090+v*120,640-v*150)),cv2.FONT_HERSHEY_DUPLEX,(1.+v)*P.c[2],(250,240,230),3,cv2.LINE_AA) for v in [((t*.8+k*.33)%1) for k in range(3)]]
def lips(P,t): P(prop(front8)[0],prop(front8)[1],0,960,852,1.,1.)
def front8(I): c=Tx(); shape(I,c,[(560,880),(1360,880),(1440,1080),(480,1080)],(60,52,50),12,3); c.flush(I)
def blank(P,t): x=960; pr(P,blk,x,930,.92,0,0,.92*(1+.03*math.sin(t*2)))
def blk(I): c=Tx(); shape(I,c,smooth([(760,700),(860,640),(960,630),(1060,640),(1160,700),(1180,800),(740,800),(760,700)],6).tolist(),(110,112,96),12,3); [ink(c,[(840+i*80,650),(830+i*84,794)],6,i,.05,.05,1,a=.5) for i in range(4)]; c.flush(I)
s.do(shadow,0); s.do(lips,1); s.do(blank,1); s.do(zzz,1); s.feel('DE',t0,t0+1.05,eo=0.,eo2=0.,mc=10,ba=-.2); s.feel('DE',t0+1.05,99,ba=-.9,eo=1.3,eo2=1.3,py=-.8,ps=.6,px=lambda:0) if 0 else s.feel('DE',t0+1.05,99,ba=-.9,eo=1.3,eo2=1.3,py=-.8,ps=.6); s.cam=[(t0,960,700,1.5),(t0+1.,960,680,1.45),(q0,960,640,1.35),(T,960,600,1.2)]; s.end(.5)
# --- 11. Ночные ведьмы
s=ch.stage(moonsky); t0=s.t0; s.say(223,gap=.2); a=s.on(223); s.say(224,gap=.5); wt=s.on(224); s.say(225,gap=.6); s.say(226,gap=.4); T=s.t; s.put('SU',[(t0,300)],.0001,in_=1e9); s.put('DE',[(t0,960)],.0001,in_=1e9); gl=a+7.2
PM=[('GIRL',-.1),('WM1',.2),('WM3',.1),('WM2',0)]
def bip(P,x,y,k,t,w,r=0.,on=1,p=None,hat=pilotk):
    c0,s0=math.cos(r),math.sin(r); f=lambda dx,dy:(x+(dx*c0-dy*s0)*k,y+(dx*s0+dy*c0)*k); d=dict(eo=1.,eo2=1.,ba=.5,mc=20.,mw=70.,px=.6,py=.1); b=(int(t*8)+ord(w[0]))%3
    if w=='SU': d,b=face(s,'SU',t); d['px']=.2
    d.update(p or {}); X,Y=f(-105,-122-(18*ch.talk('SU',t) if w=='SU' else 0)); P(ball(w,d,b,hat),OX,OY_,X,Y,.36*k,.36*k,r); pr(P,biplane,x,y,k,r,mid=1)
    X,Y=f(-62,-92); A=f(-150,-60); P(prop(scarf)[0],prop(scarf)[1]*2,20,*f(-140,-80),.5*k,.5*k*(1+.3*math.sin(t*14)),r+.10*math.sin(t*11))
    if on: spin(P,x,y-4*k,k,r,0,ord(w[1]))
    else: X,Y=P.xy(*f(288,0)); q=P.c[2]*k; cv2.line(P.I,(int(X+20*q),int(Y-80*q)),(int(X-20*q),int(Y+80*q)),(50,40,46),max(2,int(12*q)),cv2.LINE_AA)
def scarf(I): c=Tx(); shape(I,c,smooth([(1000,520),(900,500),(820,530),(740,506),(746,560),(820,580),(900,552),(1000,560)],6).tolist(),(214,66,66),9,3)
def beamsn(P,t,x0s=(260,1640),k=.20):
    J=P.I.copy()
    for i,x in enumerate(x0s): an=-1.57+.55*math.sin(t*.9+i*2.2); X,Y=P.xy(x,1200); L=1700*P.c[2]; cv2.fillPoly(J,[np.int32([(X-20,Y),(X+20,Y),(X+math.cos(an+.07)*L,Y+math.sin(an+.07)*L),(X+math.cos(an-.07)*L,Y+math.sin(an-.07)*L)])],(210,236,246),cv2.LINE_AA)
    P.I[:]=cv2.addWeighted(J,k,P.I,1-k,0)
def wit(P,t):
    if t<wt-.35:                                                        # полк в лунном свете: моторы стихают, снижаются
        rush(P,t,.9 if t<gl else .55,(0,1)); g=ez((t-gl)/1.2)
        for i,(dx,dy,k,w) in enumerate(((560,-210,.52,'WM1'),(-560,-110,.60,'WM3'),(0,30,1.05,'GIRL'))): bip(P,960+dx+40*math.sin(t*1.1+i)+(-900*(1-ez((t-t0+.2-i*.3)/1.6))),500+dy+24*math.sin(t*1.7+i*1.3)+150*g*(t-gl)*.35*(t>gl),k,t,w,.05*math.sin(t*1.3+i)+.14*g,t<gl+.3,dict(py=.4) if t>gl else None)
        streaks(P,t,10,.8)
    elif t<s.on(225)-.5:                                                # окоп: «Ведьмы!»
        z=P.c; J=bgimg(trench); cv2.warpAffine(J,np.float32([[z[2],0,W/2-z[0]*z[2]],[0,z[2],H/2-z[1]*z[2]]]),(W,H),dst=P.I,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        for i in range(3): v=(t-wt+.35)*.85+i*.2; P(sil(),280,175,-200+2000*v-i*160,230+i*70,.62,.62,.05)
        for i in range(5):
            v=(t-wt-.05-i*.2)/.6
            if 0<v<1: P(prop(S.bomb)[0],50,100,(300,1560,520,1400,240)[i],250+v*v*430,.42,.42,0)
        p,b=face(s,'DE',t); x=960+300*math.sin((t-wt)*7); P(ball('DE',p,b),OX,OY_,x,700-60*abs(math.sin(t*11)),.60,.60,.3*math.cos((t-wt)*7)); lips(P,t); booms([(wt+.65+i*.2,(300,1560,520,1400,240)[i],690) for i in range(5)],1.3)(P,t)
    else:
        rush(P,t,1.2,(0,1))
        for i in range(5): bip(P,960+(i-2)*0+((-620,-330,330,640,0)[i])+30*math.sin(t*1.2+i),360+(-150,40,-60,90,-230)[i]+20*math.sin(t*1.6+i),(.36,.42,.40,.36,.30)[i],t,('WM1','WM3','GIRL','WM2','WM1')[i],.05*math.sin(t*1.4+i)) if t>s.on(226)-.6 else None
        u=ez((t-s.on(226)+.3)/1.2); lp=0.; q=(t-s.on(225)-1.)/1.; lp=6.283*ez(q) if 0<q<1 else 0
        bip(P,900+120*math.sin(t*.9)-(1-ez((t-s.on(225)+.5)/.6))*1300-120*u,560+30*math.sin(t*1.7)+200*u,1.25-.35*u,t,'SU',.06*math.sin(t*1.5)-lp*0,1); streaks(P,t,18,1.)
        beamsn(P,t) if t>s.on(226) else None
        if t>s.on(226): booms([(s.on(226)+.8+i*.55,(300,1500,760,1700,1180,460)[i%6],(260,240,820,560,170,700)[i%6]) for i in range(16)],.55)(P,t)
s.do(wit,0); s.shake=[(wt+.65+i*.2,20) for i in range(5)]; s.feel('DE',t0,99,ba=-1.,eo=1.4,eo2=1.4,ps=.5,py=-.7); s.cam=[(t0,960,540,1.0),(a+3,960,540,1.12),(gl,960,540,1.05),(wt-.36,980,640,1.35),(wt-.34,960,640,1.1),(s.on(225)-.51,960,640,1.2),(s.on(225)-.49,960,540,1.0),(s.on(225)+.6,900,500,1.45),(s.off(225),900,500,1.55),(s.on(226)+.8,960,520,1.0),(T,960,500,1.08)]; s.end(.5)
# --- 12. Курск
s=ch.stage(kursk); t0=s.t0; s.say(227,gap=.3); a=s.on(227); T=a+6.0; s.t=T; r_=np.random.RandomState(7)
def armies(P,t):
    for R in range(6):
        y=560+R*R*13+R*22; k=.10+.085*R; n=(7,6,5,3,2,1)[R]
        for i in range(n):
            v=(t-t0)*(26+16*R); x0=960-(250+R*60)-(n-1-i)*(130+70*R)*.9; stp=min(v,150+20*R); tank(P,x0+stp*.9-120,y,k,t+i,'de',1 if v<150+20*R else .4); x1=960+(250+R*60)+i*(130+70*R)*.9; tank(P,x1-stp*.9+120,y+8,k,t+i*.7,'su',1 if v<150+20*R else .4,1)
        if R%2==0: tracer(P,700-R*70,y-60*k*3,1220+R*70,y-60*k*3,t+R*.2,3); tracer(P,1220+R*70,y-80*k*3,700-R*70,y-80*k*3,t+R*.3+.5,3)
s.do(armies,0); s.do(booms([(t0+1.+i*.22,r_.uniform(300,1650),r_.uniform(560,900)) for i in range(28)],.85),1); s.shake=[(t0+1.+i*.66,13) for i in range(9)]; s.cam=[(t0,960,620,1.5),(t0+2.4,960,540,1.0),(T,960,600,1.3)]; s.end(.0)
# --- 13. Только назад
m=ch.map([(0,34,50.6,1.5)]); t0=m.t0; m.t=ch.V.off(227)+.3 if hasattr(ch.V,'off') else m.t0+6; T=m.t; m.n=[227]
m.OC=[('c','DE',OCD,-9,.01),('p','DE',[(t0-9,FRZ)],FRS),('p','DE',[(t0,E0),(t0+.6,E0),(T+.4,E3)],SKN)]; m.put('DE',[(t0,(34.6,50.8)),(t0+.6,(34.6,50.8)),(T+.4,(28.6,50.6))],.46); m.put('SU',[(t0,(45,52.6)),(t0+.6,(44.4,52.6)),(T+.4,(37.4,52.2))],.50)
m.AR=[('SU',[(39.6,54),(36,53.6),(32.4,53.4)],t0+.6,2.,60),('SU',[(39.8,50),(36.6,49.6),(32.8,49.6)],t0+1.,2.,60)]; m.feel('DE',t0,99,ba=-.8,eo=1.2,eo2=1.2,px=.8,mc=-10,mw=50.); m.feel('SU',t0,99,ba=1.,px=-.8,mc=10); m.do(burn([(36.2,51.7),(34.6,49.8),(33,52),(31.4,50.6)],t0+.9,.5,.8),0); m.mc=[(t0,36,51.4,1.7),(T+.4,31.4,51.2,1.7)]; m.end(.35)
# --- 14. Небо над Германией
s=ch.stage(hamburg,ground=1010); t0=s.t0; s.say(228,gap=.4); a=s.on(228); T=s.t; s.put('DE',[(t0,960)],.60)
def rain(P,t):
    for i in range(15): u=((t-t0)*150+i*173+(i%3)*60)%2600; fly(P,-300+u,110+(i%5)*62+8*math.sin(t*2+i),.20+.03*(i%3),0,'gb')
    r=np.random.RandomState(6)
    for i in range(70):
        a_=a+2.2+i*.14; v=(t-a_)/1.2; x=r.uniform(40,1880)
        if 0<v<1: P(spr('bmb',S.bomb,900,410,1020,640),60,115,x+50*v,330+v*v*470,.22,.22,-.2*(1-v))
def fires(P,t): k=ez((t-a-3.4)/5); [(flame(P.I,*P.xy(x,790+(i%3)*50),(2.+4.6*k*(.7+.3*math.sin(i*2.1)))*P.c[2]*min(1,max(0,(t-a-3.2-i*.3)*2)),t,i),smoke(P.I,*P.xy(x,640+(i%3)*30),4.2*k*P.c[2]+.01,t*.8,i,6,(40,30,40))) for i,x in enumerate((140,360,560,760,1150,1340,1520,1740,60,1860)) if t>a+3.2+i*.3]
r_=np.random.RandomState(6); s.do(rain,0); s.do(fires,0); s.do(booms([(a+3.4+i*.14,r_.uniform(40,1880),800+(i%4)*30) for i in range(66)],.6),0); s.shake=[(a+3.4+i*.6,10) for i in range(12)]
s.feel('DE',t0,99,py=-.9,eo=1.25,eo2=1.25,ba=-.9,mc=-12,mw=52.); s.cam=[(t0,960,700,1.6),(a+1.2,960,640,1.35),(a+3,960,540,1.0),(T,960,520,1.12)]; s.post.append(lambda I,t:cv2.add(I,(0,int(10+8*math.sin(t*9)),int(26+16*math.sin(t*9)),0)) if t>a+4 else I); s.end(.3)
# --- 15. «Они первые начали»
s=ch.stage(ruins,ground=930); t0=s.t0; s.wait(.9); s.say(229,gap=.2); T=s.t; s.put('GB',[(t0,960)],.86)
def still8(P,t):
    [smoke(P.I,*P.xy(x,y),1.6,t*.5,i,5) for i,(x,y) in enumerate(((420,500),(1420,520),(1760,360)))]
s.do(still8,0); s.do(lambda P,t:(pr(P,teacup,960+RR*1.0,850-3*math.sin(t*2),.80,.05*math.sin(t*2)),P(mh(t),80,80,960+RR*.70,810,1.5,1.5)),1); s.do(lambda P,t:[cv2.circle(P.I,(int((i*173+t*30*(1+i%3)+30*math.sin(t+i))%W),int((i*97+t*(50+20*(i%4)))%H)),2+i%4,(120,124,140),-1,cv2.LINE_AA) for i in range(46)],2)
s.feel('GB',t0,99,px=0.,py=.1,ba=.5,eo=.62,eo2=.62,mc=-6,mw=52.); s.cam=[(t0,960,640,1.2),(T+.6,960,680,1.7)]; tint(s,(.86,.86,.9)); s.end(.55)
# --- 16. Подвал
s=ch.stage(cellar2,ground=930); t0=s.t0; s.say(230,gap=.3); T=s.t+1.7; KD=[(480,900,.42),(700,950,.50),(900,905,.38),(1090,955,.54),(1290,905,.42),(1470,945,.47)]
def lamp16(P,t): k=sum(.3*math.exp(-(t-b_)*1.4)*math.sin((t-b_)*7) for b_ in BB if t>b_); P(prop(lamp)[0],prop(lamp)[1],0,960,-30,1.2,1.2,.05*math.sin(t*1.7)+k*.6)
BB=[t0+.5,t0+1.9,t0+3.3,t0+4.3]
def kids16(P,t):
    j=sum(math.exp(-(t-b_)*4) for b_ in BB if t>b_)
    for i,(x,y,k) in enumerate(KD): x2=x+(960-x)*.18*ez((t-t0)/3.); P.sh(x2,y,RR*.9*k,14*k); P(ball('DE',dict(eo=1.2 if j<.35 else 0.,eo2=1.2 if j<.35 else 0.,ba=-1.,mc=-12.,mw=46.,py=-.6,px=0.),(int(t*7)+i)%3,(S.flat((120,96,80)),0,S.kerch((176,120,130)),S.flat((96,104,120)),S.kerch((120,140,170)),0)[i]),OX,OY_,x2,y-RR*.92*k+10*j*k,k*(1+.04*j),k*(1-.10*j+.015*math.sin(t*9+i)),(.10 if x<960 else -.10)*ez((t-t0)/3))
def dust16(P,t):
    r=np.random.RandomState(3)
    for b_ in BB:
        for i in range(34): x=r.uniform(300,1640); v=(t-b_-r.rand()*.5)/1.; (cv2.circle(P.I,tuple(int(q) for q in P.xy(x,110+v*v*800)),int(r.uniform(2,7)*P.c[2]),(150,164,176),-1,cv2.LINE_AA) if 0<v<1 else None)
s.do(lamp16,0); s.do(kids16,0); s.do(dust16,1); s.shake=[(b_,16) for b_ in BB]; s.cam=[(t0,960,620,1.1),(T,960,780,1.6)]
def dim(I,t): k=1-.35*max([math.exp(-(t-b_)*5) for b_ in BB if t>b_]+[0]); k*=1-ez((t-T+.9)/.9); return cv2.multiply(I,(k*.92,k*.96,k,0))
s.post.append(dim); s.t=T; s.end(.2)
# --- 17. Грузовик
s=ch.stage(roadsu); t0=s.t0; s.wait(.7); s.say(231,gap=.3); s.say(232,gap=.35); s.say(233,gap=.35); s.say(234,gap=.35); s.say(235,gap=.25); T=s.t+.4; o=[s.on(n) for n in (231,232,233,234,235)]; f=[s.off(n) for n in (231,232,233,234,235)]; s.put('SU',[(t0,800)],.0001,in_=1e9); s.put('US',[(t0,-300),(o[1]-1.2,-300),(o[1]-.1,1230)],.0001,in_=1e9)
def bump(t): return 9*math.sin(t*13)+6*math.sin(t*7.1)
def road(P,t):
    scroll(P,roadsu,(t-t0)*640); b=bump(t); X=790+20*math.sin(t*1.1)
    for i in range(3): dust(P.I,*P.xy(X-520-i*20,905),(t*2+i*.33)%1,2.2)
    up=ez((t-o[4]+.2)/.2); p,bb=face(s,'SU',t); sx,sy=X-140,540+b-RR*.62*.9
    if o[3]-.3<t: pr(P,boots,sx+190,665+b-34*up*abs(math.sin(t*14)),.62,.12*math.sin(t*10)+.0)
    P(ball('SU',p,bb),OX,OY_,sx,sy-(14 if t<f[0] else 8)*ch.talk('SU',t)-30*up*abs(math.sin(t*9)),.62,.62,.07*math.sin(t*6.5))
    pr(P,truckf,X+60,930+b*.5,1.18,.012*math.sin(t*11)); 
    [cv2.line(P.I,tuple(int(q) for q in P.xy(X+60+x+math.cos(an)*24,930+b*.5-76+math.sin(an)*24)),tuple(int(q) for q in P.xy(X+60+x-math.cos(an)*24,930+b*.5-76-math.sin(an)*24)),(60,54,60),max(2,int(7*P.c[2])),cv2.LINE_AA) for x in (-442,-256,414) for an in (t*17,t*17+1.57)]
    wob=1+.22*max(0,1-abs(t-o[1]-.7)*3); pr(P,tagus,X-70,735+b*.6,1.5*wob,.1*math.sin(t*3),mid=1)
    if t>o[0]+.6 and t<f[0]+.4: y=sy+20-40*abs(math.sin(t*8)); P(mh(t),80,80,sx-RR*.6,y,1.25,1.25); P(mh(t),80,80,sx+RR*.6,y,1.25,1.25)
    elif t>=f[0]+.4: P(mh(t),80,80,sx+RR*.55,sy+30,1.1,1.1); pr(P,spam,sx+RR*.55+46,sy+44+5*math.sin(t*9),.50,.1*math.sin(t*7)); pr(P,tagus,sx+RR*.55+46,sy+4+5*math.sin(t*9),.36,mid=1)
    (pr(P,tagus,sx+176,640+b-34*up*abs(math.sin(t*14)),.42,mid=1) if o[3]-.3<t else None)
def jeep(P,t):                                                          # США догоняет на своём джипе
    x=xof(s,'US',t); 
    if x<-250: return
    b=8*math.sin(t*12+1); x+=26*math.sin(t*1.4); p,bb=face(s,'US',t); p['px']=-.8; [dust(P.I,*P.xy(x-250-i*16,1040),(t*2.3+i*.5)%1,1.5) for i in range(2)]; P(ball('US',p,bb),OX,OY_,x-20,820+b-10*ch.talk('US',t),.52,.52,.05*math.sin(t*6)); pr(P,jeepf,x,1056+b*.5,1.0,.015*math.sin(t*10))
    u=max(ez((t-o[1]+.1)/.2)*(1-ez((t-f[1]-.5)/.3)),ez((t-o[3]+.1)/.2)*(1-ez((t-f[3]-.6)/.3))); 
    if u>.02: P(C('ptr',lambda:two(lambda I:hand(I,960,540,60,0,3,pose='point'),820,400,1100,680)) if 0 else mh(t),80,80,x-190-50*u+18*math.sin(t*13)*u,740+b,1.4,1.4)
def jeepf(I): c=Tx(); G=(126,134,92); shape(I,c,[(740,560),(900,560),(920,600),(1040,600),(1060,540),(1200,556),(1210,680),(740,680)],G,12,3); ink(c,[(1040,600),(1010,470)],14,4,.02,.02,1,col=LK); rect(I,c,730,660,490,24,(70,70,66),8,5); [(shape(I,c,el(x,706,50,50,24).tolist()[:-1],(60,56,62),11,x,3),wash(I,mask(el(x,706,20,20)),(196,200,204),1,.05)) for x in (820,1130)]; wash(I,mask(star(830,618,26,11,5,-math.pi/2)),(250,246,238),1,0); c.flush(I)
s.do(road,0); s.do(jeep,1); s.feel('SU',f[1]-.1,o[2]+.3,px=.5,eo=1.3,eo2=1.3,ba=-.5,mc=-4); s.feel('SU',o[2],o[3],px=-.7,cheek=.5); s.feel('SU',f[3]-.1,o[4],px=.6,py=.6,eo=1.3,eo2=1.3,ba=-.2); s.feel('US',f[1],o[3],mc=36,eo=.8,eo2=.8); s.feel('US',f[3],99,mc=40,eo=.7,eo2=.7)
s.cam=[(t0,960,600,1.05),(o[0],760,560,1.35),(f[0],720,540,1.5),(o[1]-.1,1000,660,1.15),(o[1]+.7,980,700,1.3),(o[2],720,560,1.55),(f[2],720,560,1.6),(o[3]-.1,1000,680,1.2),(f[3],900,640,1.35),(o[4]+.1,740,540,1.7),(f[4],740,540,1.8),(T,960,600,1.05)]; s.shake=[(o[4]+i*.3,14) for i in range(5)]; s.t=T; s.end(.1)
# --- 18. Конвои
s=ch.stage(ocean_n); t0=s.t0; s.say(236,gap=.2); a=s.on(236); T=s.t
def conv(P,t):
    for i in range(5): u=((t-t0)*170+i*480)%2700; fly(P,-350+u,120+(i%3)*80+8*math.sin(t*2+i),.30,0,'us') if t>a+2. else None
    for L,(y,k,v) in enumerate(((650,.36,60),(770,.58,90),(930,.92,130))):
        for i in range(3):
            x=((t-t0)*v+i*(760+80*L)+L*230)%(2700)-380; b=10*math.sin(t*1.4+i+L); pr(P,liberty,x,y+b,k,.05*math.sin(t*1.4+i+1)); 
            if L==2 or i==1: pr(P,truckf,x-40*k,y+b-128*k,.34*k,.05*math.sin(t*1.4+i+1)) if L else None
        for j in range(4): xx=(j*560+L*190-(t-t0)*v*.5)%2500-250; pr(P,floe8,xx,y+30+6*math.sin(t*1.6+j),.5*k+.2,.05*math.sin(t*1.5+j))
        sea(P,t,y+18,((56,84,116),(44,70,102),(34,56,86))[L],8+4*L,320,.9,L*1.7)
    for i,(x,h) in enumerate(((1450,a+5.8),(520,a+6.8))): u=ez((t-h)/.5); pr(P,periscope,x,960+110*(1-u)+6*math.sin(t*2),.6) if u>0 else None
    sea(P,t,1000,(28,48,76),14,420,1.1,2.)
def floe8(I): c=Tx(); shape(I,c,[(800,560),(880,500),(980,520),(1040,480),(1130,560),(1080,610),(860,612)],(232,242,250),11,3); ink(c,[(850,574),(1080,570)],6,4,.1,.1,1,a=.4); c.flush(I)
s.do(conv,0); s.do(booms([(a+6.6,1000,840),(a+7.6,300,760)],1.5),1); s.shake=[(a+6.6,24),(a+7.6,16)]; s.do(snow(130,1.8),2); s.cam=[(t0,960,560,1.0),(a+3,960,520,1.12),(a+5.6,960,620,1.05),(T,1000,700,1.35)]; s.end(.3)
# --- 19. Что в кузове
s=ch.stage(roadsu,ground=930); t0=s.t0; s.wait(.3); s.say(237,gap=.3); s.wait(.5); s.say(238,gap=.5); s.wait(max(0,s.on(238)+1.7+3.4-s.t)); e=s.t; s.say(239,gap=.9); T=s.t+1.2; op=s.on(238)+1.7
s.put('US',[(t0,1500),(op+.4,1500),(op+2.5,1540)],.72,z=3,y=1000,hat=1); s.put('SU',[(t0,1130),(op-.6,1130),(op,1090)],.72,z=2,y=930)
def truckb(I): c=Tx(); shape(I,c,[(360,330),(400,270),(1000,270),(1040,330),(1040,800),(360,800)],(150,146,110),14,3); shape(I,c,[(410,350),(990,350),(990,730),(410,730)],(38,34,40),12,4); rect(I,c,340,790,720,40,(70,70,66),11,5); [shape(I,c,[(x,830),(x+90,830),(x+90,960),(x,960)],(56,52,58),11,x,4) for x in (390,470,850,930)]; c.flush(I)
def flap(I): c=Tx(); shape(I,c,[(410,350),(990,350),(990,740),(410,740)],(166,160,120),12,4); [ink(c,smooth([(480+i*110,354),(486+i*110,540),(480+i*110,736)],6),7,i,.05,.05,1,a=.5) for i in range(5)]; c.flush(I)
def rear(P,t):
    s.A['US']['hat']=0 if t>op+1.5 else 1
    P.sh(700,962,420,26); P(prop(truckb)[0],prop(truckb)[1],prop(truckb)[2],700,960,1.,1.)
    for R in range(7):                                                  # ряды касок в глубину
        k=.10+.055*R; y=470+R*40; n=8-R//2; [pr(P,helmetp,700+(i-(n-1)/2)*560/(n)*(.62+.06*R),y,k*1.15) for i in range(n)]
    u=ez((t-op)/.7)
    if u<1: J,ax,_=prop(flap); P(J,ax,0,700,350,1.,max(.04,1-u))
    P(mh(t),80,80,955-0,(760-u*400) if t>op-.7 and t<op+1.4 else 9999,1.4,1.4)
def field(P,t):                                                         # дорога, уходящая вдаль, вся в касках
    k=ez((t-e-.2)/1.1)
    if k<=0: return
    J=C('fieldh',lambda:_fieldh()); z=1.25-.25*ez((t-e)/(T-e)); I2=cv2.warpAffine(J,np.float32([[z,0,W/2*(1-z)],[0,z,H*.62*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); P.I[:]=cv2.addWeighted(I2,k,P.I,1-k,0)
def _fieldh():
    A=sky((70,64,96),(240,150,90),y=520).astype(np.float32); c=Tx(); wash(A,mask([(0,500),(W,500),(W,H),(0,H)]),(96,82,74),1,.05,.12); wash(A,mask([(930,500),(990,500),(1500,H),(420,H)]),(140,116,96),1,.06,.1); I=out(A); Q=Pt(I,960,540,1.); r=np.random.RandomState(4)
    for R in range(34):
        u=(R/33)**1.8; y=512+u*600; k=.022+.30*u; stp=330*k+2; n=int(1000/stp)+1
        for i in range(-n,n+1):
            x=960+i*stp+(R%2)*stp*.5; hw=30+(540-30)*(y-500)/580
            if abs(x-960)>hw*1.02+150*k and -80<x<2000: pr(Q,helmetp,x+r.uniform(-8,8)*k*3,y+r.uniform(-3,3),k,r.uniform(-.12,.12))
    return Q.I
def hatus(I): c=Tx(); HAT['US'][1](I,c,{**BASE,'k':KH,'x':960,'y':760},5); c.flush(I)
def hatoff(P,t):                                                        # США снимает цилиндр
    x=xof(s,'US',t); u=ez((t-op-1.5)/.7)
    if t>op+1.3: X,Y=x+(-RR*.8)*.72*u,1000-RR*1.45*.72*1.25-140+(290)*u; (pr(P,hatus,X,Y+40,.72*.98,-.5*u,mid=1) if u>0 else None); P(mh(t),80,80,X-10,Y+80,1.3,1.3)
s.do(hatoff,1); s.do(rear,0); s.do(field,2); s.feel('US',t0,s.on(238),ba=.2,mc=36); s.feel('US',s.on(238),op,px=-.8,mc=16,ba=-.1); s.feel('US',op,99,px=-.8,eo=1.1,eo2=1.1,ba=-.9,mc=-10,mw=46.); s.feel('SU',t0,s.on(238),px=.6,ba=.2,mc=-6); s.feel('SU',s.off(238),99,px=-.6,py=.4,ba=-.8,eo=.7,eo2=.7,mc=-10)
s.cam=[(t0,1240,660,1.25),(s.on(237)+.2,1420,700,1.5),(s.off(237),1420,700,1.55),(s.on(238)+.1,1000,620,1.2),(op,860,600,1.25),(op+.8,760,570,1.6),(op+1.5,1000,620,1.15),(e-.2,1060,640,1.2),(e+1.,900,600,1.3)]; s.post.append(lambda I,t:cv2.multiply(I,(max(0,1-ez((t-T+.8)/.9)),)*3+(0,)) if t>T-.8 else I); s.t=T; s.end(.2)
ch.done()
if __name__=='__main__': main(ch)
