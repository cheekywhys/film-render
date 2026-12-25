import sys;sys.path.insert(0,'/home/claude/pero')
from art import *
def out(I,f): cv2.imwrite(f,np.clip(I,0,255).astype(np.uint8))
RE,BU,WH=(206,42,54),(36,66,150),(250,246,236)
star_=lambda c,x,y,r,col: (c.set_source_rgba(*col),[ (c.move_to if j==0 else c.line_to)(x+(r if j%2==0 else r*.42)*math.sin(j*math.pi/5),y-(r if j%2==0 else r*.42)*math.cos(j*math.pi/5)) for j in range(10)],c.close_path(),c.fill())
# 1 — каракуля
def one():
    I=PAP.copy(); s,c=surf(); K=(.12,.12,.16)
    for y in range(140,1900,92): ink(c,[(0,y),(540,y+2),(1080,y)],3,y,.01,.01,.6,col=(.55,.70,.88),a=.55)
    r=np.random.RandomState(2)
    def crayon(P,col,sd,n=26,w=15):                               # штрихуем мелком мимо контура
        P=np.array(P); x0,x1,y0,y1=P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max(); Z=[]
        for i in range(n): u=i/(n-1); Z.append((x0+(x1-x0)*u+r.randn()*7,(y0 if i%2 else y1)+r.randn()*12))
        ink(c,Z,w,sd,.02,.02,2,col=col,a=.80)
    crayon([(300,860),(520,1070)],(.22,.34,.72),5,20,17)
    for y,x0,x1 in ((880,540,770),(985,545,820),(1130,275,815),(1240,300,775)): crayon([(x0,y),(x1,y+42)],(.86,.22,.24),y,int((x1-x0)/13),13)
    ink(c,[(540+math.cos(t)*(300+14*math.sin(t*3+1)+t*3),1085+math.sin(t)*(282+18*math.sin(t*2))) for t in np.linspace(-1.9,4.75,26)],13,3,.05,.1,4,col=K)
    ink(c,[(545,800),(540,930),(552,1088),(420,1096),(262,1090)],9,4,.1,.1,4,col=K)
    for x,y in ((330,960),(430,930),(400,1030),(490,1000)): ink(c,[(x,y-26),(x+16,y+20),(x-24,y-8),(x+24,y-10),(x-14,y+22),(x,y-26)],6,x,.1,.1,1,col=(.98,.97,.94))
    for x,y,a,b,px,py in ((445,1010,58,72,16,20),(640,985,84,66,-26,-14)):
        c.save(); E=smooth(el(x,y,a,b,14,.5)+r.randn(14,2)*4,6); c.set_source_rgba(.99,.98,.95,1); c.move_to(*E[0]); [c.line_to(*q) for q in E]; c.fill(); c.restore(); ink(c,np.vstack([E[::8],E[8:9]]),10,x,.05,.1,2,col=K); (c.set_source_rgba(*K,1),c.arc(x+px,y+py,17+(x>500)*5,0,7),c.fill())
    ink(c,[(430,1180),(520,1236),(640,1200),(700,1130)],13,8,.1,.1,4,col=K); [ink(c,[(x,y),(x+4,y+34)],8,x,.1,.1,1,col=K) for x,y in ((500,1212),(560,1220),(620,1196))]
    # цилиндр: кривой
    H_=[(400,800),(430,560),(690,530),(700,790)]; crayon([(440,600),(690,640)],(.86,.22,.24),9,18,13); ink(c,H_,12,11,.1,.1,5,col=K); ink(c,[(330,830),(520,796),(790,792)],14,12,.1,.1,5,col=K); ink(c,[(426,560),(560,574),(692,532)],10,13,.1,.1,3,col=K)
    ink(c,[(170,1392),(400,1378),(700,1398),(930,1384)],9,14,.1,.2,5,col=K); put(I,s); out(I,'e1.png')
