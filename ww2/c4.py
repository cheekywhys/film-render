# c4.py — глава 4 «Шесть недель» (85–113)
from sets4 import *
from fx import *
ch=Ch(4)
# --- 1. Карта севера
m=ch.map([(0,12,57,1.2)]); t0=m.t0; m.say(85,gap=.6); m.put('DE',[(t0,(10.5,49.4))],.50); m.put('NO',[(t0,(9.5,61.4))],.42); m.put('DK',[(t0,(9.6,56.4))],.26); m.OC=[('c','DE',['Poland','Czechoslovakia'],-9,.01)]
m.AR=[('DE',[(9.6,53.6),(9.4,55),(9.6,56.4)],t0+2.4,.8,44),('DE',[(8,54),(4,57),(7,58.6)],t0+2.9,1.2,44)]; m.feel('NO',t0+2.4,99,ba=-.8,eo=1.25,eo2=1.25); m.feel('DK',t0+2.4,99,eo=1.2,eo2=1.2); m.feel('DE',t0,99,ba=.8,px=.2,py=-.4,eo=.8,eo2=.8,mc=16); m.mc=[(t0,14,52,1.0),(t0+2,12,57,1.35),(m.t+.5,10.5,57.4,1.6)]; m.end(.4)
# --- 2. Дания завтракает
s=ch.stage(kitchen,ground=880); t0=s.t0; s.wait(1.0); s.say(86,gap=.4); s.say(87,gap=.5); s.put('DK',[(t0,640)],.72,z=0,y=742); a=s.on(86)
def win(P,t):                                                            # танк заглядывает в окно
    u=ez((t-t0-.35)/.6); X,Y=P.xy(1310,560); x0,y0=P.xy(1100,140); x1,y1=P.xy(1520,560); R=P.I; x0,y0,x1,y1=[int(max(0,v)) for v in (x0,y0,x1,y1)]
    if u<=0 or x1<=x0: return
    J=R.copy(); Q=Pt(J,*P.c); pr(Q,tankfront,1310,560+520*(1-u)+6*math.sin(t*30)*(t<t0+1.1)+130,.72); z=P.c[2]; v=ch.V.E['DE'][int(t*60)] if 'DE' in ch.V.E else 0
    pp=dict(eo=1.,eo2=1.,mw=100.,mc=36.,ba=0.,px=-.85,py=.15); pp.update(mo=float(round((26+118*v)/18)*18),teeth=1.) if v>.14 else None
    if u>.9: Q(ball('DE',pp,int(t*12)%3),OX,OY_,1310,330+26*(1-ez((t-t0-1.)/.4)),.44,.44)
    R[y0:y1,x0:x1]=J[y0:y1,x0:x1]
