# c10.py — глава 10 «С двух сторон» (252–287)
from sets10 import *
from fx import *
from c8 import scroll,E3,SKN,sil,desk
from c6 import OCD,FRZ,FRS
ch=Ch(10); mh=lambda t:mitt_spr(int(t*12)%3)
def hatspr(w): 
    def f(I): c=Tx(); HAT[w][1](I,c,{**BASE,'k':KH,'x':960,'y':760},5); c.flush(I)
    f.__name__='hat_'+w; return f
def dots(P,t,L,cc): [cv2.circle(P.I,tuple(int(q) for q in P.xy(x,y)),max(1,int(r*P.c[2])),cc,-1,cv2.LINE_AA) for x,y,r in L]
# --- 1. Италия передумала
s=ch.stage(coastit,ground=930); t0=s.t0; s.wait(.5); s.say(252,gap=.2); s.say(253,gap=.35); s.say(254,gap=.35); T=s.t+1.; o=[s.on(n) for n in (252,253,254)]; f=[s.off(n) for n in (252,253,254)]; hp=o[2]+.55
s.put('IT',[(t0,1050),(t0+1.,820),(t0+2.1,1080),(f[0],880),(o[1]+.2,880),(o[1]+.5,960),(o[2],960),(hp+1.,960),(T,1080)],.74,z=2); s.put('DE',[(t0,330),(o[1]-.1,330),(o[1]+.25,560),(f[1],600),(hp+.6,600),(hp+1.1,500)],.72,z=1); s.A['IT']['hat']=1
def shipsf(P,t):
    u=(t-t0)/(T-t0)
    for i,(x,y,k,fn) in enumerate(((1500,540,.16,battleship),(1240,530,.12,liberty),(1720,560,.18,liberty),(1050,524,.09,liberty),(1380,600,.24,battleship),(1640,640,.28,liberty))): pr(P,fn,x-90*u,y+3*math.sin(t*1.7+i)+26*u,k*(.6+1.1*u),.02*math.sin(t*1.7+i),1); sea(P,t,y+4+26*u,(70,150,190),3,200,.8,i,h=22,foam=0)
def hatf(P,t):
    s.A['IT']['hat']=0 if hp-.05<t<hp+.95 else 1; x=xof(s,'IT',t)
    if hp-.05<t<hp+.95: v=(t-hp)/.9; v=min(1,max(0,v)); pr(P,hatspr('IT'),x,930-RR*.74*1.95-300*math.sin(v*3.1416)-20,.74,v*12.56,mid=1); 
def badge(P,t):
    x=xof(s,'IT',t)
    if t>hp+.95: x_,j,r,_=pose(s,'IT',t); B=spr('bdg',lambda I:(lambda c:(shape(I,c,el(960,540,50,50,28).tolist()[:-1],(250,246,238),9,3,4),wash(I,mask(star(960,540,36,15,5,-math.pi/2)),(50,90,190),1,.03),c.flush(I)))(Tx()),890,470,1030,610); k=.95*(1+.8*max(0,1-(t-hp-.95)*4)); P(B,70,70,x+10,930-RR*.74*2.25-j*.74,k,k,r)
    if hp-.3<t<hp: P(mh(t),80,80,x+60,930-RR*.74*1.9,1.4,1.4)
    if o[1]<t<f[1]+.2: P(mh(t),80,80,xof(s,'DE',t)+RR*.6+60*abs(math.sin(t*9)),760,1.4,1.4)
s.do(shipsf,0); s.do(hatf,0); s.do(badge,1); s.feel('IT',t0,f[0],py=-.4); s.feel('IT',f[0],o[2],px=-.8,eo=1.2,eo2=1.2,ba=-.5,mc=-6); s.feel('DE',f[2],99,ba=-.6,eo=1.35,eo2=1.35,mo=50.,mw=70.,mc=-8); s.feel('IT',f[2],99,mc=36,px=.4)
for a,b in ((t0,t0+1.),(t0+2.1,f[0])): s.feel('IT',a,b,px=-.7)
s.cam=[(t0,960,560,1.05),(o[0]+.3,960,620,1.3),(f[0],940,620,1.35),(o[1]+.1,760,640,1.4),(f[1],760,640,1.45),(o[2]+.2,940,560,1.35),(hp+.4,960,520,1.15),(T,900,560,1.25)]; s.t=T; s.end(.0)
# --- 2. Карта: Италию занимают
m=ch.map([(0,13,42,2.)]); t0=m.t0; m.say(255,gap=.2); a=m.on(255); T=m.t
m.OC=[('c','DE',[c for c in OCD],-9,.01),('c','DE',['Italy'],a+2.2,1.1),('p','AL',[(a+4.4,[(8,36),(20,36),(20,38),(15,37.6),(8,37)]),(a+6.,[(8,36),(20,36),(20,41),(14,41.2),(8,40.6)]),(T+1.5,[(8,36),(20,36),(20,43.6),(12.6,43.4),(8,43.2)])],['Greece','Yugoslavia','Tunisia','Albania'])]
m.put('IT',[(t0,(12.8,42.4)),(a+2.4,(12.8,42.4)),(a+2.8,(13.4,42.)),(T,(13.6,41.6))],.30,z=2); m.put('DE',[(t0,(11.4,50.)),(a+1.8,(11.4,49.6)),(a+2.6,(11.,46.0)),(a+5,(11.,46.)),(T,(11.,46.2))],.36); m.put('GB',[(t0,(18.6,34.)),(a+4.4,(18.6,34)),(a+5.2,(18.4,38.)),(T,(18.4,39.))],.28,z=3); m.put('US',[(t0,(12.4,33.4)),(a+4.4,(12.4,33.8)),(a+5.4,(10.2,37.8)),(T,(10.2,38.6))],.28,z=3)
m.AR=[('DE',[(11.4,48.4),(11.4,45.6),(12.6,42.4)],a+1.8,1.,50),('US',[(12.8,35),(14.4,37.8),(14.6,40.4)],a+4.5,1.2,44)]; m.feel('IT',a+2.2,99,ba=-.9,eo=1.25,eo2=1.25,mc=-10,mw=60.); m.feel('DE',a+1.6,99,ba=1.,mc=-12,py=.4); m.do(burn([(13.4,41.2),(14.6,41.6),(12.2,42.8),(15.,40.4)],a+5.2,.4,.7),0); m.shake=[(a+2.6,34)]; m.mc=[(t0,13,43.4,1.8),(a+2.6,12.6,44.4,2.2),(a+5,14,42.4,2.0),(T+.4,13.6,43,2.2)]; m.end(.3)
# --- 3. Медведь с ящиком
s=ch.stage(cassino,ground=940); t0=s.t0; s.wait(1.5); s.say(256,gap=.2); s.say(257,gap=.5); s.say(258,gap=.4); o=[s.on(n) for n in (256,257,258)]; f=[s.off(n) for n in (256,257,258)]; T=s.t+.5
s.put('GB',[(t0,-150),(t0+1.2,560),(o[0]+.2,560),(o[0]+.6,620)],.66,z=2,y=[(t0,960),(o[0]+.4,960),(o[0]+.8,980)]); s.put('PL',[(t0,2100),(o[1]-.6,2100),(o[1],1480),(o[2]+3,1480)],.62,z=1)
def bear10(P,x,y,k,t,mv=1.,cr=1,sal=0.):
    b=10*abs(math.sin(t*5.5))*mv; w=.34*math.sin(t*5.5)*mv
    for sg,dx in ((1,-42),(-1,44)): J,ax,ay=prop(bearleg); P(J,ax,16,x+dx*k,y-150*k-b*k,k*.72,k*.72,sg*w)
    P.sh(x,y+2,120*k,14*k); J,ax,_=prop(beararm); (P(J,ax,14,x+62*k,y-440*k-b*k,k*.9,k*.95,-.5-2.15*sal) if sal>0 else None); J,ax,ay=prop(bearb); P(J,ax,ay,x,y-62*k-b*k,k,k,.03*math.sin(t*5.5)*mv)
    J,ax,_=prop(beararm)
    if cr: pr(P,crate,x+110*k,y-240*k-b*k,k*.95,.03*math.sin(t*11)*mv); P(J,ax,14,x+20*k,y-440*k-b*k,k*.9,k*.9,-.75)
    elif sal>0: 0
