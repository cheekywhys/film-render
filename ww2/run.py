# run.py — съёмка куска фильма: python3 run.py <k> <K> <ширина> <кадр/с> <папка>   (k-я часть из K; внутри — по процессу на ядро)
#   python3 run.py --frames  — сверить число кадров глав с film.json (быстрая проверка, что код целый)
import sys,json,os,subprocess,importlib,time
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'.')
F=json.load(open('film.json'))                                           # [[модуль, кадров при 60 к/с], …] — порядок фильма
def load(m):
    sys.argv=['x']; M=importlib.import_module(m)
    if m=='p1': return M.NF,lambda i:M.frame(i)
    import film; return M.ch.NF,lambda i:film.frame(M.ch,i)
if sys.argv[1]=='--frames':
    m=sys.argv[2]; n,_=load(m); assert n==dict(map(tuple,F))[m],(m,n); print(m,n,'ок'); sys.exit()
if sys.argv[1]=='--seg':                                                 # модуль, от, до, шаг, ширина, к/с, файл
    m,a,b,st,wd,fps,out=sys.argv[2],*map(int,sys.argv[3:8]),sys.argv[8]; import cv2; n,fr=load(m); assert n==dict(map(tuple,F))[m],(m,n); h=wd*9//16; t0=time.time()
    X=lambda crf,mx:['-c:v','libx264','-preset','medium','-crf',str(crf),'-maxrate',mx+'k','-bufsize',str(int(mx)*2)+'k','-g',str(fps),'-bf','0','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-video_track_timescale','60000']
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{wd}x{h}','-r',str(fps),'-i','-','-filter_complex','[0]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][c];[c]scale=960:540[b]','-map','[a]',*X(22,'14000'),out,'-map','[b]',*X(28,'1200'),out.replace('.mp4','_small.mp4')],stdin=subprocess.PIPE)   # чистовой кусок и маленький — для просмотра
    c=0
    for i in range(a,b,st):
        I=fr(i); I=I if wd==1920 else cv2.resize(I,(wd,h),interpolation=cv2.INTER_AREA); p.stdin.write(cv2.cvtColor(I,cv2.COLOR_BGR2RGB).tobytes()); c+=1
    p.stdin.close(); assert p.wait()==0; print(f'{m} {a}-{b}: {c} кадров, {time.time()-t0:.0f} с',flush=True); sys.exit()
k,K,wd,fps=map(int,sys.argv[1:5]); out=sys.argv[5]; os.makedirs(out,exist_ok=True); st=60//fps; N=sum(n for _,n in F); q=os.cpu_count() or 2; G=[]
E=[round(N*i/(K*q)/st)*st for i in range(K*q+1)]; E[-1]=N                # границы кусков по всему фильму, кратны шагу
for j in range(k*q,k*q+q):
    A,B=E[j],E[j+1]; o=0; L=[]
    for m,n in F:
        a,b=max(A,o),min(B,o+n)
        if a<b: L.append((m,(a+st-1)//st*st-o,b-o))
        o+=n
    G.append((j,[x for x in L if x[1]<x[2]]))
# глава может начинаться не на шаге (при 30 к/с): номер кадра считается от начала фильма, поэтому пропусков и повторов нет
def cmd(j,x,i): return [sys.executable,'run.py','--seg',x[0],str(x[1]),str(x[2]),str(st),str(wd),str(fps),os.path.join(out,f's{j:03d}_{i}.mp4')]
Q=[[cmd(j,x,i) for i,x in enumerate(L)] for j,L in G]; P=[None]*q; bad=0
while any(Q) or any(P):
    for w in range(q):
        if P[w] is not None:
            r=P[w].poll()
            if r is None: continue
            P[w]=None; bad|=r!=0
        if Q[w] and not bad: P[w]=subprocess.Popen(Q[w].pop(0))
    if bad and not any(P): sys.exit('кусок не снялся')
    if bad: Q=[[] for _ in Q]
    time.sleep(.3)
print('часть',k,'готова:',sorted(os.listdir(out)))
