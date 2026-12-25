# things.py — руки, коты, псы, туча, котелок с моноклем, флаг Британии
from art import *
LK=(.16,.13,.19)
def cap(m,a,b,r0,r1,n=14):
    for i in range(n+1): u=i/n; cv2.circle(m,(int((a[0]+(b[0]-a[0])*u)*16),int((a[1]+(b[1]-a[1])*u)*16)),int((r0+(r1-r0)*u)*16),255,-1,cv2.LINE_AA,4)
def cont(m):
    C_=cv2.findContours((m>127).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]
    if not C_: return None
    Z=max(C_,key=len)[:,0].astype(float); n=len(Z); k=np.r_[Z[-6:],Z,Z[:6]]; f=np.ones(7)/7; S=np.c_[np.convolve(k[:,0],f,'same'),np.convolve(k[:,1],f,'same')][6:-6]; return S
def tr(x,y,r,rot,sx=1.,sy=1.):
    a,b=math.cos(rot),math.sin(rot); return lambda P:np.array([(x+(u*sx*a-v*sy*b)*r,y+(u*sx*b+v*sy*a)*r) for u,v in P])
FING=dict(open=[((-.42,-.30),(-.66,-1.18),.20,.17),((-.02,-.42),(-.04,-1.42),.21,.18),((.38,-.32),(.56,-1.22),.20,.17)],
          flat=[((-.36,-.30),(-.44,-1.22),.21,.17),((-.0,-.42),(0,-1.40),.21,.18),((.34,-.32),(.42,-1.22),.21,.17)])
def hand(I,x,y,r,rot=0.,sd=0,frac=1.,pose='open',ph=0.,sx=1.,sy=1.,thumb=0.):
    """перчатка: пальцы вверх; run — стоит на двух пальцах. Возвращает кончик проводимой линии"""
    f=tr(x,y,r,rot,sx,sy); m=np.zeros((H,W),np.uint8); q=r*(sx+sy)/2; LWK[0]=min(1.45,max(.62,r/130)); c=Tx(); g=lambda a,b,w0,w1:cap(m,f([a])[0],f([b])[0],w0*q,w1*q)
    lines=[]
    if pose=='run':
        g((0,-.30),(0,-.02),.58,.62); cuff=[(-.16,-.72),(.36,-.80),(.62,-1.12),(-.34,-1.05)]
        for s_,x0 in ((0.,-.22),(math.pi,.24)):
            a=ph+s_; k_=(x0+.34*math.sin(a),.62-.10*max(0,math.cos(a))); e=(x0+.62*math.sin(a),1.16-.42*max(0,math.cos(a))); g((x0,.30),k_,.23,.21); g(k_,e,.21,.19)
        g((.48,-.10),(.86,.18+.06*math.sin(ph*2)),.20,.17); g((-.42,.05),(-.46,.34),.20,.18); lines=[[(-.20,.18),(-.26,.42)],[(.30,.10),(.44,.26)]]
    else:
        g((-.10,.02),(.10,.02),.56,.56); g((-.06,.40),(.06,.40),.42,.42); [g(*F_) for F_ in FING[pose]]; g((.42,.18),(.98-.1*thumb,-.26-.5*thumb),.22,.17); cuff=[(-.52,.66),(.52,.66),(.60,1.02),(-.60,1.02)]; lines=[[(-.30,.10),(.02,.22),(.34,.02)],[(.30,.34),(.14,.18),(.12,-.02)]]
    Z=cont(m); st=max(5,int(r/22)); n=len(Z); i0=int(n*.62); Z=np.roll(Z,-i0,0); Z=np.vstack([Z,Z[:4]]); tip=Z[min(n-1,int(n*min(1,frac/.8)))]
    if frac>=1:
        wash(I,m,(252,249,242),1,.14,.02); M=np.float32([[1,0,-.10*r],[0,1,-.12*r]]); wash(I,cv2.subtract(m,cv2.warpAffine(m,M,(W,H))),(150,152,196),.55,.1,.05,True)
        Q=smooth(f(cuff+cuff[:1]),5); wash(I,mask(Q),(74,118,196),1,.2,.06); ink(c,Q[::st],11,sd+7,.05,.05,1.8,col=LK)
        for i,L in enumerate(lines): ink(c,f(L),8,sd+11+i,.15,.5,1,col=LK)
        ink(c,Z[::st],14,sd,.03,.05,2.4,col=LK)
    else:
        ink(c,Z[::st],14,sd,.03,.04,2.4,frac=min(1,frac/.8),col=LK)
        if frac>.8: Q=smooth(f(cuff+cuff[:1]),5); k_=(frac-.8)/.2; ink(c,Q[::st],11,sd+7,.05,.05,1.8,frac=k_,col=LK); tip=Q[min(len(Q)-1,int(len(Q)*k_))]
    c.flush(I); LWK[0]=1.; return tip