def bearw(P,t):
    st=o[1]-.3; v0,x0=300,-420; x=x0+v0*(t-t0-1.); X1=x0+v0*(st-t0-1.); X1=min(X1,1080); x=min(x,X1); mv=1. if x<X1-1 else 0.
    pt=o[1]+1.; sal=ez((t-pt)/.35)
    if t<pt-.4: bear10(P,x,955,1.,t,mv,1)
    else: pr(P,crate,x+240,960,.95); bear10(P,x,955,1.,t,0.,0,sal); 
    if t>f[2]-2.1: u=ez((t-f[2]+2.1)/.3); pr(P,stripes,x-46,955-370,.9*(1+1.2*(1-u)),0,mid=1) if u>0 else None; dots(P,t,[(x-46+math.cos(q)*(60+150*v),585+math.sin(q)*(50+130*v),9*(1-v)) for v in [(t-f[2]+2.1)/.7] if 0<v<1 for q in np.linspace(0,6.28,11)],(90,220,255))
s.do(booms([(t0+.4+i*.8,(760,1300,1000,1150,880,1220,960)[i%7],(560,520,400,600,470,640,520)[i%7]) for i in range(16)],.55),0); s.do(bearw,0); s.do(lambda P,t:[smoke(P.I,*P.xy(x,y),1.8*P.c[2],t*.6,i,5) for i,(x,y) in enumerate(((940,260),(1130,250),(720,560)))],0)
s.do(lambda P,t:(lambda x:(P(mh(t),80,80,x-RR*.62,800+10*math.sin(t*8),1.2,1.2) if t>o[1] else None))(xof(s,'PL',t)),1); s.feel('GB',t0,o[0]-.9,px=.5,mc=10); s.feel('GB',o[0]-.9,o[1],px=-.1,eo=1.3,eo2=1.3,ba=-.6); s.feel('GB',o[1],99,px=.8,eo=1.2,eo2=1.2,ba=-.5,mc=0,mw=50.); s.feel('PL',o[2],99,px=-.7,mc=34,eo=1.05); s.shake=[(t0+.4+i*1.6,6) for i in range(6)]
s.cam=[(t0,960,540,1.0),(o[0]-.4,700,640,1.25),(f[0],760,650,1.35),(o[1]-.2,1080,620,1.15),(f[1],1160,620,1.25),(o[2]+2.,1060,600,1.35),(f[2]-2.4,1040,600,1.45),(T,1040,560,1.6)]; s.t=T; s.end(.1)
# --- 4. Змея закурила
s=ch.stage(cassino,ground=940); t0=s.t0; s.wait(.4); s.say(259,gap=.2); s.say(260,gap=.5); s.say(261,gap=.9); o=[s.on(n) for n in (259,260,261)]; f=[s.off(n) for n in (259,260,261)]; T=s.t+.3
s.put('BR',[(t0,-250),(t0+.6,700),(T,760)],.72,z=2)
def snake(P,t):                                                         # змея вырастает из-за Бразилии и курит трубку
    u=ez((t-o[1]+.5)/.5)
    if u<=.02: return
    q=np.linspace(0,1,40); X=880+300*q+0*q; X=900+430*q-60*np.sin(q*3.1); Y=950-u*(560*q**1.4)-0; X=X+46*np.sin(q*9+t*3.2)*(1-q*.4); Q=np.int32([P.xy(a,b) for a,b in zip(X,Y)]); z=P.c[2]
    for cc,w in (((40,32,38),74),((86,176,96),56),((140,214,150),18)): cv2.polylines(P.I,[Q],False,cc,int(w*z),cv2.LINE_AA)
    for i in range(3,38,4): cv2.circle(P.I,tuple(int(v) for v in Q[i]),int(10*z),(60,130,220),-1,cv2.LINE_AA)
    pr(P,snakeh,X[-1]+26,Y[-1]-12,1.0,.10*math.sin(t*3.2),mid=1); hx,hy=X[-1]+140,Y[-1]-20
    glowr=max(0,math.sin((t-o[1])*2.6)); cv2.circle(P.I,tuple(int(v) for v in P.xy(hx+44,hy-6)),int((10+7*glowr)*z),(60,150,255),-1,cv2.LINE_AA)
    for j in range(5):                                                  # кольца дыма плывут к горе
        v=((t-o[1])*.36+j/5)%1
        if t-o[1]>v/.36: a,b=int((24+110*v)*z),int((15+62*v)*z); X_,Y_=P.xy(hx+50+90*v+30*math.sin(v*5+j),hy-30-420*v); cv2.ellipse(P.I,(int(X_),int(Y_)),(a,b),8*math.sin(t+j),0,360,(70,62,70),int(max(2,17*(1-v*.6)*z)),cv2.LINE_AA); cv2.ellipse(P.I,(int(X_),int(Y_)),(a,b),8*math.sin(t+j),0,360,(238,234,230),int(max(1,10*(1-v*.6)*z)),cv2.LINE_AA)
