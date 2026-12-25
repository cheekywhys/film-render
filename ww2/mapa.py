# mapa.py — рисованная карта мира 1938 года: map.png 9600 px, 26.7 px на градус
import json,math,numpy as np,cv2,cairocffi as cairo
MW=9600; SC=MW/360.; LON0=-170.
def merc(la): la=math.radians(max(-60,min(82,la))); return 1.25*math.log(math.tan(math.pi/4+.4*la))      # Миллер
Y0=merc(80.); MH=int((merc(80.)-merc(-56.))*180/math.pi*SC)
def xy(lo,la):
    lo=(lo-LON0)%360; return lo*SC,(Y0-merc(la))*180/math.pi*SC
COL={'Germany':(112,118,108),'USSR':(198,98,82),'United Kingdom':(214,158,146),'France':(152,138,190),'Italy':(134,168,112),'Japan':(226,154,84),'United States':(104,142,184),'China':(232,206,128),'Poland':(236,176,168),'Spain':(226,196,120)}
NEU=[(226,214,184),(216,204,176),(222,208,166),(210,206,180),(230,216,196)]
def grp(p):
    s=str(p.get('SUBJECTO') or p.get('NAME')); n=str(p.get('NAME')); t=s+' '+n
    if 'USSR' in t or n in('Armenia',): return 'USSR'
    if 'Germany' in t or n=='Austria': return 'Germany'
    if 'Japan' in t: return 'Japan'
    if 'China' in t and 'Indo' not in t and 'Cochin' not in t or n in('Chinese warlords','Xinjiang','Tibet'): return 'China'
    if 'France' in t or 'French' in t or n in('Cochin China','Laos','Cambodia','Tunisia'): return 'France'
    if 'Italy' in t or n in('Libya','Italian Somaliland','Albania'): return 'Italy'
    if 'United States' in t or n in('Philippines','Guam','Puerto Rico'): return 'United States'
    if 'United Kingdom' in t or 'GB' in t or 'British' in t or n in('Canada','Australia','New Zealand','India','Union of South Africa','Egypt','Sudan','Kenya','Nigeria','Uganda','Ceylon','Malaysia','Northern Rhodesia','Southern Rhodesia','Tanzania, United Republic of','Gold Coast','Sierra Leone','Dominion of Newfoundland','Botswana','Malawi','Brunei','Yemen (UK)','Guyana','Hong Kong','Gambia, The','Jamaica','Fiji'): return 'United Kingdom'
    return s
