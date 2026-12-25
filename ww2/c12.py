# c12.py — глава 12 «Так кто победил?» (329–353)
from sets11 import *
from fx import *
from c10 import hatspr,dots,armb
ch=Ch(12); mh=lambda t:mitt_spr(int(t*12)%3)
def square(): return cv2.imread('square.png')
HATN={'US':0,'SU':1}
# --- предметы
def beam12(I): c=Tx(); shape(I,c,smooth([(420,470),(700,452),(960,440),(1220,452),(1500,470),(1500,500),(1220,486),(960,480),(700,486),(420,500)],6).tolist(),(214,170,80),13,3); shape(I,c,el(960,462,44,44,24).tolist()[:-1],(236,200,110),12,4,4)
def post12(I): c=Tx(); shape(I,c,[(930,440),(990,440),(1004,960),(916,960)],(200,154,70),13,3); shape(I,c,[(790,960),(1130,960),(1170,1020),(750,1020)],(170,126,60),13,4)
def pan12(I): c=Tx(); shape(I,c,smooth([(780,560),(1140,560),(1090,620),(960,644),(830,620),(780,560)],7).tolist(),(224,182,92),12,3); [ink(c,[(960,300),(x,560)],7,x,.02,.02,1,col=LK) for x in (800,1120)]; c.flush(I)
def lump(I): c=Tx(); shape(I,c,[(830,560),(860,420),(1060,420),(1090,560)],(58,54,62),14,3,6); ink(c,smooth([(920,420),(930,370),(990,370),(1000,420)],6),22,4,.02,.02,1,col=LK); c.flush(I); txt(I,'WAR',960,500,78,3,(.95,.93,.9))
def wrench(I): c=Tx(); [ink(c,[(840,620),(1060,460)],w,3,.01,.01,1,col=cc) for w,cc in ((52,LK),(32,(.66,.70,.74)))]; c.flush(I); shape(I,c,smooth([(1040,500),(1030,430),(1090,390),(1100,430),(1130,450),(1160,430),(1140,500),(1080,520),(1040,500)],4).tolist(),(168,178,188),11,4)
def pwatch(I): c=Tx(); ink(c,el(960,430,26,26,20),12,3,.02,.02,1,col=LK); c.flush(I); shape(I,c,el(960,540,92,92,40).tolist()[:-1],(236,196,90),12,3,4); shape(I,c,el(960,540,68,68,34).tolist()[:-1],(250,246,234),7,4,4); [ink(c,[(960,540),q],9,i,.02,.02,1,col=LK) for i,q in enumerate(((960,490),(996,556)))]; c.flush(I)
def plast(I): c=Tx(); shape(I,c,[(830,500),(1090,500),(1090,590),(830,590)],(238,196,156),11,3,8); shape(I,c,[(910,506),(1010,506),(1010,584),(910,584)],(250,226,196),7,4); [wash(I,mask(el(x,y,5,5)),(200,150,116),1,0) for x in (860,880,1040,1060) for y in (530,560)]
def oliveb(I): c=Tx(); ink(c,smooth([(820,620),(960,540),(1110,470)],7),14,3,.02,.05,1,col=(.45,.36,.24)); c.flush(I); [shape(I,c,smooth([(x,y),(x+a*20,y-50),(x+a*54,y-70),(x+a*30,y-20),(x,y)],5).tolist(),(140,170,100),8,x) for x,y,a in ((880,590,1),(950,550,1),(1030,510,1),(920,570,-1),(1000,530,-1))]
def sandw(I): c=Tx(); shape(I,c,[(850,600),(960,440),(1080,600)],(246,226,180),11,3); shape(I,c,[(842,604),(1088,604),(1080,630),(850,630)],(120,180,90),8,4); shape(I,c,[(850,628),(1080,628),(1084,660),(846,660)],(214,160,100),10,5)
def rose12(I): c=Tx(); [shape(I,c,smooth([(960+math.cos(a)*30,520+math.sin(a)*30),(960+math.cos(a-.35)*92,520+math.sin(a-.35)*92),(960+math.cos(a+.35)*92,520+math.sin(a+.35)*92),(960+math.cos(a)*30,520+math.sin(a)*30)],5).tolist(),(246,170,70),9,i) for i,a in enumerate(np.arange(8)*math.pi/4)]; shape(I,c,el(960,520,34,34,20).tolist()[:-1],(236,120,60),8,9,4)
def book12(cc):
    def f(I): c=Tx(); rect(I,c,830,400,260,330,cc,13,3); rect(I,c,830,400,34,330,tuple(int(v*.7) for v in cc),8,4); txt(I,'HISTORY',980,480,52,3,(1,.98,.92)); shape(I,c,el(980,600,56,56,28).tolist()[:-1],(250,226,140),8,5,4); txt(I,'1',980,602,80,3)
    f.__name__='book_%d_%d_%d'%cc; return f
