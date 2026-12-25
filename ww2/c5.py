# c5.py — глава 5 «Один на острове» (114–146)
from sets5 import *
from fx import *
ch=Ch(5); mh=lambda t:mitt_spr(int(t*12)%3)
OCD=['Poland','Czechoslovakia','Denmark','Norway','Netherlands','Belgium','Luxembourg']
# --- 1. Один у обрыва
s=ch.stage(cliff,ground=812); t0=s.t0; s.wait(1.3); s.say(114,gap=.2); s.put('GB',[(t0,1020)],.80)
def cupf(P,t,x=None): P(C('cupb',lambda:two(lambda I:(lambda c:(shape(I,c,[(890,500),(1030,500),(1010,590),(910,590)],(250,246,236),11,3,6),ink(c,smooth([(1026,520),(1070,520),(1060,570),(1016,570)],6),10,4,.05,.05,1,col=LK),wash(I,mask(el(960,504,60,12)),(170,104,60),1,.05),c.flush(I)))(Tx()),860,470,1090,610)),115,70,1020+RR*.80+44,660+4*math.sin(t*3),.8,.8,.06*math.sin(t*3)); P(mh(t),80,80,1020+RR*.80+20,680+4*math.sin(t*3),1.2,1.2)
s.do(cupf,1)
def wind(P,t):
    for i in range(7): v=(t*.55+i*.19)%1; x=W*1.1-v*W*1.3; y=120+i*95+20*math.sin(i*3); L=np.int32([(x+j*22,y+10*math.sin(j*.6+t*3+i)) for j in range(9)]); cv2.polylines(P.I,[L],False,(250,250,250),3,cv2.LINE_AA)
s.do(wind,2); s.cam=[(t0,960,540,1.0),(s.on(114),980,600,1.25),(s.off(114),1000,620,1.6)]; s.feel('GB',t0,s.on(114),px=.5,py=-.3,ba=-.2); s.end(.5)
# --- 2. За спиной — четверть планеты
s=ch.stage(plain,ground=960); t0=s.t0; s.say(115,gap=.6); s.wait(.9); q=s.t; s.say(116,gap=.2); s.say(117,gap=.5); s.say(118,gap=.6); s.say(119,gap=.6); s.say(120,gap=.5)
s.put('GB',[(t0,960)],.78,z=3); s.put('IN',[(t0,1330)],.62,z=2,y=905); s.put('CA',[(t0,600)],.62,z=2,y=905)
RW=[[(x+(j%2)*60,560+j*44+j*j*7) for x in range(-40+j*10,2000,int(96+j*34))] for j in range(6)]
def mass(P,t):
    for j,R_ in enumerate(RW): crowd(P,t,[(x,y) for x,y in R_ if j<5 or abs(x-960)>520],['IN','CA','IN','AU','IN','NZ','ZA','IN'] if j%2 else ['AU','IN','ZA','IN','CA','IN','NZ'],.12+j*.032,emo_=dict(px=0.,eo=1.05,eo2=1.05,mc=14.))
HAT['NZ']=(f_nz,mountie)
s.do(mass,0); s.feel('GB',t0,s.off(115)+.5,px=.5,eo=.8,eo2=.8); s.feel('GB',s.off(115)+.5,s.on(117)-.1,px=-.8,eo=1.35,eo2=1.35,ps=.7,mc=-8,mw=50.,ba=-.8); s.feel('GB',s.off(117),s.on(119),px=.2,py=-.4,cheek=.4)
s.do(lambda P,t:P(mh(t),80,80,600+RR*.64,720-36*abs(math.sin(t*7)),1.2,1.2) if s.on(116)-.1<t<s.off(116) else None,1)
s.cam=[(t0,960,700,1.7),(s.off(115)+.4,960,700,1.7),(q,960,600,1.0),(s.on(116)+.2,760,680,1.3),(s.off(116),760,680,1.33),(s.on(117)+.2,960,680,1.4),(s.off(117),960,680,1.45),(s.on(118)+1,960,560,1.0),(s.off(118)-2,960,560,1.06),(s.on(119)+.1,1230,680,1.5),(s.off(119),1240,680,1.56),(s.on(120)+.2,1000,690,1.6),(s.off(120)+.6,1000,690,1.65)]; s.end(.8)
# --- 3. Уточка с пушкой
s=ch.stage(beach,ground=940); t0=s.t0; s.wait(1.2); s.say(121,gap=.2); s.put('DE',[(t0,640)],.80)
def dk_(P,t):
    g=.45+.55*min(1,(t-t0)/(s.t-t0))+.03*math.sin((t-t0)*8.); pr(P,duck,1260,960,1.0*g,0,0,1.05*g); y=860-46*abs(math.sin((t-t0)*4)); pr(P,pump,870,950,.8); P(mh(t),80,80,870-20,y-90,1.2,1.2); P(mh(t),80,80,870+26,y-90,-1.2,1.2)
    Z=np.int32([P.xy(*a) for a in smooth([(890,930),(960,960),(1000,930),(1050,910)],8)]); cv2.polylines(P.I,[Z],False,(44,34,42),int(9*P.c[2]),cv2.LINE_AA)