if __name__=='__main__':
    D=json.load(open('geo/world_1938.geojson')); r=np.random.RandomState(4)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,MW,MH); c=cairo.Context(s); A=lambda:np.frombuffer(s.get_data(),np.uint8).reshape(MH,MW,4)
    F=[]
    for f in D['features']:
        g=f['geometry']
        if not g: continue
        P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for pol in P:
            R=[]
            for ring in pol:
                Q=[xy(a,b) for a,b in ring]; 
                if max(q[0] for q in Q)-min(q[0] for q in Q)>MW*.7:                       # полигон через край карты
                    Q=[(q[0]+MW if q[0]<MW/2 else q[0],q[1]) for q in Q]
                R.append(Q)
            F.append((grp(f['properties']),R))
    def path(R,dx=0,dy=0):
        for Q in R:
            for o in ((0,-MW) if max(q[0] for q in Q)>MW else (0,)):
                c.move_to(Q[0][0]+dx+o,Q[0][1]+dy); [c.line_to(a+dx+o,b+dy) for a,b in Q[1:]]; c.close_path()
    def clear(): c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.restore()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    for g,R in F: path(R); c.set_source_rgba(1,1,1,1); c.fill_preserve(); c.set_line_width(3); c.stroke()
    s.flush(); LM=A()[...,3].copy(); clear()
    # фактура
    def noise(sc,sd,o=3):
        q=np.random.RandomState(sd); a=np.zeros((MH//2,MW//2),np.float32)
        for i in range(o): k=max(2,int(sc/2**i)); a+=cv2.resize(q.randn(MH//2//k+3,MW//2//k+3).astype(np.float32),(MW//2,MH//2),interpolation=cv2.INTER_CUBIC)*.55**i
        return cv2.resize(a/a.std(),(MW,MH))
    big=noise(200,1); gr=cv2.GaussianBlur(np.random.RandomState(7).randn(MH,MW).astype(np.float32),(0,0),1.1); gr/=gr.std()
    st=cv2.GaussianBlur(np.random.RandomState(8).randn(MH,MW).astype(np.float32),(0,0),sigmaX=60,sigmaY=1.8); st/=st.std(); tx=(1+big*.035+gr*.022+st*.012)
    I=np.empty((MH,MW,3),np.float32); I[:]=(172,166,118); 
    near=cv2.resize(cv2.GaussianBlur(cv2.resize(LM,(MW//8,MH//8)),(0,0),9),(MW,MH)).astype(np.float32)/255
    I+=near[...,None]*np.array([26,34,44]); I*=tx[...,None]
    # волны и толща плиты
    for i in range(1500):
        x=r.randint(40,MW-120); y=r.randint(60,MH-60)
        if LM[max(0,y-30):y+30,max(0,x-30):x+110].any(): continue
        l=r.randint(30,70); c.move_to(x,y); c.curve_to(x+l*.25,y-9,x+l*.35,y-9,x+l*.5,y); c.curve_to(x+l*.65,y-9,x+l*.8,y-9,x+l,y); c.set_source_rgba(.95,.96,.90,.5); c.set_line_width(3.4); c.stroke()
    for d in range(18,0,-2):
        for g,R in F: path(R,d*.35,d)
        c.set_source_rgba(.30,.22,.20,1); c.fill()
    s.flush(); a=A().astype(np.float32); I=I*(1-a[...,3:]/255)+a[...,:3]; clear()
    for i,(g,R) in enumerate(F):
        cc=COL.get(g) or NEU[sum(map(ord,g))%5]; path(R); c.set_source_rgba(*[v/255 for v in cc],1); c.fill_preserve(); c.set_line_width(1.5); c.stroke()
    s.flush(); a=A().astype(np.float32); al=(LM/255.)[...,None]; L=a[...,:3]/np.maximum(a[...,3:]/255,.01)*tx[...,None]; clear()
    # тёмная кромка гуаши вдоль границ
    for g,R in F: path(R); c.set_source_rgba(1,1,1,1); c.set_line_width(16); c.stroke()
    s.flush(); e=cv2.resize(cv2.GaussianBlur(cv2.resize(A()[...,3],(MW//4,MH//4)),(0,0),3.2),(MW,MH)).astype(np.float32)/255; clear(); L*=(1-.20*e)[...,None]; I=I*(1-al)+np.clip(L,0,255)*al
    # тушь: границы тонко, берег толсто
    for g,R in F: path(R); 
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(.17,.13,.19,.85); c.set_line_width(4.2); c.stroke()
    C_=cv2.findContours((LM>127).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)[0]
    for q in C_:
        if len(q)<4: continue
        q=q[:,0].astype(float); c.move_to(*q[0]); [c.line_to(*z) for z in q[1:]]; c.close_path()
    c.set_source_rgba(.15,.11,.17,1); c.set_line_width(7.5); c.stroke()
    # горы
    MT=[(6,46.2,16,47.4,12),(19,49,26,45.5,9),(40,43.2,48,41.5,8),(58,66,60,52,14),(72,36,96,28.5,26),(76,42,95,43,12),(88,50,110,52,12),(-122,49,-106,35,20),(-134,60,-122,50,10),(-79,-2,-72,-18,12),(-70,-20,-71,-46,16),(8,60.5,16,67,8),(-3,42.7,2,42.6,4),(36,9,40,12,6),(-6,32.5,8,35.5,9),(138,36.6,140,38.6,3),(12.5,43.4,16,41,4),(100,34,104,29,8),(130,66,142,61,9),(29,-30,31,-26,4),(20.5,41.5,23,39,4)]
    pk=[]
    for a,b,a2,b2,n in MT:
        for i in range(n): u=(i+.5)/n; x,y=xy(a+(a2-a)*u,b+(b2-b)*u); pk.append((y+r.randn()*16,x+r.randn()*16,r.uniform(24,44)))
    for y,x,h in sorted(pk):
        w=h*.75; c.move_to(x-w,y); c.line_to(x-w*.1,y-h); c.line_to(x+w,y); c.close_path(); c.set_source_rgba(.93,.89,.80,1); c.fill(); c.move_to(x-w*.1,y-h); c.line_to(x+w,y); c.line_to(x+w*.05,y); c.close_path(); c.set_source_rgba(.55,.49,.50,1); c.fill()
        c.move_to(x-w,y); c.line_to(x-w*.1,y-h); c.line_to(x+w,y); c.set_source_rgba(.15,.11,.17,1); c.set_line_width(5); c.stroke()
    s.flush(); a=A().astype(np.float32); I=I*(1-a[...,3:]/255)+a[...,:3]
    g_=I.mean(2,keepdims=True); I=np.clip(g_+(I-g_)*.86,0,255).astype(np.uint8); cv2.imwrite('map.png',I); print(I.shape)
    v=cv2.resize(I,(1600,int(1600*MH/MW)),interpolation=3); x,y=xy(15,50); e=I[int(y)-450:int(y)+450,int(x)-800:int(x)+800]; cv2.imwrite('m.jpg',np.vstack([v,e]))