def mic(I): c=Tx(); ink(c,[(960,800),(960,560)],18,3,.02,.02,1,col=LK); c.flush(I); shape(I,c,el(960,500,52,72,30).tolist()[:-1],(150,156,166),12,3,4); [ink(c,[(912,478+i*24),(1008,478+i*24)],5,i,.02,.02,1,a=.6) for i in range(3)]; c.flush(I)
def board12(I): c=Tx(); rect(I,c,620,200,680,560,(250,246,236),14,3); [ink(c,[(x,760),(x,960)],22,x,.02,.02,1,col=LK) for x in (700,1220)]; c.flush(I)
# --- 1. Весы
s=ch.stage(square,ground=900); t0=s.t0; s.wait(1.3); s.say(329,gap=.2); s.wait(.9)
P_=[]
for n,w in ((330,'SU'),(331,'US'),(332,'GB'),(333,'CN')): s.say(n,gap=.75); P_.append((s.on(n),s.off(n),w)); s.wait(.35)
s.say(334,gap=.5); k0=s.on(334); s.wait(.4); s.say(335,gap=.4); T=s.t+.9
IT={'SU':(helmetp,.62),'US':(wrench,.62),'GB':(pwatch,.62),'CN':(plast,.62)}; HM={'SU':1700,'US':1480,'GB':210,'CN':430}
for w in ('SU','US','GB','CN'):
    a,b=[(q[0],q[1]) for q in P_ if q[2]==w][0]; st=1330; s.put(w,[(t0,HM[w]),(a-.5,HM[w]),(a+.15,1190 if w!='CN' and w!='GB' else 1190),(b+.45,1190),(b+1.05,HM[w])] if w in('SU','US') else [(t0,HM[w]),(a-.5,HM[w]),(a+.2,1190),(b+.45,1190),(b+1.15,HM[w])],.56 if w!='CN' else .52,y=[(t0,890),(a-.5,890),(a+.1,985),(b+.45,985),(b+1.05,890)],z=1)
TP=[(b+.25,w) for a,b,w in P_]; DR=[(k0+.5,'SU'),(k0+1.35,'US'),(k0+2.2,'GB')]
def tilt(t):
    v=[(t0,1.)]; lv=[.74,.48,.22,0.]
    for (tp,w),l in zip(TP,lv): v+=[(tp,v[-1][1]),(tp+.45,l)]
    x=key(v,t); x+=sum(.10*math.exp(-(t-tp)*2.2)*math.sin((t-tp)*9) for tp,_ in TP if t>tp)
    for d,_ in DR: u=t-d; x+=.95*(ez(u/.16)*(1-ez((u-.48)/.24))) if 0<u<.8 else 0
    return x+.02*math.sin(t*1.3)
def scales(P,t):
    A=.30*tilt(t); cx,cy=960,360; L=.86*540*.94; J,ax,ay=prop(beam12)
    P(prop(post12)[0],prop(post12)[1],prop(post12)[2],cx,945,1.0,1.02); D=[]
    for sg in (-1,1): X=cx+sg*L*math.cos(A); Y=cy-sg*L*math.sin(A) if sg==1 else cy+L*math.sin(A); D.append((X,Y))
    for (X,Y),sg in zip(D,(-1,1)): sw=.05*math.sin(t*1.7+sg); pr(P,pan12,X,Y+345,1.0,sw*.3)
    P(J,ax,34,cx,cy,.94,.94,-A)
    X,Y=D[0]; pr(P,lump,X,Y+266,1.0)
    X,Y=D[1]; k=0
    for i,((tp,w),dx) in enumerate(zip(TP,(-70,40,100,-10))):
        off_=[1 for d,q in DR if q==w and d<t<d+.52]
        if t>tp and not off_: v=ez((t-tp)/.22); pr(P,IT[w][0],X+dx,Y+258-(38 if w in('CN','GB') else 0)-90*(1-v),.50,.12*(i-1.5))
