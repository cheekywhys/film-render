# c7.py — глава 7 «Спящего разбудили» (173–206)
from sets7 import *
from fx import *
from sets4 import baguette as baguette_
ch=Ch(7); mh=lambda t:mitt_spr(int(t*12)%3)
def wear(P,q,w,t,fn,k,dy=-40,dx=0): x,j,r,st=pose(q,w,t); a=q.A[w]; g=a['y'] if a['y'] is not None else q.gy; g=key(g,t) if isinstance(g,list) else g; kk=a['k']; pr(P,fn,x+dx*kk,g-RR*.95*kk-j*kk+dy*kk,k*kk,r,mid=1)
JB=['Hong Kong','Philippines','Malaysia','Dutch East Indies','French Indo-China','Laos','Cambodia','Cochin China']
# --- 1. Пляж
s=ch.stage(beach_us,ground=930); t0=s.t0; s.wait(1.2); s.say(173,gap=.2); s.say(174,gap=.4); s.say(175,gap=.4); e=s.t; s.say(176,gap=.7); T=s.t
s.put('US',[(t0,980),(e+.3,980)],.80,y=880); s.put('GB',[(t0,-250),(s.on(174)-1.,-250),(s.on(174)-.1,430)],.70)
s.do(lambda P,t:pr(P,lounge,1000,960,1.75),0); s.do(lambda P,t:pr(P,notmine,1500,950,.95),0); s.do(lambda P,t:(pr(P,radio,1330,960,.55,.02*math.sin(t*22)),wear(P,s,'US',t,shades,.86) if t<s.on(175)+.1 else None),1)
s.do(lambda P,t:(P(mh(t),80,80,980+RR*.80,720+5*math.sin(t*2),1.4,1.4),pr(P,lemonade,980+RR*.80+44,770+5*math.sin(t*2),.62)),1)
def gifts(P,t):                                                         # корабли, танки, бобы летят к Британии
    for i,(f,a) in enumerate(((liberty,s.on(175)+1.1),(tk_us,s.on(175)+2.0),(beans,s.off(175)-.5),(beans,s.off(175)-.2),(beans,s.off(175)+.1))):
        v=(t-a)/.7
        if v>0: v=min(1,v); y1=940-(0,0,40,75,110)[i]; pr(P,f,1000+((250,560,640,660,630)[i]-1000)*v,700+(y1-700)*v-230*math.sin(v*math.pi),(.24,.30,.42,.42,.42)[i],(1-v)*4,name=f.__name__)
def tk_us(I): S.tankside((126,130,88),(126,130,88))(I); wash(I,mask(star(960,456,34,14,5,-math.pi/2)),(250,246,238),1,.05)
def beans(I): c=Tx(); shape(I,c,[(880,460),(1040,460),(1040,660),(880,660)],(206,60,56),11,3); shape(I,c,el(960,460,80,22,20).tolist()[:-1],(196,200,206),9,4,4); rect(I,c,882,530,156,70,(250,240,214),7,5); txt(I,'BEANS',960,566,42,3)
s.do(gifts,1); s.feel('GB',s.off(174),s.off(175)+.8,px=.8,eo=1.2,eo2=1.2,ba=-.6); s.feel('GB',s.off(175)+.8,99,py=.6,px=.5,eo=1.1,eo2=1.1,ba=-.3,mc=14)
def oil(P,t):                                                           # нефтяной кран: США закручивает, Япония злится
    if t<s.off(176)-3.4: return
    u=ez((t-s.off(176)+3.4)/.5); pr(P,oilt,1660,1060+500*(1-u),.9); P(mh(t),80,80,1560,700+500*(1-u),1.5,1.5,(t-s.off(176))*2.5 if t<s.off(176)-.6 else 0)
