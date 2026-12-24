"""Video 12 'Gaji Pertama': assemble the Canva anime clips + ElevenLabs lines + subtitles + outro (24 fps).
usage: assemble.py OUT.mp4 HEIGHT [--zones]"""
import sys,os,subprocess,math,numpy as np
HERE=os.environ.get('WORK','/home/user/Eshal/work/12_anime');os.chdir(HERE)
sys.path.insert(0,'/home/user/Eshal/video-style')
import build as B
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,SR=1080,1920,24,48000
V='vo2/'
CUTS=[('s1c',0,5.55),('s1c',5.95,8.0),
 ('s2',.05,1.7),('s2',1.8,3.5),('s2',3.65,5.5),('s2',5.65,7.75),
 ('s3_final',.15,10.45),
 ('s4c',0,3.2),('s4c',3.25,6.3),('s4c',6.8,9.5),('s4c',10.7,13.4),
 ('s5',0,4.72),('s5',4.8,6.6),('s5',9.5,11.4),
 *__import__('json').load(open('late.json'))['cuts'],
 ('s8',.3,2.6),('s8',3.3,5.7),('s8',6.0,8.2)]
# clip, source time, file, in, out, text  (file None = already mixed into the clip, subtitle only)
VO=[('s1c',2.2,'1_danial_ijam',.08,1.68,'Abang Azlan! Kak Eza!'),('s1c',4.1,'1_danial_ijam',1.86,3.36,'Gaji pertama saya dah masuk!'),
 ('s2',.15,'2a',0,9,'Telefon baru'),('s2',1.95,'2b',0,9,'Kasut baru'),('s2',3.85,'2c',0,9,'Motor baru'),('s2',5.8,'2d',0,9,'Semua saya nak beli!'),
 ('s3_final',3.2,None,0,1.6,'Simpan berapa?'),('s3_final',6.1,None,0,.4,'Err…'),('s3_final',7.85,None,0,1.95,'kalau ada lebih, saya simpan.'),
 ('s4c',.95,'4_eza_slow',.07,1.51,'Kalau esok motor rosak?'),('s4c',3.95,'4_eza_slow',2.0,3.78,'Kalau mak ayah tiba-tiba sakit?'),('s4c',6.95,'4_eza_slow',4.29,9,'Masa tu, nak cari duit kat mana?'),
 ('s5',.31,'5_azlan',.07,1.92,'Jangan tunggu lebihan, Danial.'),('s5',2.62,'5_azlan',2.52,3.62,'Simpan dulu,'),('s5',3.82,'5_azlan',3.8,9,'baru belanja.'),
 *__import__('json').load(open('late.json'))['vo'],
 ('s8',.88,'8a_azlan',.05,1.25,'Nak simpan emas?'),('s8',3.72,'8b_eza',.04,9,'Hubungi kami hari ini.')]