s.do(win,0); s.do(lambda P,t:pr(P,btable,640,1000,1.05),1); s.do(lambda P,t:pr(P,baguette,640+230,690-60*max(0,math.sin((t-t0)*2.2))*(t<a),.32,-.5),1) if 0 else None
s.feel('DK',t0,t0+.6,eo=.5,eo2=.5,mc=30,mw=90.); s.feel('DK',t0+.7,s.on(87)-.1,px=.85,py=-.3,eo=1.3,eo2=1.3,mc=-6,mw=50.); s.cam=[(t0,700,600,1.15),(t0+.5,720,600,1.15),(t0+1.1,980,520,1.05),(a+.1,1150,440,1.45),(s.off(86),1160,440,1.5),(s.on(87)+.1,700,620,1.4),(s.off(87)+.4,690,620,1.5)]; s.end(.5)
# --- 3. Норвегия
m=ch.map([(0,10,60,1.3)]); t0=m.t0; m.OC=[('c','DE',['Poland','Czechoslovakia'],-9,.01),('c','DE',['Denmark'],t0+.7,.7)]; m.say(88,gap=.3); e=m.t; n1=t0+(e-t0)*.36
m.OC.append(('p','DE',[(n1,[(4,57.6),(10,57.8),(11.8,59),(10,59.4),(5,59)]),(e-2.2,[(3,57.6),(10.,57.4),(13.4,60),(12.4,63),(4,62.6)]),(e+2,[(3,57.),(10.,57.),(13.8,60),(20,68),(12,68)])],['Sweden','Finland']))
m.put('DK',[(t0,(9.6,56.4))],.26,out=t0+1.4); m.put('NO',[(t0,(9.6,60.6)),(n1+.3,(9.6,60.6)),(n1+2.2,(12,63.4)),(n1+4,(15.6,66)),(e-1.2,(19,68.4))],.36,hat=S.crown); m.feel('DK',t0,99,ba=-.9,eo=.8,eo2=.8); m.feel('NO',t0,n1,ba=.6,eo=1.1); m.feel('NO',n1,e-1.3,ba=-.6,px=.7,eo=1.2,eo2=1.2,mw=90.,mo=36.,teeth=1.); m.feel('NO',e-1.2,99,ba=1.,px=-.7,py=.4,eo=1.,eo2=1.,mc=-14,mw=90.,mo=36.,teeth=1.)
m.do(booms([(n1+.7+i*.42,10+i*.95+(i%2)*1.2,60.2+i*.72) for i in range(9)],.42,1),0); m.do(snow(110),2); m.mc=[(t0,10,57,1.8),(t0+1.6,10,57.4,1.8),(n1,10,60.4,1.7),(e-1.4,17,66.6,1.65),(e,18.6,68,1.95)]; m.end(.5)
# --- 4. Стена Мажино: Франция топает по стене, Британия идёт к краю и показывает на лес, багет вместо указки
s=ch.stage(maginot,ground=560); t0=s.t0; s.wait(.5); s.say(89,gap=.3); s.say(90,91,92,93); a9=s.on(89); st=[a9+1.5,a9+2.2,a9+2.9,a9+3.6]; lf=rng(s.on(93)+.1,s.off(93)+.5,.36); gb=s.on(90)-1.1
s.put('FR',[(t0,1160),(a9+1.2,1160),(a9+2.2,1290),(a9+3.6,1130),(s.on(91)-.3,1130),(s.on(91)+.4,1225)],.82); s.put('GB',[(t0,1560),(gb,1560),(gb+1.5,770),(s.off(90),770),(s.on(92)+.2,760)],.78,z=-1)
s.A['FR']['hop']=hop(st,95,.40); s.A['GB']['hop']=hop(rng(gb,gb+1.5,.38),40,.36); s.A['FR']['rot']=lambda t:.17*math.sin(t*9)*ez((t-s.on(93))/.2)*ez((s.off(93)+.7-t)/.3)
def lean(t): return -.16*ez((t-gb-1.5)/.4)*ez((s.off(90)+.2-t)/.3)-.12*ez((t-s.on(92)+.1)/.3)*ez((s.off(92)+.6-t)/.4)
s.A['GB']['rot']=lean; s.shake=[(q+.38,9) for q in st]
s.do(lambda P,t:pr(P,lounge,1330+430,566,.62),0); s.do(lambda P,t:(pr(P,bottle,1420,512,.42),pr(P,bottle,1455,512,.42)),0); s.do(lambda P,t:[bits(P,t,q+.38,xof(s,'FR',q+.38),556,(190,200,206),12,i,1.1) for i,q in enumerate(st)],1)
def bag(P,t):                                                            # багет: лежит → указка на лес → хлопает им по стене
    b=ez((t-s.on(91)+.35)/.35)
    if b<=0: pr(P,baguette,1370,524,.42,-.2); return
    X,Y=grip(P,s,'FR',t,-1.18,-.12,m=0); w=0 if t<s.on(92)-.2 else .15; sl=abs(math.sin((t-s.on(93))*8.7))*(s.on(93)<t<s.off(93)+.5); r=.12-.14*math.sin(t*6)*(t<s.off(91))+w-.55*sl; pr(P,baguette,1370+(X-52-1370)*b,524+(Y+36-24*sl-524)*b,.42,r*b+.12*b,mid=0); P(mitt_spr(int(t*12)%3),80,80,X,Y,-1.35,1.35)