CATS=[((238,150,62),(196,98,34),1),((120,118,136),(74,72,92),1),((252,246,234),(238,160,80),2),((58,52,66),(250,248,240),3)]
DOGS=[((206,150,92),(132,82,50),2),((250,244,232),(112,74,56),2),((168,110,70),(244,226,196),3),((246,206,120),(170,110,50),0)]
def beast(I,x,y,r,rot=0.,sd=0,kind='cat',col=0,pose='fall',ph=0.,scared=1):
    """fall — летит плашмя, лапы звездой; run — бежит вправо; sit — вцепился сверху"""
    A,B,pt=(CATS if kind=='cat' else DOGS)[col%4]; f=tr(x,y,r,rot); m=np.zeros((H,W),np.uint8); c=Tx(); LWK[0]=max(.55,min(1.1,r/100)); g=lambda a,b,w0,w1,M=m:cap(M,f([a])[0],f([b])[0],w0*r,w1*r); w=math.sin(ph)
    if pose=='fall':
        g((0,.25),(0,.62),.44,.46); hd=(0,-.38); [g(a,b,.17,.15) for a,b in (((-.3,.10),(-.92,-.22+.14*w)),((.3,.10),(.92,-.22-.14*w)),((-.28,.78),(-.80,1.16-.12*w)),((.28,.78),(.80,1.16+.12*w)))]; tl=[(.05,1.0),(.25*w,1.35),(.5*w+.1,1.62)]
    elif pose=='sit':
        g((-.15,.30),(.35,.34),.40,.42); hd=(-.40,-.30); [g(a,b,.15,.15) for a,b in (((-.45,.45),(-.72,.72)),((-.05,.55),(-.12,.80)),((.45,.50),(.62,.78)))]; tl=[(.72,.30),(1.05,.0+.1*w),(1.0,-.45+.2*w)]
    else:
        g((-.55,.10),(.40,.02),.38,.40); hd=(.80,-.42); s_=.55*w; [g(a,b,.15,.13) for a,b in (((.45,.25),(.62+s_,.88-.1*abs(w))),((.28,.28),(.36-s_*.8,.88)),((-.55,.28),(-.52-s_,.88-.1*abs(w))),((-.72,.25),(-.78+s_*.8,.88)))]; tl=[(-.85,-.02),(-1.25,-.22+.12*w),(-1.45,-.62+.2*w)]
    for a,b in zip(tl,tl[1:]): g(a,b,.13,.11) if kind=='cat' else g(a,b,.12,.07)
    H_=np.zeros((H,W),np.uint8); hx,hy=hd; G_=lambda *a:g(*a,M=H_)
    G_((hx-.12,hy),(hx+.12,hy),.46,.46)
    ears=[]
    if kind=='cat':
        for s_ in (-1,1): E=[(hx+s_*.50,hy-.12),(hx+s_*.52,hy-.72),(hx+s_*.14,hy-.42)]; H_[:]=cv2.max(H_,mask(f(E))); ears.append([(hx+s_*.44,hy-.28),(hx+s_*.46,hy-.58),(hx+s_*.24,hy-.40)])
    for Mx,hh in ((m,0),(H_,1)):
        wash(I,Mx,A,1,.18,.07); wash(I,cv2.subtract(Mx,cv2.warpAffine(Mx,np.float32([[1,0,-.10*r],[0,1,-.12*r]]),(W,H))),(140,120,170),.5,.1,.05,True)
        if hh==0 and pt==1:
            for u in (.18,.46,.74): P=[(-.42,u),(-.1,u+.1),(.34,u)] if pose=='fall' else [(-.6+u*1.1,-.28),(-.55+u*1.1,-.06),(-.62+u*1.1,.18)]; q=np.zeros((H,W),np.uint8); cv2.polylines(q,[smooth(f(P),4).astype(np.int32)],False,255,int(.13*r),cv2.LINE_AA); wash(I,band(q,m),B,.95,.1,.05)
        if pt in (2,3): u,v=((.18,.50) if pose=='fall' else (-.25,-.05)) if hh==0 else (hx+(.26 if pt==2 else 0),hy-.10 if pt==2 else hy+.30); wash(I,band(Mx,mask(smooth(f(el(u,v,.30,.34 if hh==0 else .30,16)),4))),B,1,.1,.05)
        if hh==1 and pt==1: [ink(c,f([(hx+u,hy-.44),(hx+u*.8,hy-.26)]),13,sd+int(u*9),.1,.5,.6,col=tuple(z/255 for z in B)) for u in (-.13,0,.13)]
        Z=cont(Mx); Z=np.vstack([Z,Z[:5]]); ink(c,Z[::max(4,int(r/13))],12,sd+hh*5,.05,.05,2,col=LK); c.flush(I)
    for E in ears: wash(I,mask(f(E)),(244,170,170),1,.1,.03)
    if kind=='dog':
        for s_ in (-1,1): E=smooth(f([(hx+s_*.34,hy-.40),(hx+s_*.62,hy-.36),(hx+s_*(.80+.05*w),hy+.08-(.45 if pose=='fall' else 0)),(hx+s_*.62,hy+.26-(.55 if pose=='fall' else 0)),(hx+s_*.46,hy-.04),(hx+s_*.34,hy-.40)]),4); wash(I,mask(E),B if pt!=3 else (120,74,46),1,.2,.07); ink(c,E[::4],9,sd+20+s_,.1,.1,1.4,col=LK)
        E=smooth(f(el(hx,hy+.20,.27,.20,14)),4); c.flush(I); wash(I,mask(E),(252,240,222),1,.12,.03)
    c.flush(I)
    for s_ in (-1,1):                               # глаза на выкате
        E=smooth(f(el(hx+s_*.20,hy-.10,.165,.20 if scared else .15,16)),4); wash(I,mask(E),(255,253,244),1,.08,.01); ink(c,E[::3],7,sd+30+s_,.1,.1,.8,col=LK); P=f([(hx+s_*.20+(.05 if pose=='run' else 0),hy-.08)])[0]; c.flush(I); cv2.circle(I,(int(P[0]*16),int(P[1]*16)),int(.088*r*16),(32,22,28),-1,cv2.LINE_AA,4)
    P=smooth(f([(hx-.07,hy+.08),(hx+.07,hy+.08),(hx,hy+.17),(hx-.07,hy+.08)]),3); wash(I,mask(P),(60,40,50) if kind=='dog' else (236,120,130),1,0,.01)
    o=.10+.10*abs(math.sin(ph*1.3)) if scared else .06; P=smooth(f([(hx-.15,hy+.22),(hx,hy+.20),(hx+.15,hy+.22),(hx+.09,hy+.24+o),(hx-.09,hy+.24+o),(hx-.15,hy+.22)]),3); wash(I,mask(P),(120,26,44),1,.1,.02); ink(c,P[::3],6,sd+40,.1,.1,.6,col=LK)
    if kind=='cat': [ink(c,f([(hx+s_*.30,hy+.14+k*.07),(hx+s_*.66,hy+.10+k*.13)]),4,sd+50+k,.1,.5,.8,col=LK) for s_ in (-1,1) for k in (0,1)]
    c.flush(I); LWK[0]=1.
CLD=[(-230,10,86),(-140,-50,100),(-20,-86,120),(110,-60,108),(220,0,90),(90,24,86),(-60,26,90)]
def cloud_(I,x,y,k,sd,frac=1.,rot=0):
    m=np.zeros((H,W),np.uint8); [cv2.circle(m,(int(x+a*k),int(y+b*k)),int(q*k),255,-1,cv2.LINE_AA) for a,b,q in CLD]; Z=cont(m); n=len(Z); c=Tx(); Z=np.vstack([Z,Z[:6]]); tip=Z[min(n-1,int(n*min(1,frac)))]
    if frac>=1:
        wash(I,m,(110,116,146),1,.16,.08); wash(I,cv2.subtract(m,cv2.warpAffine(m,np.float32([[1,0,-16*k],[0,1,-46*k]]),(W,H))),(66,62,100),.75,.1,.06); [ink(c,[(x+(a-40)*k,y+b*k),(x+a*k,y+(b-26)*k),(x+(a+44)*k,y+(b-4)*k)],8,sd+a,.2,.4,1.5,col=(.28,.27,.38)) for a,b in ((-120,-20),(20,-60),(130,-10))]
    ink(c,Z[::9],14,sd,.03,.05,3,frac=min(1,frac),col=LK); c.flush(I); return tip
def f_gb(I,m,p,sd,c):
    wash(I,m,(38,62,140),1,.14,.10); BR=lambda a,b,w:mask(G(p,[(a[0]+(b[1]-a[1])*w,a[1]-(b[0]-a[0])*w),(b[0]+(b[1]-a[1])*w,b[1]-(b[0]-a[0])*w),(b[0]-(b[1]-a[1])*w,b[1]+(b[0]-a[0])*w),(a[0]-(b[1]-a[1])*w,a[1]+(b[0]-a[0])*w)])); L=420
    for a,b in (((-L,-L*.8),(L,L*.8)),((-L,L*.8),(L,-L*.8))): wash(I,band(m,BR(a,b,.055)),(252,248,238),1,.05,.02)
    for a,b in (((-L,-L*.8),(L,L*.8)),((-L,L*.8),(L,-L*.8))): wash(I,band(m,BR(a,b,.018)),(206,40,52),1,.05,.05)
    for w,cc in ((.105,(252,248,238)),(.062,(206,40,52))):
        for a,b in (((-L,0),(L,0)),((0,-L),(0,L))): wash(I,band(m,BR(a,b,w)),cc,1,.06,.05)
def bowler(I,c,p,sd):
    c.flush(I); q=lambda P:SQ(p,np.asarray(P,float)-[0,24]); D=smooth(q([(-176,-236),(-178,-330),(-130,-408),(0,-440),(130,-408),(178,-330),(176,-236)]),7); wash(I,mask(D),(58,54,70),1,.2,.07); wash(I,mask(smooth(q([(-120,-300),(-104,-370),(-50,-402),(-70,-330),(-90,-290),(-120,-300)]),5)),(120,116,142),.8,.1,.05); wash(I,mask(q([(-177,-286),(177,-286),(178,-240),(-178,-240)])),(24,20,30),1,.1,.03)
    B=smooth(q([(-262,-262),(-200,-236),(0,-222),(200,-236),(262,-262),(232,-216),(120,-194),(0,-188),(-120,-194),(-232,-216),(-262,-262)]),6); wash(I,mask(B),(66,62,80),1,.2,.06); ink(c,D[::6],13,sd+3,.05,.05,2); ink(c,B[::6],12,sd+4,.05,.05,2); c.flush(I)
