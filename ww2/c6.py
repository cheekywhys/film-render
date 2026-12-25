# c6.py — глава 6 «Самая большая ошибка» (147–171)
from sets6 import *
from fx import *
ch=Ch(6); mh=lambda t:mitt_spr(int(t*12)%3)
OCD=['Poland','Czechoslovakia','Denmark','Norway','Netherlands','Belgium','Luxembourg','Hungary','Romania','Bulgaria','Yugoslavia','Greece']
FRZ=[(-5.2,48.9),(2,51.3),(8,49.6),(6.2,47),(-.5,47),(-1.4,43.2),(-2.2,43.4),(-1.6,47)]; FRS=['Spain','Switzerland','Italy','United Kingdom','Germany','Belgium']
def wear(P,q,w,t,fn,k,dy=-40,dx=0): x,j,r,st=pose(q,w,t); a=q.A[w]; g=a['y'] if a['y'] is not None else q.gy; g=key(g,t) if isinstance(g,list) else g; kk=a['k']; pr(P,fn,x+dx*kk,g-RR*.95*kk-j*kk+dy*kk,k*kk,r,mid=1)
# --- 1. Чемодан
s=ch.stage(wardrobe,ground=900); t0=s.t0; s.wait(2.4); s.say(147,gap=.2); T=s.t; s.put('DE',[(t0,820),(t0+.6,980),(t0+1.,900),(t0+1.6,980),(t0+2.1,860)],.84)
def pack(P,t):
    pr(P,suitcase,430,930,.95)
    for i,(f,a,k) in enumerate(((shorts,.7,.7),(shades,1.3,.6),(teacup if 0 else S.bread,1.9,.7))):
        v=(t-t0-a)/.6
        if 0<v<1.: pr(P,f,1150+(430-1150)*v,520-300*math.sin(v*math.pi)+200*v,k,v*6,mid=1)
        elif v>=1 and i==0: pr(P,f,400,690,.55,-.2,mid=1)
        elif v>=1 and i==1: pr(P,f,490,680,.5,.2,mid=1)
s.do(pack,0); s.do(lambda P,t:(pr(P,coat,1290,540-0,.0001) if 0 else None),0); s.do(lambda P,t:wear(P,s,'DE',t,shades,.86) if t>s.on(147)-.3 else None,1); s.feel('DE',t0,s.on(147),mc=36,mw=100.,ba=-.2); s.feel('DE',s.off(147),99,mc=40,mw=110.)
s.cam=[(t0,900,560,1.05),(s.on(147),840,600,1.3),(T,840,600,1.42)]; s.end(.5)
# --- 2. Стол завален записками
s=ch.stage(S.kremlin,ground=860); t0=s.t0; s.say(148,gap=.5); s.say(149,gap=.4); s.say(150,gap=.5); s.put('SU',[(t0,960)],.92,y=850,sh=0,z=0); s.put('GB',[(t0,2300),(s.on(150)-.8,2300),(s.on(150)-.1,1610)],.74,y=880,z=2)
def desk6(P,t):
    P(spr('d6',lambda I:(lambda c:(shape(I,c,[(300,800),(1620,800),(1670,850),(250,850)],(160,96,70),12,3),shape(I,c,[(290,850),(1630,850),(1600,1080),(320,1080)],(134,78,58),11,4)))(Tx()),230,780,1690,1080),730,0,960,800,1.,1.); r=np.random.RandomState(7)
    for i in range(34):
        a=t0+.3+i*.17; v=(t-a)/.55; x1=r.uniform(360,1290); y1=800-r.uniform(0,90)*max(0,1-abs(x1-830)/560)-i*1.2; x0=r.choice([-200,2100]); rr=r.uniform(-.5,.5); f=warn(i%6)
        if v>0: v=min(1,v); pr(P,f,x0+(x1-x0)*v,300+(y1-300)*v-220*math.sin(v*math.pi),.62,rr+(1-v)*5,name='warn%d'%(i%6),mid=1)