s.do(bag,1)
def hands4(P,t):
    if t<a9+1.1: P(mitt_spr(int(t*12)%3),80,80,1160-RR*.82*1.02,430+70*abs(math.sin((t-t0)*6.5)),1.4,1.4)
    if a9+3.8<t<s.on(90)-.1: [grip(P,s,'FR',t,sg*1.05,-.35-.25*abs(math.sin(t*6)),1.4,sg) for sg in (-1,1)]
    if gb+1.45<t<s.off(90)+.25: grip(P,s,'GB',t,-1.18-.10*math.sin(t*7),-.18,1.4,-1)
    if s.on(92)-.1<t<s.off(92)+.5: grip(P,s,'GB',t,-.62,-.78,1.25,-1)
    if s.on(93)-.1<t<s.off(93)+.4: grip(P,s,'FR',t,1.0,.45,1.35)
s.do(hands4,1)
s.feel('FR',a9,s.off(89),px=0.); s.feel('GB',a9,gb,px=-.7,ba=-.2); s.feel('GB',gb+1.2,s.on(91),px=-.9); s.feel('GB',s.on(92)-.1,s.off(92)+.5,px=-.9,eo=1.1,eo2=1.2); s.feel('FR',s.on(90),s.off(91),px=-.8)
s.cam=[(t0,1180,480,1.05),(a9+1,1180,430,1.25),(s.off(89)-.2,1180,440,1.22),(gb+.4,1180,460,1.12),(gb+1.7,760,470,1.25),(s.off(90),740,470,1.28),(s.on(91)+.5,790,470,1.22),(s.off(91),790,470,1.26),(s.on(92)+.1,860,430,1.36),(s.off(92),860,430,1.4),(s.on(93)+.1,1060,420,1.4),(s.off(93)+.5,1090,420,1.52)]; s.end(.7)
# --- 5. Карта: через лес
m=ch.map([(0,6,49.6,2.2)]); t0=m.t0; OD=['Poland','Czechoslovakia','Denmark','Norway']; m.OC=[('c','DE',OD,-9,.01)]; m.say(94,gap=.4); m.put('DE',[(t0,(8.8,51.4))],.44); m.put('FR',[(t0,(2.4,47.6))],.46)
def wallm(P,t):                                                         # стена на карте, обрывается у леса
    Z=np.array([P.xy(*ll(*a)) for a in ((7.5,47.7),(7.8,48.6),(7.3,49.1),(6.2,49.4),(5.6,49.5))]); cv2.polylines(P.I,[np.int32(Z)],False,(44,34,42),int(26*P.c[2]/2),cv2.LINE_AA); cv2.polylines(P.I,[np.int32(Z)],False,(176,184,190),int(15*P.c[2]/2),cv2.LINE_AA)
    for lo,la in ((5.4,50.1),(5.9,50.25),(5.1,49.9),(5.6,49.85),(6.1,49.95),(5.9,50.5)): x,y=P.xy(*ll(lo,la)); k=P.c[2]/2; cv2.line(P.I,(int(x),int(y)),(int(x),int(y+16*k)),(40,50,70),int(6*k),cv2.LINE_AA); cv2.circle(P.I,(int(x),int(y)),int(18*k),(44,34,42),-1,cv2.LINE_AA); cv2.circle(P.I,(int(x),int(y)),int(14*k),(84,140,88),-1,cv2.LINE_AA)
m.do(wallm,0); m.AR=[('DE',[(7.6,50.6),(5.9,50.2),(4.6,49.7),(3.2,49.8)],t0+1.4,1.9,46)]; m.feel('FR',t0,99,px=.8,ba=-.1,eo=.7,eo2=.7,mc=30); m.feel('DE',t0,99,px=-.8,eo=.65,eo2=.65,mc=30); m.mc=[(t0,6.2,49.8,2.1),(m.t+.6,5.6,49.8,2.7)]; m.end(.7)
# --- 6. Пробка
s=ch.stage(ardennes,ground=930); t0=s.t0; s.wait(.6); s.say(95,gap=.2); s.say(96,gap=.6); jam=[(150+i*330,930-(i%2)*20) for i in range(6)]
s.do(lambda P,t:[tank(P,60+i*300+3*math.sin(t*6+i),800+(i%2)*10,.42,t,mv=.6) for i in range(7)],0); s.put('DE',[(t0,820)],.60,y=664,sh=0,z=0)
s.do(lambda P,t:[tank(P,-40+i*620+(6*math.sin(t*5) if i==1 else 4*math.sin(t*7+i)),960,.86,t,mv=.8) for i in range(4)],1)
def honk(P,t):
    for i,x in enumerate((180,560,1000,1420,1780)):
        v=(t*1.3+i*.37)%1
        if v<.45: X,Y=P.xy(x,690-40*v); [cv2.ellipse(P.I,(int(X),int(Y)),(int((26+q*22)*P.c[2]),)*2,0,-60,60,(40,34,200),int(6*P.c[2]),cv2.LINE_AA) for q in range(3) if v*7>q]