def carry(P,t):
    for a,b,w in P_:
        x=xof(s,w,t); y=key(s.A[w]['y'],t); tp=b+.25
        if t<tp and t>a-1.2: u=ez((t-b)/.25); X=x+(RR*.5 if x<900 else -RR*.5)*(1-u)+u*150; pr(P,IT[w][0],X,y-RR*.22-60*u,.50,.1*math.sin(t*5),mid=1); [P(mh(t),80,80,X+q*46,y-RR*.22-52*u+16,1.1,1.1) for q in (-1,1)]
    for d,w in DR:
        if d-.12<t<d+.7: v=min(1,max(0,(t-d)/.5)); X=1380+40*math.sin(v*3.1); Y=650-130*math.sin(v*3.1); pr(P,IT[w][0],X,Y,.55,mid=1) if 0<v<1 else None; P(mh(t),80,80,X+20,Y+30,1.4,1.4)
s.do(scales,0); s.do(carry,1); [s.feel(w,t0,P_[0][0]-.4,py=.3,ba=-.5,eo=.75,eo2=.75,mc=-6) for w in HM]
for a,b,w in P_: s.feel(w,a,b+.5,ba=-.5,eo=.8,eo2=.8,mc=-4,px=-.4)
[s.feel(w,k0,99,px=p_,py=-.3,eo=1.2,eo2=1.2,ba=-.6,mc=-6,mw=50.) for w,p_ in (('SU',-.7),('US',-.7),('GB',.7),('CN',.7))]
s.shake=[(d+.16,14) for d,_ in DR]+[(tp+.2,5) for tp,_ in TP]; C_=[(t0,960,560,1.0),(P_[0][0]-.9,960,560,1.02)]
for a,b,w in P_: C_+=[(a-.1,1160,700,1.4),(b-.1,1160,700,1.46),(b+.5,1040,600,1.12),(b+.8,1040,600,1.1)]
s.cam=C_+[(k0,960,560,1.0),(k0+3.,960,560,1.02),(s.on(335),1400,640,1.35),(T,1360,640,1.4)]; s.t=T; s.end(.1)
# --- 2. Остальные выходят
s=ch.stage(square,ground=900); t0=s.t0; s.wait(.7); LL_=[(336,'PL',folder,.62),(337,'IN',rose12,.75),(338,'GR',oliveb,.75),(339,'CA',sandw,.72)]; tm=[]
for n,w,f,k in LL_: s.say(n,gap=.5); tm.append((s.on(n),s.off(n),w,f,k)); s.wait(.2)
T=s.t+.4
for i,(a,b,w,f,k) in enumerate(tm): X=480+i*320; s.put(w,[(t0,2150 if i%2 else -250),(a-.75,2150 if i%2 else -250),(a-.05,X),(T,X)],.60,z=1,y=930)
OT=[('AU',150),('BR',330),('CZ',510),('FR',690),('BE',870),('GR',9999),('NO',1050),('DK',1230),('NL',1410),('YU',1590),('ET',1770),('ZA',90)]
def backs(P,t):
    for i,(w,x) in enumerate(OT):
        u=ez((t-t0-.2-i*.14)/.5); 
        if x<2000 and u>0: P.sh(x,790,RR*.33,8); P(ball(w,dict(eo=1.,eo2=1.,mc=10.,mw=64.,ba=-.2,py=.1),(int(t*5)+i)%3),OX,OY_,x,790+200*(1-u)-RR*.36-8*abs(math.sin(t*2.4+i)),.38,.38,.04*math.sin(t*2+i))
def gives(P,t):
    for i,(a,b,w,f,k) in enumerate(tm):
        x=xof(s,w,t); y=930; up=ez((t-a+.1)/.3); X=x+10; Y=y-RR*.16-16*up+5*math.sin(t*4+i)
        if t>a-.8: pr(P,f,X,Y,k*(1+.14*max(0,1-abs(t-a-.3)*3)),.08*math.sin(t*3+i),mid=1,name=f.__name__); [P(mh(t),80,80,X+q*78,Y+26,1.1,1.1) for q in (-1,1)]
    a=tm[0][0]
    if t>a+.9: u=ez((t-a-.9)/.4); pr(P,bearb,480-270,925+20,.36*u,.04*math.sin(t*4)); pr(P,bearleg,480-290,945,.18*u); pr(P,bearleg,480-250,945,.18*u)
