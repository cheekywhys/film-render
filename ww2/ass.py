# ass.py — площадь 1945 года, флаги и шапки фильма «Кто победил?»
from base import *
RED=(200,38,42); GOLD=(250,204,84)
def f_su(I,m,p,sd,c):
    wash(I,m,RED,1,.2,.09); q=lambda P,cx,cy,k:G(p,np.asarray(P,float)*k+[cx,cy]); cx,cy,k=-168,108,.62
    a=np.linspace(-1.9,1.75,16); S=np.vstack([np.c_[np.cos(a)*62,np.sin(a)*62],np.c_[np.cos(a[::-1])*46-10,np.sin(a[::-1])*48-2]]); wash(I,band(m,mask(q(S,cx,cy,k))),GOLD,1,.05,.03)
    for P in ([(-62,66),(-46,80),(-20,54),(-34,40)],[(-52,-44),(-38,-58),(56,60),(42,72)],[(-74,-34),(-26,-76),(-10,-58),(-58,-14)]): wash(I,band(m,mask(q(P,cx,cy,k))),GOLD,1,.05,.03)
def ushanka(I,c,p,sd):
    c.flush(I); q=lambda P:SQ(p,np.asarray(P,float)-[0,6]); fur=(150,112,84)
    r=np.random.RandomState(4); fz=lambda P,a:smooth([(x+math.cos(i*2.4)*a,y+math.sin(i*2.4)*a) for i,(x,y) in enumerate(smooth(P,22))],4)
    top=smooth(q([(-206,-250),(-190,-372),(-90,-430),(90,-430),(190,-372),(206,-250),(0,-226),(-206,-250)]),6); wash(I,mask(top),(104,112,84),1,.2,.08); ink(c,top[::6],12,sd+1,.05,.05,2); c.flush(I)
    for sg in (-1,1): E=q(fz([(sg*206,-300),(sg*286,-250),(sg*300,-150),(sg*262,-60),(sg*216,-80),(sg*200,-190),(sg*206,-300)],6)); wash(I,mask(E),fur,1,.25,.12); ink(c,E[::4],11,sd+3+sg,.05,.05,2); c.flush(I)
    B=q(fz([(-226,-226),(-236,-330),(-120,-366),(0,-374),(120,-366),(236,-330),(226,-226),(110,-206),(0,-200),(-110,-206),(-226,-226)],6)); wash(I,mask(B),fur,1,.22,.14); wash(I,band(mask(B),mask(q([(-240,-330),(240,-330),(240,-392),(-240,-392)]))),(186,148,116),.7,.1,.12); ink(c,B[::4],12,sd+6,.05,.05,2)
    S=q(star(0,-286,48,20,5,-math.pi/2)); wash(I,mask(S),(214,40,44),1,.1,.04); ink(c,S,8,sd+8,.05,.05,1); c.flush(I)
HAT={'US':(f_us,hat4),'SU':(f_su,ushanka),'GB':(f_gb,bowler)}
def ruin(I,c,x0,x1,yt,yb,cc,sd,win=(3,3)):                 # остов дома с рваным верхом
    r=np.random.RandomState(sd); n=11; X=np.linspace(x0,x1,n); top=[(x,yt+r.uniform(0,(yb-yt)*.42)*(abs(i-n*.35)/n+.25)) for i,x in enumerate(X)]; J=[]
    for a,b in zip(top,top[1:]): J+= [a,(b[0]-4,a[1]+r.uniform(-8,8))]
    Q=J+[top[-1],(x1,yb),(x0,yb)]; m=mask(Q); wash(I,m,cc,1,.2,.10); wash(I,band(m,mask([(x0+(x1-x0)*.62,yt-50),(x1+9,yt-50),(x1+9,yb),(x0+(x1-x0)*.70,yb)])),(120,96,120),.45,.1,.1,True)
    w,h=(x1-x0)/win[0],(yb-yt)/(win[1]+.8)
    for i in range(win[0]):
        for j in range(win[1]):
            a,b=x0+w*(i+.24),yt+h*(j+.9); W_=[(a,b),(a+w*.5,b),(a+w*.5,b+h*.58),(a,b+h*.58)]; mm=band(m,mask(W_))
            if mm.mean()<.05: continue
            wash(I,mm,(255,206,140) if (i+j+sd)%3 else (74,58,70),1,.12,.05); ink(c,W_+W_[:1],6,sd*9+i*3+j,.05,.05,1.2,col=LK); ink(c,[(a+w*.25,b),(a+w*.25,b+h*.58)],4,sd+i,.1,.1,1,col=LK)
    for k in range(int((yb-yt)*(x1-x0)/9000)): x,y=r.uniform(x0+10,x1-50),r.uniform(yt+(yb-yt)*.4,yb-14); ink(c,[(x,y),(x+r.uniform(16,34),y+1)],4,sd+k,.2,.3,1,a=.55)
    ink(c,np.array(J+[top[-1]]),11,sd+70,.05,.05,2,col=LK); ink(c,[(x0,top[0][1]),(x0,yb)],11,sd+71,.05,.05,2,col=LK); ink(c,[(x1,top[-1][1]),(x1,yb)],12,sd+72,.05,.05,2,col=LK); c.flush(I)