def snakeh(I): c=Tx(); shape(I,c,smooth([(860,540),(890,480),(980,460),(1050,500),(1070,550),(1040,590),(960,600),(880,590),(860,540)],6).tolist(),(96,180,88),12,3); [wash(I,mask(el(x,506,17,20)),(255,255,250),1,0) for x in (946,1004)]; [wash(I,mask(el(x+4,508,8,11)),(36,28,34),1,0) for x in (946,1004)]; [ink(c,Z,9,4,.02,.02,1,col=LK) for Z in ([(920,474),(970,486)],[(1034,480),(990,488)])]; ink(c,[(1040,566),(1120,560)],18,5,.02,.02,1,col=LK); shape(I,c,[(1100,520),(1150,516),(1146,576),(1108,578)],(120,76,50),9,6); c.flush(I)
def troop(P,t):                                                         # бразильцы маршируют сзади
    if t>o[2]-.6:
        for i in range(9): x=-120-i*150+(t-o[2]+.6)*300; k=.34; b=26*abs(math.sin(t*7+i)); P.sh(x,880,RR*k*.8,8); P(ball('BR',dict(eo=1.,eo2=1.,ba=.6,mc=16.,mw=76.,px=.6),(int(t*8)+i)%3),OX,OY_,x,880-RR*k-b,k,k,.08*math.sin(t*7+i))
s.do(troop,0); s.do(booms([(t0+.6+i*.9,(1300,1000,1180,880)[i%4],(520,420,600,480)[i%4]) for i in range(12)],.5),0); s.do(snake,0); s.feel('BR',t0,o[1],px=.4); s.feel('BR',f[1],99,px=.6,mc=34,eo=.8,eo2=.8); s.cam=[(t0,900,560,1.05),(o[0]+.2,760,680,1.45),(f[0],760,680,1.5),(o[1]-.5,900,600,1.15),(o[1]+.8,980,580,1.2),(o[2],960,560,1.0),(T,1060,500,1.12)]; s.t=T; s.end(.1)
# --- 5. Надувной танк
s=ch.stage(plain,ground=900); t0=s.t0; s.wait(.5); s.say(262,gap=.2); s.say(263,gap=.4); s.say(264,gap=.35); o=[s.on(n) for n in (262,263,264)]; f=[s.off(n) for n in (262,263,264)]; T=s.t+.45
s.put('GB',[(t0,480),(o[2]-.4,480),(o[2]-.1,1230),(T,1230)],.64,z=2,y=[(t0,920),(T,920)]); s.put('US',[(t0,2200),(o[1]-.7,2200),(o[1]-.1,1540),(T,1500)],.66,z=2,y=930)
def infl(P,t):
    u=min(1,(t-t0+.4)/(o[1]-.5-t0)); st=u*6; q=(math.floor(st)+ez((st%1)*1.8))/6; q=max(.12,min(1,q)); w=.05*math.sin(t*6.5)*(1.3-q); pk=.10*math.exp(-max(0,t-o[1]-.9)*3)*math.sin((t-o[1]-.9)*22) if t>o[1]+.9 else 0
    pr(P,btank,980,890,1.15*(.55+.45*q)*(1+pk),w,ky=1.15*q*(1-pk+.03*math.sin(t*5)))
    if t<o[1]-.4: ph=abs(math.sin(math.pi*st)); X=690; J,ax,ay=prop(pump); pr(P,pump,X,930,.62); P(mh(t),80,80,X,760-70*ph,1.3,1.3); X1,Y1=P.xy(X+30,915); X2,Y2=P.xy(790,860); cv2.line(P.I,(int(X1),int(Y1)),(int(X2),int(Y2)),(44,34,42),int(8*P.c[2]),cv2.LINE_AA)
    if o[1]+.5<t<f[1]+.2: P(mh(t),80,80,1290-40*abs(math.sin((t-o[1])*6)),720,1.4,1.4)
def shh(P,t):
    if t>o[2]-.05: P(mh(t),80,80,xof(s,'GB',t)+46,760+4*math.sin(t*9),1.1,1.1)
s.do(infl,0); s.do(shh,1); s.do(lambda P,t:[pr(P,btank,x,y,.26+.02*i,.04*math.sin(t*2.4+i),ky=(.26+.02*i)*(1+.06*math.sin(t*3+i))) for i,(x,y) in enumerate(((260,640),(620,610),(1380,612),(1720,650)))],0); s.feel('GB',t0,o[0],mc=-8,ba=.6,eo=.7,eo2=.7,px=.6); s.feel('US',o[1]-.7,o[2],px=-.8,eo=1.25,eo2=1.25); s.feel('US',o[2],99,px=-.7,eo=1.2,eo2=.7,ba=-.4,mc=-4)
s.cam=[(t0,760,660,1.35),(o[0]+1.4,760,640,1.3),(f[0],860,640,1.25),(o[1]-.1,1240,640,1.25),(f[1],1240,640,1.32),(o[2]+.2,1260,660,1.45),(T,1240,660,1.55)]; s.t=T; s.end(.05)
# --- 6. Фальшивая армия и корова
s=ch.stage(plain,ground=900); t0=s.t0; s.say(265,gap=.2); a=s.on(265); T=s.t; hr=a+2.7
def farmy(P,t):
    L=[(x,600+R*78,.24+.13*R,R*7+i) for R,(n,sp) in enumerate(((8,250),(6,330),(4,470))) for i in range(n) for x in [120+i*sp+R*40]]
    for x,y,k,i in L: pop=ez((t-t0-(i%7)*.09)/.35); (pr(P,btank,x,y,k*(.8+.2*pop),.05*math.sin(t*2.6+i),ky=k*max(.1,pop)*(1+.05*math.sin(t*3.3+i))) if i!=15 else None)
    x0=700; 
    if t<hr: pr(P,btank,x0,880,.80,.04*math.sin(t*4),ky=.80*(1+.05*math.sin(t*5)))
    else:                                                               # улетает со свистом, петляя
        v=t-hr; x=x0+330*math.sin(v*3.1)+v*260; y=800-430*v+130*math.sin(v*7); k=.80*math.exp(-v*.55); pr(P,btank,x,y,k,v*8+math.sin(v*17)*.5,ky=k*(1-.3*abs(math.sin(v*20))),mid=1) if v<2.6 else None; [dots(P,t,[(x-60*j,y+30*j+20*math.sin(t*30+j),14-3*j)],(250,248,244)) for j in range(1,4)] if v<2.6 else None
    X=2150-(t-t0)*430; X=max(X,1100); mv=X>1101; hd=-.12*math.sin(t*7)*mv; X-=70*math.exp(-((t-hr)*5)**2); pr(P,cow,X,985+(-8*abs(math.sin(t*9)))*mv,1.05,.02*math.sin(t*9)*mv+(-.08*math.exp(-((t-hr)*4)**2)),1); 
    if t>hr+.6: [dots(P,t,[(X-330-30*math.sin(t*6),880+16*math.sin(t*6+1),5)],(60,110,70))]
def spyp(P,t):                                                          # немецкий разведчик считает «танки», корова идёт дальше
    v=(t-hr-1.5)/5.
    if 0<v<1.2: x=-250+2300*v; y=330+30*math.sin(t*2); pilot(P,'DE',x,y,.80,t,s,'de',0,.04*math.sin(t*2),dict(py=.5,px=.3,ba=-.2,mc=24.,eo=1.2,eo2=1.2)); pr(P,binoc,x+70,y-60,.30,mid=1)