def oilt(I): c=Tx(); shape(I,c,[(860,560),(1060,560),(1060,800),(860,800)],(64,60,70),12,3); txt(I,'OIL',960,690,80,3,(.98,.86,.4)); shape(I,c,[(900,560),(900,500),(780,500),(780,560),(740,560),(740,460),(960,460),(960,560)],(150,150,160),10,4); ink(c,[(860,460),(860,410)],10,5,.02,.02,1,col=LK); ink(c,[(800,410),(920,410)],20,6,.05,.05,1,col=(.8,.2,.2)); c.flush(I)
s.do(oil,1); s.feel('US',s.on(176),99,mc=30,eo=.85,eo2=.85)
s.cam=[(t0,1040,620,1.12),(s.on(173)+.5,1040,640,1.3),(s.off(173),1040,640,1.34),(s.on(174),760,620,1.1),(s.off(174),560,660,1.35),(s.on(175)+.3,860,620,1.15),(e,800,620,1.15),(s.on(176)+1.5,960,560,1.0),(s.off(176)-3.4,960,560,1.03),(T,1280,620,1.3)]; s.end(.4)
# --- 2. Япония хочет океан
m=ch.map([(0,132,26,.5)]); t0=m.t0; m.say(177,gap=.5); m.put('JP',[(t0,(137,35))],.66); m.OC=[('c','JP',['French Indo-China','Laos','Cochin China'],-9,.01)]; m.mc=[(t0,140,28,.60),(m.on(177)+.8,138,31,.95),(m.off(177)-1.,138,30,1.0),(m.off(177)+.5,150,18,.34)]; m.end(.6)
# --- 3. Пёрл-Харбор
s=ch.stage(harbor,ground=1010); t0=s.t0; s.wait(1.4); s.say(178,gap=.3); a=s.t+1.4; s.wait(3.4); s.say(179,gap=1.4); r1=s.t; s.say(180,gap=1.0); s.put('US',[(t0,960)],.72,y=1000,z=3); r_=np.random.RandomState(5)
SH=[(330,690,.52),(860,650,.46),(1400,680,.52),(1720,760,.46)]
def ships(P,t):
    for i,(x,y,k) in enumerate(SH):
        h=a+.35+i*.45; u=ez((t-h)/3.5) if i!=1 else ez((t-h)/3.); pr(P,battleship,x,y+4*math.sin(t*1.5+i)+70*u,k,(.05,-.17,.12,-.08)[i]*u)
        sea(P,t,y+6,(92,154,176) if t<a else (70,104,120),5,240,.8,i,h=26,foam=0)
        if t>h: [flame(P.I,*P.xy(x+q*60*k,y-150*k+60*u),2.4*k*P.c[2]*min(1,t-h),t,i*3+q) for q in (-2,0,2)]; smoke(P.I,*P.xy(x,y-230*k+60*u),5.*k*P.c[2]*min(1,t-h),t*.8,i,8,(40,36,44))