def rub(I,c,x,y,n,w,sd):                                    # куча кирпича
    r=np.random.RandomState(sd)
    for i in range(n):
        u=r.uniform(-1,1); h=(1-abs(u))*w*.34; a,b=x+u*w,y-r.uniform(0,h); s=r.uniform(16,30); t=r.uniform(-.6,.6); f=tr(a,b,s,t); Q=f([(-1,-.55),(1,-.55),(1,.55),(-1,.55)]); wash(I,mask(Q),[(188,104,82),(170,146,128),(150,92,80),(206,184,158)][i%4],1,.2,.1); ink(c,np.vstack([Q,Q[:1]]),7,sd+i,.05,.05,1.2,col=LK); c.flush(I)
def square():
    I=np.full((H,W,3),255,np.float32); c=Tx(); g=np.linspace(0,1,H)[:,None]; al=np.full((H,W),255,np.uint8); wash(I,al,(142,176,196),1,0,.10); wash(I,(al*np.clip(1.25-abs(g-.52)*3.2,0,1)).astype(np.uint8),(255,206,142),.95,0,.08); wash(I,mask(el(1010,470,150,140)),(255,238,190),.9,0,.03)
    for x,y,k,sd in ((300,150,1.5,3),(1560,120,1.8,5),(980,70,1.1,9)):
        for a,b,q in ((-90,6,46),(-30,-16,60),(40,-8,54),(100,10,40)): wash(I,mask(el(x+a*k,y+b*k,q*k*1.4,q*k*.62)),(255,232,206),.75,.12,.06)
    r=np.random.RandomState(2)                                 # дальний город
    for i in range(17):
        x=-30+i*122; h=r.uniform(90,240); Q=[(x,640),(x,640-h),(x+r.uniform(20,50),640-h+r.uniform(-30,40)),(x+70,640-h*r.uniform(.6,.95)),(x+r.uniform(96,132),640-h*.7),(x+128,640)]; wash(I,mask(Q),(196,154,142),.9,.15,.08)
    D=smooth([(840,560),(850,470),(910,410),(960,398),(1010,410),(1070,470),(1080,560)],5); wash(I,mask(np.vstack([D,[(1080,640),(840,640)]])),(176,136,136),1,.15,.08)
    for i in range(7): a=870+i*30; ink(c,[(a,560),(960+(a-960)*.35,420)],5,i+30,.1,.1,1,a=.55)
    ink(c,D[::5],8,20,.05,.05,2,a=.8); c.flush(I)
    ruin(I,c,-60,330,150,740,(216,178,150),4,(3,4)); ruin(I,c,345,600,330,720,(190,160,158),7,(2,3)); ruin(I,c,1330,1590,300,720,(206,176,150),11,(2,3)); ruin(I,c,1600,2000,110,745,(224,190,156),15,(3,4))
    P=np.array([(0,706),(500,690),(960,684),(1400,690),(1920,706),(1920,1080),(0,1080)],float); gm=mask(P); wash(I,gm,(206,178,150),1,.12,.12)
    for j in range(13):
        y=704+j*j*2.5+j*4; w=46+j*13
        for i in range(int(1920/w)+2): x=i*w-(j%2)*w*.5+r.uniform(-5,5); ink(c,smooth([(x,y+12+j),(x+w*.12,y),(x+w*.8,y-2),(x+w*.94,y+12+j)],6),3.5+j*.28,j*50+i,.3,.4,1.4,a=.42)
    c.flush(I); rub(I,c,120,800,46,210,3); rub(I,c,1800,806,50,220,8); rub(I,c,560,728,14,90,5); rub(I,c,1380,730,16,100,6)
    ink(c,[(1210,712),(1206,560),(1222,470),(1262,448),(1290,470)],15,60,.02,.05,2,col=LK); wash(I,mask(el(1290,492,22,26)),(255,226,150),1,.1); ink(c,el(1290,492,22,26,12),7,61,.05,.05,1,col=LK)
    for k in range(70): x,y=r.uniform(0,1920),r.uniform(740,1060); f=tr(x,y,r.uniform(5,10),r.uniform(0,3)); wash(I,mask(f([(-1,-.6),(1,-.6),(1,.6),(-1,.6)])),[(214,60,60),(70,110,180),(250,244,230),(240,190,80)][k%4],1,.05,.02)
    c.flush(I); return np.clip(I,0,255).astype(np.uint8)
if __name__=='__main__':
    B=square(); cv2.imwrite('square.png',B); J=B.astype(np.float32)
    for w,x,e in (('GB',520,dict(mo=0,ba=-.4,eo=.7,eo2=.8)),('US',960,dict(mw=100,mc=40,mo=40,teeth=1)),('SU',1400,dict(ba=.9,mo=70,mw=110,mc=0,teeth=1))):
        f,h=HAT[w]; hero(J,{**BASE,'k':.76,'x':x,'y':640,**e},3000+x,f,ground=868,over=h)
        if w=='GB': monocle(J,{**BASE,'k':.76,'x':x,'y':640},5)
    cv2.imwrite('m.jpg',cv2.resize(J.clip(0,255).astype(np.uint8),(1440,810),interpolation=3))