s.do(honk,1); s.do(lambda P,t:fly(P,2100-(t-s.on(96)-2.6)*430,170+16*math.sin(t*3),.5,.02*math.sin(t*2),'gb',1),1); s.cam=[(t0,820,620,1.35),(s.off(95),820,620,1.42),(s.on(96)+.8,960,560,1.0),(s.off(96),960,540,1.0)]; s.feel('DE',s.off(95),99,ba=1.,mc=-16,px=-.4,eo=1.); s.end(.4)
# --- 7. Записка на стену
s=ch.stage(maginot,ground=560); t0=s.t0; s.wait(1.5); n0=s.t; s.say(97,gap=.2); b=s.t; s.say(98,gap=1.2); s.say(99,gap=.7); s.say(100,gap=.4); s.put('FR',[(t0,1160)],.86); jp=s.on(98)+.02; s.A['FR']['hop']=lambda t:hop([jp],125,.55)(t)+hop(rng(s.on(97),s.off(97),.34),26,.3)(t)+hop(rng(s.on(99),s.off(99),.40),44,.32)(t); s.A['FR']['rot']=lambda t:.16*math.sin(t*9)*ez((t-s.on(97))/.2)*ez((s.off(97)-t)/.3)+.09*math.sin(t*46)*(jp<t<jp+1.); go=s.on(100)+.55*(s.off(100)-s.on(100)); dx7=lambda t:1590+3*math.sin(t*38)+max(0,t-go)**1.6*150
s.do(lambda P,t:pr(P,lounge,1420,566,.62),0); s.do(lambda P,t:fly(P,2050-(t-t0)*900,150+30*math.sin(t*4),.42,0,'gb',1),0)
def note(P,t):                                                           # поймал, смеётся, комкает и бросает за стену
    u=min(1,(t-t0-.9)/.6); c_=s.off(97)-.25
    if t<t0+.95: grip(P,s,'FR',t,-.92,.42+.05*math.sin(t*4),1.35,-1); g_=grip(P,s,'FR',t,-.92,.42+.05*math.sin(t*4),m=0); P(prop(bottle)[0],prop(bottle)[1],prop(bottle)[2],g_[0]+10,g_[1]+20,.42,.42,1.0+.12*math.sin(t*4)); return
    if t>c_:
        v=(t-c_-.35)/.8; x,y=(1000,430) if v<0 else (1000-620*v,430+430*v-330*math.sin(v*math.pi))
        if v<1: q=int(t*12)%3; X,Y=P.xy(x,y); z=P.c[2]; pp=np.int32([(X+math.cos(a)*z*(34+7*((a*7+(q if v<0 else 0))%2)),Y+math.sin(a)*z*(32+7*((a*5)%2))) for a in np.arange(0,6.2,.5)+max(0,v)*9]); cv2.fillPoly(P.I,[pp],(232,246,250),cv2.LINE_AA); cv2.polylines(P.I,[pp],True,(40,30,36),int(6*z),cv2.LINE_AA)
        if v<.15: P(mitt_spr(int(t*12)%3),80,80,x+44+8*math.sin(t*30),y+10,1.35,1.35); P(mitt_spr(int(t*12)%3),80,80,x-40-8*math.sin(t*30),y+14,-1.35,1.35)
        return
    if u>=1: P(mitt_spr(int(t*12)%3),80,80,1030,480+6*math.sin(t*8),1.35,1.35)
    if u>0 and t<b+.3: x=1290+(1000-1290)*u+30*math.sin(u*9)*(1-u); P(spr('fp',S.fmtpaper,840,410,1100,670),130,130,x,170+(400-170)*u,.8,.8,.3*math.sin(t*6)*(1-u)-.08)