def monocle(I,p,sd):
    c=Tx(); LWK[0]=max(.5,p['k']); E=smooth(F(p,el(98,-58,92,104,26)),6); ink(c,np.vstack([E,E[:3]])[::4],17,sd,.02,.02,1.2,col=(.55,.40,.10)); ink(c,np.vstack([E,E[:3]])[::4],9,sd,.02,.02,1.2,col=(.96,.78,.30)); a=E[int(len(E)*.12)]; b=F(p,[(214,120)])[0]; ink(c,[a,(a+b)/2+[14*p['k'],30*p['k']],b,b+[-6,60*p['k']]],6,sd+2,.02,.1,1.5,col=(.60,.44,.12)); c.flush(I); LWK[0]=1.

def fillc(I,m,cc,edge=.18,tex=.07,shade=(140,120,170),r=60,a=.5): wash(I,m,cc,1,edge,tex); wash(I,cv2.subtract(m,cv2.warpAffine(m,np.float32([[1,0,-.10*r],[0,1,-.12*r]]),(W,H))),shade,a,.1,.05,True)
def outl(c,m,w,sd,step,col=LK):
    for q in cv2.findContours((m>127).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
        if len(q)<40: continue
        Z=q[:,0].astype(float); k=np.r_[Z[-6:],Z,Z[:6]]; f=np.ones(7)/7; Z=np.c_[np.convolve(k[:,0],f,'same'),np.convolve(k[:,1],f,'same')][6:-6]; Z=np.vstack([Z,Z[:5]]); ink(c,Z[::step],w,sd,.05,.05,2,col=col)
HC=[((176,112,70),(70,46,40)),((236,226,210),(150,140,150)),((92,74,80),(40,32,40)),((214,164,104),(250,240,214))]
def horse(I,x,y,r,rot=0.,sd=0,col=0,ph=0.,pose='run',scared=1):
    """лошадь вправо; x,y — середина корпуса; копыта на y+1.25r"""
    A,B=HC[col%4]; f=tr(x,y,r,rot); c=Tx(); LWK[0]=max(.6,min(1.2,r/100)); m=np.zeros((H,W),np.uint8); g=lambda a,b,w0,w1,M=m:cap(M,f([a])[0],f([b])[0],w0*r,w1*r); s=math.sin(ph); k=math.cos(ph)
    mt=np.zeros((H,W),np.uint8); tl=[(-1.0,-.22),(-1.42,-.30+.12*s),(-1.78,.08+.24*s)] if pose=='run' else [(-1.0,-.22),(-1.24,.05),(-1.22,.55)]; [g(a,b,.13,.15,mt) for a,b in zip(tl,tl[1:])]; fillc(I,mt,B,r=r); outl(c,mt,10,sd+1,max(4,int(r/16))); c.flush(I)
    L=[((.55,.2),.95*s,.55*max(0,k)),((.36,.25),.95*math.sin(ph+.7),.55*max(0,math.cos(ph+.7))),((-.62,.2),.9*math.sin(ph+2.6),.5*max(0,math.cos(ph+2.6))),((-.80,.22),.9*math.sin(ph+3.3),.5*max(0,math.cos(ph+3.3)))] if pose=='run' else [((.72,.2),.55,0),((.50,.25),.42,0),((-.52,.2),.55,0),((-.72,.22),.42,0)]
    ends=[]
    for (hx,hy),sw,li in L: kx,ky=hx+sw*.42,hy+.52-.10*abs(sw); ex,ey=hx+sw*.78+(.0 if sw>0 else -.12*li),1.18-li*.7; g((hx,hy),(kx,ky),.17,.12); g((kx,ky),(ex,ey),.115,.10); ends.append(((ex,ey),(kx,ky)))
    g((-.70,-.02),(.60,-.04),.42,.40); g((.62,-.12),(1.02,-.86),.30,.21)
    fillc(I,m,A,r=r); outl(c,m,12,sd,max(4,int(r/14)))
    for (ex,ey),_ in ends: Q=smooth(f([(ex-.13,ey-.02),(ex+.13,ey-.02),(ex+.17,ey+.12),(ex-.15,ey+.12),(ex-.13,ey-.02)]),3); c.flush(I); wash(I,mask(Q),(52,42,50),1,.1,.03)
    h=np.zeros((H,W),np.uint8); hd=.05*s; g((1.04,-.92+hd),(1.50,-.62+hd),.26,.19,h); E1=mask(f([(.90,-1.08+hd),(.92,-1.44+hd),(1.12,-1.16+hd)])); h=cv2.max(h,E1); fillc(I,h,A,r=r); outl(c,h,12,sd+5,max(4,int(r/16))); c.flush(I)
    mn=np.zeros((H,W),np.uint8); [g((.98-.12*i,-1.18+.22*i+hd*(1-i/4)),(.76-.13*i-.10*(pose=='run'),-1.10+.24*i+.06*math.sin(ph+i)),.10,.075,mn) for i in range(5)]; fillc(I,mn,B,r=r); outl(c,mn,8,sd+7,max(4,int(r/18))); c.flush(I)
    Q=smooth(f(el(1.52,-.58+hd,.19,.15,14)),4); wash(I,mask(Q),tuple(min(255,int(z*.6+100)) for z in A),1,.1,.04); q=f([(1.60,-.62+hd)])[0]; cv2.circle(I,(int(q[0]),int(q[1])),max(2,int(.035*r)),(40,30,36),-1,cv2.LINE_AA)
    for dx,k_ in ((1.02,1.),(1.24,.85)):
        E=smooth(f(el(dx,-.98+hd,.12*k_,.16*k_,14)),4); wash(I,mask(E),(255,253,246),1,.06,.01); ink(c,E[::3],6,sd+20,.1,.1,.6,col=LK); c.flush(I); q=f([(dx+.04,-.96+hd)])[0]; cv2.circle(I,(int(q[0]*16),int(q[1]*16)),int(.062*r*16),(32,22,28),-1,cv2.LINE_AA,4)
    if pose=='run': Q=smooth(f([(1.38,-.44+hd),(1.58,-.44+hd),(1.54,-.30+hd),(1.40,-.32+hd),(1.38,-.44+hd)]),3); wash(I,mask(Q),(120,30,46),1,.1,.02); ink(c,Q[::3],5,sd+22,.1,.1,.6,col=LK)
    for a,b in (((1.20,-.46+hd),(1.40,-.78+hd)),((.98,-.66+hd),(1.33,-.70+hd))): ink(c,f([a,b]),7,sd+24,.05,.05,.6,col=(.62,.16,.18))
    c.flush(I); LWK[0]=1.; return f([(1.2,-.56+hd)])[0]
def penguin(I,x,y,r,sd=0,ph=0.,look=0.):
    w=.10*math.sin(ph); f=tr(x,y,r,w); c=Tx(); LWK[0]=max(.6,min(1.1,r/90)); m=np.zeros((H,W),np.uint8); g=lambda a,b,w0,w1,M=m:cap(M,f([a])[0],f([b])[0],w0*r,w1*r)
    for s_ in (-1,1): Q=smooth(f([(s_*.12,.92),(s_*.55,.90-.10*max(0,s_*math.sin(ph))),(s_*.62,1.06-.12*max(0,s_*math.sin(ph))),(s_*.10,1.06),(s_*.12,.92)]),4); wash(I,mask(Q),(246,160,60),1,.2,.05); ink(c,Q[::3],8,sd+s_,.05,.05,1,col=LK)
    c.flush(I)
    for s_ in (-1,1): fl=np.zeros((H,W),np.uint8); g((s_*.52,-.05),(s_*(.86+.10*math.sin(ph*2)),.42-.2*abs(math.sin(ph))),.15,.09,fl); fillc(I,fl,(48,50,70),r=r); outl(c,fl,9,sd+3,4)
    c.flush(I); g((0,-.42),(0,.40),.50,.62); fillc(I,m,(48,50,70),r=r); q=np.zeros((H,W),np.uint8); g((0,.02),(0,.46),.36,.48,q); [g((s_*.17,-.46),(s_*.17,-.40),.22,.24,q) for s_ in (-1,1)]; wash(I,band(q,m),(255,253,246),1,.08,.03); outl(c,m,12,sd,5); c.flush(I)
    for s_ in (-1,1): p=f([(s_*.19+.05*look,-.46)])[0]; cv2.circle(I,(int(p[0]*16),int(p[1]*16)),int(.075*r*16),(32,22,28),-1,cv2.LINE_AA,4); cv2.circle(I,(int((p[0]-.02*r)*16),int((p[1]-.03*r)*16)),int(.026*r*16),(255,255,255),-1,cv2.LINE_AA,4)
    Q=smooth(f([(-.15+.06*look,-.30),(.15+.06*look,-.30),(.06*look,-.12),(-.15+.06*look,-.30)]),3); wash(I,mask(Q),(246,160,60),1,.15,.03); ink(c,Q[::3],7,sd+9,.05,.05,.7,col=LK); [wash(I,mask(f(el(s_*.36,-.24,.09,.06,12))),(246,150,150),.7,0,.05) for s_ in (-1,1)]; c.flush(I); LWK[0]=1.
def umbrella(I,x,y,r,rot=0.,sd=0,frac=1.,inv=0.):
    """x,y — рука на ручке; купол сверху, радиус r; inv 0…1 — вывернуло"""
    f=tr(x,y,r,rot); c=Tx(); top=-1.62; op=inv<.5; us=np.linspace(-1.45,1.45,8); arc=lambda u:(math.sin(u),top+.70*(1-math.cos(u)) if op else top+.22-.70*(1-math.cos(u))); by=arc(1.45)[1]
    ar=[arc(u) for u in np.linspace(-1.45,1.45,25)]; lo=[]
    for a,b in zip(us[::-1],us[::-1][1:]): p,q=math.sin(a),math.sin(b); lo+=[(p+(q-p)*v,by+(-.11 if op else .10)*math.sin(v*math.pi)) for v in (0,.25,.5,.75)]
    Z=f(ar+lo+[ar[0]]); hd=f([(0,top+.05),(0,.10),(.02,.24),(.12,.30),(.20,.20)])
    if frac<1: ink(c,Z,13,sd,.03,.04,2.2,frac=min(1,frac/.75),col=LK); (ink(c,hd,14,sd+3,.03,.04,1.5,frac=(frac-.75)/.25,col=LK) if frac>.75 else None); c.flush(I); return
    ink(c,hd,20,sd+3,.03,.05,1.5,col=LK); ink(c,hd,10,sd+3,.03,.05,1.5,col=(.72,.50,.30)); c.flush(I); m=mask(Z); fillc(I,m,(70,92,176),r=r*.8); ap=(0,top if op else top+.22)
    rib=lambda u:[ap,(math.sin(u)*.62,ap[1]+(by-ap[1])*.36),(math.sin(u),by)]
    for i in range(1,7,2): Q=[tuple(q) for q in smooth(np.array(rib(us[i]))*100,4)/100]+[tuple(q) for q in (smooth(np.array(rib(us[i+1]))*100,4)/100)[::-1]]; wash(I,band(m,mask(f(Q))),(214,60,66),1,.12,.06)
    [ink(c,f(rib(u)),6,sd+i,.05,.1,1,col=LK) for i,u in enumerate(us[1:-1])]; ink(c,Z,13,sd,.03,.03,2.2,col=LK); ink(c,f([(0,ap[1]),(0,top-.16 if op else top+.02)]),12,sd+5,.05,.2,1,col=LK); c.flush(I)
def f_fr(I,m,p,sd,c):
    for i,cc in enumerate(((40,70,160),(250,248,240),(222,50,60))): x0=-R+i*2*R/3; wash(I,band(m,mask(G(p,[(x0-(60 if i==0 else 0),-R-60),(x0+2*R/3+(60 if i==2 else 0),-R-60),(x0+2*R/3+(60 if i==2 else 0),R+60),(x0-(60 if i==0 else 0),R+60)]))),cc,1,.14,.07)
def beret(I,c,p,sd):
    c.flush(I); q=lambda P:SQ(p,P); B=smooth(q([(-196,-214),(-262,-290),(-190,-372),(0,-396),(200,-360),(272,-270),(190,-216),(0,-240),(-196,-214)]),6); wash(I,mask(B),(70,76,150),1,.22,.08); ink(c,B[::6],13,sd+3,.05,.05,2); ink(c,q([(10,-392),(18,-430),(40,-446)]),14,sd+4,.05,.2,1); c.flush(I)
def cheese(I,x,y,r,rot=0.,sd=0):
    f=tr(x,y,r,rot); c=Tx(); Z=f([(-1,.35),(.9,.55),(1.0,-.05),(-1,-.18)]); T_=f([(-1,-.18),(1.0,-.05),(.55,-.62)]); wash(I,mask(T_),(255,228,130),1,.15,.05); wash(I,mask(Z),(250,204,84),1,.2,.06); [wash(I,mask(f(el(u,v,w,w*.8,14))),(214,156,50),1,.15,.05) for u,v,w in ((-.6,.12,.14),(-.1,.24,.18),(.45,.18,.12),(.75,.36,.10),(.35,-.28,.10))]; ink(c,np.vstack([Z,Z[:1]]),11,sd,.04,.04,1.4,col=LK); ink(c,np.vstack([T_,T_[:1]]),10,sd+1,.04,.04,1.4,col=LK); c.flush(I)
def picnic(I,x,y,sd=0):                             # плед, корзинка, багет; y — земля
    c=Tx(); Z=[(x-250,y-4),(x+240,y-8),(x+286,y+36),(x-300,y+40)]; m=mask(Z); wash(I,m,(252,246,238),1,.1,.04); 
    for i in range(7): a=(x-250+i*70,y-4); b=(x-300+i*84,y+40); wash(I,band(m,mask([a,(a[0]+36,y-4),(b[0]+43,y+40),b])),(216,60,66),.8,.05,.06)
    wash(I,band(m,mask([(x-300,y+10),(x+300,y+8),(x+300,y+22),(x-300,y+24)])),(216,60,66),.6,.05,.06); ink(c,Z+Z[:1],11,sd,.03,.03,2,col=LK); c.flush(I)
    Q=[(x+96,y-4),(x+84,y-86),(x+212,y-86),(x+200,y-4)]; wash(I,mask(smooth(Q+Q[:1],5)),(196,140,82),1,.22,.1); ink(c,Q+Q[:1],11,sd+1,.03,.03,1.6,col=LK); [ink(c,[(x+90,y-v),(x+206,y-v)],6,sd+v,.05,.05,1.5,col=(.45,.28,.15)) for v in (28,54)]; ink(c,[(x+92,y-84),(x+110,y-150),(x+186,y-150),(x+204,y-84)],12,sd+3,.03,.03,2,col=(.45,.28,.15)); B=smooth([(x+150,y-86),(x+196,y-190),(x+224,y-186),(x+190,y-84)],5); c.flush(I); wash(I,mask(B),(236,184,104),1,.2,.06); ink(c,B[::4],9,sd+5,.05,.05,1.2,col=LK); c.flush(I)
def cup(I,x,y,sd=0):
    c=Tx(); Q=[(x-36,y),(x-32,y-50),(x+32,y-50),(x+36,y)]; wash(I,mask(smooth(Q+Q[:1],4)),(170,120,80),1,.2,.08); ink(c,Q+Q[:1],9,sd,.04,.04,1.4,col=LK); C_=[(x-20,y-82),(x+20,y-82),(x+14,y-54),(x-14,y-54)]; c.flush(I); ink(c,[(x+18,y-77),(x+32,y-72),(x+17,y-62)],6,sd+1,.05,.05,.8,col=LK); wash(I,mask(smooth(C_+C_[:1],3)),(255,253,246),1,.1,.02); ink(c,C_+C_[:1],7,sd+2,.05,.05,.9,col=LK); [ink(c,[(x+u,y-90),(x+u+6,y-100),(x+u,y-110)],4,sd+u,.2,.4,1,col=LK) for u in (-8,8)]; c.flush(I)
def txt(I,s_,x,y,sz,sd,col=INK,wh=0):
    s,c=surf(); c.select_font_face('Comic Relief',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(sz); e=c.text_extents(s_); r=np.random.RandomState(sd); X=x-e[2]/2-e[0]
    for ch in s_:
        c.save(); c.translate(X+r.randn()*.8,y+r.randn()*1.2); c.rotate(r.randn()*.015); c.move_to(0,0); c.text_path(ch); 
        if wh: c.set_source_rgba(1,1,1,1); c.set_line_width(wh); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        c.set_source_rgba(*col,1); c.fill(); c.restore(); X+=c.text_extents(ch)[4]
    put(I,s)
def hud_clock(I,x,y,mins,sd=0):                     # mins — минут после 4:00 (дробные)
    c=Tx(); e=smooth(el(x,y,66,66,24),5); wash(I,mask(smooth(el(x+4,y+6,72,72,24),5)),(70,60,80),.35,0,.02); wash(I,mask(smooth(el(x,y,72,72,24),5)),(212,60,60),1,.2,.06); wash(I,mask(smooth(el(x,y,56,56,24),5)),(255,253,244),1,.08,.02); ink(c,smooth(el(x,y,72,72,24),5)[::5],11,sd,.02,.02,1.4,col=LK); ink(c,smooth(el(x,y,56,56,24),5)[::5],6,sd+1,.02,.02,1.2,col=LK)
    for i in range(12): a=i*math.pi/6; ink(c,[(x+math.sin(a)*46,y-math.cos(a)*46),(x+math.sin(a)*(38 if i%3 else 34),y-math.cos(a)*(38 if i%3 else 34))],6,sd+i,.05,.05,.5,col=LK)
    a=(4+mins/60)*math.pi/6; ink(c,[(x,y),(x+math.sin(a)*24,y-math.cos(a)*24)],10,sd+20,.02,.1,.6,col=LK); a=mins/60*2*math.pi; ink(c,[(x,y),(x+math.sin(a)*42,y-math.cos(a)*42)],7,sd+21,.02,.1,.6,col=(.80,.16,.18)); c.flush(I); cv2.circle(I,(int(x),int(y)),6,(40,30,36),-1,cv2.LINE_AA); q=int(mins+1e-6); txt(I,f'{4+q//60}:{q%60:02d}',x+138,y+20,58,sd,wh=12)
def hud_ink(I,x,y,lev,sd=0):                        # пузырёк, lev 0…1
    c=Tx(); B=[(x-22,y-74),(x+22,y-74),(x+22,y-48),(x+52,y-26),(x+56,y+58),(x-56,y+58),(x-52,y-26),(x-22,y-48)]; S=smooth(B+B[:1],5); m=mask(S); wash(I,mask(S+[5,7]),(70,60,80),.3,0,.02); wash(I,m,(236,244,250),.95,.12,.02); yy=y+58-lev*92; s_=4*math.sin(sd*1.9); wash(I,band(m,mask([(x-60,yy+s_),(x,yy-s_),(x+60,yy+s_),(x+60,y+70),(x-60,y+70)])),(42,38,84) if lev>.2 else (170,40,60),1,.15,.06); wash(I,mask(smooth([(x-42,y-14),(x-34,y-20),(x-34,y+36),(x-42,y+38),(x-42,y-14)],4)),(255,255,255),.75,0,.02); ink(c,S[::5],10,sd,.02,.02,1.4,col=LK); K=[(x-28,y-76),(x-26,y-98),(x+26,y-98),(x+28,y-76)]; c.flush(I); wash(I,mask(K),(214,164,90),1,.2,.06); ink(c,K+K[:1],9,sd+2,.03,.03,1.1,col=LK); c.flush(I)

_s=open('s14.py').read(); RE,BU,WH=(206,42,54),(36,66,150),(250,246,236); exec(_s[_s.index('def f_us'):_s.index('def four')])
def f_de(I,m,p,sd,c):
    for i,cc in enumerate(((44,40,48),(214,44,50),(250,204,70))): y0=-R+i*2*R/3; wash(I,band(m,mask(G(p,[(-R-60,y0-(60 if i==0 else 0)),(R+60,y0-(60 if i==0 else 0)),(R+60,y0+2*R/3+(60 if i==2 else 0)),(-R-60,y0+2*R/3+(60 if i==2 else 0))]))),cc,1,.12,.06)
def tyrol(I,c,p,sd):
    c.flush(I); q=lambda P:SQ(p,np.asarray(P,float)-[0,22]); D=smooth(q([(-150,-232),(-150,-330),(-96,-410),(-30,-384),(60,-418),(140,-330),(156,-232)]),6); wash(I,mask(D),(74,128,74),1,.2,.08); wash(I,mask(q([(-152,-284),(156,-284),(158,-236),(-152,-236)])),(190,44,50),1,.12,.05); B=smooth(q([(-250,-240),(-150,-222),(0,-212),(150,-222),(256,-250),(210,-196),(0,-180),(-206,-190),(-250,-240)]),6); wash(I,mask(B),(84,140,82),1,.2,.07); ink(c,D[::6],12,sd+3,.05,.05,2); ink(c,B[::6],12,sd+4,.05,.05,2); c.flush(I); F_=smooth(q([(120,-262),(160,-360),(230,-440),(226,-350),(170,-270),(120,-262)]),5); wash(I,mask(F_),(252,250,242),1,.15,.04); ink(c,F_[::5],9,sd+6,.05,.05,1.4); ink(c,q([(126,-262),(180,-350),(224,-430)]),5,sd+7,.05,.2,1); c.flush(I)
def cream(I,x,y,k,sd=0):                            # холмик крема спереди
    c=Tx(); m=np.zeros((H,W),np.uint8); [cv2.circle(m,(int(x+a*k),int(y-b*k)),int(q*k),255,-1,cv2.LINE_AA) for a,b,q in ((-190,0,56),(-110,26,66),(-20,34,72),(76,30,68),(170,4,60))]; cv2.rectangle(m,(int(x-250*k),int(y)),(int(x+240*k),int(y+90*k)),255,-1); m[int(y+34*k):]=0; fillc(I,m,(255,251,244),r=60,shade=(190,170,200),a=.0); Z=smooth([(x-246*k,y+20*k)]+[(x+a*k,y-b*k) for a,b in ((-240,20),(-190,58),(-140,50),(-110,94),(-60,72),(-20,108),(30,74),(76,100),(116,60),(170,66),(226,20))]+[(x+232*k,y+24*k)],6); ink(c,Z[::5],12,sd,.1,.1,2,col=LK); [cv2.ellipse(I,(int(x+a*k),int(y-b*k)),(9,4),q,0,360,cc,-1,cv2.LINE_AA) for a,b,q,cc in ((-150,30,20,(90,90,236)),(-60,40,-30,(240,170,80)),(20,64,50,(90,200,250)),(110,50,10,(140,200,110)),(180,24,-40,(200,110,240)))]; c.flush(I)
def cakewall(I,x,y,w,h,holes,sd=0):                 # огромный кусок торта; holes — выеденные круги (x,y,r)
    c=Tx(); m=np.zeros((H,W),np.uint8); cv2.rectangle(m,(int(x),int(y-h)),(int(x+w),int(y+10)),255,-1); ft=np.zeros((H,W),np.uint8); cv2.rectangle(ft,(int(x-14),int(y-h-26)),(int(x+w+14),int(y-h+34)),255,-1); r=np.random.RandomState(5); xx=x
    while xx<x+w: rr=r.randint(26,48); cv2.ellipse(ft,(int(xx+rr),int(y-h+30)),(rr,r.randint(34,84)),0,0,180,255,-1,cv2.LINE_AA); xx+=rr*2
    m=cv2.max(m,ft); hm=np.zeros((H,W),np.uint8); [cv2.circle(hm,(int(a),int(b)),int(q),255,-1,cv2.LINE_AA) for a,b,q in holes]; vis=cv2.subtract(m,hm); fillc(I,vis,(246,206,140),r=40)
    for k,(a,b,cc) in enumerate(((.20,.30,(232,90,110)),(.46,.56,(255,250,240)),(.72,.82,(146,96,66)))): q=np.zeros((H,W),np.uint8); cv2.rectangle(q,(int(x-6),int(y-h+h*a)),(int(x+w+6),int(y-h+h*b)),255,-1); wash(I,band(q,vis),cc,1,.05,.06)
    f_=cv2.subtract(ft,hm); wash(I,f_,(255,190,212),1,.12,.05); outl(c,f_,10,sd+3,9); outl(c,vis,14,sd,10); [cv2.circle(I,(int(x+w*(.15+.23*i)),int(y-h-50)),30,(66,50,222),-1,cv2.LINE_AA) for i in range(4) if not hm[max(0,int(y-h-50)),min(W-1,int(x+w*(.15+.23*i)))]]; [ink(c,el(x+w*(.15+.23*i),y-h-50,30,30,14),9,sd+i,.03,.03,1.2,col=LK) for i in range(4) if not hm[max(0,int(y-h-50)),min(W-1,int(x+w*(.15+.23*i)))]]; c.flush(I)
def fork(I,x,y,k,sd=0):                             # зубцами вниз; x,y — кончик
    c=Tx(); m=np.zeros((H,W),np.uint8); g=lambda a,b,w0,w1:cap(m,(x+a[0]*k,y+a[1]*k),(x+b[0]*k,y+b[1]*k),w0*k,w1*k); [g((u,0),(u,-190),9,13) for u in (-60,-20,20,60)]; g((-60,-200),(60,-200),16,16); g((0,-210),(0,-300),34,18); g((0,-300),(0,-760),16,26); fillc(I,m,(206,212,226),r=40); outl(c,m,13,sd,8); ink(c,[(x+8*k,y-330*k),(x+12*k,y-700*k)],6,sd+3,.1,.1,1,col=(1,1,1)); c.flush(I)
def pickle_(I,x,y,k,rot,sd=0,frac=1.,back=0):       # огурец длиной ~3.4 шара; окно для лица посередине
    f=tr(x,y,k,rot); c=Tx(); P=smooth(f([(-250,20),(-236,-80),(-150,-138),(0,-150),(150,-140),(238,-84),(256,14),(232,96),(130,146),(-10,152),(-150,140),(-236,100),(-250,20)]),6)
    if frac<1: ink(c,P[::4],14,sd,.03,.05,2.6,frac=frac,col=LK); c.flush(I); return
    m=mask(P); fillc(I,m,(116,164,62),r=70*k,edge=.26); r=np.random.RandomState(4)
    for i in range(5): v=-96+i*48; ink(c,f([(-220+abs(v)*.5,v),(0,v*1.12+4),(224-abs(v)*.5,v)]),7,sd+i,.2,.2,2,col=(.30,.46,.16))
    c.flush(I)
    for a,b,q in ((-196,-30,15),(-166,60,17),(-190,20,10),(-120,-104,14),(-110,112,15),(120,-108,15),(176,-52,16),(196,36,14),(150,86,17),(110,118,11),(-40,-134,11),(40,134,12)): Q=smooth(f(el(a,b,q,q*.86,12)),4); wash(I,mask(Q),(160,200,90),1,.3,.05); ink(c,Q[::4],7,sd+q,.05,.05,1,col=(.20,.32,.12))
    ink(c,P[::5],15,sd,.03,.03,2.6,col=LK); Q=smooth(f([(-246,30),(-286,26),(-300,2)]),4); ink(c,Q,20,sd+9,.05,.2,1,col=(.30,.40,.16)); c.flush(I); w=smooth(f(el(0,0,136,124,24)),5); wash(I,mask(w),(214,232,150),1,.25,.05); ink(c,np.vstack([w,w[:3]])[::4],12,sd+11,.03,.03,2,col=LK); c.flush(I)
def slice_(I,x,y,r,rot,sd=0): f=tr(x,y,r,rot); c=Tx(); Q=smooth(f(el(0,0,1,.9,18)),4); wash(I,mask(Q),(110,160,60),1,.1,.05); q=smooth(f(el(0,0,.78,.70,18)),4); wash(I,mask(q),(206,226,140),1,.15,.05); [wash(I,mask(f(el(.42*math.cos(a),.38*math.sin(a),.09,.14,10))),(246,246,206),1,0,.02) for a in np.arange(0,6.2,1.047)]; ink(c,np.vstack([Q,Q[:3]])[::4],10,sd,.04,.04,1.4,col=LK); c.flush(I)
def bricks(I,x,y,w,h,broken=0,sd=0):
    c=Tx(); m=mask([(x,y+8),(x+3,y-h),(x+w-3,y-h+4),(x+w,y+8)]); 
    if broken: hm=mask(star(x+w*.45,y-190,150,104,9,.3)); m=cv2.subtract(m,hm)
    fillc(I,m,(196,98,78),r=50); s2,c2=surf(); n=int(h//52)
    for j in range(n+1):
        yy=y-j*52; ink(c2,[(x,yy),(x+w,yy+2)],6,sd+j,.02,.02,1.2,col=(.95,.86,.76)); [ink(c2,[(x+q,yy),(x+q+2,yy-52)],6,sd+j*7+q,.05,.05,.8,col=(.95,.86,.76)) for q in range(45 if j%2 else 90,int(w),90)]
    A=arr(s2).copy(); A[...,:4]=(A.astype(np.uint16)*m[...,None]//255).astype(np.uint8); a=A[...,3:].astype(np.float32)/255; I[:]=I*(1-a)+A[...,:3]; outl(c,m,14,sd,9); c.flush(I)
def legs(I,x,y,k,ph,sd=0,pose='run',grow=1.):       # x,y — низ шарика; ноги в инее
    c=Tx(); L_=176*k*grow; bl=(150,204,240)
    for j,s_ in enumerate((-1,1)):
        a=ph+(math.pi if j else 0); m=np.zeros((H,W),np.uint8); hx,hy=x+s_*44*k,y-26*k
        if pose=='run': kx,ky=hx+math.sin(a)*74*k*grow,hy+(.52-.10*max(0,math.cos(a)))*L_; fx,fy=hx+math.sin(a)*118*k*grow-34*k*max(0,math.cos(a)),hy+(1.0-.42*max(0,math.cos(a)))*L_
        else: kx,ky=hx+s_*(10+8*math.sin(ph))*k,hy+.5*L_; fx,fy=hx+s_*8*k,hy+L_
        cap(m,(hx,hy),(kx,ky),24*k,20*k); cap(m,(kx,ky),(fx,fy),20*k,17*k); cap(m,(fx-8*k,fy+4*k),(fx+58*k,fy+10*k),21*k,25*k); [cap(m,(fx+(66+q*4)*k,fy+(18-q*13)*k),(fx+(76+q*3)*k,fy+(18-q*13)*k),9*k,9*k) for q in range(3)]; fillc(I,m,bl if not j else (176,220,248),r=40,shade=(110,140,210)); outl(c,m,12,sd+j,6)
        [ink(c,[(kx+u*k,ky+(v-8)*k),(kx+(u+10)*k,ky+(v+6)*k)],5,sd+u,.1,.3,.8,col=(1,1,1)) for u,v in ((-8,0),(2,18))]; [ink(c,[(fx+(10+q*18)*k,fy+26*k),(fx+(12+q*18)*k,fy+(44+8*(q%2))*k)],7,sd+q,.05,.6,.6,col=(.75,.90,1.)) for q in range(3)]; c.flush(I)
def sled(I,x,y,k,sd=0): c=Tx(); f=tr(x,y,k,0); ink(c,f([(-170,0),(120,0),(178,-30),(186,-70),(160,-86)]),20,sd,.03,.05,2,col=LK); ink(c,f([(-170,0),(120,0),(178,-30),(186,-70),(160,-86)]),10,sd,.03,.05,2,col=(.80,.20,.22)); [ink(c,f([(u,-2),(u+4,-48)]),13,sd+u,.03,.03,1,col=LK) for u in (-120,-20,84)]; c.flush(I); Z=f([(-180,-46),(150,-50),(150,-74),(-180,-70)]); wash(I,mask(Z),(206,150,90),1,.2,.08); ink(c,np.vstack([Z,Z[:1]]),11,sd+3,.03,.03,1.6,col=LK); c.flush(I)
def plank(I,x,y,w,rot,sd=0,ice=0): f=tr(x,y,1,rot); c=Tx(); Z=f([(-w/2,-11),(w/2,-13),(w/2,12),(-w/2,11)]); wash(I,mask(smooth(np.vstack([Z,Z[:1]]),4)),(190,130,80) if not ice else (190,226,248),1,.22,.09); ink(c,np.vstack([Z,Z[:1]]),9,sd,.04,.04,1.6,col=LK); (ink(c,f([(-w/2+8,14),(-w/2+12,40)]),8,sd,.05,.7,.6,col=(.75,.9,1.)),ink(c,f([(w/2-14,14),(w/2-10,32)]),8,sd+1,.05,.7,.6,col=(.75,.9,1.))) if ice else None; c.flush(I)
def puddle(I,x,y,k,sd=0): c=Tx(); Q=smooth([(x-120*k,y),(x-60*k,y-14*k),(x+50*k,y-12*k),(x+130*k,y+2*k),(x+60*k,y+16*k),(x-70*k,y+16*k),(x-120*k,y)],5); wash(I,mask(Q),(150,204,240),1,.2,.05); ink(c,Q[::5],8,sd,.05,.05,1.4,col=LK); c.flush(I)

def wing(I,x,y,r,rot,flap,sd=0,flip=1,cc=(255,253,248)):   # крыло из перьев; корень в x,y, растёт назад-вверх
    c=Tx(); a0=rot; m=np.zeros((H,W),np.uint8); L=[]
    for q in range(5): a=a0+flip*(-.30+q*.24)*(.55+.45*abs(flap)); l=r*(1.-.13*q); p0=(x+math.cos(a)*r*.12,y+math.sin(a)*r*.12); p1=(x+math.cos(a)*l,y+math.sin(a)*l); cap(m,p0,p1,.13*r,.10*r); L.append((p0,p1))
    cap(m,(x,y),(x+math.cos(a0)*r*.35,y+math.sin(a0)*r*.35),.20*r,.18*r); fillc(I,m,cc,r=r*.6,shade=(170,170,214)); outl(c,m,11,sd,max(4,int(r/16))); [ink(c,[p0,((p0[0]+p1[0])/2,(p0[1]+p1[1])/2),(p1[0]*.8+p0[0]*.2,p1[1]*.8+p0[1]*.2)],5,sd+q,.2,.4,1,col=(.5,.5,.66)) for q,(p0,p1) in enumerate(L[1:])]; c.flush(I)
def pig(I,x,y,r,ph,sd=0,look=0.,wh=0):              # летит вправо; r — полувысота туловища; спина на y−.8r
    pk=((250,176,186),(244,196,200),(246,168,160))[wh%3]; f=tr(x,y,r,0.); LWK[0]=max(.6,min(1.2,r/100)); fl=math.sin(ph); c=Tx()
    wing(I,*f([(-.25,-.55)])[0],r*1.55,-2.0+.75*fl,fl,sd+3,1); m=np.zeros((H,W),np.uint8); g=lambda a,b,w0,w1,M=m:cap(M,f([a])[0],f([b])[0],w0*r,w1*r)
    for q,(lx,sw) in enumerate(((-.85,.25),(-.45,-.1),(.45,.2),(.85,-.15))): a=.35*math.sin(ph+q)+sw; g((lx,.55),(lx+math.sin(a)*.40,1.02),.17,.15)
    g((-.62,.06),(.62,.04),.82,.80); fillc(I,m,pk,r=r); outl(c,m,13,sd,max(4,int(r/13))); c.flush(I)
    ink(c,[(f([(-1.38-.12*q+.12*math.cos(q*2.2+ph),-.05-.10*math.sin(q*2.2+ph))])[0]) for q in np.arange(0,3,.4)],14,sd+5,.05,.1,1,col=LK); ink(c,[(f([(-1.38-.12*q+.12*math.cos(q*2.2+ph),-.05-.10*math.sin(q*2.2+ph))])[0]) for q in np.arange(0,3,.4)],6,sd+5,.05,.1,1,col=tuple(z/255 for z in pk)); c.flush(I)
    for s_ in (-1,1): E=smooth(f([(1.02+s_*.34,-.62),(.98+s_*.60,-1.02),(1.10+s_*.66,-.60),(1.05+s_*.50,-.40),(1.02+s_*.34,-.62)]),4); wash(I,mask(E),tuple(int(z*.88) for z in pk),1,.2,.06); ink(c,E[::4],10,sd+7+s_,.05,.05,1.4,col=LK)
    c.flush(I); h=np.zeros((H,W),np.uint8); cap(h,f([(.95,-.14)])[0],f([(1.20,-.12)])[0],.58*r,.54*r); fillc(I,h,pk,r=r); outl(c,h,12,sd+9,max(4,int(r/14))); c.flush(I)
    Q=smooth(f(el(1.34+look*.1,.02,.30,.22,18)),4); wash(I,mask(Q),tuple(int(z*.86) for z in pk),1,.15,.05); ink(c,np.vstack([Q,Q[:3]])[::4],10,sd+11,.04,.04,1.2,col=LK); c.flush(I); [wash(I,mask(f(el(1.34+look*.1+s_*.10,.02,.045,.08,10))),(110,50,64),1,0,.02) for s_ in (-1,1)]
    for s_ in (-1,1): E=smooth(f(el(1.16+look*.1+s_*.24,-.36,.15,.18,14)),4); wash(I,mask(E),(255,253,246),1,.06,.01); ink(c,E[::3],7,sd+13+s_,.1,.1,.6,col=LK); c.flush(I); q=f([(1.20+look*.1+s_*.24-.05*look*0,-.34)])[0]; cv2.circle(I,(int(q[0]*16),int(q[1]*16)),int(.07*r*16),(32,22,28),-1,cv2.LINE_AA,4)
    ink(c,f([(1.10,.34),(1.30,.42),(1.52,.32)]),8,sd+15,.1,.2,.8,col=LK); wash(I,mask(f(el(.92,.10,.13,.08,12))),(240,120,130),.5,0,.03); c.flush(I); wing(I,*f([(-.05,-.40)])[0],r*1.7,-2.15+.85*fl,fl,sd+4,1); LWK[0]=1.
def mhand(I,x,y,k,rot,sd=0): f=tr(x,y,k,rot); c=Tx(); Z=f([(-14,60),(-14,-60),(-34,-60),(0,-128),(34,-60),(14,-60),(14,60)]); wash(I,mask(smooth(np.vstack([Z,Z[:1]]),4)),(214,60,60),1,.15,.05); ink(c,np.vstack([Z,Z[:1]]),12,sd,.03,.03,1.4,col=LK); c.flush(I)
def clockw(I,x,y,r,ph,m1,sd=0,hand_=1,brk=0):       # часы с крыльями
    fl=math.sin(ph); wing(I,x-r*.7,y-r*.2,r*1.9,math.pi+.35-.7*fl,fl,sd,-1); wing(I,x+r*.7,y-r*.2,r*1.9,-.35+.7*fl,fl,sd+1,1); c=Tx(); a=smooth(el(x,y,r,r,26),5); wash(I,mask(a),(212,60,60),1,.2,.06); b=smooth(el(x,y,r*.78,r*.78,26),5); wash(I,mask(b),(255,253,244),1,.08,.02); ink(c,a[::5],12,sd,.02,.02,1.4,col=LK); ink(c,b[::5],7,sd+1,.02,.02,1.2,col=LK)
    for i in range(12): q=i*math.pi/6; ink(c,[(x+math.sin(q)*r*.66,y-math.cos(q)*r*.66),(x+math.sin(q)*r*.54,y-math.cos(q)*r*.54)],7,sd+i,.05,.05,.5,col=LK)
    ink(c,[(x,y),(x+math.sin(m1*.4+4.2)*r*.36,y-math.cos(m1*.4+4.2)*r*.36)],12,sd+20,.02,.1,.6,col=LK)
    if hand_: ink(c,[(x,y),(x+math.sin(m1)*r*.60,y-math.cos(m1)*r*.60)],9,sd+21,.02,.1,.6,col=(.8,.16,.18))
    c.flush(I)
    for s_ in (-1,1): cv2.circle(I,(int(x+s_*r*.24),int(y-r*.16)),int(r*.12),(40,30,36),-1,cv2.LINE_AA); cv2.circle(I,(int(x+s_*r*.24-r*.03),int(y-r*.20)),int(r*.04),(255,255,255),-1,cv2.LINE_AA)
    ink(c,[(x-r*.16,y+r*.26),(x,y+r*.36),(x+r*.18,y+r*.24)],8,sd+25,.1,.2,.8,col=LK); c.flush(I)
def floe(I,x,y,w,sd=0):                             # льдина: верх на y
    c=Tx(); r=np.random.RandomState(sd); up=[(x-w/2+w*q/6,y+(0 if 0<q<6 else 10)+r.randint(-3,4)) for q in range(7)]; dn=[(x+w/2-w*q/5+r.randint(-14,14),y+r.randint(46,86)) for q in range(6)]; Z=smooth(np.array(up+[(x+w/2-6,y+34)]+dn+[(x-w/2+4,y+34),up[0]]),5); m=mask(Z); wash(I,m,(122,170,220),1,.2,.07); q=np.zeros((H,W),np.uint8); q[:int(y+24)]=255; wash(I,band(q,m),(226,242,252),1,.06,.04); ink(c,Z[::5],13,sd,.03,.03,2.2,col=LK); ink(c,[(x-w*.46,y+26),(x-w*.1,y+30),(x+w*.45,y+25)],6,sd+3,.1,.1,2,col=(.45,.60,.80)); c.flush(I)
def home_(I,x,y,lit=1,sd=0,wall=1):                  # дом Британии без двери: x — левый край, y — земля; 760×560
    dn=lambda Q:np.vstack([Q[q]*(1-u)+Q[(q+1)%len(Q)]*u for q in range(len(Q)) for u in (.04,.5,.96)]); c=Tx(); P=lambda Q,cc,s,w=11,sm=1:P0(dn(np.asarray(Q,float)),cc,s,w,sm); P0=lambda Q,cc,s,w,sm:(wash(I,mask(smooth(np.vstack([Q,Q[:1]]),5) if sm else np.array(Q)),cc,1,.18,.07),ink(c,np.vstack([Q,Q[:1]]),w,s,.03,.03,2,col=LK),c.flush(I))
    P(np.array([(x+560,y-470),(x+560,y-640),(x+630,y-640),(x+630,y-470)]),(170,84,72),sd+1); P(np.array([(x+40,y+6),(x+44,y-360),(x+716,y-360),(x+720,y+6)]),(238,220,186),sd+2,13)
    for i in range(18): a=x+70+(i*137)%600; b=y-30-(i*89)%300; ink(c,[(a,b),(a+36,b),(a+36,b+14),(a,b+14),(a,b)],5,sd+i,.05,.05,.8,col=(.72,.60,.46))
    P(np.array([(x-20,y-346),(x+110,y-540),(x+650,y-540),(x+780,y-346)]),(150,74,66),sd+3,14); [ink(c,[(x+10+q*30,y-372-q*46),(x+380,y-366-q*47),(x+750-q*30,y-372-q*46)],6,sd+q,.03,.03,2,col=(.40,.18,.16)) for q in range(4)]; c.flush(I)
    for a in (110,530): P(np.array([(x+a,y-290),(x+a+124,y-290),(x+a+124,y-150),(x+a,y-150)]),(255,226,130) if lit else (120,140,180),sd+a,10); ink(c,[(x+a+62,y-288),(x+a+62,y-152)],7,sd,.03,.03,1,col=LK); ink(c,[(x+a+2,y-220),(x+a+122,y-220)],7,sd,.03,.03,1,col=LK); P(np.array([(x+a-12,y-150),(x+a+136,y-150),(x+a+128,y-122),(x+a-4,y-122)]),(120,80,60),sd+a+1,8); [cv2.circle(I,(int(x+a+8+q*22),int(y-158-(q%2)*6)),12,((60,70,220),(120,190,250),(200,120,240))[q%3],-1,cv2.LINE_AA) for q in range(6)]
    # крыльцо, коврик, фонарь, номер — а двери нет
    P(np.array([(x+290,y+6),(x+290,y-20),(x+470,y-20),(x+470,y+6)]),(190,186,196),sd+20,10); P(np.array([(x+318,y-20),(x+324,y-32),(x+438,y-32),(x+444,y-20)]),(190,70,66),sd+21,7); P(np.array([(x+362,y-300),(x+398,y-300),(x+392,y-262),(x+368,y-262)]),(255,226,130) if lit else (120,140,180),sd+22,8); ink(c,[(x+296,y-24),(x+298,y-246),(x+380,y-254),(x+462,y-246),(x+464,y-24)],6,sd+25,.02,.02,2,col=(.66,.54,.42)); c.flush(I)
if __name__=='__main__':
    I=PAP.copy(); [pig(I,170+q*330,190,90,q*1.6,q,wh=q) for q in range(3)]; clockw(I,1240,190,90,.8,1.,2); clockw(I,1640,190,80,2.4,1.,2,0); mhand(I,1820,500,1.,.4,2); floe(I,420,560,700,2); floe(I,1000,560,300,3); home_(I,1000,1040,1,2); I2=I.copy(); cv2.imwrite('t2.jpg',np.clip(I,0,255).astype(np.uint8))