s.do(farmy,0); s.do(spyp,1); s.do(lambda P,t:(lambda v:pr(P,S.boom,1010,640,.28*(1+v),0,mid=1) if 0<v<1 else None)((t-hr-4.2)/.16),1); s.do(lambda P,t:(lambda v:pr(P,S.boom,760,800,.5*(1+v),0,mid=1) if 0<v<1 else None)((t-hr)/.18),1); s.cam=[(t0,960,540,1.0),(hr-.5,900,680,1.35),(hr+.3,900,640,1.25),(hr+1.6,1000,480,1.05),(hr+4,960,500,1.08),(T,1060,480,1.12)]; s.end(.1)
# --- 7. Шпион с двумя медалями
s=ch.stage(london,ground=930); t0=s.t0; s.say(266,gap=.35); a,b=s.on(266),s.off(266); T=s.t+.5; s.put('ES',[(t0,640),(a+.4,700),(a+1.6,1180),(a+2.2,1180),(b-.6,760),(T,700)],.78)
SW=[t0+.0,a+.9,a+2.6,b-.9,b-.3]
def medal(P,t):
    n=sum(t>q for q in SW)-1; v=(t-SW[max(0,n)])/.35; c_=abs(math.cos(min(1,v)*3.1416)) if n>0 else 1; g=(n+(v<.5 and n>0))%2; x,j,r,_=pose(s,'ES',t); pr(P,(medalcr,medalgb)[g],x+74,930-RR*.78*.55-j*.78,.95*max(.08,c_),r,ky=.95,mid=1)
    if n>0 and v<1.6: P(mh(t),80,80,x+74+60*math.sin(v*2),930-RR*.78*.55+70,1.2,1.2)
def feet(P,t):                                                          # прохожие: немец слева, британец справа — он каждому свою медаль
    for w,x,sd in (('DE',170,1),('GB',1700,-1)): P.sh(x,880,RR*.5,10); X=xof(s,'ES',t); p=dict(eo=1.,eo2=1.,ba=.1,mc=22.,mw=70.,px=sd*.7); P(ball(w,p,int(t*6)%3),OX,OY_,x,880-RR*.5-18*abs(math.sin(t*5))*(abs(X-x)<640),.52,.52,.05*math.sin(t*5))
s.do(feet,0); s.do(medal,1); s.feel('ES',t0,99,eo=.75,eo2=.75,mc=28); s.feel('ES',a+1.4,a+2.5,px=.8); s.feel('ES',b-.4,99,px=0.,eo2=0.,mc=36); s.cam=[(t0,820,640,1.3),(a+1.6,1100,640,1.25),(b-.6,820,640,1.35),(T,720,660,1.65)]; s.t=T; s.end(.0)
# --- 8. Шестое июня
s=ch.stage(dsea); t0=s.t0; s.wait(.8); s.say(267,gap=.4); T=s.t+.2; a=s.on(267); r_=np.random.RandomState(9); FL=[(r_.uniform(-100,2000),R) for R in range(5) for _ in range((22,15,8,4,0)[R])]
def fleet(P,t):
    for i in range(18): fly(P,-300+((t-t0)*190+i*190+(i%3)*50)%2600,70+(i%4)*56+6*math.sin(t*2+i),.17,0,('us','gb')[i%2])
    dt=t-t0
    for i,(x,R) in enumerate(sorted(FL,key=lambda q:q[1])):
        y=536+(12,34,74,130)[R]+(i*7%11); k=(.07,.13,.22,.36)[R]; pr(P,(battleship,liberty,liberty)[i%3] if R<3 else lcraft,(x+dt*(5+9*R)+300)%2500-300,y+(2+3*R)*math.sin(t*1.6+i),k,.04*math.sin(t*1.6+i)); 
        if i and i%8==0 and R<3: sea(P,t,y+3,((96,118,130),(88,110,124),(80,102,116))[R],3+R*2,220,.8,i,h=60,foam=0)
    for L,(y,k,v,sp) in enumerate(((770,.62,60,820),(960,1.02,110,1060))):
        sea(P,t,y-70,((70,92,108),(58,80,98))[L],12+6*L,330,1.,L*2)
        for i in range(3):
            x=(dt*v+i*sp+L*300)%(sp*3)-420; b=(12+10*L)*math.sin(t*1.7+i*2+L); rr=.07*math.sin(t*1.7+i*2+1+L)
            for j,w in enumerate(('US','GB','CA','US')):
                e=dict(eo=1.15,eo2=1.15,ba=-.7,mc=-8.,mw=50.,px=.7,py=-.1); P(ball(w,e,(int(t*5)+j+i)%3,helmus),OX,OY_,x+(-170+j*96)*k*1.05,y+b-150*k-20*k*abs(math.sin(t*2+j)),.42*k,.42*k,rr+.05*math.sin(t*3+j))
            pr(P,lcraft,x,y+b,k,rr); sea(P,t,y-14,((62,84,100),(48,70,88))[L],10+6*L,300,1.1,L*2+1,h=60 if L==0 else 300) if i==2 else None
    for i in range(14): v=((t*.9+i*.31)%1); dots(P,t,[((i*151)%1920+40*v,900-260*math.sin(v*3.1)*(.4+.6*((i*7)%5)/4),4+4*(i%3))],(214,220,220))
def helmus(I,c,p,sd): from_=__import__('cast'); c.flush(I); q=from_._q(p,0); from_.pc(I,c,q,[(-276,-120),(-270,-240),(-170,-370),(0,-410),(170,-370),(270,-240),(276,-120),(0,-160)],(122,130,92),12,sd)
s.do(fleet,0); s.do(lambda P,t:[cv2.line(P.I,((i*97+int(t*900))%1980,(i*211+int(t*1500))%1100),((i*97+int(t*900))%1980-10,(i*211+int(t*1500))%1100-34),(214,206,200),2,cv2.LINE_AA) for i in range(60)],2); s.cam=[(t0,960,480,1.0),(a+3,960,560,1.0),(T,1060,740,1.6)]; s.t=T; s.end(.1)
# --- 9. Берег: США тащит Канаду
s=ch.stage(dbeach); t0=s.t0; s.wait(1.2); s.say(268,gap=.2); s.say(269,gap=.6); T=s.t+1.6; o=[s.on(268),s.on(269)]; s.put('US',[(t0,1300),(T,760)],.0001,in_=1e9); s.put('CA',[(t0,1300)],.0001,in_=1e9)
def drag(P,t):
    u=(t-t0)/(T-t0); st=(t-t0)*1.5; h=(math.floor(st)+ez((st%1)*1.4))/((T-t0)*1.5); h=min(1,h); x=1300-520*h; y=660+330*h; k=.40+.34*h; pull=.12*math.sin(st*6.28)
    for i in range(7):                                                  # остальные бегут из воды
        q=((t-t0)*.16+i*.143)%1; X=(300,1650,620,1450,140,1800,980)[i]+(q*60); Y=600+q*q*430; kk=.14+.30*q; P.sh(X,Y,RR*kk*.85,9*kk*2); P(ball(('US','CA','GB')[i%3],dict(eo=1.2,eo2=1.2,ba=-.6,mc=-8.,mw=56.,px=.1,py=.2),(int(t*10)+i)%3,helmus),OX,OY_,X,Y-RR*kk-70*kk*abs(math.sin(t*6.5+i)),kk,kk,.12*math.sin(t*6.5+i))
    c_=RR*k; P.sh(x+c_*2.1,y+4,c_*.95,16*k); p,b=face(s,'CA',t); P(ball('CA',p,b,helmus),OX,OY_,x+c_*2.05,y-c_*.88-6*ch.talk('CA',t),k*.96,k*.96,.55+pull*.4); pr(P,bandg,x+c_*2.05,y-c_*1.0,k*.9,.55+pull*.4,mid=1)
    P.sh(x,y+4,c_*.95,16*k); p,b=face(s,'US',t); P(ball('US',p,b,helmus),OX,OY_,x,y-c_*.95-26*k*abs(math.sin(st*3.14)),k,k,-.16+pull); P(mh(t),80,80,x+c_*.98,y-c_*.8,2.1*k,2.1*k); [dust(P.I,*P.xy(x+c_*3.1,y),(st%1),2.*k) for _ in (0,)]