MUTE=[('s1c',2.5,8),('s4c',.7,2.6),('s5',.15,4.8),('s8',.7,2.2),('s8',3.3,5.7),*__import__('json').load(open('late.json'))['mute']]
GAIN={'s2':.55,'s4c':.6,'s1c':.7}
def pcm(f,ch=2):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
def fade(x,n=960):
    n=min(n,len(x)//2);r=np.linspace(0,1,n)[:,None];x[:n]*=r;x[-n:]*=r[::-1];return x
cuts=[];t=0
for c,a,b in CUTS:
    n=round((b-a)*FPS);cuts.append((c,a,n,t));t+=n
BODY=t;OUTF=round(B.OUTRO*FPS);TOT=BODY+OUTF
def out_t(clip,s):
    for c,a,n,o in cuts:
        if c==clip and a-1e-3<=s<a+n/FPS:return o/FPS+s-a
    raise SystemExit(f'{clip} {s} is cut away')
# ---- audio
A=np.zeros((int(TOT/FPS*SR)+SR,2),np.float32);voice=np.zeros_like(A)
src={c:pcm(c+'.mp4') for c in {x[0] for x in cuts}}
for c,a,n,o in cuts:
    x=src[c];tt=np.arange(len(x))/SR
    g=np.ones(len(x),np.float32)
    for mc,m0,m1 in MUTE:
        if mc==c:g*=np.clip(np.maximum((m0-tt)/.05,(tt-m1)/.05),0,1)
    i=int(a*SR);seg=(x*g[:,None])[i:i+int(n/FPS*SR)]*GAIN.get(c,1.)
    j=int(o/FPS*SR);A[j:j+len(seg)]+=fade(seg.copy(),480)
room=pcm('s3v2.mp4')[int(6.25*SR):int(7.05*SR)];room=fade(room.copy(),4800)*.6
warm=[(o/FPS,(o+n)/FPS) for c,a,n,o in cuts if c in('s1c','s5','s6','s8')]
for a,b in warm:
    k=int(a*SR)
    while k+len(room)<b*SR:A[k:k+len(room)]+=room;k+=len(room)-4800
subs=[]
for c,s,f,a,b,txt in VO:
    o=out_t(c,s)
    if f:
        x=pcm(V+f+'.mp3',1);x=x[int(a*SR):int(b*SR)];e=np.sqrt(np.convolve(x[:,0]**2,np.ones(960)/960,'same'))
        act=np.where(e>10**(-36/20))[0];x=x[max(0,act[0]-960):act[-1]+1920]
        ee=e[act];x=fade(x*(10**(-18/20)/np.sqrt((ee**2).mean())),480)
        print(f,txt,'src %.2f-%.2f out %.2f-%.2f'%(s,s+len(x)/SR,o,o+len(x)/SR))
        j=int(o*SR);voice[j:j+len(x)]+=x;d=len(x)/SR
    else:d=b
    ws=txt.split();L=np.cumsum([0]+[len(w)+1 for w in ws])/sum(len(w)+1 for w in ws)
    subs.append([o,o+d,ws,[o+d*l for l in L]])
subs.sort()
for i,s in enumerate(subs):   # hold briefly, never overlap the next line
    s[1]=min(s[1]+.25,subs[i+1][0] if i+1<len(subs) else 1e9)
def whoosh(t,d=.5,v=.25):
    r=np.random.default_rng(int(t*100));m=int(d*SR);y=np.convolve(r.standard_normal(m),np.ones(24)/24,'same')*np.sin(np.linspace(0,math.pi,m))**2*v
    j=int(t*SR);A[j:j+m]+=y[:,None].astype(np.float32)
o4=[o for c,a,n,o in cuts if c=='s4c'];whoosh(o4[1]/FPS-.25);whoosh((o4[3]+cuts[[c[3] for c in cuts].index(o4[3])][2])/FPS-.25);whoosh(BODY/FPS-.2)
o2=[o for c,a,n,o in cuts if c=='s2'];whoosh(o2[0]/FPS-.2,.4,.2)
for t0,b0 in((voice,None),):A+=t0
import wave
A=A[:int(TOT/FPS*SR)];w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(A*.8,-1,1)*32767).astype(np.int16).tobytes());w.close()
# ---- picture
F=ImageFont.truetype(os.path.join(B.FONTS,'Jost-SemiBold.ttf'),50);cache={}
def sub(ws,act):
    k=(tuple(ws),act)
    if k not in cache:
        sp=F.getlength(' ');wd=[F.getlength(x) for x in ws];tw=sum(wd)+sp*(len(ws)-1);im=Image.new('RGBA',(int(tw+60),88),(0,0,0,0));d=ImageDraw.Draw(im)
        d.rounded_rectangle([0,0,im.width-1,87],44,fill=(18,18,22,190));x=30
        for i,(q,u) in enumerate(zip(ws,wd)):d.text((x,43),q,font=F,fill=((247,228,160) if i==act else (255,255,255))+(255,),anchor='lm');x+=u+sp
        if im.width>800:im=im.resize((800,int(88*800/im.width)),Image.LANCZOS)
        cache[k]=im
    return cache[k]
out,hh=sys.argv[1],int(sys.argv[2]);ww=hh*9//16
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','mix.wav','-vf',f'scale={ww}:{hh}:flags=lanczos','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out],stdin=subprocess.PIPE)
_,logo=B.load_logos();fi=0
for c,a,n,o in cuts:
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{a}','-i',c+'.mp4','-vf',f'fps={FPS},scale=-2:{H}:flags=lanczos,crop={W}:{H},unsharp=5:5:0.4','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    for k in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3:last=b
        t=fi/FPS;fr=last
        for s0,s1,ws,wt in subs:
            if s0<=t<s1:
                act=max(0,sum(t>=x for x in wt[:-1])-1);sp=sub(ws,act);im=Image.frombytes('RGB',(W,H),last);im.paste(sp,(int(B.TT_CENTER_X-sp.width/2),1330),sp)
                if '--zones' in sys.argv:
                    d=ImageDraw.Draw(im,'RGBA');[d.rectangle(z,fill=(255,0,0,70)) for z in((0,0,W,150),(0,1460,W,H),(940,760,W,1520))]
                fr=im.tobytes();break
        q.stdin.write(fr);fi+=1
    p.kill()
for k in range(OUTF):q.stdin.write(B.outro_frame(k/FPS,k,logo).convert('RGB').tobytes())
q.stdin.close();q.wait();print('duration',TOT/FPS,'cuts',[(c,round(o/FPS,2)) for c,a,n,o in cuts])