s.do(dk_,1); s.feel('DE',t0,s.on(121)-.2,px=.7,ba=.8,mc=-10,mw=90.); s.cam=[(t0,1000,680,1.25),(s.off(121),940,640,1.1)]; s.shake=[]; s.end(.8)
# --- 4. Воздушный бой: всё летит, никто не висит
s=ch.stage(skyb); t0=s.t0; s.say(122,gap=.4); a=s.t; s.wait(1.5); s.say(123,gap=.2); s.say(124,gap=.35); s.say(125,gap=.3); s.say(126,gap=.35); e0=s.on(126)+.2; h=max(s.off(126)+.9,e0+3.4); s.t=h+.9; s.say(127,gap=.3); s.say(128,gap=.7); s.wait(.6); r_=np.random.RandomState(8); s.put('GB',[(t0,700)],.1,out=-1); s.put('PL',[(t0,1300)],.1,out=-1); z8=s.on(128)
D_=[(r_.uniform(0,6.28),r_.uniform(330,820),r_.uniform(130,360),r_.uniform(1.0,1.6)*(1 if i%2 else -1),i%2) for i in range(12)]
def wing_(t,x,y,am=1.,sd=0.): return x+am*(46*math.sin(t*1.9+sd)+20*math.sin(t*4.3+sd)),y+am*(38*math.sin(t*2.4+sd*2)+16*math.sin(t*5.1+sd)),am*(.07*math.sin(t*2.4+sd*2+1.2)+.03*math.sin(t*6+sd))
def gbp(t):                                                              # Британия уворачивается
    x,y,r=wing_(t,620,620,1.,0.); u=t-a
    y+=150*math.sin(max(0,min(1,(u-.1)/1.4))*math.pi*2)*1.; r+=.34*math.cos(max(0,min(1,(u-.1)/1.4))*math.pi*2)*(0<u<1.5)
    d=ez((t-e0-.9)/.4)*(1-ez((t-h-.2)/.5)); y+=70*math.sin(t*7.)*d; r+=.16*math.cos(t*7.)*d; x+=560*ez((t-e0-.1)/1.4); return x-1500*(1-ez((t-a+.9)/1.1))+1700*ez((t-z8+.5)/1.),y,r
def plp(t):                                                              # Польша: влетает вверх ногами, бочка, мёртвая петля
    x,y,r=wing_(t,1230,360,.8,2.); u=ez((t-s.on(123)+1.)/1.); x+=1100*(1-u)*-1.6; y-=620*(1-u); r+=.55*(1-u)
    L=(t-e0-.75)/(h-e0-1.45)                                             # мёртвая петля: вверх, назад и за хвост немцу
    if 0<L<1: A=2*math.pi*ez(L*.9+.05); x=1230+330*math.sin(A)-1230*ez(L); y=360-330*(1-math.cos(A))*.62+170*ez(L); r=-A
    if L>=1: v=ez((t-h-.25)/.9); x0,y0,_=wing_(t,0,530,.6,2.); X1,Y1,_=wing_(t,690,330,.8,2.); x=x0+(X1-x0)*v; y=y0+(Y1-y0)*v-90*math.sin(v*math.pi); r-=.25*math.sin(v*math.pi)
    return x+2400*ez((t-z8+.5)/1.1),y,r