s.do(backs,0); s.do(gives,1); s.cam=[(t0,960,560,1.0)]+[q for i,(a,b,w,f,k) in enumerate(tm) for q in ((a-.1,480+i*320,700,1.4),(b,480+i*320,700,1.46))]+[(T,960,580,1.0)]; s.t=T; s.end(.1)
# --- 3. Учебники
s=ch.stage(square,ground=930); t0=s.t0; s.say(340,gap=.3); T=s.t+.5; BK_=[('US',300,(60,96,180)),('SU',740,(196,50,46)),('GB',1180,(44,60,130)),('FR',1620,(90,110,200))]; [s.put(w,[(t0,x)],.64,z=1) for w,x,_ in BK_]
def books(P,t):
    for i,(w,x,cc) in enumerate(BK_): u=ez((t-s.on(340)-1.2-i*.28)/.35); Y=1270-560*u-14*abs(math.sin(t*4+i))*(u>=1); pr(P,book12(cc),x,Y,.62,.05*math.sin(t*3+i),mid=1); [P(mh(t),80,80,x+q*92,Y+30,1.2,1.2) for q in (-1,1)]
s.do(backs,0); s.do(books,1); [s.feel(w,s.on(340)+1.3+i*.28,99,mc=30,ba=.1,eo=.8,eo2=.8,px=0.) for i,(w,_,_) in enumerate(BK_)]; s.cam=[(t0,960,560,1.0),(T,960,620,1.15)]; s.t=T; s.end(.1)
# --- 4. Опрос
s=ch.stage(street29,ground=930); t0=s.t0; s.say(341,gap=.4); s.say(342,gap=.5); s.say(343,gap=.6); T=s.t+1.1; a=s.on(341); o=[s.on(342),s.on(343)]; s.put('FR',[(t0,1500)],.70,z=2); a57=a+4.6; fl_=a+8.2; a58=s.off(341)-1.5
def poll(P,t):
    pr(P,board12,700,960,1.1); y4=t>fl_+.35; cn=t>o[1]-.3
    if not cn:
        v=(t-fl_)/.7; pr(P,cal('2004' if v>0 else '1945','YEAR'),500,430,.66,.03*math.sin(t*2),name='pq%d'%(v>0)); (pr(P,cal('1945','YEAR'),500-400*v,430-200*v+400*v*v,.66,-v*3,name='pq0') if 0<v<1 else None)
        b=(t-a57) if not y4 else (t-a58); w='US' if y4 else 'SU'
        if b>0: u=ez(b/.35); P(ball(w,dict(eo=1.,eo2=1.,mc=34.,mw=96.,ba=.1),int(t*6)%3),OX,OY_,820,400-10*abs(math.sin(t*5)),.42*u,.42*u,.05*math.sin(t*4)); n=int((58 if y4 else 57)*ez(b/.7)); pct(P,n,820,610)
    else:                                                               # щит становится экраном: кино с США в главной роли
        fk=.92+.08*math.sin(t*40); x0,y0=P.xy(348,146); x1,y1=P.xy(1052,718); cv2.rectangle(P.I,(int(x0),int(y0)),(int(x1),int(y1)),(int(60*fk),int(70*fk),int(80*fk)),-1); fly(P,460+((t-o[1])*150)%500,230,.26,0,'us'); booms([(o[1]+i*.5,(440,960,500,920)[i%4],600) for i in range(8)],.5)(P,t); X=700+30*math.sin(t*3); P(ball('US',dict(eo=1.,eo2=1.,mc=36.,mw=100.,ba=.5),int(t*8)%3),OX,OY_,X,530-20*abs(math.sin(t*6)),.70,.70,.06*math.sin(t*6)); pr(P,shades,X,500-20*abs(math.sin(t*6)),.64,.06*math.sin(t*6),mid=1); J=P.I.copy(); cv2.fillPoly(J,[np.int32([P.xy(1880,1000),P.xy(1050,230),P.xy(1050,760)])],(200,236,250)); P.I[:]=cv2.addWeighted(J,.16,P.I,.84,0)