def bandg(I): c=Tx(); shape(I,c,[(760,470),(1160,400),(1168,470),(770,540)],(250,246,236),10,3); c.flush(I); wash(I,mask(el(1000,452,1,1)),(250,246,236),0,0) if 0 else None
def bul(P,t):
    r=np.random.RandomState(4)
    for i in range(80):
        v=(t-t0-i*.12)/.35; x,y=r.uniform(80,1850),r.uniform(520,1040)
        if 0<v<1: h=(30+90*(y-500)/540)*math.sin(v*3.1); [cv2.line(P.I,tuple(int(q) for q in P.xy(x+d*.2*h,y)),tuple(int(q) for q in P.xy(x+d*.5*h,y-h)),(196,204,206) if y<620 else (120,150,170),max(2,int(6*P.c[2])),cv2.LINE_AA) for d in (-1,0,1)]
s.do(drag,0); s.do(bul,1); s.do(booms([(t0+.5+i*.75,(420,1700,560,1800,250,1640)[i%6],(590,640,560,740,760,580)[i%6]) for i in range(12)],.9),0); s.shake=[(t0+.5+i*1.5,14) for i in range(5)]; s.do(lambda P,t:[smoke(P.I,*P.xy(x,y),3.2*P.c[2],t*.5,i,6) for i,(x,y) in enumerate(((200,420),(980,400),(1700,430)))],0); s.do(lambda P,t:[cv2.line(P.I,((i*97+int(t*900))%1980,(i*211+int(t*1500))%1100),((i*97+int(t*900))%1980-10,(i*211+int(t*1500))%1100-34),(214,206,200),2,cv2.LINE_AA) for i in range(50)],2)
s.feel('US',t0,99,px=.6,ba=-.6,eo=1.1,eo2=1.1); s.feel('CA',t0,99,ba=-.8,eo=.7,eo2=.7,px=-.5); s.cam=[(t0,1180,560,1.2),(o[0]+.5,1180,680,1.55),(o[1]+.2,1080,760,1.6),(T,960,620,1.05)]; s.t=T; s.end(.0)
# --- 10. Тише, он спит
s=ch.stage(corr10,ground=900); t0=s.t0; s.wait(.3); s.say(270,gap=.2); a=s.on(270); T=s.t+.2; s.put('DE',[(t0,2150),(t0+.4,1560),(a+2.4,1010),(a+3.0,1010),(a+4.4,900)],.0001,in_=1e9)
def night10(P,t):
    pr(P,door10,330,745,1.0); [cv2.putText(P.I,'z',tuple(int(q) for q in P.xy(400+v*130,200-v*150)),cv2.FONT_HERSHEY_DUPLEX,(1.4+1.6*v)*P.c[2],(240,236,230),4,cv2.LINE_AA) for v in [((t*.5+k*.33)%1) for k in range(3)]]
    x=xof(s,'DE',t); tip=abs(math.sin(t*5)); mv=1 if abs(xof(s,'DE',t+.05)-x)>1 else 0; ring=t<a+3.3; R_=.10*math.sin(t*46)*ring*(int(t*2.2)%2)
    y=1000 if t<a+2.6 else 1000; k=.70; e=dict(eo=1.3,eo2=1.3,ba=-.9,mc=-8.,mw=48.,px=-.7,py=-.2); sit=ez((t-a-3.)/.25)
    pr(P,phone,760,646,.80,R_) if t<a+3.0 else None
    if t>a+2.9: pr(P,phone,900,1000-130+40,.7,.03*math.sin(t*50),ky=.45) if 0 else None
    X=x if t<a+3. else 1010-250*sit; Yb=y-40*tip*mv-(200*math.sin(sit*3.1) if 0<sit<1 else 0)-(372*sit); P.sh(X,1000-372*sit,RR*k*.9,14*k); p=dict(e); 
    P(ball('DE',p,int(t*9)%3),OX,OY_,X,Yb-RR*k*.95+(4*math.sin(t*40) if sit>=1 else 0),k,k,.10*math.sin(t*5)*mv); 
    if sit>=1: pr(P,pillow,X,Yb+16,.70,.02*math.sin(t*40)); [dots(P,t,[(X+sg*(150+30*v),Yb-10-50*v,5*(1-v))],(230,230,240)) for sg in (-1,1) for v in [(t*2)%1]]
    P(mh(t),80,80,X-10,Yb-RR*k*.55,1.1,1.1) if t>a+4.2 else P(mh(t),80,80,X-RR*k*.8,Yb-RR*k*.8+20*tip,1.2,1.2)
s.do(night10,0); s.cam=[(t0,1100,560,1.1),(a+1.5,900,560,1.05),(a+3.1,800,560,1.2),(T,740,500,1.45)]; s.t=T; s.end(.05)
# --- 11. Кале: «вот-вот»
s=ch.stage(beach,ground=900); t0=s.t0; s.wait(.3); s.say(271,gap=.2); a=s.on(271); T=s.t+1.1; s.put('DE',[(t0,820)],.70,y=900)
def calais(P,t):
    pr(P,btank,1480,900,.80,.10*math.sin(t*2.4),ky=.80*(1+.05*math.sin(t*3))); X1=P.xy(1300,900); X2=P.xy(1260,960); cv2.line(P.I,tuple(int(q) for q in X1),tuple(int(q) for q in X2),(60,50,56),3,cv2.LINE_AA)