def clean(level):
    s,c=surf(); X,Y,RR=540,1085,292; rgb=lambda q,a=1:c.set_source_rgba(q[0]/255,q[1]/255,q[2]/255,a)
    if level==2: rgb((126,196,240)); c.paint(); rgb((96,178,86)); c.rectangle(0,1300,W,700); c.fill()
    else:
        g=cairo.LinearGradient(0,0,0,1300); g.add_color_stop_rgb(0,.24,.55,.90); g.add_color_stop_rgb(1,.80,.93,1); c.set_source(g); c.paint()
        for x,y,k in ((220,360,1.),(850,560,.8),(700,220,.6)):
            for dx,dy,q in ((-90,10,60),(-30,-26,82),(50,-12,70),(105,14,48)): rgb((255,255,255),.95); c.arc(x+dx*k,y+dy*k,q*k,0,7); c.fill()
            rgb((255,255,255),.95); c.rectangle(x-100*k,y+10*k,215*k,52*k); c.fill()
        for cx,cy,q,col in ((200,1640,520,(108,190,96)),(880,1700,560,(92,176,84))): rgb(col); c.arc(cx,cy,q,0,7); c.fill()
        g=cairo.LinearGradient(0,1300,0,1920); g.add_color_stop_rgb(0,.38,.72,.34); g.add_color_stop_rgb(1,.18,.50,.24); c.set_source(g); c.rectangle(0,1310,W,700); c.fill()
        c.save(); c.translate(X+20,1384); c.scale(1,.13); g=cairo.RadialGradient(0,0,20,0,0,310); g.add_color_stop_rgba(0,0,.12,.05,.55); g.add_color_stop_rgba(1,0,.1,.05,0); c.set_source(g); c.arc(0,0,310,0,7); c.fill(); c.restore()
    c.save(); c.arc(X,Y,RR,0,7); c.clip(); n=5 if level==2 else 7
    for i in range(n): rgb(RE if i%2==0 else (255,255,255)); c.rectangle(X-RR,Y-RR+i*2*RR/n,2*RR,2*RR/n+1); c.fill()
    m=3 if level==2 else 4; rgb(BU if level==3 else (40,60,170)); c.rectangle(X-RR,Y-RR,RR*.98,2*RR*m/n); c.fill()
    if level==2: star_(c,X-130,Y-90,74,(1,1,1,1))
    else: [star_(c,X+dx,Y+dy,34,(1,1,1,1)) for dx,dy in ((-190,-150),(-100,-205),(-50,-130),(-235,-50),(-140,-60),(-50,-30),(-200,20))]
    if level==3:
        g=cairo.RadialGradient(X-90,Y-120,40,X,Y,RR*1.02); g.add_color_stop_rgba(0,1,1,1,.42); g.add_color_stop_rgba(.35,1,1,1,0); g.add_color_stop_rgba(.7,.05,0,.2,.05); g.add_color_stop_rgba(1,.05,0,.2,.50); c.set_source(g); c.paint()
    c.restore()
    if level==3: rgb((30,22,36)); c.set_line_width(9); c.arc(X,Y,RR,0,7); c.stroke()
    for sg in (-1,1):
        a,b=(56,56) if level==2 else (62,76); rgb((255,255,255)); c.save(); c.translate(X+sg*96,Y-58); c.scale(a,b); c.arc(0,0,1,0,7); c.restore(); c.fill_preserve(); rgb((20,18,26)); c.set_line_width(5 if level==2 else 9); c.stroke(); c.arc(X+sg*96,Y-54,22 if level==2 else 30,0,7); c.fill()
        if level==3: rgb((255,255,255)); c.arc(X+sg*96-10,Y-66,10,0,7); c.fill(); rgb((30,22,36)); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); yy=Y-168-(14 if sg>0 else 0); c.move_to(X+sg*56,yy+6); c.curve_to(X+sg*80,yy-16,X+sg*120,yy-16,X+sg*146,yy+6); c.stroke()
    rgb((20,18,26)); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if level==2: c.set_line_width(10); c.arc(X,Y+48,78,.35,math.pi-.35); c.stroke()
    else:
        c.move_to(X-92,Y+66); c.curve_to(X-40,Y+92,X+50,Y+92,X+98,Y+56); c.curve_to(X+80,Y+170,X-64,Y+176,X-92,Y+66); rgb((110,24,40)); c.fill_preserve(); c.save(); c.clip(); rgb((255,255,255)); c.rectangle(X-110,Y+50,230,50); c.fill(); rgb((236,110,116)); c.arc(X,Y+176,54,0,7); c.fill(); c.restore(); c.move_to(X-92,Y+66); c.curve_to(X-40,Y+92,X+50,Y+92,X+98,Y+56); c.curve_to(X+80,Y+170,X-64,Y+176,X-92,Y+66); rgb((30,22,36)); c.set_line_width(9); c.stroke()
    # цилиндр
    hy=Y-RR+36; w,h=124,220; lw=0 if level==2 else 9
    k=3 if level==2 else 6
    for i in range(k): rgb(RE if i%2==0 else (255,255,255)); c.rectangle(X-w+i*2*w/k,hy-h,2*w/k+1,h); c.fill()
    rgb(BU if level==3 else (40,60,170)); c.rectangle(X-w,hy-74,2*w,74); c.fill()
    if level==3: [star_(c,X+d,hy-38,24,(1,1,1,1)) for d in (-74,0,74)]; g=cairo.LinearGradient(X-w,0,X+w,0); g.add_color_stop_rgba(0,0,0,.1,.22); g.add_color_stop_rgba(.3,1,1,1,.28); g.add_color_stop_rgba(1,0,0,.1,.38); c.set_source(g); c.rectangle(X-w,hy-h,2*w,h); c.fill()
    else: star_(c,X,hy-37,28,(1,1,1,1))
    if lw: rgb((30,22,36)); c.set_line_width(lw); c.rectangle(X-w,hy-h,2*w,h); c.stroke()
    if level==2: rgb((40,60,170)); c.rectangle(X-200,hy-14,400,34); c.fill()
    else:
        c.save(); c.translate(X,hy); c.scale(216,32); c.arc(0,0,1,0,7); c.restore(); rgb((44,78,170)); c.fill_preserve(); rgb((30,22,36)); c.set_line_width(9); c.stroke()
    out(arr(s)[...,:3].copy(),f'e{level}.png')