def birds(P,t):                                                         # точки → самолёты
    for i in range(14):
        v=(t-t0-.6)/(a-t0-.6); x0,y0=700+(i%7)*90+(i//7)*40,330+(i//7)*36+(i%3)*16
        if t<a-.5: k=.02+.10*max(0,v)**3; (cv2.circle(P.I,tuple(int(q) for q in P.xy(x0,y0+3*math.sin(t*6+i))),max(2,int(4*P.c[2])),(60,48,56),-1,cv2.LINE_AA) if v<.45 else fly(P,x0+(x0-960)*max(0,v-.4)*.6,y0-60*max(0,v-.4),k,0,'jp',i%2))
        elif t<r1-1.5: q=(t-a+.5)*.62+i*.31; X=(q%1.6)/1.6; fl=i%2; x=-200+X*2300; fly(P,W-x if fl else x,170+(i%5)*92+40*math.sin(q*5),.40,.12*math.sin(q*5),'jp',fl)
s.do(ships,0); s.do(birds,0); s.do(booms([(a+.35+i*.45,x,y-60) for i,(x,y,k) in enumerate(SH)]+[(a+2.3+i*.55,r_.uniform(200,1750),r_.uniform(600,860)) for i in range(9)],1.),0); s.shake=[(a+.35+i*.45,20) for i in range(4)]+[(a+2.3+i*.55,9) for i in range(9)]
s.do(lambda P,t:(pr(P,lemonade,960+RR*.72,900+(300*max(0,t-a-.5)**2 if t>a+.5 else 0),.55,max(0,t-a-.5)*4),wear(P,s,'US',t,shades,.86,-40-(0 if t<s.on(180)-.6 else 150*ez((t-s.on(180)+.6)/.4))) if t<s.on(180)-.1 else None),1)
def pier(I):
    c=Tx(); [ink(c,[(x,620),(x,900)],34,x,.01,.01,2,col=LK) for x in (560,820,1100,1360)]; [ink(c,[(x,620),(x,900)],20,x,.01,.01,2,col=(.52,.38,.28)) for x in (560,820,1100,1360)]; c.flush(I); shape(I,c,[(500,560),(1420,560),(1470,640),(450,640)],(196,146,98),13,3); [ink(c,[(560+i*100,562),(530+i*108,638)],6,i,.02,.02,1.5,a=.6) for i in range(9)]; c.flush(I)
s.do(lambda P,t:P(prop(pier)[0],prop(pier)[1],0,960,948,.92,.92),0)
def soot(I,t):
    k=ez((t-a-.4)/2.)*(1-.35*ez((t-r1)/2)); return cv2.addWeighted(I,1-.38*k,np.full_like(I,(52,46,56)),.38*k,0)
s.post.append(soot); s.feel('US',t0,a,mc=26); s.feel('US',a,r1-.2,ba=-.9,eo=1.3,eo2=1.3,mc=-14,mw=60.,px=0.); s.feel('US',r1-.2,99,ba=1.,eo=.85,eo2=.85,mc=-16,px=0.)
s.cam=[(t0,960,620,1.15),(s.on(178),960,640,1.3),(s.off(178),960,560,1.25),(a-.6,960,460,1.35),(a+.2,960,560,1.0),(r1-.4,960,580,1.05),(s.on(180)-.4,960,760,1.5),(s.off(180)+.6,960,770,1.85)]; s.end(1.)
# --- 4. «Правда?»: позади война идёт давно — взрывы, дым; Китай трогает США за плечо, США пятится в общий строй
s=ch.stage(plain,ground=880); t0=s.t0; s.wait(1.2); s.say(181,gap=.4); s.say(182,gap=1.3); tp=s.on(181)-.55
s.put('US',[(t0,1085),(s.off(182)-.3,1085),(s.off(182)+.9,1060)],.72,z=3,y=[(t0,1010),(s.off(182)-.3,1010),(s.off(182)+.9,905)]); s.A['US']['hop']=lambda t:hop(rng(t0,tp-.1,.30),44,.27)(t)+hop([s.on(181)+.05],110,.42)(t)
for w,x in (('PL',170),('GB',480),('SU',1290),('FR',1620)): s.put(w,[(t0,x)],.62,y=800,z=0)
s.put('CN',[(t0,790),(tp-.6,790),(tp,805),(s.off(182)+.3,805),(s.off(182)+1.,780)],.62,y=[(t0,800),(tp-.6,800),(tp,880),(s.off(182)+.3,880),(s.off(182)+1.,800)],z=1)
for w in ('PL','GB','CN','SU','FR'): s.feel(w,t0,99,ba=.1,eo=.62,eo2=.62,mc=-8,px={'PL':.6,'GB':.5,'CN':.6,'SU':-.5,'FR':-.6}[w],py=.3)
hz=[(t0+.25,380,560),(t0+1.3,1500,545),(t0+2.5,760,555),(t0+3.6,1720,560),(t0+4.7,180,550)]
s.do(lambda P,t:[smoke(P.I,*P.xy(x+30*i,560),2.6*P.c[2],t*.7,i,7,(92,88,96)) for i,x in enumerate((250,900,1430,1760))],0); s.do(lambda P,t:[flame(P.I,*P.xy(x+30*i,575),1.5*P.c[2],t,i) for i,x in enumerate((250,900,1430,1760))],0); s.do(booms(hz,.55),0); s.do(lambda P,t:[fly(P,-200+(t-t0)*300-i*330,250+i*60+14*math.sin(t*2+i),.26,.02*math.sin(t*3+i),'de') for i in range(3)],0); s.shake=[(q[0],5) for q in hz]+[(s.on(181)+.45,8)]
def busy(P,t):                                                           # каждый занят своим
    if tp-.15<t<s.on(181)+.35: x,j_,_,_=pose(s,'CN',t); P(mitt_spr(int(t*12)%3),80,80,936-26*abs(math.sin((t-tp)*9)),815,1.25,1.25)
    x,y=grip(P,s,'SU',t,.72+.12*math.sin(t*4),-.72+.05*math.sin(t*8),1.2)                     # вытирает лоб
    X,Y=grip(P,s,'GB',t,-.98,.30+.16*math.sin(t*3.2),m=0); pr(P,beans,X-6,Y+36,.42); P(mitt_spr(int(t*12)%3),80,80,X+16,Y,-1.2,1.2)
    a_=(t*1.1)%1; [grip(P,s,'PL',t,.70-.25*a_,-.30+sg*.10,1.05) for sg in (0,)]
    X,Y=grip(P,s,'FR',t,.95,.05,m=0); pr(P,baguette_,X+20,Y+40,.34,-1.0+.1*math.sin(t*3)); P(mitt_spr(int(t*12)%3),80,80,X,Y,1.2,1.2)
    if t>s.on(182)-.1: grip(P,s,'US',t,.86+.06*math.sin(t*9),-.80+.05*math.sin(t*13),1.35)
s.do(busy,2); s.feel('US',t0,tp+.2,ba=1.,mc=-14,eo=.9,eo2=.9,mw=96.); s.feel('US',s.on(181)-.1,s.on(182),px=-.8,py=-.5,eo=1.3,eo2=1.3,ps=.7,mc=-6,mw=50.); s.feel('US',s.off(182),99,cheek=.6,mc=10,px=.5,py=.3)
s.cam=[(t0,1030,820,1.6),(t0+.7,960,600,1.0),(tp-.5,950,610,1.04),(s.on(181)+.1,870,680,1.45),(s.off(181)+.3,870,680,1.5),(s.on(182),1010,740,1.42),(s.off(182)-.2,1010,740,1.5),(s.off(182)+1.,960,600,1.05)]; tint(s,(.94,.96,1.)); s.end(.8)
# --- 5. Германия объявляет войну
m=ch.map([(0,-20,46,.62)]); t0=m.t0; m.OC=[('c','DE',['Poland','Czechoslovakia','Denmark','Norway','Netherlands','Belgium','Luxembourg','Hungary','Romania','Bulgaria','Yugoslavia','Greece'],-9,.01)]; m.put('US',[(t0,(-96,38))],.62); m.put('DE',[(t0,(10.5,51))],.44); m.put('IT',[(t0,(13,41.6))],.38,z=1)
m.say(183,gap=.4); m.say(184,gap=.4); m.say(185,gap=.4); m.do(lambda P,t:(lambda u:warp(P.I,spr('fp',S.fmtpaper,840,410,1100,670),130,130,*(lambda A,B:(A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u-260*math.sin(u*3.14)))(P.xy(*ll(8,53)),P.xy(*ll(-90,40))),.55,.55,u*12) if 0<u<1 else None)((t-t0-.8)/1.6),1); m.feel('US',t0+2.4,99,ba=.9,eo=1.1,mc=-8,px=.8); m.feel('DE',m.off(184)-.2,99,eo=.9,px=.3); m.mc=[(t0,-40,46,.42),(t0+2.6,-40,46,.42),(m.on(184)-.1,12,46,1.8),(m.t+.5,11.6,47,2.0)]; m.end(.7)
# --- 6. Полгода Япония
m=ch.map([(0,122,14,.52)]); t0=m.t0; m.say(186,gap=.4); g=m.on(186); m.say(187,gap=.6); m.say(188,gap=.4); m.put('JP',[(t0,(137,35)),(g+2,(137,35)),(m.off(186),(127,16))],.56); m.put('AU',[(t0,(134,-26))],.52); m.put('US',[(t0,(171,24))],.50)
m.OC=[('c','JP',['French Indo-China','Laos','Cambodia','Cochin China','Hong Kong'],g+1.2,.5),('c','JP',['Philippines'],g+3.0,.6),('c','JP',['Malaysia','Brunei','Siam'],g+4.0,.7),('p','JP',[(g+4.8,[(97.8,16),(99.6,16),(99,12),(98,13)]),(g+6.4,[(92,26),(98.4,27.6),(99.6,16),(98.4,10),(94,16)])],['British Raj','Chinese warlords','None','Tibet','Siam','India']),('c','JP',['Dutch East Indies'],g+5.6,1.)]
m.AR=[('JP',[(131,31),(125,24),(121.6,17)],g+1.6,1.3,54),('JP',[(121,22),(114,12),(104,3.4)],g+2.7,1.5,54),('JP',[(125,12),(123,3),(113,-5)],g+4.2,1.5,54),('JP',[(105,14),(101,16.4),(97.4,20)],g+4.6,1.2,46)]; m.do(burn([(114.2,22.4),(121,14.8),(103.8,1.5),(96.2,17.),(106.8,-6.2)],g+2.,.95,.9),0); m.feel('AU',g+4.5,99,py=-.6,eo=1.25,eo2=1.25,ba=-.8,mc=-8,mw=56.); m.feel('JP',g,99,ba=1.,mc=10); m.feel('US',t0,m.on(188),px=-.6,ba=.4)
m.mc=[(t0,134,22,.50),(g+2,124,18,.60),(m.off(186),122,6,.60),(m.on(187)+.2,133,-16,.85),(m.off(187),133,-16,.9),(m.on(188)+.2,160,14,.72),(m.t+.3,166,20,.85)]; m.end(.4)
# --- 7. Корабли как пирожки
s=ch.stage(shipyard,ground=900); t0=s.t0; s.wait(.8); s.say(189,gap=.3); s.say(190,gap=.6); s.say(191,gap=.4); e=s.t; s.put('US',[(t0,1480)],.70,z=2,y=1010); s.put('JP',[(t0,2300),(s.on(190)-.7,2300),(s.on(190),1000)],.0001,y=400,in_=1e9)
def belt(P,t):
    P(prop(beltf)[0],prop(beltf)[1],0,960,770,1.,1.); 
    for i in range(12):
        x=270+((t-t0)*250-i*430); 
        if 200<x<2300: pr(P,liberty,x,776-3*abs(math.sin(t*12+i)),.40*min(1,(x-200)/160)); smoke(P.I,*P.xy(x,640),.5*P.c[2],t,i,2,(180,176,176)) if x<700 else None
    P(spr('arch',lambda I:(lambda c:(wash(I,mask([(60,440),(120,380),(420,380),(480,440),(480,560),(410,540),(340,480),(200,480),(130,540),(60,560)]),(150,90,70),1,.2),ink(c,[(60,560),(60,440),(120,380),(420,380),(480,440),(480,560)],13,3,.02,.02,1,col=LK),ink(c,[(130,560),(130,540),(200,480),(340,480),(410,540),(410,560)],10,4,.02,.02,1,col=LK),c.flush(I)))(Tx()),40,360,500,580),0,0,40,360,1.,1.)
    for i,(x,w) in enumerate(((640,'WM1'),(900,'WM3'),(1160,'GIRL'),(1420,'WM1'))):
        hit=max(0,math.sin(t*8+i*1.3)); P(ball(w,dict(eo=1.,eo2=1.,mw=76.,mc=18.,ba=.4,px=.2,py=-.2),int(t*6+i)%3),OX,OY_,x,1040-RR*.95*.40-5*hit,.40,.40,.05*math.sin(t*8+i)); P(mh(t),80,80,x+70,900-50*hit,1.,1.); pr(P,hammer,x+80,900-50*hit,.42,.9-1.1*hit); (cv2.circle(P.I,tuple(int(q) for q in P.xy(x+130,800)),int(12*P.c[2]),(140,230,255),-1,cv2.LINE_AA) if hit<.12 else None)
def hammer(I): c=Tx(); ink(c,[(960,760),(960,470)],22,3,.02,.02,1,col=LK); ink(c,[(960,760),(960,470)],12,3,.02,.02,1,col=(.7,.5,.32)); c.flush(I); shape(I,c,[(890,420),(1040,420),(1040,500),(890,500)],(120,126,136),11,4)
s.do(belt,0)
def sunk(P,t):                                                          # вставка: Япония топит корабль
    u=ez((t-s.on(190)+.4)/.25)*(1-ez((t-s.on(191)-.6)/.3))
    if u<=.02: return
    J=np.zeros((620,900,3),np.uint8); J[:]=(222,196,150); J2=cv2.resize(bgimg(ocean_d),(900,506)); J[57:563]=J2; 
    A_=np.full((H,W,3),0,np.uint8); A_[:]=cv2.resize(bgimg(ocean_d),(W,H)); Q=Pt(A_,960,540,1.); v=max(0,t-s.on(190)); pr(Q,liberty,620,800+120*min(1,v*.4)*v*.6,.95,.5*min(1,v*.5)); pr(Q,carrier('jp'),1350,850+4*math.sin(t*2),.70); sea(Q,t,800,(66,140,172),14,260,1.,0); p=face(s,'JP',t)[0]; Q(ball('JP',p,int(t*12)%4),OX,OY_,1350,560,.95,.95,.04*math.sin(t*9)); booms([(s.on(190)+.05,620,640)],1.4)(Q,t); fr=cv2.resize(A_,(int(860*u),int(484*u)),interpolation=3) if u>.05 else None
    if fr is not None: h_,w_=fr.shape[:2]; x,y=130,60; cv2.rectangle(P.I,(x-12,y-12),(x+w_+12,y+h_+12),(40,30,36),-1); cv2.rectangle(P.I,(x-7,y-7),(x+w_+7,y+h_+7),(236,244,250),-1); P.I[y:y+h_,x:x+w_]=fr
s.do(sunk,2); s.feel('US',t0,s.on(190),mc=30,px=-.5); s.feel('US',s.on(190),s.on(191),px=-.8,eo=.8,eo2=.8,mc=20); s.cam=[(t0,900,560,1.0),(s.on(189)+2,820,600,1.12),(s.off(189)-3.2,960,560,1.0),(s.on(190),960,540,1.0),(s.on(191)+.5,960,540,1.0),(s.on(191)+1.2,1300,680,1.35),(e,1300,680,1.4)]; s.end(.5)
# --- 8. То, что не хотели показывать
s=ch.stage(camp); t0=s.t0; s.say(192,gap=.6); s.say(193,gap=.5); s.wait(.5); s.say(194,gap=.7); s.put('US',[(t0,960),(s.off(192)+.3,960),(s.off(192)+1.4,1610)],.82,z=5,y=1080)
def folk(P,t): 
    for i,(x,y) in enumerate(((520,860),(640,880),(730,850),(900,880),(1040,856),(1160,884))): k=(.30,.34,.22,.32,.24,.34)[i]; P.sh(x,y,RR*.86*k,12*k); P(ball('ISS',dict(eo=.78,eo2=.78,mw=58.,mc=-10.,ba=-.7,px=0.,py=.1),(int(t*4)+i)%3,(S.flat((120,110,104)),0,0,S.kerch((150,120,140)),0,S.fedora)[i]),OX,OY_,x,y-RR*.95*k,k,k,.02*math.sin(t*1.5+i))
def f_iss(I,m,p,sd,c): wash(I,m,(244,214,180),1,.12,.06); c.flush(I); ink(c,smooth(G(p,[(-200,-190),(-120,-262),(0,-284),(120,-262),(200,-190)]),7),64,sd,.05,.05,2,col=(.14,.11,.13)); c.flush(I); wash(I,band(m,mask(G(p,[(-60,170),(60,170),(60,200),(-60,200)]))),(214,40,52),1,.05); 
HAT['ISS']=(f_iss,None)
s.do(folk,0); s.do(lambda P,t:P(prop(wire)[0],prop(wire)[1],prop(wire)[2],960,1110,1.05,1.05),0)
def curtain(P,t):                                                       # США прикрывает угол карты, карта отдёргивает
    u=ez((t-s.on(192)-.0)/.3)*(1-ez((t-s.off(192)-.35)/.5)) if t>t0 else 0; u=1-ez((t-s.off(192)-.35)/.6)
    if u>0: M=mview(3200,1700,.8); h=int(H*u); P.I[:h]=M[H-h:]; cv2.rectangle(P.I,(0,max(0,h-16)),(W,h),(220,236,244),-1); [P(mh(t),80,80,960+sg*(RR*.9),760,1.6,1.6) for sg in (-1,1)]; act(s,P.I,'US',t,Pt(P.I,960,540,1.))
s.do(curtain,2); s.feel('US',s.off(192),s.on(194),px=-.8,py=.4,eo=.7,eo2=.7,mc=-12,ba=-.8,cheek=.5); s.feel('US',s.off(194),99,px=-.8,py=.4,eo=.6,eo2=.6,mc=-14,ba=-.9); s.cam=[(t0,960,540,1.0),(s.off(192)+1.,960,560,1.0),(s.off(193)-3,860,740,1.45),(s.off(193)+.3,860,740,1.5),(s.on(194)+.2,1300,760,1.3),(s.off(194)+.4,1300,760,1.36)]; s.end(1.)
# --- 9. Волки Атлантики
s=ch.stage(ocean_n); t0=s.t0; s.say(195,gap=.7); s.say(196,gap=.6); s.say(197,gap=.7); k0=s.t; s.say(198,gap=1.2); k1=s.t; s.wait(1.9); s.say(199,gap=.4); s.wait(.6); T=s.t; s.put('GB',[(t0,300)],.0001,in_=1e9); s.put('DE',[(t0,300)],.0001,in_=1e9); s.put('CA',[(t0,300)],.0001,in_=1e9)
def atl(P,t):
    wv=(40,62,92); far=t<s.on(197)-.4 or t>k1+1.5
    for i in range(5): x=((i*470+(t-t0)*46)%2500)-250; pr(P,liberty,x,640+12*math.sin(t*1.3+i),.34,.05*math.sin(t*1.3+i+1))
    sea(P,t,630,(46,70,104),12,300,.8,0)
    x=1240 if t<s.on(197) else 1240; b=16*math.sin(t*1.2); pr(P,liberty,520,800+b,.86,.05*math.sin(t*1.2+1)); p=face(s,'GB',t)[0]; P(ball('GB',p,int(t*12)%4),OX,OY_,500,800+b-292-8*ch.talk('GB',t),.44,.44,.05*math.sin(t*1.2+1))
    sea(P,t,780,(36,56,88),18,360,1.,1.)
    # подлодка под водой в разрезе
    u=ez((t-t0-2.)/1.5); 
    if u>0 and t<k1+.5: hh=930+260*(1-u); pr(P,periscope,1300,hh-0+4*math.sin(t*2),.62) if 0 else pr(P,periscope,1300,800+130*(1-u)+4*math.sin(t*2),.52)
    J=P.I.copy(); y0=int(P.xy(0,840)[1]); 
    sea(P,t,846,(28,44,72),14,420,1.1,2.); 
    if u>0 and t<k1+.45: Sx=1300; pr(P,subm,Sx,1050+260*(1-u)+5*math.sin(t*1.5),.78); p=face(s,'DE',t)[0]; Y=990+260*(1-u)+5*math.sin(t*1.5); X_,Y_=P.xy(Sx,Y-14); cv2.circle(P.I,(int(X_),int(Y_)),int(96*P.c[2]),(150,220,240),-1,cv2.LINE_AA); cv2.circle(P.I,(int(X_),int(Y_)),int(96*P.c[2]),(44,34,42),int(10*P.c[2]),cv2.LINE_AA); P(ball('DE',p,int(t*12)%4),OX,OY_,Sx,Y-6,.33,.33,.03*math.sin(t*2)); 
    for i in range(3):                                                  # стая
        xx=300+i*620+30*math.sin(t+i); (pr(P,periscope,xx,846+30*math.sin(t*1.1+i)+90*(1-ez((t-t0-2.4-i*.4)/1.)),.30) if t<s.on(196) else None)
def cana(P,t):
    u=ez((t-s.off(197)-.1)/.9)
    if t>s.off(197) and t<T+9: x=2300+(1560-2300)*u; b=10*math.sin(t*1.7); pr(P,fishboat,x,850+b,.80,.04*math.sin(t*1.7),1); p=face(s,'CA',t)[0]; P(ball('CA',p,int(t*12)%4),OX,OY_,x-40,850+b-262-8*ch.talk('CA',t),.42,.42,.04*math.sin(t*1.7)); sea(P,t,852,(28,44,72),14,420,1.1,2.,h=24,foam=0) ; tp=max(0,math.sin((t-k0+.9)*9)) if k0-.9+0<t<k0+.4 or s.off(198)<t<s.off(198)+.5 else 0; P(mh(t),80,80,1395-60*tp if u>.9 else x-200,700+b*.3,1.1,1.1)
    if k1<t<k1+2.6: v=t-k1; P(prop(bomb_)[0],50,100,1420-60*v,600+500*v*v,.5,.5,v) if v<.6 else None
bomb_=S.bomb
s.do(atl,0); s.do(cana,0); s.do(booms([(k1+.55,1300,980)],1.5),1)
def plume(P,t):
    v=(t-k1-.55)/1.5
    if 0<v<1: [cv2.circle(P.I,tuple(int(q) for q in P.xy(1300+(j-6)*26*(1+v),850-(330-abs(j-6)*44)*math.sin(min(1,v*1.3)*math.pi)*1.)),int((34-abs(j-6)*3)*(1-v*.5)*P.c[2]),(246,238,226),-1,cv2.LINE_AA) for j in range(13)]
def hunt(P,t):                                                          # после перелома: самолёты и круги радара
    if t>s.on(199)-.2:
        for i in range(4): fly(P,-300+((t-s.on(199))*260+i*520)%2500,170+i%2*110+10*math.sin(t+i),.42,0,'us' if i%2 else 'gb')
        q=t-s.on(199); X,Y=P.xy(960,700); [cv2.ellipse(P.I,(int(X),int(Y)),(int(900*((q*.45+j/3)%1)*P.c[2]),int(330*((q*.45+j/3)%1)*P.c[2])),0,0,360,(150,226,120),max(1,int(5*(1-((q*.45+j/3)%1)))),cv2.LINE_AA) for j in range(3)]
s.do(plume,1); s.do(hunt,1); s.do(booms([(s.on(199)+2.+i*1.3,(420,1500,900,1750,640)[i],900) for i in range(5)],.7),1); s.shake=[(k1+.55,26)]
s.feel('DE',t0,s.on(198)-.2,eo=.7,eo2=.7,mc=28,py=-.5); s.feel('DE',k0-.7,k0+.3,py=-.8,eo=1.3,eo2=1.3,mc=-6,mw=50.); s.feel('DE',s.on(198),99,ba=-1.,eo=1.35,eo2=1.35,ps=.6,mc=-14,py=-.6); s.feel('CA',t0,99,mc=26,px=-.6)
s.cam=[(t0,960,560,1.0),(s.off(195),960,600,1.05),(s.on(196)+.1,600,640,1.45),(s.off(196),600,640,1.5),(s.on(197)+.1,1300,820,1.6),(s.off(197),1300,820,1.65),(k0-.9,1420,760,1.35),(s.on(198)+.1,1500,680,1.5),(s.off(198),1500,680,1.55),(k1+.3,1300,760,1.1),(k1+2,960,560,1.0),(T,960,580,1.06)]; s.end(.3)
# --- 10. Мидуэй
s=ch.stage(ocean_d); t0=s.t0; s.say(200,gap=.6); s.say(201,gap=2.4); s.say(202,gap=.5); d0=s.off(200)+.3; s.put('JP',[(t0,300)],.0001,in_=1e9); CV=[(420,720,.52),(1250,690,.46),(860,850,.70),(1590,880,.62)]
def fleetj(P,t):
    for i in np.argsort([q[1] for q in CV]):
        x,y,k=CV[i]; h=d0+.9+i*.42; u=ez((t-s.on(202)-i*.5)/4.) if t>h else 0; b=5*math.sin(t*1.4+i); pr(P,carrier('jp'),x+(t-t0)*8*(t<h),y+b+150*k*u*1.6,k,.22*u*(-1)**i)
        if t>h: [flame(P.I,*P.xy(x+q*120*k,y-150*k+120*k*u),2.6*k*P.c[2]*min(1,(t-h)*2)*(1-u*.7),t,i*3+q) for q in (-2,-1,0,1)]; smoke(P.I,*P.xy(x,y-190*k),5.4*k*P.c[2]*min(1,t-h),t*.8,i,8,(44,40,48))
        if i==2: p=face(s,'JP',t)[0]; P(ball('JP',p,int(t*12)%4),OX,OY_,x+(t-t0)*8*(t<h)+260*k,y+b-150*k-RR*.36+150*k*u*1.6-8*ch.talk('JP',t),.40,.40,.04*math.sin(t*3))
        sea(P,t,y+4,(66,140,172),6,260,.9,i,h=60 if i!=3 else 400,foam=1)
def dive(P,t):
    for i in range(12):
        a=d0+i*.17; v=(t-a)/1.0; x1,y1,_=CV[i%4]; x0=x1-520+(i//4)*120
        if 0<v<1.75: x=x0+(x1-x0)*min(1,v)+(v>1)*(v-1)*700; y=-160+(y1-420+160)*min(1,v)-(v>1)*(v-1)*300; fly(P,x,y,.40,.75 if v<1 else -.35,'us'); (P(prop(S.bomb)[0],50,100,x+40*(v-.8)*5,y+60+(v-.8)*900,.32,.32,-.3) if .8<v<1.15 else None)
s.do(fleetj,0); s.do(dive,1); s.do(booms([(d0+.9+i*.42,CV[i][0],CV[i][1]-90*CV[i][2]) for i in range(4)]+[(d0+2.7+i*.3,CV[i%4][0]+(-1)**i*90,CV[i%4][1]-60) for i in range(5)],1.3),1); s.shake=[(d0+.9+i*.42,22) for i in range(4)]; s.feel('JP',t0,d0,px=.4,mc=16,ba=.7); s.feel('JP',d0,s.on(201),py=-.8,eo=1.35,eo2=1.35,ba=-.9,mc=-12)
s.cam=[(t0,960,560,1.1),(s.on(200)+2.,960,580,1.0),(d0,960,500,1.0),(d0+2.4,960,560,1.0),(s.on(201)+.1,1060,560,1.6),(s.off(201),1060,570,1.65),(s.on(202)+.5,960,560,1.05),(s.t,960,580,1.0)]; s.end(.7)
# --- 11. Не так быстро
m=ch.map([(0,180,18,.42)]); t0=m.t0; m.say(203,gap=.4); buzz(m.t+.1,m); m.say(204,gap=1.3); m.put('US',[(t0,(176,27))],.56); m.put('JP',[(t0,(138,35))],.50)
m.OC=[('c','JP',JB+['Siam'],-9,.01)]
ISL=[(160,-9.4),(167,-5),(173,1.6),(168,9),(158,7),(150,14),(145.6,15.4),(134.5,7.3),(125,10.8),(141.3,24.8),(128,26.6)]
def hops(P,t):
    u=(t-m.on(204)-1.4)/.42
    for i,(lo,la) in enumerate(ISL):
        if u>i: X,Y=P.xy(*ll(lo,la)); k=min(1,(u-i)*2)*(1+.4*max(0,1-(u-i)*2)); cv2.circle(P.I,(int(X),int(Y)),int(17*k),(40,30,36),-1,cv2.LINE_AA); cv2.circle(P.I,(int(X),int(Y)),int(12*k),(214,130,60),-1,cv2.LINE_AA)
        if i and u>i: A,B=P.xy(*ll(*ISL[i-1])),P.xy(*ll(lo,la)); v=min(1,(u-i)*1.6); cv2.line(P.I,tuple(int(q) for q in A),(int(A[0]+(B[0]-A[0])*v),int(A[1]+(B[1]-A[1])*v)),(40,30,36),6,cv2.LINE_AA)
m.do(hops,0); m.feel('US',m.off(203)+.1,99,ba=-.4,eo=1.1,px=-.5,mc=-6); m.mc=[(t0,172,26,.62),(m.off(203),172,27,.7),(m.on(204)+1.,165,14,.46),(m.t+.5,152,15,.5)]; m.end(.6)
# --- 12. Сколько же островов
s=ch.stage(ocean_d); t0=s.t0; s.wait(3.1); s.say(205,gap=.1); s.say(206,gap=.6); T=s.t; s.put('US',[(t0,300)],.0001,in_=1e9); s.put('JP',[(t0,1500)],.0001,in_=1e9)
IS=[(480,960,.95),(1040,850,.66),(1400,770,.46),(1180,700,.33),(1500,650,.25),(1330,612,.18),(1570,588,.13),(1440,568,.10),(1620,555,.07),(1500,547,.05),(700,640,.2),(420,600,.14),(860,580,.1),(250,566,.08),(620,556,.06)]
HP=[(t0+.3,0),(t0+1.2,1),(t0+2.0,2)]
def isl(P,t):
    for x,y,k in sorted(IS,key=lambda q:q[1]): pr(P,island,x,y+60*k,k); sea(P,t,y+36*k,(66,140,172),4,200,.8,x,h=max(8,30*k),foam=0) if k>.3 else None
    a=[(-300,500,.62)]+[(IS[i][0],IS[i][1]-20*IS[i][2],.62*IS[i][2]/.95*1.05) for _,i in HP]; x,y,k=a[0]; r=0
    for (tt,i),A,B in zip(HP,a,a[1:]):
        v=(t-tt)/.55
        if v>=0: v=min(1,v); x=A[0]+(B[0]-A[0])*v; k=A[2]+(B[2]-A[2])*v; y=A[1]+(B[1]-A[1])*v-260*math.sin(v*math.pi)*(k/.6)**.5; r=.5*math.sin(v*math.pi)
    p=face(s,'US',t)[0]; P(ball('US',p,int(t*12)%4),OX,OY_,x,y-RR*.95*k-10*ch.talk('US',t),k,k,r); [ (pr(P,flagus,IS[i][0]-190*IS[i][2],IS[i][1]+4,.62*IS[i][2]) if t>tt+.5 else None) for tt,i in HP]
    if t>s.on(206)-.35: u=ez((t-s.on(206)+.35)/.3); p=face(s,'JP',t)[0]; P(ball('JP',p,int(t*12)%4),OX,OY_,1570,600+40-60*u-RR*.95*.17,.17,.17)
s.do(isl,0); s.do(lambda P,t:[dust(P.I,*P.xy(IS[i][0],IS[i][1]),(t-tt-.5)/.5,IS[i][2]) for tt,i in HP],1); s.feel('US',t0,s.on(205),eo=1.1,mc=24,px=.6); s.feel('US',s.off(205),99,px=.6,py=-.3,eo=.8,eo2=.8,ba=-.9,mc=-14); s.feel('JP',t0,99,mc=20,px=-.4)
s.cam=[(t0,560,720,1.2),(t0+1.4,900,660,1.3),(t0+2.6,1300,620,1.8),(s.on(205),1380,620,2.1),(s.off(205)-.3,1380,620,2.1),(s.off(205)+.1,1460,560,1.5),(s.on(206)-.2,1560,560,2.6),(s.off(206)+.2,1560,560,2.7),(T+.6,960,540,1.0)]; s.wait(.8); fade(s,s.t-.3,s.t+.4); s.end(.5)
ch.done()
if __name__=='__main__': main(ch)