proll=lambda t:-math.cos(math.pi*min(1,max(0,(t-s.on(125)+.25)/.5)))      # вверх ногами до «No», потом бочка
def dep(t):                                                              # немец на хвосте у Британии
    v=ez((t-e0)/1.1); x,y,r=wing_(t,-420+1030*v,560,.9,4.); 
    if L_(t)>0: pass
    return x,y+30*math.sin(t*7-.5)*v,r
L_=lambda t:0
def fight(P,t):
    k=1-ez((t-a+.7)/.8)+ez((t-z8+.3)/.8)
    if k<=.02: return
    for i,(f,A_,B_,v,e_) in enumerate(D_):
        an=f+v*t; q=(2.6-1.6*min(1,k)); x,y=960+A_*math.cos(an)*q,520+B_*math.sin(an*1.3)*q; dx=-A_*math.sin(an)*v; dy=B_*math.cos(an*1.3)*1.3*v; fl=dx<0; r=math.atan2(dy,abs(dx))*(-1 if fl else 1)*.7
        for j in range(1,9): u=an-v*j*.05; X,Y=P.xy(960+A_*math.cos(u)*q,520+B_*math.sin(u*1.3)*q); cv2.circle(P.I,(int(X),int(Y)),max(1,int((9-j*.6)*P.c[2])),(255,252,250),-1,cv2.LINE_AA)
        fly(P,x,y,.36,r,'de' if e_ else ('gb' if i%3 else 'pl'),int(fl))
        if i%3==0: tracer(P,x+(-90 if fl else 90),y,x+(-420 if fl else 420),y+dy*.2,t+i)
def duo(P,t):
    if t<a-.9 or t>z8+.8: return
    gx,gy,gr=gbp(t); px_,py_,pr2=plp(t)
    if t<a+1.7: [tracer(P,-200,gy0,2100,gy0+60,t*1.3+j,6) for j,gy0 in enumerate((gby(t)-130,gby(t)+150))] # по нему бьют
    if t>e0:                                                             # немец
        if t<h: x,y,r=dep(t); fly(P,x,y,.80,r,'de'); (tracer(P,x+260,y+10,gx-160,gy-40,t*1.9,7) if t>e0+.9 else None)
        else: v=t-h; x,y,r=dep(h); X,Y=x+260*v,y+120*v+560*v*v; fly(P,X,Y,.80,r+v*2.6,'de') if v<1.6 else None; [smoke(P.I,*P.xy(x+260*(v-j*.12),y+120*(v-j*.12)+560*(v-j*.12)**2),1.5*(1-j*.12),t+j,j,2,(44,40,48)) for j in range(6) if v-j*.12>0]
    if h-.75<t<h+.05: x,y,r=dep(t); tracer(P,px_+150,py_+40,x+60,y-10,t*2.2,8)
    pilot(P,'GB',gx,gy,1.12,t,s,'gb',0,gr); pilot(P,'PL',px_,py_,1.12,t,s,'pl',0,pr2,None,proll(t) if t<e0+.5 else 1.)
    if h+.1<t<s.on(127)+.6: X,Y=P.xy(px_+300,py_+20); smoke(P.I,X,Y,.7,t,1,3,(200,200,200))
gby=lambda t:gbp(t)[1]
s.do(lambda P,t:rush(P,t,.55+.75*ez((t-a+.9)/.8)*(1-ez((t-z8)/.8)),(0,1)),0); s.do(fight,0); s.do(duo,0); s.do(lambda P,t:rush(P,t,.55+.75*ez((t-a+.9)/.8)*(1-ez((t-z8)/.8)),(2,)),1); s.do(lambda P,t:streaks(P,t) if a-.6<t<z8+.3 else None,2)
s.do(booms([(t0+2.1,420,330),(t0+4.4,1420,640),(t0+6.6,900,260),(z8+2.6,500,300),(z8+4.6,1400,360),(z8+6.8,1000,760)],.6),1); s.do(lambda P,t:booms([(h,dep(h)[0],dep(h)[1])],1.25)(P,t),1)
s.feel('GB',a,s.on(123)-.1,ba=-.9,eo=1.3,eo2=1.3,mc=-10,px=-.6); s.feel('PL',t0,s.on(123),mc=30,px=-.5); s.feel('PL',s.on(124)-.1,s.on(125),px=-.6,mc=24); s.feel('GB',s.on(126)+1.,s.off(126)-.1,eo=.0,eo2=.0); s.feel('PL',e0+.2,h+.1,px=-.9,ba=1.,eo=.8,eo2=.8,mc=-6); s.feel('GB',h+.02,s.on(127)+.8,eo=1.35,eo2=1.35,ps=.7,mw=50.,mc=-6,ba=-.8,px=-.8); s.feel('PL',s.off(127),99,mc=34,eo=.8,eo2=.8,px=-.6)
def ccam(t):                                                             # камера летит вместе с ними и дышит
    g=gbp(t); p=plp(t); return g,p