def f_us(I,m,p,sd,c):
    for i in range(0,7,2): y=-R+i*2*R/7; wash(I,band(m,mask(G(p,smooth([(-330,y+6),(0,y-3),(330,y+4)]).tolist()+smooth([(330,y+2*R/7+3),(0,y+2*R/7-4),(-330,y+2*R/7+4)]).tolist()))),RE,.97,.18,.08)
    wash(I,band(m,mask(G(p,[(-330,-330),(-8,-330),(-2,42),(-330,46)]))),(250,246,236),1,0,.02); wash(I,band(m,mask(G(p,[(-330,-330),(-8,-330),(-2,42),(-330,46)]))),BU,.97,.2,.12)
    for x,y in ((-190,-150),(-112,-212),(-50,-150),(-245,-60),(-215,20),(-36,-236)): wash(I,band(m,mask(G(p,star(x,y,34,14,5,-1.5+x*.01)))),WH,1,.05,.02)
def hat4(I,c,p,sd):
    c.flush(I); q=lambda P:SQ(p,P); w=128; top=[(-w-8,-478),(0,-500),(w+10,-474)]; 
    for i in range(6): a,b=i/6,(i+1)/6; x=lambda u,k:(-w+2*w*u)*k; wash(I,mask(q([(x(a,1),-250),(x(a,1.07),-488+8*abs(i-3)),(x(b,1.07),-488+8*abs(i-2)),(x(b,1),-250)])),RE if i%2==0 else WH,1,.12,.08)
    wash(I,mask(q([(-w-2,-330),(0,-316),(w+2,-330),(w,-250),(-w,-250)])),BU,1,.2,.1); [wash(I,mask(q(star(x,-288,24,10,5,-1.57))),WH,1,.05,.02) for x in (-78,0,78)]
    wash(I,mask(q([(20,-250),(w*.4,-490),(w+10,-476),(w,-250)])),(140,130,180),.55,.1,.1,True)
    B=smooth(q(el(0,-252,226,38,24)),7); wash(I,mask(B),(48,80,166),1,.25,.1); wash(I,mask(smooth(q(el(20,-244,190,22,20)),7)),(110,110,170),.4,.1,.1,True)
    for P,wd in ((q([(-w,-262),(-w-8,-478)]),12),(q([(w,-262),(w+10,-474)]),14),(q(top),12),(q([(-w-2,-330),(0,-316),(w+2,-330)]),7)): ink(c,P,wd,sd+wd,.1,.1,2)
    n=len(B); ink(c,B[:n//2+4:6],15,sd+3,.1,.1,2); ink(c,B[n//2-2::6],10,sd+4,.1,.1,2); c.flush(I)
def four():
    I=PAP.copy(); wash(I,np.full((H,W),255,np.uint8),(126,200,232),.95,0,.03); g=(np.linspace(0,1,H)[:,None]*np.ones((1,W))); wash(I,(np.clip((g-.3)*2.2,0,.9)*255).astype(np.uint8),(252,206,150),.9,0,.05); s,c=surf()
    # город гуашью: дома, окна, статуя-силуэт вдали не нужна
    r=np.random.RandomState(9)
    for lay,(cc,y0) in enumerate((((150,150,190),700),((112,104,160),840))):
        x=-30
        while x<1100:
            w=r.randint(90,170); h=r.randint(0,330); P=[(x,1340),(x+4,y0+h),(x+w-3,y0+h+r.randint(-8,8)),(x+w,1340)]; wash(I,mask(P),cc,1,.2,.1); 
            if lay: 
                for yy in range(y0+h+34,1290,52):
                    for xx in range(x+18,x+w-26,36):
                        if r.rand()<.6: wash(I,mask([(xx,yy),(xx+17,yy+1),(xx+16,yy+25),(xx+1,yy+24)]),(255,222,130),.95,.1,.03)
                for q in (P[:2],P[1:3],P[2:]): ink(c,q,8,x+lay,.1,.1,2)
            x+=w+r.randint(-4,14)
    wash(I,mask([(0,1310),(1080,1304),(1080,1920),(0,1920)]),(120,112,136),1,.1,.05); ink(c,[(0,1310),(500,1302),(1080,1306)],10,7,.02,.02,3)
    for i in range(5): y=1470+i*95; wash(I,mask([(520-i*7,y),(560+i*7,y),(570+i*9,y+52),(510-i*9,y+52)]),(250,214,110),1,.15,.06)
    put(I,s); p={**BASE,'mw':94.,'mo':78.,'mc':26.,'teeth':1.,'mt':-6.,'bh':-.1,'eo2':.86}; hero(I,p,11,f_us,over=hat4); out(I,'e4.png')
one(); clean(2); clean(3); four()