def pct(P,n,x,y): S_=C(('pct',n),lambda:two(lambda I:txt(I,'%d%%'%n,960,540,150,3),700,420,1220,660)); P(S_,260,120,x,y,1.,1.)
def micf(P,t): X=1500-RR*.70*1.25; pr(P,mic,X,930-40*(o[0]-.3<t<s.off(342)+.2),.72,.12*math.sin(t*3)); P(mh(t),80,80,X,860-40*(o[0]-.3<t<s.off(342)+.2),1.3,1.3)
s.do(poll,0); s.do(micf,1); s.feel('FR',t0,o[0]-.2,px=-.7); s.feel('FR',o[1],99,px=-.8,eo=.7,eo2=.7,ba=-.2,mc=4); s.cam=[(t0,960,560,1.0),(a57-.4,820,600,1.2),(fl_,800,600,1.25),(a58+1,820,600,1.3),(o[0]-.1,1380,680,1.45),(s.off(342),1380,680,1.5),(o[1],900,600,1.1),(T,780,560,1.3)]; s.t=T; s.end(.2)
# --- 5. Пустое место: выходят те, кто не вернулся
s=ch.stage(square,ground=930); t0=s.t0; s.wait(1.3); s.say(344,gap=.2); s.say(345,gap=1.0); g0=s.t+.4; s.wait(4.2); s.say(346,gap=.2); s.say(347,gap=1.0); s.say(348,gap=1.0); s.wait(1.0); s.say(349,gap=.6); T=s.t+2.6; o=[s.on(n) for n in range(344,350)]; f=[s.off(n) for n in range(344,350)]
s.put('GB',[(t0,700),(g0+.4,700),(g0+2.6,235)],.62,z=2,y=[(t0,930),(g0+2.6,1010)]); s.put('US',[(t0,1180),(g0+.6,1180),(g0+2.8,1390)],.62,z=2,y=[(t0,930),(g0+2.6,1010)]); s.put('SU',[(t0,1420),(g0+.6,1420),(g0+2.4,1650)],.62,z=2,y=[(t0,930),(g0+2.4,1000)])
for w,x,d in (('JP',480,3.),('DE',1850,3.6),('IT',50,3.4)): s.put(w,[(t0,-300 if x<900 else 2250),(g0+d,-300 if x<900 else 2250),(g0+d+1.6,x)],.46,z=0,y=930,hat=0)
GH=[('milkman',S.flat((90,100,130)),'GB',560,900,.50,milk),('fisher',S.flat((60,70,100)),'GB',760,860,.44,None),('girl',S.kerch((206,70,76)),'SU',900,930,.38,sledge),('pilot',pilotk,'PL',1060,860,.46,None),('mum',S.kerch((90,130,170)),'WM1',1200,890,.44,None),('kid',S.flat((250,246,238)),'JP',1010,960,.34,crane)]
CR=['SU','CN','PL','US','GB','JP','DE','IT','FR','YU','GR','IN','WM1','GIRL','WM3','CZ','NL','CA','AU','WM2','SU','CN','SU','CN']; HD=[helmetp]
def rows12(ph,g):                                                       # дальние ряды — один слой, три «кипящих» фазы
    def mk():
        A=np.zeros((H,W,4),np.uint8); Q=Pt(A,960,540,1.); r=np.random.RandomState(6); Rs=range(11,7,-1) if g==2 else range(7,3,-1) if g==1 else range(3,-1,-1)
        for R in Rs:
            y=704+236*((12-R)/12)**1.55; k=.045+.32*((12-R)/12)**1.5; st=RR*k*2.05; n=int(1000/st)+1
            for i in range(-n,n+1):
                x=960+i*st+(R%2)*st*.5+r.uniform(-.1,.1)*st; w=CR[r.randint(len(CR))]; h=1 if w in ('SU','CN','PL','GB','FR','IN','WM1','GIRL','WM3','WM2') else (helmus12 if w in ('US','CA','AU') else 0)
                if 640<x<1200 and R<1: continue
                P_=ball(w,dict(eo=1.,eo2=1.,mc=10.,mw=56.,ba=-.1,px=0.,py=0.),(ph+R+i)%3,h); Q(P_,OX,OY_,x,y-RR*k-4*math.sin(ph*2.1+i+R),k,k,.04*math.sin(ph*2.1+i*1.7))
        B=A.astype(np.float32); B[...,:3]=B[...,:3]*.60+B[...,3:]*.40*np.array((1.,.97,.90)); return B.clip(0,255).astype(np.uint8)
    return C(('rw',ph,g),mk)
