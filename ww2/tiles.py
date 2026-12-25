# tiles.py <имя…> — миры: закольцованные ленты земли (P=6000) и дальние планы (Q=4800). land_X.png (премульт.), far_X.png. y мира −220..1380
import re,sys,cv2,numpy as np,math
P_,Q_,HH,OY=6000,4800,1600,220
GYF=dict(country=[(3,22),(7,9)],town=[(2,7),(5,4)],meadow=[(4,40),(9,12)],cake=[(3,10),(8,6)],market=[(5,6)],snow=[(3,18),(7,8)],sunset=[(1,0)],lake=[(1,0)],water=[(1,0)],home=[(3,6)])      # (волн на ленту, размах); в 0 и P/2 всегда 760
def gyt(k,x): u=(np.asarray(x,float)%P_)/P_*2*np.pi; return 760+sum(a*np.sin(n*u) for n,a in GYF[k])
T=(.16,.13,.19)
if __name__=='__main__':
    src=open('pero.py').read()
    def eng(w):
        ns={}; exec(src.replace('W,H=1920,1080',f'W,H={w},{HH}').split('# ---------- фон')[0],ns); i=src.index('def put('); j=src.index('# ---------- герой'); exec(src[i:j],ns); exec(re.search(r'def el\(.*?\n    t=.*?\n',src,re.S).group(0),ns); return ns
    PAD=500; WL=P_+2*PAD; WF=Q_+2*PAD; H=HH
    def put_(I,s,GR,w):
        A=np.frombuffer(s.get_data(),np.uint8).reshape(HH,w,4); xs=np.where(A[...,3].max(0)>0)[0]
        if len(xs): a0,a1=xs[0],xs[-1]+1; g=(1.06-.13*np.clip(GR[:,a0:a1],0,3)).clip(0,1)[...,None]; Q=A[:,a0:a1].astype(np.float32)*g; I[:,a0:a1]=I[:,a0:a1]*(1-Q[...,3:]/255)+Q[...,:3]
    def seam(I,p):                                  # сшить края: последние PAD плавно переходят в начало
        a=I[:,PAD:PAD+p].astype(np.float32); b=I[:,PAD+p:PAD+p+240].astype(np.float32); u=np.linspace(0,1,240)[None,:,None]; a[:,:240]=b*(1-u)+a[:,:240]*u; return np.clip(a,0,255)
    E=eng(WL); F=eng(WF)
    def far(name,sky1,sky2,hills,extra=None,clouds=6,cl=(255,250,238),dark=None):
        wash,mask,smooth,ink,surf,el=[F[k] for k in ('wash','mask','smooth','ink','surf','el')]; W=WF; I=F['PAP'].copy(); wash(I,np.full((H,W),255,np.uint8),sky1,.95,0,.018); g=np.clip((np.arange(H)/H-.22)*1.9,0,.9)[:,None]*np.ones((1,W)); wash(I,(g*255).astype(np.uint8),sky2,.95,0,.012); s,c=surf(); r=np.random.RandomState(len(name)*7)
        for i in range(-1,clouds+1):
            x=PAD+(i+.5)*Q_/clouds; rr=np.random.RandomState((i%clouds)+len(name)); y=rr.randint(120,330); k=rr.uniform(.75,1.1); B=[(-150,30),(-165,-10),(-110,-48),(-70,-40),(-40,-100),(30,-112),(72,-60),(130,-62),(168,-14),(150,30),(60,38),(-60,36),(-150,30),(-160,0)]; Z=smooth([(x+a*k,y+OY-60+b*k) for a,b in B]); wash(I,mask(Z),cl,.97,.06,.04); ink(c,Z[::9],7,i%clouds,.1,.1,2.5,col=T)
        put_(I,s,F['GR'],W); s,c=surf()
        if extra: extra(I,c,F,'back'); put_(I,s,F['GR'],W); s,c=surf()
        for lay,(cc,y0,am,n1_,n2_) in enumerate(hills):
            Z=smooth([(x,OY+y0+am*math.sin((x-PAD)/Q_*6.2832*n1_+lay*2)+am*.5*math.sin((x-PAD)/Q_*6.2832*n2_)) for x in range(-40,W+70,70)],9); wash(I,mask(np.vstack([Z,[(W+40,H),(-40,H)]])),cc,1,.12,.08); ink(c,Z[::12],7,lay,.02,.02,2.5,col=(.30,.36,.42))
        put_(I,s,F['GR'],W); s,c=surf()
        if extra: extra(I,c,F,'front'); put_(I,s,F['GR'],W)
        cv2.imwrite(f'far_{name}.png',np.clip((seam(I,Q_)-128)*1.05+134,0,255).astype(np.uint8)); print('даль',name)
    def tile(name,items,rock=((196,132,92),(170,104,78),(222,164,116)),top=(122,176,84),gc=(.13,.30,.13),grass=150,street=False):
        wash,mask,smooth,ink,surf,el=[E[k] for k in ('wash','mask','smooth','ink','surf','el')]; W=WL; GRr=E['GR']; Y=lambda y:y+OY; gy=lambda x:gyt(name,np.asarray(x,float)-PAD)
        def draw(I):
            st=dict(); st['s'],st['c']=surf(); r=np.random.RandomState(3)
            def flush(): put_(I,st['s'],GRr,W); st['s'],st['c']=surf()
            def ik(*a,**k): return ink(st['c'],*a,**k)
            xs=np.arange(-60,W+61,40); Z=smooth(np.c_[xs,gy(xs)],8); m=mask(np.vstack([Z,[(W+60,1420),(-60,1420)]])+[0,OY]); wash(I,m,rock[0],1,.2,.10)
            for k,yy in enumerate(range(900,1400,92)):
                L=[(x,yy+OY+12*math.sin((x-PAD)/P_*6.2832*8+k)) for x in range(-60,W+61,70)]; q=np.zeros((H,W),np.uint8); cv2.polylines(q,[np.array(smooth(L,10)).astype(np.int32)],False,255,30,cv2.LINE_AA); wash(I,cv2.bitwise_and(q,m),rock[1+k%2],.8,.05,.08)
            if street:
                B=np.vstack([Z,Z[::-1]+[0,74]])+[0,OY]; wash(I,mask(B),top,1,.12,.08); ik((Z+[0,OY+74])[::12],9,7,.01,.01,2,col=T); ik((Z+[0,OY+26])[::12],5,8,.01,.01,1.5,col=(.32,.33,.40))
                for i in range(int(W/58)): x=i*58+(PAD%58); y=float(gy(x)); ik([(x,Y(y+28)),(x+3,Y(y+72))],5,i%50,.05,.05,.8,col=(.32,.33,.40))
                for x in range(PAD+260,W-PAD,760): e=smooth(el(x,Y(float(gy(x))+14),110,12,18),5); wash(I,mask(e),(150,190,214),.95,.1,.03); ik(e[::5],5,x%90,.1,.1,1,col=(.30,.42,.52))
            else:
                w_=lambda x:46+16*np.sin((x-PAD)/P_*6.2832*40)+10*np.sin((x-PAD)/P_*6.2832*105); wash(I,mask(np.vstack([Z,Z[::-1]+np.c_[np.zeros(len(Z)),w_(Z[::-1,0])]])+[0,OY]),top,1,.15,.10); ik((Z+np.c_[np.zeros(len(Z)),w_(Z[:,0])]+[0,OY])[::3],6,6,.01,.01,1,col=(.2,.33,.16) if gc[1]<.4 else tuple(v*.62 for v in gc))
            ik((Z+[0,OY])[::12],13,5,.01,.01,3,col=T,press=[1,1.1,.8,1,.9,1.1,1])
            for i in range(grass):
                x=PAD+r.randint(0,P_); y=float(gy(x))+2; k=r.uniform(.6,1.1)
                for j in (-1,0,1): ik([(x+j*9*k,Y(y)),(x+j*13*k,Y(y-14*k)),(x+j*22*k,Y(y-(30-abs(j)*8)*k))],5,i*3+j,.05,.8,.8,col=gc)
            flush(); A=dict(I=I,wash=wash,mask=mask,smooth=smooth,el=el,ink=ik,flush=flush,Y=Y,gy=gy,W=W,cv2=cv2)
            for fn,x,*a in items:
                for dx in (0,-P_,P_):
                    if -300<x+dx+PAD<W+300: fn(A,x+dx+PAD,*a); flush()
        A=np.full((H,W,3),255,np.float32); draw(A); B=np.zeros((H,W,3),np.float32); draw(B); a=1-np.clip((A-B).mean(2)/255,0,1); O=np.dstack([np.clip(B*1.04+4*a[...,None],0,255*a[...,None]),a*255]); cv2.imwrite(f'land_{name}.png',seam(O,P_).astype(np.uint8)); print('лента',name)
    # ---------- вещи
    def bx(A,x0,y0,x1,y1,col,sd,w=8): Y=A['Y']; Z=[(x0,Y(y1)),(x0+2,Y(y0)),(x1-2,Y(y0+2)),(x1,Y(y1))]; A['wash'](A['I'],A['mask'](Z),col,1,.2,.07); [A['ink'](q,w,sd+k,.08,.08,1.6,col=T) for k,q in enumerate((Z[:2],Z[1:3],Z[2:]))]
    def pl(A,Q,col,sd,w=9,sm=False):
        Z=[(x,A['Y'](y)) for x,y in Q]; Z=Z+Z[:1]; S=A['smooth'](Z,5); A['wash'](A['I'],A['mask'](S),col,1,.2,.07); A['ink'](Z if not sm else S[::5],w,sd,.04,.04,1.8,col=T)
    def ln(A,Q,w,col,sd=1): A['ink']([(x,A['Y'](y)) for x,y in Q],w,sd,.03,.03,1.2,col=col)
    def blobs(A,L,x,y,col,sd,w=11):
        q=np.zeros((H,A['W']),np.uint8); [cv2.circle(q,(int(x+a),int(A['Y'](y-b))),int(rr),255,-1,cv2.LINE_AA) for a,b,rr in L]; A['wash'](A['I'],q,col,1,.2,.12); C_=cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]
        if C_: Z=max(C_,key=len)[:,0].astype(float); Z=np.vstack([Z,Z[:9]]); A['ink'](Z[::14],w,sd,.05,.1,3,col=T)
    def house(A,x,k,cc,rf,sd):
        y=float(A['gy'](x+80*k))+8; bx(A,x,y-150*k,x+190*k,y,cc,sd); pl(A,[(x-24*k,y-146*k),(x+40*k,y-246*k),(x+150*k,y-246*k),(x+214*k,y-146*k)],rf,sd); bx(A,x+128*k,y-290*k,x+156*k,y-232*k,(176,92,74),sd+4,7); bx(A,x+78*k,y-88*k,x+118*k,y,(70,110,150),sd+7,7)
        for u in (18,136): pl(A,[(x+u*k,y-108*k),(x+(u+38)*k,y-108*k),(x+(u+38)*k,y-66*k),(x+u*k,y-66*k)],(255,232,150),sd+u,6)
    def tree(A,x,k,sd,cc=(96,158,84)):
        y=float(A['gy'](x))+6; Q=[(x,y),(x+6,y-110*k),(x-4,y-190*k)]; ln(A,Q,34*k,T,sd); ln(A,Q,22*k,(.55,.36,.24),sd); A['flush'](); blobs(A,[(a*k,b*k,r*k) for a,b,r in ((-70,210,66),(0,275,84),(74,215,68),(0,200,70))],x,y,cc,sd,12); [ln(A,[(x+a*k,y-b*k),(x+(a+20)*k,y-(b-12)*k),(x+(a+40)*k,y-b*k)],6,(.15,.32,.16),sd+a) for a,b in ((-60,220),(10,290),(50,215),(-10,215))]
    def phone(A,x,sd):
        y=float(A['gy'](x))+6; bx(A,x,y-230,x+104,y,(212,44,50),sd,10); pl(A,[(x-8,y-226),(x+10,y-258),(x+94,y-258),(x+112,y-226)],(212,44,50),sd+2); pl(A,[(x+18,y-206),(x+86,y-206),(x+86,y-40),(x+18,y-40)],(206,232,238),sd+3,7); [ln(A,[(x+18,y-u),(x+86,y-u)],5,T,sd+u) for u in (80,122,164)]; ln(A,[(x+52,y-206),(x+52,y-40)],5,T)
    def sheep(A,x,sd):
        y=float(A['gy'](x))+4; [ln(A,[(x+u,y-40),(x+u+2,y)],12,T,sd+u) for u in (-26,-10,18,32)]; A['flush'](); blobs(A,[(-34,60,26),(-8,72,30),(24,66,28),(-14,48,28),(18,46,26)],x,y,(254,250,240),sd,8); e=A['smooth'](A['el'](x-60,A['Y'](y-64),20,24,14),4); A['wash'](A['I'],A['mask'](e),(74,66,76),1,.1,.05); A['ink'](e[::4],6,sd+3,.1,.1,.8,col=T); [cv2.circle(A['I'],(int(x-60+u),int(A['Y'](y-68))),5,(255,255,255),-1,cv2.LINE_AA) for u in (-8,8)]
    def terrace(A,x,w,h,cc,shop,sd):               # городской дом в ряд
        y=float(A['gy'](x+w/2))+8; bx(A,x,y-h,x+w,y,cc,sd,9); pl(A,[(x-6,y-h+4),(x+w*.18,y-h-86),(x+w*.82,y-h-86),(x+w+6,y-h+4)],(84,82,104),sd+1); bx(A,x+w*.66,y-h-140,x+w*.80,y-h-70,(150,82,74),sd+3,7); [bx(A,x+w*(.67+.07*i),y-h-162,x+w*(.71+.07*i),y-h-138,(206,120,90),sd+4+i,5) for i in (0,1)]
        for fl in range(int((h-150)//120)):
            for i in range(3): X=x+w*(.12+.29*i); yy=y-h+30+fl*120; pl(A,[(X,yy),(X+w*.18,yy),(X+w*.18,yy+76),(X,yy+76)],(255,226,140) if (i+fl+sd)%3 else (150,176,200),sd+i+fl*5,6); ln(A,[(X+w*.09,yy),(X+w*.09,yy+76)],4,T); ln(A,[(X,yy+38),(X+w*.18,yy+38)],4,T); bx(A,X-5,yy+76,X+w*.18+5,yy+86,(236,232,222),sd+9,5)
        if shop:
            pl(A,[(x+w*.08,y-100),(x+w*.60,y-100),(x+w*.60,y-22),(x+w*.08,y-22)],(255,236,170),sd+20,7); n=6
            for i in range(n): a=x+w*(.05+.58*i/n); b=x+w*(.05+.58*(i+1)/n); pl(A,[(a,y-142),(b,y-142),(b+3,y-104),((a+b)/2,y-92),(a-1,y-104)],shop if i%2 else (252,246,236),sd+30+i,5)
            [pl(A,[(x+w*(.16+.14*i),y-44),(x+w*(.24+.14*i),y-44),(x+w*(.23+.14*i),y-26),(x+w*(.17+.14*i),y-26)],((226,120,90),(120,170,120),(230,180,90))[i],sd+40+i,5) for i in range(3)]
        bx(A,x+w*.70,y-108,x+w*.88,y,((60,96,150),(160,52,58),(62,120,84))[sd%3],sd+25,8); cv2.circle(A['I'],(int(x+w*.85),int(A['Y'](y-52))),4,(120,214,250),-1,cv2.LINE_AA)
    def lamp(A,x,sd):
        y=float(A['gy'](x))+4; ln(A,[(x,y),(x,y-250)],15,T,sd); ln(A,[(x-16,y-6),(x+16,y-6)],16,T,sd); pl(A,[(x-20,y-254),(x-30,y-316),(x+30,y-316),(x+20,y-254)],(255,232,140),sd+1,8); pl(A,[(x-36,y-314),(x,y-346),(x+36,y-314)],(60,58,74),sd+2,8)
    def bus(A,x,sd):                                # двухэтажный
        y=float(A['gy'](x+200))+6; pl(A,[(x,y-330),(x+16,y-352),(x+424,y-352),(x+440,y-330),(x+440,y-34),(x,y-34)],(208,42,48),sd,12); 
        for yy,n in ((y-316,5),(y-172,4)):
            for i in range(n): X=x+22+i*82; pl(A,[(X,yy),(X+66,yy),(X+66,yy+72),(X,yy+72)],(196,224,236),sd+i+int(yy)%7,7)
        bx(A,x+352,y-176,x+418,y-38,(120,30,38),sd+9,7); bx(A,x+4,y-222,x+436,y-190,(250,240,220),sd+11,6)
        for u in (92,320): e=A['smooth'](A['el'](x+u,A['Y'](y-36),42,42,20),4); A['wash'](A['I'],A['mask'](e),(60,56,68),1,.2,.05); A['ink'](e[::4],10,sd+u,.05,.05,1.2,col=T); e=A['smooth'](A['el'](x+u,A['Y'](y-36),16,16,14),4); A['wash'](A['I'],A['mask'](e),(200,200,210),1,.1,.03)
    def postbox(A,x,sd): y=float(A['gy'](x))+4; pl(A,[(x,y),(x,y-118),(x+14,y-140),(x+52,y-140),(x+66,y-118),(x+66,y)],(212,44,50),sd); ln(A,[(x+16,y-100),(x+50,y-100)],9,T)
    def fence(A,x,n,sd):
        for i in range(n): X=x+i*70; y=float(A['gy'](X))+6; pl(A,[(X-9,y),(X-9,y-84),(X,y-98),(X+9,y-84),(X+9,y)],(226,196,150),sd+i,7)
        for h in (34,66): Z=[(x+i*35-14,float(A['gy'](x+i*35))-h) for i in range(n*2)]; ln(A,Z,15,T,sd+h); ln(A,Z,8,(.88,.76,.58),sd+h)
    def hay(A,x,k,sd): y=float(A['gy'](x))+6; blobs(A,[(0,60*k,62*k),(0,40*k,52*k)],x,y,(236,196,96),sd,11); [ln(A,[(x+math.cos(a)*q*k,y-60*k-math.sin(a)*q*k) for a in np.linspace(.3,5.6,12)],5,(.62,.46,.16),sd+q) for q in (18,34,48)]
    def mill(A,x,sd):
        y=float(A['gy'](x))+8; pl(A,[(x-70,y),(x-46,y-270),(x+46,y-270),(x+70,y)],(244,232,206),sd,11); pl(A,[(x-58,y-266),(x,y-336),(x+58,y-266)],(168,84,66),sd+1); bx(A,x-20,y-70,x+20,y,(120,80,60),sd+2,7); pl(A,[(x-16,y-190),(x+16,y-190),(x+16,y-150),(x-16,y-150)],(170,200,214),sd+3,6)
        for a in (.5,2.07,3.64,5.21): d=np.array([math.cos(a),math.sin(a)]); n=np.array([-d[1],d[0]]); o=np.array([x,y-262.]); ln(A,[o,o+d*180],10,T,sd); pl(A,[tuple(o+d*40),tuple(o+d*176),tuple(o+d*176+n*40),tuple(o+d*40+n*34)],(252,246,234),sd+int(a*9),7)
    def flowers(A,x,n,sd):
        r=np.random.RandomState(sd)
        for i in range(n):
            X=x+r.randint(0,460); y=float(A['gy'](X)); h=r.randint(24,52); ln(A,[(X,y),(X+3,y-h)],5,(.2,.42,.2),i); cc=[(244,92,92),(252,200,70),(246,150,200),(255,255,250)][i%4]; [cv2.circle(A['I'],(int(X+3+9*math.cos(q)),int(A['Y'](y-h+9*math.sin(q)))),8,cc[::-1],-1,cv2.LINE_AA) for q in np.arange(0,6.2,1.256)]; cv2.circle(A['I'],(int(X+3),int(A['Y'](y-h))),6,(60,150,240),-1,cv2.LINE_AA)
    def cow(A,x,sd):
        y=float(A['gy'](x))+4; [ln(A,[(x+u,y-60),(x+u,y)],20,T,sd+u) for u in (-60,-34,44,68)]; [ln(A,[(x+u,y-60),(x+u,y-10)],11,(.97,.95,.9),sd+u) for u in (-60,-34,44,68)]; A['flush'](); pl(A,[(x-86,y-140),(x+80,y-144),(x+92,y-60),(x-84,y-50)],(252,248,238),sd,10,True); [pl(A,Q,(74,62,66),sd+7,5,True) for Q in ([(x-50,y-138),(x-6,y-136),(x-16,y-96),(x-54,y-104)],[(x+30,y-100),(x+76,y-108),(x+70,y-70),(x+34,y-66)])]; pl(A,[(x-140,y-166),(x-92,y-172),(x-84,y-118),(x-104,y-92),(x-136,y-96)],(252,248,238),sd+1,9,True); pl(A,[(x-144,y-116),(x-104,y-114),(x-106,y-88),(x-140,y-88)],(244,180,176),sd+2,7,True); [cv2.circle(A['I'],(int(x-124+u),int(A['Y'](y-140))),6,(36,28,34),-1,cv2.LINE_AA) for u in (0,20)]
    def bench_tea(A,x,sd):                          # спрятанная чашка на пеньке
        y=float(A['gy'](x))+4; pl(A,[(x-30,y),(x-26,y-44),(x+26,y-44),(x+30,y)],(170,120,80),sd,8); pl(A,[(x-16,y-70),(x+16,y-70),(x+11,y-48),(x-11,y-48)],(255,253,246),sd+1,6); ln(A,[(x+15,y-66),(x+25,y-62),(x+14,y-54)],5,T)
    G=(120,170,80); O_=(206,150,70)
    I1=[(tree,300,1.,11),(house,520,1.15,(244,226,190),(150,84,70),13),(sheep,1000,15),(phone,1200,17),(tree,1560,1.2,19,G),(house,1960,1.,(206,112,88),(84,84,104),21),(sheep,2380,23),(sheep,2520,24),(tree,2820,.95,25),(house,3060,1.3,(238,238,226),(108,132,96),27),(phone,3560,29),(tree,3880,1.25,31,O_),(sheep,4180,33),(house,4380,1.1,(226,180,140),(140,70,64),35),(tree,4820,1.1,37),(house,5080,1.2,(210,220,230),(80,90,120),41),(tree,5560,1.,43,O_)]
    I2=[(terrace,40,300,420,(188,96,80),(206,70,70),1),(terrace,342,260,520,(224,196,160),None,2),(lamp,640,3),(bus,720,4),(terrace,1200,310,400,(140,120,140),(80,130,170),5),(terrace,1512,270,530,(196,110,86),None,6),(phone,1830,7),(lamp,1990,8),(terrace,2060,300,450,(230,214,190),(90,150,110),9),(terrace,2362,280,390,(170,84,74),None,10),(postbox,2700,11),(terrace,2980,320,540,(206,170,140),(200,90,60),12),(terrace,3302,260,410,(150,130,150),None,14),(lamp,3620,15),(terrace,3700,300,470,(190,100,84),(230,180,80),16),(terrace,4002,290,380,(232,216,196),None,17),(phone,4350,18),(bus,4520,19),(lamp,5020,20),(terrace,5090,310,500,(176,90,78),(90,130,180),21),(terrace,5402,280,420,(214,190,160),None,22),(postbox,5760,23)]
    I3=[(flowers,60,12,1),(fence,420,8,2),(tree,1130,1.3,3,G),(cow,1420,4),(hay,1760,1.1,5),(flowers,1900,14,6),(mill,2500,7),(fence,2750,7,8),(cow,3420,9),(tree,3860,1.1,11),(flowers,4060,14,12),(hay,4650,1.,13),(hay,4800,.8,14),(tree,5100,1.25,15,(150,190,90)),(fence,5360,6,16)]
    # ---------- торт, рынок, снег
    def candle(A,x,h,cc,sd):
        y=float(A['gy'](x))+4; pl(A,[(x-17,y),(x-17,y-h),(x+17,y-h),(x+17,y)],(252,248,240),sd); [pl(A,[(x-17,y-h+q),(x+17,y-h+q-26),(x+17,y-h+q-8),(x-17,y-h+q+18)],cc,sd+q,4) for q in range(34,int(h)-10,52)]; ln(A,[(x,y-h),(x+3,y-h-20)],6,T,sd); pl(A,[(x+3,y-h-74),(x+22,y-h-38),(x+3,y-h-16),(x-16,y-h-38)],(255,196,70),sd+1,8,True)
    def berry(A,x,k,sd): y=float(A['gy'](x))+4; blobs(A,[(-34*k,20*k,34*k),(0,30*k,42*k),(34*k,20*k,34*k)],x,y,(255,250,242),sd,9); pl(A,[(x-40*k,y-96*k),(x,y-122*k),(x+40*k,y-96*k),(x+26*k,y-52*k),(x,y-36*k),(x-26*k,y-52*k)],(226,48,62),sd+1,10,True); pl(A,[(x-34*k,y-104*k),(x-12*k,y-112*k),(x,y-136*k),(x+12*k,y-112*k),(x+34*k,y-104*k),(x,y-94*k)],(96,170,80),sd+2,7); [cv2.ellipse(A['I'],(int(x+a*k),int(A['Y'](y-b*k))),(3,5),0,0,360,(120,226,255),-1,cv2.LINE_AA) for a,b in ((-18,84),(4,90),(20,78),(-6,66),(12,58))]
    def lolly(A,x,h,cc,sd): y=float(A['gy'](x))+4; ln(A,[(x,y),(x+4,y-h)],18,T,sd); ln(A,[(x,y),(x+4,y-h)],9,(.98,.96,.92),sd); A['flush'](); e=A['smooth'](A['el'](x+4,A['Y'](y-h-62),74,74,26),5); A['wash'](A['I'],A['mask'](e),cc,1,.15,.05); A['ink'](e[::5],12,sd,.03,.03,1.8,col=T); A['ink']([(x+4+math.cos(q)*q*4.6,A['Y'](y-h-62)+math.sin(q)*q*4.6) for q in np.arange(.4,13.6,.45)],13,sd+1,.1,.1,1,col=(1,.98,.95))
    def cupcake(A,x,k,cc,sd): y=float(A['gy'](x))+6; pl(A,[(x-62*k,y-84*k),(x+62*k,y-84*k),(x+44*k,y),(x-44*k,y)],(240,186,110),sd); [ln(A,[(x+u*k,y-82*k),(x+u*.72*k,y-4*k)],5,(.62,.42,.2),sd+u) for u in (-36,-12,12,36)]; A['flush'](); blobs(A,[(-44*k,100*k,34*k),(0,108*k,44*k),(44*k,100*k,34*k),(-18*k,140*k,34*k),(20*k,142*k,32*k),(2*k,172*k,24*k)],x,y,cc,sd+2,10); pl(A,[(x-14*k,y-212*k),(x+14*k,y-212*k),(x+14*k,y-190*k),(x-14*k,y-190*k)],(222,44,60),sd+3,7,True)
    def choco(A,x,n,sd):
        for i in range(n): X=x+i*74; y=float(A['gy'](X))+6; pl(A,[(X-33,y),(X-33,y-92),(X+33,y-92),(X+33,y)],(122,74,50),sd+i,9); pl(A,[(X-20,y-16),(X-20,y-76),(X+20,y-76),(X+20,y-16)],(152,96,64),sd+i+3,6)
    def stall(A,x,w,cc,goods,sd):                   # прилавок с полосатым навесом
        y=float(A['gy'](x+w/2))+6; [ln(A,[(x+u,y),(x+u,y-250)],16,T,sd+int(u)) for u in (12,w-12)]; [ln(A,[(x+u,y),(x+u,y-250)],8,(.72,.5,.32),sd+int(u)) for u in (12,w-12)]; A['flush'](); bx(A,x-8,y-104,x+w+8,y,(190,130,80),sd,10); [ln(A,[(x-4,y-v),(x+w+4,y-v)],5,(.42,.26,.14),sd+v) for v in (36,70)]; n=max(4,int(w/54))
        for i in range(n): X=x+w*(i+.5)/n; g=goods[i%len(goods)]; blobs(A,[(-18,112,15),(6,112,15),(-6,132,14),(20,126,13)],X,y,g,sd+i,6)
        for i in range(n+1): a=x-26+(w+52)*i/(n+1); b=x-26+(w+52)*(i+1)/(n+1); pl(A,[(a+10*(i<n/2),y-316),(b-10*(i>=n/2),y-316),(b,y-250),((a+b)/2,y-226),(a,y-250)],cc if i%2 else (252,246,236),sd+20+i,8)
    def barrel(A,x,k,sd): y=float(A['gy'](x))+6; pl(A,[(x-40*k,y),(x-54*k,y-60*k),(x-40*k,y-124*k),(x+40*k,y-124*k),(x+54*k,y-60*k),(x+40*k,y)],(168,110,66),sd); [ln(A,[(x-50*k,y-v*k),(x+50*k,y-v*k)],9,(.32,.30,.36),sd+v) for v in (30,92)]
    def crates(A,x,cc,sd):
        for i,(a,b) in enumerate(((0,0),(96,0),(48,78))): y=float(A['gy'](x+48))+6-b; pl(A,[(x+a,y),(x+a,y-74),(x+a+88,y-74),(x+a+88,y)],(214,166,104),sd+i,9); ln(A,[(x+a+6,y-38),(x+a+82,y-38)],6,(.48,.32,.18),sd+i); [cv2.circle(A['I'],(int(x+a+18+q*26),int(A['Y'](y-82))),14,cc[::-1],-1,cv2.LINE_AA) for q in range(3)]; [A['ink'](A['el'](x+a+18+q*26,A['Y'](y-82),14,14,12),5,sd+q,.1,.1,.8,col=T) for q in range(3)]
    def flagsline(A,x,w,sd): y=float(A['gy'](x+w/2))-430; [ln(A,[(x+u,float(A['gy'](x+u))),(x+u,y-6)],12,T,sd+int(u)) for u in (0,w)]; f=lambda q:y+90*4*q*(1-q)*.5; ln(A,[(x+w*q,f(q)) for q in np.linspace(0,1,12)],6,T,sd); [pl(A,[(x+w*q-20,f(q)),(x+w*q+20,f(q)),(x+w*q,f(q)+46)],[(222,60,66),(250,200,70),(80,140,200),(110,180,90)][i%4],sd+i,6) for i,q in enumerate(np.linspace(.08,.92,9))]
    def pine(A,x,k,sd):
        y=float(A['gy'](x))+8; ln(A,[(x,y),(x,y-60*k)],30*k,T,sd); ln(A,[(x,y),(x,y-60*k)],18*k,(.45,.30,.22),sd); A['flush']()
        for i,(w,h0,h1) in enumerate(((118,40,170),(92,120,240),(64,196,310))): pl(A,[(x-w*k,y-h0*k),(x,y-h1*k),(x+w*k,y-h0*k),(x+w*.4*k,y-(h0-12)*k),(x-w*.4*k,y-(h0-12)*k)],(74,128,122),sd+i,11); pl(A,[(x-w*.52*k,y-(h0+(h1-h0)*.50)*k),(x,y-(h1+4)*k),(x+w*.52*k,y-(h0+(h1-h0)*.50)*k),(x+w*.2*k,y-(h0+(h1-h0)*.62)*k),(x-w*.12*k,y-(h0+(h1-h0)*.46)*k)],(252,253,255),sd+5+i,6)
    def drift(A,x,k,sd): y=float(A['gy'](x))+20; blobs(A,[(-70*k,20*k,46*k),(0,34*k,62*k),(74*k,18*k,44*k)],x,y,(246,250,255),sd,9)
    def snowman(A,x,sd):
        y=float(A['gy'](x))+6; blobs(A,[(0,52,58)],x,y,(250,252,255),sd,10); blobs(A,[(0,134,44)],x,y,(250,252,255),sd+1,10); blobs(A,[(0,200,33)],x,y,(250,252,255),sd+2,10); [cv2.circle(A['I'],(int(x+u),int(A['Y'](y-v))),5,(40,30,36),-1,cv2.LINE_AA) for u,v in ((-11,206),(11,206),(0,150),(0,128),(0,106))]; pl(A,[(x,y-198),(x+44,y-190),(x,y-186)],(246,140,50),sd+3,6); pl(A,[(x-36,y-172),(x+36,y-172),(x+34,y-156),(x-34,y-156)],(210,50,56),sd+4,7); [ln(A,[(x+s*40,y-140),(x+s*92,y-176)],9,(.36,.24,.18),sd+s) for s in (-1,1)]
    def cabin(A,x,k,sd): house(A,x,k,(176,116,76),(250,252,255),sd)
    PK,LV,YL,MT,CH=(250,160,190),(196,170,236),(255,222,120),(150,220,196),(146,96,66)
    I4=[(berry,140,1.2,1),(candle,420,240,PK,2),(cupcake,700,1.3,PK,3),(lolly,1010,190,(238,84,120),4),(choco,1240,6,5),(berry,1800,1.5,6),(candle,2060,300,MT,7),(candle,2150,220,YL,8),(cupcake,2480,1.6,MT,9),(berry,2820,1.1,10),(lolly,3080,240,(120,180,236),11),(lolly,3240,150,(250,180,70),12),(candle,3480,260,LV,13),(cupcake,3780,1.2,LV,14),(choco,4030,5,15),(berry,4520,1.6,16),(candle,4800,280,PK,17),(cupcake,5100,1.5,YL,18),(lolly,5420,210,(140,200,110),19),(berry,5720,1.2,20)]
    I5=[(stall,60,330,(214,60,60),[(230,60,60),(250,170,60)],1),(barrel,470,1.,2),(crates,560,(240,150,50),3),(stall,820,280,(70,130,190),[(120,180,70),(230,210,90)],4),(flagsline,1150,760,5),(barrel,1230,.9,6),(stall,1420,360,(100,160,90),[(190,90,170),(250,120,90)],7),(terrace,1960,300,430,(206,170,140),None,8),(stall,2330,300,(230,170,60),[(230,60,60),(120,180,70)],9),(crates,2700,(214,60,60),10),(lamp,2960,11),(stall,3060,340,(190,80,140),[(250,190,70),(240,120,60)],12),(flagsline,3450,760,13),(barrel,3560,1.1,14),(barrel,3680,.9,15),(terrace,3800,280,480,(190,100,84),None,16),(stall,4140,300,(70,130,190),[(120,180,70),(230,60,60)],17),(crates,4520,(130,180,70),18),(stall,4780,360,(214,60,60),[(250,170,60),(190,90,170)],19),(lamp,5240,20),(terrace,5330,300,410,(224,196,160),None,21),(barrel,5740,1.,22),(barrel,5860,.8,23)]
    I6=[(pine,160,1.1,1),(drift,430,1.,2),(pine,640,.8,3),(snowman,980,4),(pine,1280,1.25,5),(drift,1600,1.2,6),(cabin,1820,1.2,7),(pine,2240,1.,8),(pine,2440,.7,9),(drift,2700,.9,10),(pine,3060,1.2,11),(snowman,3420,12),(drift,3700,1.1,13),(pine,3960,.9,14),(cabin,4220,1.1,15),(pine,4660,1.3,16),(drift,4960,1.,17),(pine,5240,.85,18),(pine,5560,1.1,19)]
    def sweets(I,c,F,w):
        if w=='back':
            wash,mask,smooth,ink,el=[F[k] for k in ('wash','mask','smooth','ink','el')]; r=np.random.RandomState(6)
            for i in range(9):
                x=PAD+i*Q_/9+60; wd=r.randint(260,420); h=r.randint(170,330); y=OY+720; 
                for q in range(3): cc=[(250,206,214),(236,196,150),(214,190,236),(196,226,214)][(i+q)%4]; yy=y-h*q/2.4; ww=wd*(1-.24*q); Z=[(x,yy+220),(x+3,yy-h/2.6),(x+ww-3,yy-h/2.6),(x+ww,yy+220)]; wash(I,mask(smooth(Z,5)),cc,1,.12,.06); ink(c,Z,6,i*3+q,.05,.05,2,col=(.5,.38,.44)); x+=wd*.12
    def peaks(I,c,F,w):
        if w=='back':
            wash,mask,smooth,ink=[F[k] for k in ('wash','mask','smooth','ink')]; r=np.random.RandomState(8)
            for i in range(-1,9): x=PAD+(i+.5)*Q_/8; rr=np.random.RandomState(i%8+3); h=rr.randint(330,520); wd=rr.randint(420,560); y=OY+800; Z=[(x-wd*.62,y),(x-wd*.2,y-h*.62),(x,y-h),(x+wd*.22,y-h*.55),(x+wd*.62,y)]; wash(I,mask(smooth(Z,6)),(150,170,204),1,.15,.08); wash(I,mask([(x,y-h),(x+wd*.17,y-h*.66),(x+wd*.06,y-h*.60),(x,y-h*.70),(x-wd*.08,y-h*.60),(x-wd*.15,y-h*.70)]),(252,253,255),1,.06,.03); ink(c,Z,8,i%8,.05,.05,2.5,col=(.34,.38,.5))
    def ben(I,c,F,w):
        if w=='front':
            wash,mask,smooth,ink,el=[F[k] for k in ('wash','mask','smooth','ink','el')]; x,y=PAD+2400,OY+700
            def b(x0,y0,x1,y1,col,sd): Z=[(x0,y1),(x0+3,y0),(x1-2,y0+3),(x1,y1)]; wash(I,mask(Z),col,1,.2,.07); [ink(c,q,7,sd+k,.08,.08,1.6,col=T) for k,q in enumerate((Z[:2],Z[1:3],Z[2:]))]
            b(x,y-430,x+96,y+40,(214,180,120),3); Z=[(x-10,y-428),(x+48,y-570),(x+106,y-428)]; wash(I,mask(Z),(96,120,120),1,.2,.08); ink(c,Z,8,5,.05,.05,2,col=T); e=smooth(el(x+48,y-360,36,36,20),4); wash(I,mask(e),(255,252,238),1,.1,.02); ink(c,e[::4],7,6,.05,.05,1,col=T); ink(c,[(x+48,y-360),(x+34,y-382)],6,7,.1,.1,.6,col=T); ink(c,[(x+48,y-360),(x+50,y-390)],5,8,.1,.1,.6,col=T)
    def roofs(I,c,F,w):
        if w=='back':
            wash,mask,ink=F['wash'],F['mask'],F['ink']; r=np.random.RandomState(4); x=-60
            while x<WF+60:
                w_=r.randint(120,220); h=r.randint(0,170); Z=[(x,OY+900),(x+3,OY+520-h),(x+w_*.5,OY+450-h),(x+w_-3,OY+520-h),(x+w_,OY+900)]; wash(I,mask(F['smooth'](Z,5)),(142,148,176),1,.15,.06); ink(c,Z,6,int(x)%99,.05,.05,2,col=(.32,.33,.44)); [cv2.rectangle(I,(int(x+w_*(.2+.3*i)),int(OY+560-h+j*70)),(int(x+w_*(.2+.3*i)+22),int(OY+592-h+j*70)),(130,214,246),-1) for i in range(2) for j in range(3) if r.rand()<.5]; x+=w_+r.randint(0,12)
    J=dict(country=lambda:(far('country',(140,206,232),(252,230,184),[((150,186,190),620,46,4,9),((128,176,140),720,34,4,11)],ben),tile('country',I1)),
           town=lambda:(far('town',(150,176,206),(214,210,214),[((130,140,160),760,8,3,7)],roofs,5,(206,212,226)),tile('town',I2,((150,146,160),(128,124,142),(170,166,178)),(178,180,192),(.2,.3,.2),0,True)),
           meadow=lambda:(far('meadow',(126,206,246),(250,244,190),[((156,204,170),560,70,3,7),((140,196,110),660,56,5,8),((120,182,90),740,30,4,13)],None,7),tile('meadow',I3,((186,128,84),(160,100,70),(212,158,104)),(134,200,84),(.14,.38,.12),230)))
    def sun_(I,c,F,w):
        wash,mask,smooth,ink,el=[F[k] for k in ('wash','mask','smooth','ink','el')]
        if w=='back':
            x,y=PAD+1500,OY+560
            for q,cc,k in ((330,(255,214,150),.35),(250,(255,226,160),.5),(170,(255,240,186),1.)): wash(I,mask(smooth(el(x,y,q,q,36),6)),cc,k,0,.02)
            r=np.random.RandomState(9)
            for i in range(26): X=PAD+r.randint(0,Q_); Y=OY+r.randint(60,980); l=r.randint(160,420); Z=smooth([(X,Y),(X+l*.3,Y-16),(X+l*.7,Y-12),(X+l,Y+2),(X+l*.6,Y+12),(X+l*.2,Y+10),(X,Y)],6); [wash(I,mask(Z+[dx,0]),((255,196,170),(250,170,180),(255,226,190))[i%3],.6,.05,.03) for dx in (0,Q_,-Q_)]
        else:                                        # море облаков внизу
            for lay,(y0,cc,n) in enumerate(((860,(236,170,190),16),(980,(250,206,200),14),(1120,(255,232,216),12))):
                q=np.zeros((H,WF),np.uint8); rr=np.random.RandomState(20+lay); R_=[(rr.randint(90,190),rr.randint(-30,50)) for _ in range(n)]
                for i in range(-3,n+4): a,b=R_[i%n]; cv2.circle(q,(int(PAD+(i+.5)*Q_/n),int(OY+y0+b)),a,255,-1,cv2.LINE_AA)
                q[OY+y0:]=255; wash(I,q,cc,1,.10,.05); Z=max(cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0].astype(float); Z=Z[Z[:,1]<OY+y0+40]; Z=Z[np.argsort(Z[:,0],kind='stable')]; u=np.unique(Z[:,0].astype(int)); T_=np.array([(x_,Z[Z[:,0]==x_][:,1].min()) for x_ in u[::14]]); ink(c,T_,8,lay,.01,.01,2,col=(.55,.36,.48))
    def night_(I,c,F,w):
        wash,mask,smooth,ink,el=[F[k] for k in ('wash','mask','smooth','ink','el')]; r=np.random.RandomState(3)
        if w=='back':
            for i in range(230):
                X=PAD+r.randint(0,Q_); Y=OY+r.randint(-200,600); q=r.choice([2,3,3,4,6]); [cv2.circle(I,(int(X+dx),int(Y)),int(q),(210,240,255),-1,cv2.LINE_AA) for dx in (0,Q_,-Q_)]
            x,y=PAD+2300,OY+210
            for q,k in ((230,.10),(170,.16)): wash(I,mask(smooth(el(x,y,q,q,30),6)),(220,224,255),k,0,.01)
            m=smooth(el(x,y,112,112,30),5); wash(I,mask(m),(255,250,220),1,.08,.03); ink(c,m[::6],8,3,.02,.02,1.6,col=(.3,.3,.45)); [wash(I,mask(smooth(el(x+a,y+b,q,q*.9,14),4)),(232,222,186),1,.1,.03) for a,b,q in ((-40,-30,20),(30,20,28),(-20,50,14),(50,-46,12))]
        else:
            for i in range(0,34):
                X=PAD+(i+.5)*Q_/34+r.randint(-26,26); h=r.randint(130,300); y=OY+800; Z=[(X-h*.32,y),(X,y-h),(X+h*.32,y)]; wash(I,mask(Z),(38,46,84),1,.1,.05); ink(c,Z,6,i,.05,.05,2,col=(.10,.11,.22))
    def lampn(A,x,sd): lamp(A,x,sd); y=float(A['gy'](x))+4; A['wash'](A['I'],A['mask'](A['smooth'](A['el'](x,A['Y'](y-286),120,120,24),6)),(255,226,130),.22,0,.01)
    def crack(A,x,l,sd): r=np.random.RandomState(sd); Q=[(x+l*q/6+r.randint(-14,14),760+16+q*7*(r.rand()<.7)+r.randint(-6,6)) for q in range(7)]; ln(A,Q,5,(.55,.70,.86),sd)
    IL=[(crack,x,r_,i) for i,(x,r_) in enumerate(((200,300),(900,220),(1500,360),(2300,260),(3000,320),(3700,240),(4400,340),(5200,280)))]
    IH=[(lampn,770,2),(fence,900,8,3),(tree,1640,1.2,4,(60,110,90)),(flowers,1800,12,5),(lampn,2500,6),(tree,3060,1.,7,(70,120,96)),(fence,3300,8,8),(lampn,4200,9),(tree,4600,1.25,10,(60,110,90)),(flowers,4900,12,11),(tree,5500,1.,12,(70,120,96))]
    def cliff():                                     # отвесная скала: cliff.png 1700×2300
        w,h=1700,2300; ns={}; exec(src.replace('W,H=1920,1080',f'W,H={w},{h}').split('# ---------- фон')[0],ns); q1=src.index('def put('); q2=src.index('# ---------- герой'); exec(src[q1:q2],ns); wash,mask,smooth,ink,surf=[ns[k] for k in ('wash','mask','smooth','ink','surf')]; r=np.random.RandomState(5)
        ed=[(120+46*math.sin(i*1.7)+r.randint(-26,26),60+i*110) for i in range(21)]
        def dr(I):
            s,c=surf(); P=np.vstack([smooth(ed,8),[(w+20,h+20),(w+20,60)]]); m=mask(P); wash(I,m,(142,150,186),1,.16,.10); rr=np.random.RandomState(7)
            for i in range(70): x=rr.randint(160,w-60); y=rr.randint(120,h-60); a=rr.randint(60,170); Z=[(x,y),(x+a,y-rr.randint(6,40)),(x+a*.9,y+rr.randint(40,120)),(x+a*.2,y+rr.randint(50,110))]; wash(I,cv2.bitwise_and(m,mask(Z)),((164,172,206),(120,126,166),(180,188,218))[i%3],.8,.1,.06); ink(c,Z[:3],6,i,.1,.3,2,col=(.28,.30,.44))
            for i in range(15): x=rr.randint(130,w-200); y=160+i*140; Z=smooth([(x,y),(x+60,y-22),(x+170,y-16),(x+240,y+4),(x+170,y+18),(x+90,y+34),(x+30,y+16),(x,y)],6); wash(I,cv2.bitwise_and(m,mask(Z)),(252,253,255),1,.05,.03); ink(c,Z[::6],8,i,.05,.05,1.6,col=T)
            ink(c,smooth(ed,8)[::12],15,3,.01,.01,3.5,col=T); tp=smooth([(70,84),(200,40),(500,58),(900,36),(1300,56),(w+20,40)],8); wash(I,mask(np.vstack([tp,[(w+20,120)],[(900,140),(700,110),(480,150),(260,112),(110,140)]])),(252,253,255),1,.06,.03); ink(c,tp[::12],14,5,.02,.02,3,col=T)
            A=np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4).astype(np.float32); I[:]=I*(1-A[...,3:]/255)+A[...,:3]
        A=np.full((h,w,3),255,np.float32); dr(A); B=np.zeros((h,w,3),np.float32); dr(B); a=1-np.clip((A-B).mean(2)/255,0,1); cv2.imwrite('cliff.png',np.dstack([np.clip(B*1.04+4*a[...,None],0,255*a[...,None]),a*255]).astype(np.uint8)); print('скала')
    def empty(n): cv2.imwrite(f'land_{n}.png',np.zeros((HH,P_,4),np.uint8))
    NB=(30,38,92); NB2=(104,96,168)
    J.update(sunset=lambda:(far('sunset',(110,96,176),(255,176,130),[],sun_,1,(255,214,206)),empty('sunset')),
             lake=lambda:(far('lake',NB,NB2,[((52,60,110),730,26,3,7)],night_,4,(70,76,140)),tile('lake',IL,((70,104,160),(60,90,146),(92,130,184)),(206,230,248),(.7,.8,.92),40)),
             water=lambda:(empty('water'),cv2.imwrite('far_water.png',cv2.imread('far_lake.png')),tile('water',[],((26,38,86),(36,54,110),(22,30,72)),(44,70,132),(.4,.5,.8),0)),
             home=lambda:(cv2.imwrite('far_home.png',cv2.imread('far_lake.png')),tile('home',IH,((112,84,92),(94,68,80),(132,104,108)),(72,120,90),(.10,.24,.18),160)),cliff=cliff)
    J.update(cake=lambda:(far('cake',(252,206,222),(255,240,206),[((250,226,190),700,26,4,9),((232,190,214),770,18,5,8)],sweets,6,(255,252,250)),tile('cake',I4,((236,196,140),(150,98,66),(252,232,214)),(255,250,244),(.9,.5,.6),0)),
             market=lambda:(far('market',(160,214,236),(255,226,170),[((206,190,170),740,10,3,7)],roofs,6),tile('market',I5,((196,168,140),(170,142,118),(214,190,160)),(206,186,160),(.3,.3,.2),0,True)),
             snow=lambda:(far('snow',(170,204,236),(226,234,246),[((214,226,242),660,50,3,7),((232,240,250),760,26,5,9)],peaks,6,(246,248,255)),tile('snow',I6,((156,170,204),(130,146,184),(186,200,226)),(250,252,255),(.62,.72,.86),60)))
    for n in (sys.argv[1:] or J): J[n]()
    V=[]
    V=[]
    for n in (sys.argv[1:] or J): 
        import os
        if n!='cliff' and os.path.exists(f'land_{n}.png'): f=cv2.imread(f'far_{n}.png')[:1300,:4800]; l=cv2.imread(f'land_{n}.png',-1)[:1300,:4800]; V.append(cv2.resize((f*(1-l[...,3:]/255.)+l[...,:3]).clip(0,255).astype(np.uint8),(1900,515),interpolation=3))
    cv2.imwrite('t.jpg',np.vstack(V))