s.do(desk6,1); s.do(lambda P,t:[P(mh(t),80,80,960+sg*RR*.86,640+4*math.sin(t*14),1.7,1.7) for sg in (-1,1)],1); s.feel('SU',t0,s.on(149)-.1,eo=0.,eo2=0.,mc=-14,mw=90.,ba=.8); s.feel('SU',s.off(149)+.1,s.on(150)+1.2,eo=0.,eo2=0.,mc=-14); s.feel('SU',s.on(150)+1.2,99,eo=1.2,eo2=1.2,px=.8,mc=-10,ba=-.4)
s.do(lambda P,t:(lambda x:(P(spr('fp',S.fmtpaper,840,410,1100,670),130,130,x-RR*.74-30,690,.55,.55,.1),P(mh(t),80,80,x-RR*.74,720,1.2,1.2)))(xof(s,'GB',t)) if t>s.on(150)-.8 else None,2) if 0 else None
s.cam=[(t0,960,560,1.0),(s.off(148),960,600,1.2),(s.on(149)+.1,960,600,1.45),(s.off(149),960,600,1.5),(s.on(150)+.1,1300,620,1.3),(s.off(150)+.4,1300,620,1.36)]; s.end(.6)
# --- 3. 22 июня, рассвет
s=ch.stage(dawn41); t0=s.t0; s.wait(2.6); f0=s.t; s.say(151,gap=1.2); s.wait(.5); r_=np.random.RandomState(3)
FLS=[(f0+i*.21,r_.uniform(60,1860)) for i in range(44)]
def horizon(P,t):
    g=ez((t-f0)/1.5)
    if g>0: J=cv2.resize(np.clip(255*np.exp(-((yy[::4,::4]-P.xy(0,640)[1])/110)**2)*g*(.75+.25*math.sin(t*23)*math.sin(t*7)),0,255).astype(np.uint8),(W,H)); P.I[:]=cv2.add(P.I,cv2.merge([cv2.convertScaleAbs(J,alpha=.18),cv2.convertScaleAbs(J,alpha=.45),cv2.convertScaleAbs(J,alpha=.75)]))
    for i,(a,x) in enumerate(FLS):
        v=(t-a)/.5
        if 0<v<1: X,Y=P.xy(x,646); cv2.circle(P.I,(int(X),int(Y)),int((16+34*v)*P.c[2]),(90,190,255),-1,cv2.LINE_AA) if v<.5 else None; cv2.circle(P.I,(int(X),int(Y)),int((8+18*v)*P.c[2]),(200,245,255),-1,cv2.LINE_AA) if v<.4 else None