from c11 import helmus as helmus12
def lay(I,A,a): m=cv2.merge([A[...,3]]*3); I[:]=cv2.add(cv2.multiply(I,cv2.subtract(np.full_like(m,255),cv2.multiply(m,(a,a,a,0))),scale=1/255.),cv2.multiply(A[...,:3],(a,a,a,0)))
def ghosts(P,t):
    if t<g0-.2: return
    k=ez((t-g0)/2.); X,Y=P.xy(960,560); J=P.I.copy(); cv2.ellipse(J,(int(X),int(Y)),(int(900*k)+1,int(420*k)+1),0,0,360,(214,240,252),-1); J=cv2.resize(cv2.GaussianBlur(cv2.resize(J,(W//8,H//8)),(0,0),12),(W,H)); P.I[:]=cv2.addWeighted(J,.55*k,P.I,1-.55*k,0)
    cx,cy,z=P.c; M=np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]); ph=int(t*3)%3
    for g,d in ((2,3.2),(1,2.2),(0,1.2)):
        a=.80*ez((t-g0-d)/2.2)
        if a>.01: lay(P.I,cv2.warpAffine(rows12(ph,g),M,(W,H),flags=cv2.INTER_LINEAR),a)
    A=np.zeros((H,W,4),np.uint8); Q=Pt(A,cx,cy,z); tot=0
    for i,(nm,h,w,x,y,k_,pf) in enumerate(GH):
        a=ez((t-g0-.2-i*.35)/1.6)
        if a<=.01: continue
        y=y+92; look=dict(eo=1.,eo2=1.,mc=20.,mw=62.,ba=-.2,px=0.,py=0.); b=3*math.sin(t*1.5+i); y2=y-24*(1-a); Q(ball(w,look,(int(t*3)+i)%3,h),OX,OY_,x,y2-RR*k_-b,k_,k_,.03*math.sin(t*1.3+i))
        if pf: pr(Q,pf,x+RR*k_*1.0,y2-RR*k_*.5-b,.42 if pf is not crane else .34,mid=1)
        if nm=='mum': Q(ball('GIRL',look,(int(t*3))%3),OX,OY_,x+100,y2-52-b,.22,.22,0); pr(Q,case9(0),x-94,y2+4,.36,name='case9_0')
        if nm=='pilot': pass
        tot=max(tot,a)
    B=A.astype(np.uint16) if 0 else A; m=A[...,3:]; A[...,:3]=cv2.add(cv2.multiply(A[...,:3],(.68,.68,.68,0)),cv2.multiply(cv2.merge([A[...,3]]*3),(.32,.31,.29,0))); lay(P.I,A,.92*min(1,ez((t-g0-.2)/2.)))
def hats12(P,t):                                                        # трое снимают шапки
    for w,d,sg in (('GB',1.6,-1),('US',1.9,1),('SU',2.3,1)):
        u=ez((t-g0-d)/.6); s.A[w]['hat']=0 if u>.02 else 1
def hatsh(P,t):
    for w,d,sg in (('GB',1.6,-1),('US',1.9,1),('SU',2.3,1)):
        u=ez((t-g0-d)/.6)
        if u>.02: x=xof(s,w,t); k=s.A[w]['k']; y=key(s.A[w]['y'],t); X=x-sg*RR*k*.95*u; Y=y-RR*k*2.2+RR*k*1.75*u; pr(P,hatspr(w),X,Y,k*.95,-sg*.4*u,mid=1); P(mh(t),80,80,X,Y+30,1.2,1.2)
s.do(ghosts,0); s.do(hats12,0); s.do(hatsh,1)
s.feel('GB',o[0],g0,px=.2,py=.4,ba=-.6); s.feel('US',t0,g0,px=-.6,py=.3,ba=-.5,mc=-4); s.feel('SU',t0,g0,px=-.7,py=.3,ba=-.3); s.feel('GB',g0,99,px=.75,py=-.1,ba=-.9,eo=1.1,eo2=1.1,mc=-10,mw=50.); s.feel('US',g0,99,px=-.75,py=-.1,ba=-.9,eo=1.1,eo2=1.1,mc=-10,mw=50.); s.feel('SU',g0,99,px=-.75,py=-.1,ba=-.7,eo=1.05,eo2=1.05,mc=-10); [s.feel(w,t0,99,py=.75,ba=-.9,eo=.55,eo2=.55,mc=-12,mw=50.) for w in ('DE','IT')]; s.feel('JP',t0,o[4]-.6,py=.75,ba=-.9,eo=.55,eo2=.55,mc=-12); s.feel('JP',o[4]-.6,99,px=.8,py=.1,ba=-1.,eo=.9,eo2=.9,mc=-12)
s.cam=[(t0,960,560,1.1),(o[0]+.2,860,660,1.35),(f[0],900,640,1.3),(o[1],960,560,1.05),(g0+.6,960,700,1.25),(g0+4.,960,560,1.0),(o[2]-.1,1480,760,1.5),(f[2],1480,760,1.56),(o[3]-.4,1330,780,1.6),(f[3],1330,780,1.66),(o[4]-.5,520,800,1.7),(f[4]+.6,540,800,1.76),(o[5],960,600,1.15),(T,960,540,1.0)]; s.t=T; s.end(.0)
# --- 6. «А ты кто?» и снимок
q=s; s=ch.stage(square,ground=930); t0=s.t0; s.wait(.4); s.say(350,gap=.2); s.say(351,gap=.7); s.say(352,gap=1.0); FL=s.t+.7; s.wait(2.6); PH=s.t; s.say(353,gap=2.2); T=s.t+3.6; o=[s.on(n) for n in range(350,354)]
for w in ('GB','US','SU','JP','DE','IT'): e=q.A[w]; s.put(w,[(t0,xof(q,w,t0-.02))],e['k'],z=e['z'],y=[(t0,key(e['y'],t0-.02) if isinstance(e['y'],list) else e['y'])],hat=0)
def still12(P,t): ghosts(P,t); 
def hats2(P,t): hatsh(P,t)
def rays(P,t):                                                          # рука фотографа и лоток со вспышкой
    u=ez((t-o[2]+.2)/.4)*(1-ez((t-FL+.8)/.35))
    if t<FL-.4: P(mh(t),80,80,1500-40*math.sin(t*5),1180-190*u,3.0,3.0,.2*math.sin(t*5)) if u>0 else None
s.do(ghosts,0); s.do(hatsh,1); s.do(rays,2); s.feel('US',t0,s.off(351),px=0.,py=0.,ba=-.3,eo=1.1,eo2=1.1,mc=-2); s.feel('SU',s.on(351),s.off(351),px=0.,py=0.); s.feel('GB',s.on(351),s.off(351),px=0.,py=0.); [s.feel(w,o[2],99,px=0.,py=0.,ba=-.3,eo=1.,eo2=1.,mc=4,mw=60.) for w in ('US','GB','SU','JP','DE','IT')]
s.cam=[(t0,960,540,1.0),(o[0],1380,760,1.35),(s.off(350),1380,760,1.4),(o[1]+.3,960,560,1.05),(o[2],960,540,1.0),(T,960,540,1.0)]
def shot12(I,t):
    if t<FL: return I
    J=C('last',lambda:_last()); u=t-FL; k=max(0,min(1,1.25-u*1.2)); D=J.copy(); z=.80+.06*ez((t-PH)/ (T-PH)); A_=cv2.warpAffine(J,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_AREA,borderValue=(58,76,112)); x0,y0=int(W/2*(1-z)),int(H/2*(1-z)); cv2.rectangle(A_,(x0-22,y0-22),(W-x0+22,H-y0+22),(226,238,244),44); cv2.rectangle(A_,(x0-46,y0-46),(W-x0+46,H-y0+46),(44,34,42),6)
    out_=1-ez((t-T+1.2)/1.2); A_=cv2.multiply(A_,(out_,out_,out_,0)); return cv2.addWeighted(A_,1-k,np.full_like(A_,255),k,0)
def _last():
    I=draw_stage(ch.S[-1],FL-.02); g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY).astype(np.float32); g=np.clip((g-120)*1.06+134,0,255); return np.dstack([g*.72+26,g*.88+18,g*.98+10]).clip(0,255).astype(np.uint8)
s.post.append(shot12); s.t=T; s.end(.2)
ch.done()
if __name__=='__main__': main(ch)