KC=[(t0,960,540,1.15),(a-.6,960,540,1.0),(s.on(123)+.3,1080,440,1.25),(s.off(123),1120,430,1.32),(s.on(124)+.2,800,590,1.38),(s.off(124),800,600,1.42),(s.on(125),1200,430,1.45),(s.off(125),1210,430,1.55),(s.on(126)+.3,700,600,1.35),(e0+.5,760,580,1.15),(e0+1.3,960,470,1.0),(h,900,520,1.0),(h+.4,900,540,1.03),(s.on(127)+.1,800,430,1.38),(s.off(127)+.2,820,430,1.46),(z8+.4,960,540,1.0),(s.t,960,540,1.12)]
s.cam=[]
for (q0,x0,y0,zz0),(q1,x1,y1,zz1) in zip(KC,KC[1:]):
    n=max(1,int((q1-q0)/.12)); s.cam+=[(q0+(q1-q0)*i/n,x0+(x1-x0)*ez(i/n)+22*math.sin((q0+(q1-q0)*i/n)*2.3),y0+(y1-y0)*ez(i/n)+16*math.sin((q0+(q1-q0)*i/n)*3.1),zz0+(zz1-zz0)*ez(i/n)+.015*math.sin((q0+(q1-q0)*i/n)*1.7)) for i in range(n)]