def horde(P,t):
    u=max(0,(t-f0-1.8))
    if u>0:
        for j in range(3):
            for i in range(7-j): x=-300+u*(70+j*26)+i*(300+j*60)-1500+j*200; tank(P,x,716+j*96,.26+j*.17,t+i*.3) if x<2300 else None
        for i in range(14): fly(P,-900+u*330+(i%7)*250-(i//7)*120,130+(i//7)*120+(i%3)*34+8*math.sin(t*2+i),.36,0,'de',0)
s.do(horizon,0); s.do(horde,1); s.shake=[(f0+i*.9,10) for i in range(7)]; tint(s,(.92,.86,.86)); s.cam=[(t0,960,560,1.18),(f0,960,560,1.12),(f0+1,960,540,1.0),(s.t,960,540,1.08)]; s.end(.1)
# --- 4. Карта: котлы
m=ch.map([(0,30,53,1.2)]); t0=m.t0; m.say(152,gap=.8); m.say(153,gap=.6); a=m.on(153); b=m.off(153); m.say(154,gap=.6); m.say(155,gap=.5); m.say(156,gap=.6); d=b-a
Z0=[(22.6,55.),(23.6,54),(23.6,52),(24.,50.4),(26.4,48.2),(28.4,46.),(20,46),(18,50),(18,54.6)]; Z1=[(27,57.6),(28,55.),(28.5,53),(28.,50.8),(28.4,49),(29.8,46.6),(20,46),(18,50),(18,54.6)]; Z2=[(29.5,59.4),(31.8,56),(32.4,54),(30.6,51.4),(30.6,49.),(31.4,46.8),(20,46),(18,50),(18,54.6)]; Z3=[(30.,59.8),(33.,56),(33.6,53.8),(33.8,51),(34,49),(33.2,46.4),(20,46),(18,50),(18,54.6)]
m.OC=[('c','DE',OCD,-9,.01),('p','DE',[(t0-9,FRZ)],FRS),('p','DE',[(t0+.4,Z0),(a+d*.16,Z1),(a+d*.34,Z2),(b,Z3)],['Turkey','Sweden','Finland','Germany','Greece'])]
m.put('SU',[(t0,(37,54.6)),(a,(37,54.6)),(b,(41.5,55)),(m.t,(41.5,55))],.62); m.put('DE',[(t0,(14.5,51.6)),(a,(16,51.8)),(b,(24,52.4))],.52)
m.AR=[('DE',[(21,54.6),(24.6,56.4),(28.6,58.8)],t0+.7,3.,50),('DE',[(22,52.4),(27,53.8),(31.6,54.8)],t0+.9,3.2,58),('DE',[(22.6,50.4),(26.4,50),(29.6,50)],t0+1.1,3.,50)]
def pocket(lo,la,rx,ry,ta):                                              # клещи смыкаются
    def f(P,t):
        u=(t-ta)/1.1
        if u<=0: return
        X,Y=P.xy(*ll(lo,la)); z=P.c[2]; an=181*min(1,ez(u)); w=int(13*z); cl=u>=1
        for sg in (1,-1):
            A_=[-180+sg*q for q in np.linspace(0,an,30)]; Z=np.int32([(X+rx*z*math.cos(math.radians(q)),Y+ry*z*math.sin(math.radians(q))) for q in A_]); cv2.polylines(P.I,[Z],False,(36,30,40),w+6,cv2.LINE_AA); cv2.polylines(P.I,[Z],False,(52,46,206) if cl else (70,66,62),w,cv2.LINE_AA)
        if u<3: [Pt(P.I,960,540,1.)(ball('SU',dict(eo=1.3,eo2=1.3,mw=50.,mc=-14.,ba=-.9,px=0.,py=0.),(int(t*6)+i)%3),OX,OY_,X+dx*z,Y+dy*z-20*z,.075*z,.075*z) for i,(dx,dy) in enumerate(((-30,8),(24,-6),(0,24)))]
    return f
m.do(pocket(27.6,53.9,84,52,a+.2),0); m.do(pocket(32,54.8,84,52,a+d*.19),0); m.do(pocket(31.6,50.4,110,72,a+d*.42),0)
m.feel('SU',t0,a,ba=-.9,eo=1.25,eo2=1.25,mc=-14); m.feel('SU',a,m.on(154),ba=-.9,eo=1.1,eo2=1.1,mc=-16,px=-.7); m.feel('SU',m.on(154)-.1,99,ba=-.8,eo=.7,eo2=.7,py=.5,mc=-16); m.feel('DE',t0,99,ba=.9,mc=26,px=.7,eo=.8,eo2=.8)
m.mc=[(t0,32,54,1.5),(m.off(152),34,54.4,1.6),(a+.2,30,55,1.65),(a+d*.3,32,55,1.65),(a+d*.55,33,53.4,1.7),(b,34,53.6,1.65),(m.on(154)+.2,38.6,54.8,2.0),(m.t+.6,40.6,55.8,2.6)]; m.end(1.2)
# --- 5. Без шуток: деревни
s=ch.stage(dawn41); t0=s.t0; s.say(157,gap=.8); s.wait(.9)
def village(P,t):
    for i,(x,y,k) in enumerate(((300,760,1.),(760,730,.8),(1180,790,1.15),(1660,740,.9))):
        pr(P,cot,x,y,k); [flame(P.I,*P.xy(x+q*46*k,y-110*k),2.2*k*P.c[2],t,i*3+q) for q in (-1,0,1)]; smoke(P.I,*P.xy(x,y-180*k),2.6*k*P.c[2],t*.6,i,7,(48,44,52))
def cot(I): c=Tx(); shape(I,c,[(820,760),(820,600),(1100,600),(1100,760)],(92,78,76),11,3); shape(I,c,[(790,606),(960,500),(1130,606)],(70,54,54),11,4); rect(I,c,920,660,60,100,(46,38,44),7,5)
s.do(village,0); tint(s,(.70,.62,.66)); s.do(snow(70,.5),2); s.cam=[(t0,900,620,1.1),(s.t,1020,600,1.25)]; fade(s,s.t-.4,s.t+.4); s.end(.5)
# --- 6. Ленинград
s=ch.stage(leningrad); t0=s.t0; s.say(158,gap=1.2); s.wait(.5); s.do(lambda P,t:pr(P,sledge,1180-46*(t-t0),900,1.05,0,1),0); s.do(snow(190,.8),2); tint(s,(1.,.94,.88)); fade(s,t0,t0+.8,0); s.cam=[(t0,960,560,1.0),(s.t,900,600,1.2)]; s.end(.1)
def dark6(): I=paper((52,54,70),.1); g=np.exp(-((xx_-960)/560)**2-((yy_-600)/380)**2)[...,None]; return out(I+(255-I)*g*np.array([.30,.28,.26]))
s=ch.stage(dark6); t0=s.t0; s.say(159,gap=.8); s.wait(1.2)
def palm(P,t): o=ho(300); P(hs(int(t*8),300),o[0],o[1],960,760,1.,1.,1.45+.01*math.sin(t*2)) if 0 else None; [P(hs(int(t*8),190,1.,'flat'),ho(190)[0],ho(190)[1],960+sg*150,790+4*math.sin(t*1.6),-sg*1.5,1.5,-sg*1.12) for sg in (-1,1)]; pr(P,slice125,960,716+4*math.sin(t*1.6),1.35)
def palmf(I): c=Tx(); shape(I,c,smooth([(620,700),(680,600),(800,570),(960,560),(1130,566),(1260,590),(1330,680),(1290,790),(1160,860),(1130,1000),(800,1000),(770,860),(660,800),(620,700)],8).tolist(),(236,206,184),13,3); [ink(c,smooth([(760+i*110,600),(770+i*108,650),(790+i*100,690)],6),6,i,.1,.4,2,a=.5) for i in range(4)]; c.flush(I); shape(I,c,smooth([(620,700),(560,640),(520,560),(566,534),(640,600),(690,640)],7).tolist(),(236,206,184),12,9)
s.do(palm,0); s.do(snow(60,.4),2); s.cam=[(t0,960,600,1.0),(s.t,960,620,1.14)]; s.end(.1)
s=ch.stage(dark6); t0=s.t0; bt=[t0+.5+i*.95 for i in range(3)]; s.wait(3.); s.say(160,gap=.4); s.wait(1.)
def metr(P,t): pr(P,metronome,960,960,1.25); an=.42*math.cos(math.pi*(t-t0-.5)/.95); x0,y0=P.xy(960,900); L=560*P.c[2]; e=(x0+math.sin(an)*L,y0-math.cos(an)*L); cv2.line(P.I,(int(x0),int(y0)),(int(e[0]),int(e[1])),(40,32,44),int(13*P.c[2]),cv2.LINE_AA); w=(x0+math.sin(an)*L*.66,y0-math.cos(an)*L*.66); cv2.circle(P.I,(int(w[0]),int(w[1])),int(30*P.c[2]),(40,32,44),-1,cv2.LINE_AA); cv2.circle(P.I,(int(w[0]),int(w[1])),int(21*P.c[2]),(90,176,214),-1,cv2.LINE_AA)
s.do(metr,0); s.do(snow(60,.4),2); s.cam=[(t0,960,600,1.0),(s.t,960,600,1.1)]; fade(s,s.t-.5,s.t+.1); s.end(1.1)
# --- 7. Заводы на восток
s=ch.stage(ural,ground=870); t0=s.t0; s.say(161,gap=.9); s.wait(.6); T=s.t
def train(P,t):
    x=-300+(t-t0)*250; bob=3*math.sin(t*9)
    for i in range(7):
        X=x-620-i*800; 
        if not -900<X<2900: continue
        pr(P,flatcar,X,866+bob*.4*(-1)**i,.95); pr(P,(tarp,lathe,tarp,boxw)[i%4],X-60,866-108+bob*.5,.95); [(lambda w,q:(P(ball(w,dict(eo=.8,eo2=.8,mw=60.,mc=2.,ba=-.5,px=.4,py=0.),(int(t*5)+q)%3),OX,OY_,X+170+q*96,758-RR*.95*.26+bob*.5,.26,.26,.03*math.sin(t*4+q))))(('WM1','WM2','GIRL','WM3')[(i+q)%4],q) for q in range(2)]
    pr(P,loco,x,866+bob*.3,1.02,0,1); [cv2.circle(P.I,tuple(int(q) for q in P.xy(x+250-((t*1.4+j*.25)%1)*520,480-((t*1.4+j*.25)%1)*190)),int((26+70*((t*1.4+j*.25)%1))*P.c[2]),(214,212,210),-1,cv2.LINE_AA) for j in range(4)]
s.do(train,0); s.do(snow(130),2); s.cam=[(t0,960,560,1.0),(T,960,580,1.12)]; s.end(.1)
# --- 8. Цех без крыши
s=ch.stage(noroof,ground=900); t0=s.t0; s.wait(.4); s.say(162,gap=.4); s.say(163,gap=.4); s.wait(1.6); T=s.t; s.put('SU',[(t0,520),(s.off(162),520),(s.off(162)+1.6,-300)],.80,z=2)
def shop(P,t):
    for i,(x,w) in enumerate(((760,'WM1'),(1180,'WM2'),(1640,'WM3'))): P.sh(x,846,90,14); P(ball(w,dict(eo=.8,eo2=.8,mw=60.,mc=0.,ba=.2,px=.5,py=.3),int(t*6+i)%3),OX,OY_,x,846-RR*.95*.40-6*abs(math.sin(t*6+i)),.40,.40,.05*math.sin(t*6+i)); pr(P,lathe,x+150,860,.52)
    sp=(int(t*12)); r=np.random.RandomState(sp); [cv2.line(P.I,tuple(int(q) for q in P.xy(1150+60,790)),tuple(int(q) for q in P.xy(1210+r.uniform(-60,60),790+r.uniform(-60,30))),(120,220,255),2,cv2.LINE_AA) for _ in range(6)]
def girl(P,t):
    pr(P,boxw,1080,1000,.8); P.sh(1080,872,110,14); bl=t>s.t1-3.6 and t<s.t1-1.6; pp=dict(eo=.35 if bl else 1.,eo2=.35 if bl else 1.,mw=36. if bl else 60.,mo=20. if bl else 0.,mc=2.,ba=-.5,px=0. if bl else .7,py=.5); P(ball('GIRL',{k_:float(v) for k_,v in pp.items()},int(t*6)%3),OX,OY_,1080,872-RR*.95*.56-(0 if bl else 4*abs(math.sin(t*7))),.56,.56,.03*math.sin(t*5)); pr(P,lathe,1470,1000,.92)
    if bl: [P(mh(t),80,80,1080+sg*34,790,.9,.9*sg if 0 else .9) for sg in (-1,1)]; [cv2.circle(P.I,tuple(int(q) for q in P.xy(1080+30*math.sin(j+t*3),770-60*((t*1.2+j*.3)%1))),int((8+16*((t*1.2+j*.3)%1))*P.c[2]),(250,246,244),2,cv2.LINE_AA) for j in range(3)]
    else: [P(mh(t),80,80,1080+RR*.5+90,800+14*math.sin(t*7+sg),1.,1.) for sg in (0,2)]
s.do(shop,0); s.do(lambda P,t:girl(P,t) if t>s.off(162)+.5 else None,1); s.do(snow(170),2); s.cam=[(t0,760,600,1.2),(s.off(162),740,600,1.26),(s.on(163)+1.2,960,560,1.0),(s.off(163)-3.4,1000,600,1.1),(s.off(163),1140,740,1.6),(T+.4,1110,750,1.8)]; s.end(.4)
# --- 9. Распутица
s=ch.stage(mud,ground=930); t0=s.t0; s.wait(1.); s.say(164,gap=.2); s.say(165,gap=.5); s.say(166,gap=.4); s.say(167,gap=.4); z=s.t; s.say(168,gap=.5); s.put('DE',[(t0,780)],.72,y=[(t0,850),(z,884)],z=0,sh=0); s.put('SU',[(t0,1530)],.74,z=2); T=s.t
def stuck(P,t):
    tank(P,560,800,.50,t,mv=.5); P(ball('DE',dict(eo=1.,eo2=1.,mw=78.,mc=0.,ba=.2,px=0.,py=0.),0),OX,OY_,-900,0) if 0 else None
def slosh(P,t):
    P(spr('sl',lambda I:shape(I,Tx(),smooth([(560,600),(640,560),(760,576),(880,548),(1000,572),(1130,550),(1260,574),(1360,610),(1300,680),(960,700),(620,680),(560,600)],8).tolist(),(98,72,54),12,3),530,530,1390,720),430,60,780,890+4*math.sin(t*6),.62,.62)
    P(spr('sl',None,530,530,1390,720) if 0 else spr('sl',lambda I:None,530,530,1390,720),430,60,560,810,.7,.6)
s.do(stuck,0); s.do(slosh,1)
def rain(P,t):
    k=1-ez((t-z-2.2)/1.)
    if k>0: r=np.random.RandomState(1); [cv2.line(P.I,(int(x*W),int(y_)),(int(x*W-14),int(y_+46)),(206,196,186),2,cv2.LINE_AA) for x,y_ in ((r.rand(),((r.rand()+t*2.6)%1.1)*H) for _ in range(int(120*k)))]
    g=ez((t-z-2.4)/2.6)
    if g>0: J=P.I; P.I[:]=cv2.addWeighted(J,1-.34*g,np.full_like(J,(255,246,236)),.34*g,0); snow(int(200*g))(P,t)
s.do(rain,2); s.feel('DE',z+2.6,99,ba=-.95,eo=.8,eo2=.8,mc=-16,mw=90.,mo=18.,teeth=1.); s.feel('SU',s.off(167),99,mc=20,eo=.7,eo2=.7,px=-.6)
s.cam=[(t0,900,640,1.15),(s.on(164),800,680,1.35),(s.off(164),800,680,1.4),(s.on(165)+.1,1420,640,1.45),(s.off(165),1420,640,1.45),(s.on(166)+.1,800,680,1.55),(s.off(166),800,680,1.6),(s.on(167)+.1,1400,640,1.45),(s.off(167),1400,640,1.5),(z+1.4,960,580,1.05),(T,820,660,1.3)]; s.end(.5)
# --- 10. Москва видна
s=ch.stage(moscow,ground=920); t0=s.t0; s.wait(.8); s.say(169,gap=.2); s.say(170,gap=.6); s.put('DE',[(t0,360),(t0+1.,560)],.86,skin='DEICE'); s.put('SU',[(t0,2300),(s.on(170)-.7,2300),(s.on(170)-.1,1120)],.92,z=2)
s.do(lambda P,t:(wear(P,s,'DE',t,shades,.86),wear(P,s,'DE',t,shorts,1.05,206)),1); s.do(snow(200,1.2),2); s.shake=[]; s.feel('DE',s.off(169),99,ba=-.95,eo=1.2,eo2=1.2,mc=-16,mw=96.,mo=18.,teeth=1.); s.A['DE']['X']=[(t0,360)]+[(t0+1+i*.09,560+(7 if i%2 else -7)) for i in range(int((s.t+1-t0-1)/.09))]
s.cam=[(t0,900,560,1.0),(s.on(169),620,660,1.3),(s.on(169)+1.6,1100,540,1.15),(s.off(169),1200,520,1.3),(s.on(170)+.1,1000,640,1.35),(s.off(170)+.4,1040,640,1.5)]; s.end(.7)
# --- 11. Контрнаступление
s=ch.stage(moscow,ground=930); t0=s.t0; s.say(171,gap=.5); s.say(172,gap=.6); s.wait(3.); T=s.t; g0=s.off(172)-2.6; s.put('DE',[(t0,520),(g0,520),(g0+.5,470),(g0+3.4,-500)],.80,skin='DEICE',z=5)
r_=np.random.RandomState(4); WL=sorted([(r_.uniform(900,2300),r_.uniform(700,1010)) for _ in range(46)],key=lambda q:q[1])
def wall(P,t):
    u=t-s.off(171)+2.; 
    if u<0: return
    for i,(x,y) in enumerate(WL):
        X=x+900-min(u,g0-s.off(171)+2.)*110-max(0,t-g0)*430; k=.18+(y-700)/310*.34
        if -200<X<2200: P.sh(X,y,RR*.8*k,12*k); P(ball('SUW',dict(eo=.9,eo2=.9,mw=80.,mc=-10.,ba=.95,px=-.7,py=0.,mo=36. if t>g0 else 0.,teeth=1.),(int(t*7)+i)%3),OX,OY_,X,y-RR*.95*k-16*abs(math.sin(t*8+i)),k,k,-.06)
    [tank(P,2500-(t-g0)*420+i*420,820+i%2*120,.6,t,'su',1,1) for i in range(3)] if t>g0 else None
s.do(wall,0); s.do(snow(230,1.4),2); fog(s,t0+2,s.on(172)+1.5,.62,.08,(248,246,244)); s.feel('DE',t0,g0-1.5,px=.6,ba=-.8,eo=1.1,eo2=1.1,mc=-12); s.feel('DE',g0-1.5,99,ba=-1.,eo=1.35,eo2=1.35,ps=.6,mo=72.,mw=80.,mc=-12,px=.8); s.do(lambda P,t:wear(P,s,'DE',t,shorts,1.05,206),1); s.shake=[(g0+i*.7,8) for i in range(5)]
s.cam=[(t0,800,600,1.2),(s.off(171),820,600,1.25),(s.on(172)+1.5,1000,580,1.05),(g0,960,580,1.05),(g0+1.2,900,580,1.12),(T,860,580,1.0)]; fade(s,s.t-.2,s.t+.6); s.end(.7)
ch.done()
if __name__=='__main__': main(ch)