def bin_(P,t):
    x,j,r,_=pose(s,'DE',t); sw=60*math.sin(t*1.5); y=900-RR*.70*1.0-j*.7; pr(P,binoc,x+sw*.5,y-14,.78,r,mid=1); [P(mh(t),80,80,x+sw*.5+sg*92,y+16,1.2,1.2) for sg in (-1,1)]
    v=ez((t-t0-.9)/.9); yy_=900-RR*.7*2.23-j*.7; pr(P,gull,x+20+700*(1-v),yy_-300*(1-v)**1.5+8+4*abs(math.sin(t*4)),.62,.08*math.sin(t*4)+(.3*math.sin(t*20) if v<1 else 0),1)
    for i in range(3): X,Y=P.xy(300+i*560+90*math.sin(t*.7+i*2)+((t*60)%200),240+i*50+16*math.sin(t*2+i)); w=16*math.sin(t*9+i); [cv2.line(P.I,(int(X),int(Y)),(int(X+sg*34),int(Y-14-w)),(60,50,56),4,cv2.LINE_AA) for sg in (-1,1)]
s.do(calais,0); s.do(bin_,1); s.do(lambda P,t:sea(P,t,790,(130,160,170),6,300,.6,0,h=10) if 0 else None,0); s.feel('DE',t0,99,eo=0.,eo2=0.) if 0 else s.feel('DE',t0,99,ba=.7,mc=16); s.cam=[(t0,1000,600,1.1),(a+.6,860,620,1.35),(s.off(271),860,620,1.42),(T,1060,580,1.05)]; s.t=T; s.end(.0)
# --- 12. Карта: США хвастается, вопрос на засыпку
m=ch.map([(0,0,49,2.)]); t0=m.t0; m.wait(.4); m.say(272,gap=.2); m.say(273,gap=.4); q0=m.t; m.wait(1.7); m.say(274,gap=.1); T=m.t; o=[m.on(n) for n in (272,273,274)]; f=[m.off(n) for n in (272,273,274)]
ALN=[(-1.8,48.6),(-1.8,49.8),(.2,49.6),(0.4,48.9)]; N0=[(-9,[(-5.2,48.9),(2,51.3),(8,49.6),(6.2,47),(-.5,47),(-1.4,43.2),(-2.2,43.4),(-1.6,47)])]
G10=[('c','DE',OCD+['Italy'],-9,.01),('p','DE',[(t0-9,FRZ)],FRS),('p','DE',[(t0-9,E3)],SKN)]
m.OC=G10+[('p','AL',[(t0-1,ALN)],['United Kingdom'])]
m.put('US',[(t0,(-7,49.4)),(o[0],(-4.4,49.4)),(f[0]-.4,(-3.6,49.5)),(T,(-3.6,49.5))],.42,z=3); m.put('GB',[(t0,(-1.6,53.4))],.32); m.put('SU',[(t0,(38,54.6)),(q0,(38,54.6)),(q0+.5,(33.4,53.6)),(T+3,(33.4,53.6))],.60,z=2); m.put('DE',[(t0,(12,51.4))],.36)
def flagm(P,t): u=ez((t-o[0]-.2)/.3); X=P.xy(*ll(1.6,48.8)); pr(Pt(P.I,960,540,1.),flagus,X[0],X[1],.62*u*(P.c[2]/2)**.5,.08*math.sin(t*4)) if u>.03 else None
def armup(P,t):
    if t>q0+.4: X=P.xy(*ll(33.4,53.6)); P(mh(t),80,80,*(lambda Q:Q)((lambda A:A)(tuple(np.array(P.c[:2])+((np.array(X)+[RR*.52*.9,-330-60*abs(math.sin(t*11))])-[W/2,H/2])/P.c[2]))),1.7/P.c[2],1.7/P.c[2])