s.shake=[(h,30),(a+.1,12),(a+.8,12),(e0+1.2,10),(e0+1.9,12)]; s.end(.2)
# --- 5. Блиц
s=ch.stage(blitz); t0=s.t0; s.say(129,gap=.6); s.wait(.8)
def beams(P,t):
    J=np.zeros((H//2,W//2),np.uint8)
    for i,x in enumerate((260,760,1240,1700)): an=-math.pi/2+.55*math.sin(t*.55+i*1.7); X,Y=P.xy(x,840); e=(X+math.cos(an)*1500,Y+math.sin(an)*1500); n=np.array([-math.sin(an),math.cos(an)]); cv2.fillPoly(J,[np.int32(np.array([(X-n[0]*16,Y-n[1]*16),(e[0]-n[0]*130,e[1]-n[1]*130),(e[0]+n[0]*130,e[1]+n[1]*130),(X+n[0]*16,Y+n[1]*16)])/2)],60)
    J=cv2.resize(cv2.GaussianBlur(J,(0,0),4),(W,H)); m=np.float32(np.clip((840-yy)/500,0,1)*0+1); P.I[:]=cv2.add(P.I,cv2.merge([cv2.convertScaleAbs(J,alpha=.75),cv2.convertScaleAbs(J,alpha=.95),J]))
    for i in range(9): x=-200+((t-t0)*95+i*270)%2500; fly(P,x,140+(i%3)*76+8*math.sin(t+i),.24,0,'de',0)
    r=np.random.RandomState(3)
    for i in range(26):
        a_=t0+.4+i*.36; v=(t-a_)/1.3; x=r.uniform(80,1840)
        if 0<v<1: P(spr('bmb',S.bomb,900,410,1020,640),60,115,x+60*v,220+v*v*580,.34,.34,-.2*(1-v))
s.do(beams,0); r_=np.random.RandomState(3); s.do(booms([(t0+1.7+i*.36,r_.uniform(80,1840)+60,800+(i%3)*20) for i in range(24)],.42),1); s.do(lambda P,t:[flame(P.I,*P.xy(x,806),2.8*P.c[2],t,i) for i,x in enumerate((220,480,700,1330,1560,1790)) if t>t0+1+i*.7],1); s.shake=[(t0+1.7+i*1.1,9) for i in range(8)]; s.cam=[(t0,960,540,1.0),(s.t,960,600,1.18)]; s.end(.1)
# --- 6. Метро
s=ch.stage(metro,ground=900); t0=s.t0; s.wait(2.6); s.say(130,gap=.4); s.put('GB',[(t0,1180),(t0+1.4,1040)],.74,z=2); d1=t0+1.5
KD=[(170+i*120,820+(i%2)*46) for i in range(6)]+[(1390+i*120,826+(i%2)*46) for i in range(5)]
def kids(P,t):
    for i,(x,y) in enumerate(KD):
        w=('GB',)[0]; k=.24+.03*(i%3); P.sh(x,y,RR*.9*k,16*k); br=1+.03*math.sin(t*2.2+i); P(ball('GB',dict(eo=0.,eo2=0.,mc=10.,mw=60.,ba=-.3,px=0.,py=0.),i%3,S.flat([(150,110,90),(110,120,150),(170,130,90)][i%3])),OX,OY_,x,y-RR*.9*k,k*1.02,k*br,.16*(-1)**i)
        P(spr('bl%d'%(i%3),lambda I,i=i:(lambda c:(shape(I,c,[(800,560),(880,520),(1040,520),(1120,560),(1140,660),(780,660)],[(150,70,70),(80,110,150),(110,130,90)][i%3],11,i%3+3,7),[ink(c,[(850+j*90,530),(840+j*100,650)],6,j,.1,.1,2,a=.5) for j in range(3)],c.flush(I)))(Tx()),760,500,1160,680),200,170,x,y+30,.52*k/.25*.9,.50*k/.25*.9)
def lampf(P,t): a_=.10*math.sin(t*2.2)+.22*math.exp(-max(0,t-d1)*1.5)*math.sin((t-d1)*9)*(t>d1); pr_=prop(lamp); P(pr_[0],pr_[1],0,1000,0-60,1.25,1.25,a_)
def pour(P,t):
    x=xof(s,'GB',t); P(mh(t),80,80,x-RR*.80,690,1.2,1.2); X,A1,A2=prop(teapot); P(X,A1,A2,x-RR*.80-60,690+4*math.sin(t*4),.62,.62,.35*ez((t-t0-1.)/.4)*(1-ez((t-d1-.1)/.3))-0)
    P(mh(t),80,80,x+RR*.82,720,1.2,1.2); P(C('cupb',lambda:None) if 0 else spr('cupc',lambda I:(lambda c:(shape(I,c,[(890,500),(1030,500),(1010,590),(910,590)],(250,246,236),11,3,6),wash(I,mask(el(960,504,60,12)),(170,104,60),1,.05),c.flush(I)))(Tx()),860,470,1060,610),100,70,x+RR*.82+20,694,.72,.72)
def dustf(P,t):
    r=np.random.RandomState(2)
    if t>d1: 
        for i in range(60): v=(t-d1-r.rand()*.9)/1.1; x=r.uniform(300,1700); (cv2.circle(P.I,tuple(int(q) for q in P.xy(x,60+v*v*760)),int(r.uniform(2,8)*P.c[2]),(150,170,184),-1,cv2.LINE_AA) if 0<v<1 else None)
        v=(t-d1-.25)/.45; x=xof(s,'GB',t)+RR*.82+20
        if 0<v<1: X,Y=P.xy(x,60+v*600); cv2.rectangle(P.I,(int(X-15),int(Y-12)),(int(X+15),int(Y+12)),(40,34,44),-1); cv2.rectangle(P.I,(int(X-11),int(Y-8)),(int(X+11),int(Y+8)),(190,206,214),-1)
        if 1<=v<1.8: [cv2.circle(P.I,tuple(int(q) for q in P.xy(x+math.cos(j)*90*(v-1),665-70*(v-1)*2+120*(v-1)**2+math.sin(j)*20)),int(7*P.c[2]),(60,104,170),-1,cv2.LINE_AA) for j in range(7)]
s.do(lampf,0); s.do(kids,0); s.do(pour,1); s.do(dustf,2); s.shake=[(d1,34),(s.on(130)+1.2,12)]; s.feel('GB',d1+.1,s.on(130)-.5,py=-.6,eo=1.2,eo2=1.2,ba=-.6,mw=50.); s.feel('GB',s.on(130)-.5,s.on(130),px=.7,py=.4,eo=.8,eo2=.8); s.cam=[(t0,960,560,1.0),(d1,1000,580,1.15),(s.on(130)-.3,1080,640,1.5),(s.off(130)+.4,1080,640,1.58)]; tint(s,(.84,.92,1.0)); s.end(.7)
# --- 7. Молочник
s=ch.stage(ruins,ground=930); t0=s.t0; s.say(131,gap=.4); s.wait(.5); T=s.t; s.put('GB',[(t0,-160),(t0+1,60),(T,1320)],.62,hat=S.flat((90,100,130)))
s.do(lambda P,t:(P(mh(t),80,80,xof(s,'GB',t)+RR*.60,790,1.1,1.1),pr(P,milk,xof(s,'GB',t)+RR*.60+30,915+6*math.sin(t*7),.62,.08*math.sin(t*7))),1); s.do(lambda P,t:[smoke(P.I,*P.xy(x,y),1.3,t*.5,i,5) for i,(x,y) in enumerate(((420,500),(1420,520),(1760,360)))],0); s.feel('GB',t0,99,px=.6,mc=18,ba=-.2,eo=.9); s.cam=[(t0,560,620,1.35),(T,1120,600,1.2)]; s.end(.5)
# --- 8. Через пролив
m=ch.map([(0,1,51,2.6)]); t0=m.t0; m.say(132,gap=.5); m.say(133,gap=.6); m.OC=[('c','DE',OCD,-9,.01),('p','DE',[(t0-9,[(-5.2,48.9),(2,51.3),(8,49.6),(6.2,47),(-.5,47),(-1.4,43.2),(-2.2,43.4),(-1.6,47)])],['Spain','Switzerland','Italy','United Kingdom','Germany','Belgium'])]
m.put('DE',[(t0,(5.4,49.4))],.50); m.put('GB',[(t0,(-1.6,52.4))],.46); m.do(lambda P,t:[fly(P,*P.xy(*ll(-3+((t*1.5+i*2.3)%9),50.2+i*.5)),.13,0,'de' if i%2 else 'gb',i%2) if 0 else None for i in range(0)],0)
m.do(lambda P,t:warp(P.I,spr('cupc',lambda I:None,860,470,1060,610),100,70,*(lambda X:(X[0]+120,X[1]-60))(P.xy(*ll(-1.6,52.4))),.55,.55,0) if t>m.off(132) else None,1); m.feel('GB',t0,m.on(133)-.1,eo=.0,eo2=.0,mc=18); m.feel('DE',m.off(132),99,ba=1.,mc=-16,teeth=1.,mo=18.,mw=96.,red=.5); m.mc=[(t0,3,50.6,2.2),(m.on(132)+.1,4.6,50.6,2.9),(m.off(132),4.6,50.6,3.),(m.on(133)+.3,-.6,52.6,2.9),(m.t+.3,-.6,52.6,3.1)]; m.end(.6)
# --- 9. Особняк
s=ch.stage(mansion,ground=900); t0=s.t0; s.say(134,gap=.4); s.say(135,gap=.6); s.say(136,gap=.5); s.put('GB',[(t0,700)],.74); s.put('PL',[(t0,2100),(s.on(135)-1.2,2100),(s.on(135),1290)],.72)
s.do(lambda P,t:pr(P,bombe(int(t*5)%6),880,760,.74),0); s.do(lambda P,t:(lambda x:(pr(P,folder,x-RR*.72-50,800,.62,.04*math.sin(t*5)),P(mh(t),80,80,x-RR*.72,770,1.2,1.2)))(xof(s,'PL',t)-(300*ez((t-s.off(135))/.5))) if s.on(135)-1.3<t<s.on(136)+1.5 else None,1)
s.feel('GB',t0,s.on(135)-1.,px=.4,py=-.3,eo=.8,eo2=.8,mc=10); s.feel('GB',s.on(135)-.9,s.off(135)+1.5,eo=1.3,eo2=1.3,px=.8,mc=8,mw=56.,ba=-.6)
def hush(P,t):
    if t>s.on(136)+1.6: x=xof(s,'GB',t); P(mh(t),80,80,x+10,725,1.1,1.1)
s.do(hush,1); s.feel('GB',s.on(136)+1.4,99,px=0.,eo=.7,eo2=.7,mc=6,mw=50.); s.cam=[(t0,900,540,1.05),(s.off(134),880,500,1.25),(s.on(135),1160,620,1.3),(s.off(135),1160,620,1.36),(s.on(136)+1.4,800,620,1.35),(s.t,760,640,1.5)]; s.end(.5)
# --- 10. Балкон Италии
s=ch.stage(balcony,ground=812); t0=s.t0; s.wait(.7); s.say(137,gap=.2); s.put('IT',[(t0,960)],.86,sh=0)
s.do(lambda P,t:P(spr('rail',lambda I:(lambda c:(shape(I,c,[(380,800),(1540,800),(1540,850),(380,850)],(246,236,214),12,3),[shape(I,c,[(430+i*110,850),(480+i*110,850),(490+i*110,900),(476+i*110,960),(500+i*110,1080),(410+i*110,1080),(434+i*110,960),(420+i*110,900)],(240,226,200),9,i+4) for i in range(10)]))(Tx()),340,780,1580,1080),620,0,960,780,1.,1.),1)
s.do(lambda P,t:[P(mh(t),80,80,960+sg*(RR*.86+20),500-90*abs(math.sin(t*6+sg)),1.5,1.5) for sg in (-1,1)],1); s.feel('IT',t0,s.on(137),mc=40,mw=110.,eo=1.1); s.cam=[(t0,960,540,1.0),(s.on(137)+.3,960,540,1.2),(s.off(137)+.3,960,540,1.35)]; s.end(.5)
# --- 11. Греция говорит «нет»
s=ch.stage(greek,ground=900); t0=s.t0; s.wait(.5); s.say(138,gap=.3); s.say(139,gap=1.1); s.say(140,gap=1.0); k=s.t; s.say(141,gap=1.3); s.put('GR',[(t0,1240)],.62,y=800,z=1,sh=0); s.put('IT',[(t0,300),(t0+1.,700),(s.on(140)-.1,700),(s.on(140)+.3,760),(k+.55,760),(k+.7,720),(k+3.6,-500)],.74,y=[(k+.6,900),(k+3.6,1010)])
s.A['IT']['out']=k+.62; s.do(lambda P,t:pr(P,stonep,1240,870,.72),0)
s.do(lambda P,t:(pr(P,olive,1420,800,.6),(lambda v:cv2.circle(P.I,tuple(int(q) for q in P.xy(1390-130*v,745-60*math.sin(v*3.1)-20*v)),int(9*P.c[2]),(66,140,120),-1,cv2.LINE_AA) if 0<v<1 else None)(((t-t0)*.7)%1.6)),1)
s.do(lambda P,t:(lambda x:(pr(P,surr,x+RR*.74+50,790,.6,.06+.04*math.sin(t*6)),P(mh(t),80,80,x+RR*.74,740,1.2,1.2)))(xof(s,'IT',t)) if t<k+.5 else None,1)
def roll(P,t):
    v=t-k-.62
    if v>0: x=720-560*v-60*v*v; y=780+20*v-abs(math.sin(v*5))*150*max(0,1-v*.2)-(0); P(ball('IT',dict(eo=1.3,eo2=1.3,ps=.6,mw=90.,mo=72.,mc=-10.,ba=-.9,teeth=0.,px=0.,py=0.),int(t*12)%3,0),OX,OY_,x,y-30,.74,.74,-v*9); dust(P.I,*P.xy(x+90,y+170),(v*2)%1,1.2); P(prop(surr)[0],110,130,640-220*v,560-120*v+90*v*v,.6,.6,v*4); h_=ball('IT',dict(eo=0.,eo2=0.),0,0)
def kick(P,t):
    u=ez((t-k-.45)/.14)*(1-ez((t-k-.8)/.3))
    if u>0: P(mh(t),80,80,1240-RR*.6-330*u,720,2.6,2.6)
s.do(roll,1); s.do(kick,1); s.do(booms([(k+.6,790,740)],.5),1); s.shake=[(k+.6,28)]; s.feel('GR',t0,s.on(139)-.8,px=.5,py=.3,eo=.8,eo2=.8); s.feel('GR',s.on(139)-.7,s.on(139),px=-.8,eo=.6,eo2=.6,ba=.3); s.feel('GR',s.off(139),k+.4,px=-.8,eo=.55,eo2=.55,ba=.9,mc=-8); s.feel('GR',k+1.,99,mc=34,px=-.4,eo=.9,eo2=.9,ba=.2)
s.cam=[(t0,900,620,1.1),(s.on(138)+.5,820,680,1.3),(s.off(138),820,680,1.33),(s.on(139)-.5,1200,660,1.6),(s.off(139)+.2,1200,660,1.75),(s.on(140)+.1,820,680,1.45),(s.off(140),820,680,1.5),(k+.3,960,640,1.1),(k+2.6,700,640,1.05),(s.on(141)+2.6,1100,640,1.25),(s.t,1180,650,1.5)]; s.end(.6)
# --- 12. Звонок Германии
m=ch.map([(0,15,45,1.6)]); t0=m.t0; m.say(142,gap=.5); m.say(143,gap=.4); m.say(144,gap=.5); g=m.on(144); m.put('IT',[(t0,(13.4,41.6))],.44); m.put('DE',[(t0,(11,50.6)),(g+.2,(11,50.6)),(g+1.8,(18.4,45.6)),(m.off(144)-3.4,(21.6,41.4)),(m.t,(21.6,41.4))],.48); m.put('GR',[(t0,(22.6,38.4))],.32); m.put('YU',[(t0,(19.4,43.6))],.30,out=g+2.)
m.OC=[('c','DE',OCD,-9,.01),('c','DE',['Hungary','Romania','Bulgaria'],g,.8),('c','DE',['Yugoslavia'],g+1.2,1.),('c','DE',['Greece'],g+2.8,1.2)]; m.AR=[('DE',[(14,48),(17.4,46),(20.4,43.6)],g+.4,1.4,46),('DE',[(23.6,43),(22.8,40.6),(23.4,38.6)],g+2.2,1.4,42)]
m.do(lambda P,t:(lambda X:warp(P.I,prop(phone)[0],prop(phone)[1],prop(phone)[2],X[0]+110,X[1]-20,.5,.5,.06*math.sin(t*30)*(t<m.on(142))))(P.xy(*ll(13.4,41.6))) if t<g else None,1); m.do(burn([(20.,43.2),(21.4,41.8),(22.2,39.6),(18.8,43.8),(23.9,35.4)],g+4.2,.35,.7),0)
m.feel('IT',m.on(143)-.2,m.off(143)+.3,ba=-1.,eo=1.2,eo2=1.2,py=-.4,mc=-10); m.feel('IT',g+.6,99,mc=30,px=.6); m.feel('DE',g,99,ba=1.,mc=-10,py=.3); m.mc=[(t0,13,43,2.2),(m.off(142),13.4,42.6,2.4),(m.on(143)+.2,11.6,50,2.2),(m.off(143),11.6,50,2.3),(g+1.,17,45,1.7),(m.t,20,42,2.0)]; m.end(.5)
# --- 13. Карта согласна
m=ch.map([(0,2,52,1.6)]); t0=m.t0; m.OC=[('c','DE',OCD+['Hungary','Romania','Bulgaria','Yugoslavia','Greece'],-9,.01),('p','DE',[(t0-9,[(-5.2,48.9),(2,51.3),(8,49.6),(6.2,47),(-.5,47),(-1.4,43.2),(-2.2,43.4),(-1.6,47)])],['Spain','Switzerland','Italy','United Kingdom','Germany','Belgium'])]; m.put('GB',[(t0,(-1.6,52.4))],.52); m.put('US',[(t0,(-15,46))],.50); m.put('SU',[(t0,(33,54))],.62)
m.say(145,gap=.5); m.say(146,gap=1.1); ding(m.off(145)+.35,m); m.feel('SU',m.off(145),99,ba=1.,mc=-16,px=-.8,eo=.8,eo2=.8); m.feel('US',m.off(145),99,px=.8,mc=20); m.feel('GB',m.off(145)+.3,m.on(146)+.2,eo=1.2,eo2=1.2,mc=30); m.feel('GB',m.on(146)+.4,99,eo=0.,eo2=0.,mc=24)
m.mc=[(t0,-1,52.6,2.0),(m.off(145),-1.4,52.8,2.5),(m.on(146),2,52,1.9),(m.t+.6,12,51.6,1.15)]; m.A['GB']['rot']=0; m.wait(.8); m.end(.3)
ch.done()
if __name__=='__main__': main(ch)