s.do(note,1); s.do(lambda P,t:[P(mitt_spr(int(t*12)%3),80,80,1160+sg*165,545-120*abs(math.sin(t*8+(sg>0)*1.57)),1.4*sg,1.4) for sg in (-1,1)] if s.on(99)-.1<t<s.off(99)+.2 else None,1); s.do(lambda P,t:[bits(P,t,q,1160+sg*165,550,(190,200,206),7,sg+2,.8) for q in rng(s.on(99)+.1,s.off(99),.39) for sg in (-1,1)],1); s.put('DE',[(t0,1590),(go,1590)]+[(go+q*.2,dx7(go+q*.2)) for q in range(1,16)],.62,y=430,z=-1,sh=0,in_=b+.15)
s.do(lambda P,t:pr(P,tankfront,dx7(t),600+500*(1-ez((t-b-.15)/.8)),.78) if t>b+.1 else None,0); s.A['DE']['y']=[(b,930),(b+.15,930),(b+.95,372)]; s.A['DE']['z']=1
s.feel('DE',b,99,px=-.8,eo=.8,eo2=.8,mc=34,mw=100.); s.feel('FR',n0,s.off(97),px=-.6,py=.4); s.feel('FR',s.off(97)+.1,s.on(98)+.1,eo=0.,eo2=0.,mc=40,mw=110.,mo=36.,teeth=1.); s.feel('FR',s.on(98)+.25,s.on(99),px=.85,eo=1.35,eo2=1.35,ps=.6,mc=-10,mw=50.,ba=-.9); s.feel('FR',s.off(99),99,px=.8,ba=-1.,eo=1.2,eo2=1.2,mc=-16)
s.shake=[(s.on(98)+.05,12)]; s.cam=[(t0,1200,480,1.1),(n0,1130,440,1.35),(b,1130,430,1.45),(b+.4,1360,420,1.12),(s.off(98),1370,420,1.16),(s.on(99)+.1,1150,410,1.6),(s.off(99),1150,410,1.7),(s.on(100)+.2,1500,400,1.35),(go,1480,400,1.4),(s.off(100)+.6,1500,440,1.15)]; s.end(.6)
# --- 8. Карта: к морю
m=ch.map([(0,4,49.6,2.0)]); t0=m.t0; m.say(101,gap=.3); e=m.t; OD2=OD
m.OC=[('c','DE',OD,-9,.01),('c','DE',['Netherlands'],t0+1.2,.8),('c','DE',['Luxembourg'],t0+.3,.4),('p','DE',[(t0+.2,[(6.4,50.3),(6.4,49.6),(6.2,49.5),(6.2,50.4),(6.6,51.8)]),(t0+2.6,[(3.4,50.3),(1.4,50.4),(1.6,49.6),(6,49.3),(6.8,51.9)]),(e+1,[(3.4,50.8),(1.5,50.9),(1.4,49.6),(6,49.2),(6.6,52)])],['United Kingdom'])]
m.AR=[('DE',[(6.6,50),(4,49.6),(1.8,50.1)],t0+.3,2.2,48),('DE',[(6.6,51.6),(5,51.4),(3.9,51.2)],t0+.9,1.6,40)]
L_c=[(2.0+(i%4)*.27,51.02-(i//4)*.13) for i in range(12)]
def tiny(P,t):
    a=ez((t-e+4.2)/.6)
    for i,(lo,la) in enumerate(L_c): X,Y=P.xy(*ll(lo,la)); k=.062*(P.c[2]/2.4)*a; Q=Pt(P.I,960,540,1.); (Q(ball(('GB','FR','BE')[i%3],dict(eo=1.2,eo2=1.2,mw=60.,mc=-14.,ba=-.9,px=.3,py=0.),(int(t*6)+i)%3),OX,OY_,X,Y-RR*.95*k-abs(math.sin(t*5+i))*4,k*1.35,k*1.35) if a>0 else None)
m.do(tiny,1); m.mc=[(t0,4.6,50,2.0),(t0+2.6,3.4,50.4,2.3),(e-3.6,2.6,50.7,3.4),(e+.6,2.5,50.8,3.9)]; m.end(.6)
# --- 9. Дюнкерк
s=ch.stage(beach,ground=920); t0=s.t0; s.say(102,gap=.7); n=s.t; s.say(103,gap=.6); y=s.t; s.say(104,gap=.9); s.say(105,gap=.6); g=s.t; s.wait(1.2); v0=s.t; s.say(106,gap=.3); s.say(107,gap=.8); end=s.t; r_=np.random.RandomState(6)
s.put('GB',[(t0,640),(g,640),(g+.8,760)],.74,z=2,out=g+1.); s.put('FR',[(t0,1290),(g,1290),(v0+.2,1120)],.74,z=2)
CR=[(90+i*118+r_.uniform(-24,24),850+(i%3)*34) for i in range(16)]
def sol(P,t):                                                           # солдаты на берегу; уходят к лодкам
    L=[]; 
    for i,(x,y_) in enumerate(CR):
        if i%4==1 and i>4: L.append((x,y_,'FR')); continue
        u=(t-s.on(105)+.6-(i%8)*.28)/1.5; L.append((x+(0),y_-150*ez(u),'GB' if i%3 else 'BE')) if u<1 else None
    [crowd(P,t,[(x,y_)],[w],.21*(1-.35*max(0,(850-y_)/150)),emo_=dict(ba=-.8,eo=1.1,eo2=1.1,py=-.3,mc=-6.)) for x,y_,w in sorted(L,key=lambda z:z[1])]
FL=[(warship,n+.2,2400,1500,560,.62,1),(warship,n+.9,-500,330,545,.5,0),(ferry,s.on(103)+2.4,2300,1180,600,.52,1),(fishboat,s.on(103)+2.9,-300,520,640,.55,0),(fishboat,s.on(103)+3.3,2200,900,630,.46,1),(yacht,y+.15,2300,1080,690,.92,1),(fishboat,y+.9,-300,170,700,.7,0),(ferry,y+1.3,-600,760,605,.42,0)]
def fleet(P,t):
    for i,(f,a,x0,x1,y_,k,fl) in enumerate(FL):
        u=ez((t-a)/3.4); w_=ez((t-g-i*.12)/3.2); x=x0+(x1-x0)*u; back=(x+(x0-x1)*0)+(2500 if fl==0 else -1300)*0
        if u<=0: continue
        yy_1=y_-70*w_; kk=k*(1-.45*w_); pr(P,f,x+(960-x)*.25*w_,yy_1+5*math.sin(t*1.7+i),kk,.02*math.sin(t*1.4+i),fl if w_<.5 else fl)
        if s.on(105)+1.<t and w_<.95: [P(ball(('GB','BE','GB')[j%3],dict(eo=1.,eo2=1.,mw=80.,mc=24.,ba=-.2,px=0.,py=0.),(int(t*6)+j)%3),OX,OY_,x+(960-x)*.25*w_+(j-1)*70*kk,yy_1-105*kk+5*math.sin(t*1.7+i),.13*kk/.5,.13*kk/.5) for j in range(3)]
s.do(fleet,0); s.do(sol,0); s.do(lambda P,t:P(mitt_spr(int(t*12)%3),80,80,1120+RR*.80,700+0-60*abs(math.sin(t*3.2)),1.4,1.4) if t>v0 else None,1)
s.do(booms([(t0+.9,1650,800),(t0+2.2,330,960),(end-5.4,1500,830),(end-3.2,520,960),(end-1.6,1720,900)],.8),1)
s.feel('GB',s.off(102),y-.1,px=.2,py=-.3,ba=-.7,eo=1.1); s.feel('FR',t0,v0,px=-.3,py=-.3,ba=-.6); s.feel('FR',s.off(106),99,px=-.2,py=-.4,ba=-.3,eo=.85,eo2=.85,mc=6); fog(s,t0,t0+.01,.55,.55); s.post.pop(); fog(s,n+.2,s.on(103)+4,.42,.08)
s.cam=[(t0,780,620,1.25),(s.off(102),760,620,1.32),(n+.4,960,540,1.0),(s.on(103)+3,960,560,1.08),(y+.1,1200,600,1.25),(s.on(104)+.2,760,620,1.35),(s.off(104),760,620,1.38),(s.on(105)+.3,960,560,1.05),(g,960,540,1.0),(v0+.2,1100,640,1.4),(s.off(106),1100,640,1.45),(end+.6,1010,590,1.12)]; s.end(.8)
# --- 10. Париж
s=ch.stage(paris,ground=900); t0=s.t0; s.say(108,gap=.6); a=s.t; s.say(109,gap=.5); s.say(110,111); z=s.t; s.put('FR',[(t0,640)],.72); s.put('DE',[(t0,2200),(t0+(a-t0)*.45,2200),(t0+(a-t0)*.62,1240)],.86); s.put('IT',[(t0,2200),(a+.1,2200),(a+1.,1610),(s.on(111)-.1,1610),(s.on(111)+.6,1480)],.80)
s.do(lambda P,t:P(spr('fp',S.fmtpaper,840,410,1100,670),130,130,860,790,.7*ez((t-t0-(a-t0)*.66)/.3),.7*ez((t-t0-(a-t0)*.66)/.3),.1),1); s.do(lambda P,t:[tank(P,2300-(t-t0-(a-t0)*.5)*190+i*420,790,.4,t,flip=1) for i in range(3)] if t>t0+(a-t0)*.5 else None,0)
s.feel('FR',t0,99,ba=-.95,eo=.7,eo2=.7,py=.5,mc=-16); s.feel('DE',t0,s.on(110)-.2,mc=30,eo=.7,eo2=.7,px=-.6); s.feel('IT',s.off(111),99,mc=40,px=-.8,eo=1.2,eo2=1.2,mw=110.)
s.do(lambda P,t:[P(mitt_spr(int(t*12)%3),80,80,x+sg*RR*.84,640-60*abs(math.sin(t*8)),1.4,1.4) for x in (xof(s,'IT',t),) for sg in (-1,1)] if a+.9<t<s.off(109) else None,1); tint(s,(1.0,.96,.92))
s.cam=[(t0,760,520,1.0),(t0+(a-t0)*.4,680,600,1.2),(t0+(a-t0)*.7,900,580,1.08),(a,900,580,1.1),(a+.9,1360,580,1.3),(s.off(109),1380,580,1.34),(s.on(110)+.1,1260,580,1.4),(s.off(110),1260,580,1.44),(s.on(111)+.3,1420,590,1.45),(z+.5,1420,590,1.5)]; s.end(.6)
# --- 11. Лондон, радио
s=ch.stage(S.london,ground=900); t0=s.t0; s.say(112,gap=.5); s.say(113,gap=.6); e=s.t; s.put('FR',[(t0,-180),(t0+2.2,820)],.80); s.do(lambda P,t:(pr(P,radio,1080,890,.80,.02*math.sin(t*20)*(t>t0+3)),),0)
def waves(P,t):
    if t>t0+3.2:
        for q in range(3): v=((t*.8+q/3)%1); X,Y=P.xy(1080,760); cv2.ellipse(P.I,(int(X),int(Y)),(int((120+260*v)*P.c[2]),)*2,0,-150,-30,(60,48,56),max(1,int(8*(1-v))),cv2.LINE_AA)
s.do(waves,0); s.do(lambda P,t:pr(P,chairbrit,1420,900,.78),0); tint(s,(.86,.80,.76)); s.feel('FR',t0+2.2,99,ba=.5,px=.5,eo=.9,mc=-4); s.cam=[(t0,900,560,1.0),(t0+3,960,580,1.12),(s.on(113)+.2,840,600,1.45),(s.off(113),850,600,1.55),(e+1.6,1250,600,1.2)]; s.wait(1.2); fade(s,s.t-.3,s.t+.5); s.end(.6)
ch.done()
if __name__=='__main__': main(ch)