m.do(flagm,0); m.do(armup,1); m.feel('US',t0,f[0],mc=38); m.feel('US',f[1]-1.2,q0+.4,mo=60.,ba=-.3,eo=1.2,eo2=1.2,mc=6,mw=70.,py=-.4); m.feel('US',q0+.4,o[2],mo=0.,ba=-.7,eo=1.1,px=.5,mc=-10,mw=50.); m.feel('US',o[2],99,px=.8,eo=.8,eo2=.8,mc=-6); m.feel('SU',q0,99,mc=38,eo=1.2,eo2=1.2,px=-.6); m.A['SU']['X']=[(t0,(38,54.6)),(q0+.2,(38,54.6)),(q0+.6,(33.4,53.6)),(T+9,(33.4,53.6))]
m.mc=[(t0,-1,50.4,2.2),(f[0],-1.4,50.4,2.6),(o[1]+.6,-2,50.8,2.9),(q0+.2,-2,50.8,2.9),(q0+.9,31,53,2.3),(T,32,53.2,2.6)]; m.shake=[(o[2]+i*.3,12) for i in range(int((T-o[2])/.3))]; m.end(.15)
# --- 13. Белоруссия: фронт стёрт
m=ch.map([(0,28,54,1.9)]); t0=m.t0; m.say(275,gap=.2); m.say(276,gap=.3); m.say(277,gap=1.0); m.say(278,gap=.35); T=m.t; o=[m.on(n) for n in range(275,279)]; f=[m.off(n) for n in range(275,279)]
BK=[(20,46),(18,50),(18,54.6)]; B0=[(30.2,59.4),(30.6,56.4),(31.8,53.6),(30,51.6),(29,49.6),(30,46.6)]+BK; B1=[(29.6,59.2),(28.4,56.8),(27.6,54),(27,51.8),(27,49.8),(29,46.8)]+BK; B2=[(27,59.2),(24.4,57),(21.4,53.4),(21.2,51.4),(22,49.8),(27.4,46.6)]+BK
m.OC=G10[:2]+[('p','DE',[(t0-9,B0),(o[0]+3.2,B0),(o[1]+.4,B1),(f[1]-3,B2),(T+9,B2)],SKN),('p','AL',[(t0-1,ALN),(T,[(-2,47.6),(-1.8,49.8),(1.2,49.8),(2,48.)])],['United Kingdom'])]
m.put('SU',[(t0,(37,54.6)),(o[0]+3.,(36,54.4)),(o[1]+.4,(31,54.2)),(f[1]-3,(26,53.8)),(o[3]-.1,(26,53.8)),(o[3]+.2,(24.4,53.4)),(T,(23.6,53.2))],.56,z=2); m.put('DE',[(t0,(27.6,52.6)),(o[0]+3.4,(27.6,52.6)),(o[1]+.4,(24,52.4)),(f[1]-3,(15,52))],.42); m.put('US',[(t0,(2,49)),(o[2]-1.2,(2,49)),(o[2]-.4,(17.4,55.8))],.42,z=1)
m.AR=[('SU',[(34,56),(30,55.6),(26,55.4)],o[0]+3.,1.8,64),('SU',[(34,53),(30,53.2),(25,53)],o[0]+3.4,1.8,70),('SU',[(33,51.4),(29,51.8),(24,51.6)],o[0]+3.8,1.8,60)]
r_=np.random.RandomState(3)
def armyg(P,t):                                                         # серые танки группы армий исчезают один за другим
    L=[(27.4+(i%5)*.9+r1,55.6-(i//5)*.95+r2) for i,(r1,r2) in enumerate(np.random.RandomState(3).uniform(-.3,.3,(20,2)))]
    for i,(lo,la) in enumerate(L):
        d=o[0]+3.6+((L[i][0]*-1+32)*.6+i*.07); X=P.xy(*ll(lo,la)); 
        if t<d: tank(Pt(P.I,960,540,1.),X[0],X[1],.15*(P.c[2]/2)**.6,t+i,'de',.6,1)
        elif t<d+.45: v=(t-d)/.45; warp(P.I,spr('boom',S.boom,700,300,1220,780),260,240,X[0],X[1],.34*(1-v*.5),.34*(1-v*.5),i)
m.do(armyg,0); m.feel('DE',o[0]+3.4,99,ba=-1.,eo=1.35,eo2=1.35,px=.8,mo=30.,teeth=1.); m.feel('SU',o[0]+3,f[1],ba=1.,px=-.7,mc=6); m.feel('US',o[2]-1.2,99,eo=1.3,eo2=1.3,ba=-.6,mc=-6,mw=50.,px=.7); m.feel('US',o[3],99,eo=1.1,eo2=1.1,ba=-.9,px=.8,cheek=.5); m.shake=[(o[0]+3.6+i*.5,14) for i in range(6)]+[(o[3]+i*.32,16) for i in range(int((T-o[3])/.32))]
m.mc=[(t0,31,54.2,2.1),(o[0]+3,30,54,2.0),(o[1]+2,27,53.6,1.9),(f[1]-.6,23,53,1.6),(o[2]+.1,18,55.,2.6),(f[2],18,55,2.7),(o[3]+.2,22,54.4,2.3),(T+.3,21.6,54.2,2.5)]; m.end(.4)
# --- 14. Китай, на который никто не смотрит
m=ch.map([(0,112,32,1.2)]); t0=m.t0; m.say(279,gap=.3); m.say(280,gap=.4); m.say(281,gap=.7); T=m.t+.4; o=[m.on(n) for n in (279,280,281)]; f=[m.off(n) for n in (279,280,281)]
JP0=[(112,41),(120,41),(122,31.6),(120.5,30),(116.6,30.4),(113.8,30.8),(113.6,34.6),(111,36)]; JP1=[(112,41),(120,41),(122,31.6),(119,25.4),(114,22.6),(108,21.8),(109,26),(111,36)]
m.OC=[('p','JP',[(t0-9,JP0),(o[1]+1.6,JP0),(f[1]-1,JP1),(T+9,JP1)],['Mongolia','Korea','British Raj','French Indo-China','Tibet','USSR']),('c','JP',['French Indo-China','Hong Kong','Philippines','Laos','Cambodia','Cochin China'],-9,.01)]
m.put('CN',[(t0,(106.6,30.6)),(o[1]+1.6,(106.6,30.6)),(o[1]+2.2,(105.4,30.2)),(o[1]+3.4,(105.2,29.8)),(o[1]+4.,(103.8,29.4)),(f[1],(103.,29.)),(T,(103,29))],.54,z=2); m.put('JP',[(t0,(123,37)),(o[1]+1.4,(118.6,36)),(o[1]+3.,(113.6,31)),(f[1]-1,(111.4,26.6))],.54)
m.AR=[('JP',[(114,35),(113.4,31),(112.6,27.4)],o[1]+1.4,1.7,72),('JP',[(113,28),(111,25.4),(108.6,23)],o[1]+3.,1.7,66)]
def hold(P,t):                                                          # машет, потом упирается руками в катящуюся стрелу
    X=P.xy(*ll(*(key([(k[0],k[1][i]) for k in m.A['CN']['X']],t) for i in (0,1)))) if not isinstance(m.A['CN']['X'][0][1],float) else None
    if X is None: return
    Q=Pt(P.I,960,540,1.); k=.86*(P.c[2]/.5)**.55*.54; c_=RR*k
    if t<f[0]+.3: Q(mh(t),80,80,X[0]+c_*.9,X[1]-c_*2.1-60*abs(math.sin(t*7)),1.7,1.7)
    elif t<f[1]: [Q(mh(t),80,80,X[0]+c_*1.05+6*math.sin(t*30),X[1]-c_*(.7+.6*i),1.6,1.6) for i in (0,1)]; [dust(P.I,X[0]-c_*.4,X[1],(t*2.2+j*.5)%1,1.3) for j in (0,1)]
m.do(hold,1); m.do(burn([(113.6,34.7),(113,28.2),(110.3,25.3),(112.6,26.9)],o[1]+1.8,.6,.8),0); m.feel('CN',o[1]+1.4,f[1],ba=-.5,mc=-14,eo=.8,eo2=.8,px=.8,teeth=1.,mo=20.); m.feel('CN',f[1],99,py=.4,ba=-.8,eo=.6,eo2=.6); m.feel('JP',t0,99,ba=1.,px=-.7,mc=8)
m.mc=[(t0,108,31.6,1.9),(f[0],108,31.6,2.0),(o[1]+1.4,112,31.6,1.6),(f[1]-1.4,110,29,1.7),(o[2]+.1,103.6,30.2,2.6),(T,103.6,30.2,2.9)]; m.t=T; m.end(.2)
# --- 15. Варшава
s=ch.stage(river10); t0=s.t0; s.say(282,gap=.4); s.say(283,gap=.5); s.say(284,gap=1.2); s.wait(.9); s.say(285,gap=.2); T=s.t+1.6; o=[s.on(n) for n in range(282,286)]; f=[s.off(n) for n in range(282,286)]
s.put('PL',[(t0,460),(o[1]-.2,470),(o[1]+.3,700),(f[1]+.4,720),(o[3]+1.,560)],.56,y=[(t0,800),(o[1]+.3,790),(o[3]+1,810)],z=1); s.put('SU',[(t0,1640)],.60,y=860,z=1)
def city(P,t):
    k=min(1,max(0,(t-o[0])/6)); q=.5+.5*ez((t-o[3])/3)
    for i,(x,y) in enumerate(((70,600),(230,560),(420,600),(560,540),(700,590),(330,520),(820,610))): z=P.c[2]; (flame(P.I,*P.xy(x,y),(1.2+2.6*k*q)*z,t,i),smoke(P.I,*P.xy(x,y-60),3.4*k*z*q+.01,t*.7,i,6,(46,38,46))) if t>o[0]+.8+i*.5 else None
def riverw(P,t): [cv2.line(P.I,tuple(int(q) for q in P.xy(980+i*37%300+8*math.sin(t*2+i),690+i*26)),tuple(int(q) for q in P.xy(1040+i*37%300+8*math.sin(t*2+i),690+i*26)),(120,96,84),max(1,int(4*P.c[2])),cv2.LINE_AA) for i in range(14)]
def campf(P,t): [flame(P.I,*P.xy(x,y),1.5*P.c[2],t,x) for x,y in ((1420,770),)]; [tank(P,x,y,.22,0,'su',0,1) for x,y in ((1790,696),(1890,712))]
def barr(P,t):
    pr(P,barri,430,980,.88); n=ez((t-o[3]-1)/6)
    for i,x in enumerate((160,290,640,800)):                             # защитники, их становится меньше
        g=o[3]+2.+i*1.5; a_=1-ez((t-g)/.6)
        if a_>.05: k=.36; y=890+(i%2)*22+140*(1-a_); P(ball('PL',dict(eo=1.1,eo2=1.1,ba=.7,mc=-6.,mw=60.,px=.4),(int(t*8)+i)%3),OX,OY_,x,y-RR*k-26*abs(math.sin(t*5+i))*a_,k*a_**.3,k*a_**.3,.08*math.sin(t*5+i)); x_=x
    if t<f[3]: tracer(P,520,820,100,650,t,3); tracer(P,60,640,480,850,t+.4,3)
def band_(P,t): x,j,r,_=pose(s,'PL',t); y=key(s.A['PL']['y'],t); pr(P,armb,x,y-RR*.56*.42-j*.56,.98,r,mid=1); (P(mh(t),80,80,x+RR*.56*.9,y-RR*.56*1.9-50*abs(math.sin(t*9)),1.3,1.3) if o[1]-.2<t<o[2] else None)
s.do(city,0); s.do(riverw,0); s.do(campf,0); s.do(band_,1); s.do(barr,1); s.do(booms([(o[0]+1+i*1.1,(200,520,360,760,100,640)[i%6],(640,600,560,640,600,660)[i%6]) for i in range(24)],.7),0); s.shake=[(o[0]+1+i*2.2,8) for i in range(11)]
s.feel('SU',t0,o[1],px=-.4,ba=.2); s.feel('SU',o[1],o[2]+.0,px=-.7,ba=-.1); s.feel('SU',f[1]+.35,99,px=.85,py=.3,ba=-.2,eo=.7,eo2=.7,mc=-6); s.feel('PL',f[1]+.2,o[3],px=.85,eo=1.2,eo2=1.2,ba=-.6,mc=-8,mw=50.); s.feel('PL',o[3],99,ba=-.8,eo=.7,eo2=.7,mc=-12,py=.3); s.cam=[(t0,960,560,1.0),(o[0]+3,960,580,1.05),(o[1]+.2,700,700,1.5),(f[1],760,700,1.5),(o[2]-.5,1560,700,1.6),(f[2]+.3,1580,700,1.7),(o[3]+.6,1500,680,1.4),(o[3]+4.,960,600,1.05),(f[3],520,680,1.45),(T,520,640,1.2)]
s.post.append(lambda I,t:cv2.multiply(I,(1-.55*ez((t-f[3])/1.6),)*3+(0,)) if t>f[3] else I); s.t=T; s.end(.2)
# --- 16. Париж
s=ch.stage(paris,ground=930); t0=s.t0; s.wait(1.3); s.say(286,gap=.2); s.say(287,gap=.5); T=s.t+1.2; o=[s.on(286),s.on(287)]
s.put('FR',[(t0,240),(t0+1.1,960),(T,960)],.70,z=2,y=[(t0,930),(t0+.7,930),(t0+.95,560),(t0+1.15,790),(T,790)]); s.put('GB',[(t0,-200),(t0+.6,-200),(t0+1.4,430)],.64); s.put('US',[(t0,2150),(t0+.8,2150),(t0+1.6,1500)],.64)
def bells(P,t): [P(prop(bell)[0],prop(bell)[1],0,x,20,k,k,.42*math.sin(t*5.2+i)) for i,(x,k) in enumerate(((300,.7),(620,.55),(1240,.55),(1620,.75)))]
def conf(P,t):
    r=np.random.RandomState(8)
    for i in range(150): a,b,c=r.rand(3); x=(a*1960+50*math.sin(t*1.4+i))%1960-20; y=((b+t*(.12+.12*c))%1)*1130-30; leaf10(P.I,x,y,8+7*c,t*3+i,((190,90,50),(248,248,250),(60,50,214))[i%3])
def leaf10(I,x,y,q,r,cc): Q=np.array([(-q,-q*.5*math.cos(r*1.7)),(q,-q*.5*math.cos(r*1.7)),(q,q*.5*math.cos(r*1.7)),(-q,q*.5*math.cos(r*1.7))]); c_,s_=math.cos(r),math.sin(r); cv2.fillPoly(I,[np.int32(np.c_[Q[:,0]*c_-Q[:,1]*s_+x,Q[:,0]*s_+Q[:,1]*c_+y]*8)],cc,cv2.LINE_AA,3)
def crowdp(P,t): [ (P.sh(x,830+(i%2)*30,RR*.26,7),P(ball('FR',dict(eo=1.1,eo2=1.1,mc=34.,mw=90.,ba=-.2,mo=30.*(math.sin(t*6+i)>0)),(int(t*8)+i)%3),OX,OY_,x,830+(i%2)*30-RR*.3-50*abs(math.sin(t*6+i*1.3)),.31,.31,.1*math.sin(t*6+i))) for i,x in enumerate((80,210,330,560,700,1220,1340,1620,1740,1860))]
s.do(bells,0); s.do(crowdp,0); s.do(lambda P,t:pr(P,chairfr,960,945,.92*(1+.04*math.exp(-max(0,t-t0-1.15)*6)*math.sin((t-t0-1.15)*30)),ky=.92*(1-.10*math.exp(-max(0,t-t0-1.15)*6)*(t>t0+1.15))),0); s.do(conf,2); s.do(lambda P,t:(pr(P,hatspr('GB'),xof(s,'GB',t)+RR*.6,560-20*math.sin(t*5),.64,.3,mid=1),P(mh(t),80,80,xof(s,'GB',t)+RR*.62,610-20*math.sin(t*5),1.2,1.2)) if t>o[1]-.2 else None,1)
def hatg(P,t): s.A['GB']['hat']=0 if t>o[1]-.2 else 1
s.do(hatg,0); s.feel('FR',t0,o[0],mc=36); s.feel('FR',s.off(286),99,mc=36,eo=.0,eo2=.0,ba=-.4); s.feel('US',t0,99,mc=34,px=-.6); s.cam=[(t0,960,540,1.0),(t0+1.2,960,600,1.25),(s.off(286),960,600,1.45),(o[1]+.1,660,640,1.4),(s.off(287),680,640,1.45),(T,960,540,1.0)]; s.t=T; s.end(.4)
ch.done()
if __name__=='__main__': main(ch)
