"""Series 13 'Kotak Cincin Mak': assemble one episode from Canva clips + ElevenLabs lines (24 fps).
usage: 13_episode.py ep1.json OUT.mp4 HEIGHT      (run in work/13_kotak)
json: title, sub, next, cuts [clip,in,out], vo [clip,src_time,file|null,in,out,text], mute [clip,a,b],
      room {clip:[a,b]} quiet stretch looped under muted speech, gain {clip:g}, whoosh [cut index]"""
import sys,os,subprocess,json,wave,numpy as np
sys.path.insert(0,'/home/user/Eshal/video-style')
import build as B
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS,SR=1080,1920,24,48000
C=json.load(open(sys.argv[1]));out,hh=sys.argv[2],int(sys.argv[3]);ww=hh*9//16
def pcm(f,ch=2):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch).copy()
def fade(x,n=960):
    n=min(n,len(x)//2);r=np.linspace(0,1,n)[:,None];x[:n]*=r;x[-n:]*=r[::-1];return x
cuts=[];t=0
for c,a,b in C['cuts']:
    n=round((b-a)*FPS);cuts.append((c,a,n,t));t+=n
BODY=t;CARD=round(C.get('card',2.6)*FPS);OUTF=round(B.OUTRO*FPS);TOT=BODY+CARD+OUTF
def out_t(clip,s):
    for c,a,n,o in cuts:
        if c==clip and a-1e-3<=s<a+n/FPS:return o/FPS+s-a
    raise SystemExit(f'{clip} {s} is cut away')
# ---- audio
A=np.zeros((int(TOT/FPS*SR)+SR,2),np.float32);src={}
for c in {x[0] for x in cuts}:
    x=pcm(c+'.mp4');tt=np.arange(len(x))/SR;m=np.ones(len(x),np.float32)
    for mc,a,b in C['mute']:
        if mc==c:m*=np.clip(np.maximum((a-tt)/.06,(tt-b)/.06),0,1)
    bed=np.zeros_like(x)
    if c in C['room']:
        a,b=C['room'][c];r=x[int(a*SR):int(b*SR)].copy();f=SR//4;w=np.sqrt(np.linspace(0,1,f))[:,None];r[:f]*=w;r[-f:]*=w[::-1];k=-f
        while k<len(x):
            i=max(k,0);seg=r[i-k:][:len(x)-i];bed[i:i+len(seg)]+=seg;k+=len(r)-f
    if 'beds' in C:                # several places: a continuous background per place; the clip's own sound passes only where an effect rises above it
        db=next(d[5] for d in C['beds'] for i in range(d[0],d[1]+1) if cuts[i][0]==c)
        e=np.sqrt(np.convolve((x[:,0]*m)**2,np.ones(4800)/4800,'same'));lv=20*np.log10(e+1e-6);g=np.clip((lv-(db+5))/6,0,1)
        h=SR//20;q=np.array([g[i:i+h].max() for i in range(0,len(g),h)]);q=np.maximum.reduce([np.r_[q[k:],np.zeros(k)] if k>=0 else np.r_[np.zeros(-k),q[:k]] for k in range(-6,4)])
        g=np.convolve(np.interp(np.arange(len(g)),np.arange(len(q))*h+h/2,q),np.ones(9600)/9600,'same');m=(m*g).astype(np.float32);bed=0*bed
    if 'bed' in C:                 # one continuous background for the whole episode: from each clip keep only the sound effects listed in 'sfx'
        m=np.zeros(len(x),np.float32)
        for mc,a,b,g in C.get('sfx',[]):
            if mc==c:m=np.maximum(m,g*np.clip(np.minimum((tt-a)/.15,(b-tt)/.25),0,1))
        bed=0*bed;m=m.astype(np.float32)
    src[c]=(x*m[:,None]+bed*(1-m)[:,None])*C['gain'].get(c,1.)
for c,a,n,o in cuts:
    i=int(a*SR);seg=src[c][i:i+int(n/FPS*SR)];j=int(o/FPS*SR);A[j:j+len(seg)]+=fade(seg.copy(),480)
last=cuts[-1];tail=src[last[0]][int((last[1]+last[2]/FPS)*SR)-SR*2:][:SR*2];j=int(BODY/FPS*SR);A[j:j+len(tail)]+=tail*np.linspace(1,0,len(tail))[:,None]
def loop(c,a,b,db,n,f=SR):
    r=pcm(c+'.mp4')[int(a*SR):int(b*SR)].copy();r*=10**(db/20)/np.sqrt((r**2).mean());f=min(f,len(r)//3);w=np.sqrt(np.linspace(0,1,f))[:,None];r[:f]*=w;r[-f:]*=w[::-1];k=-f;o=np.zeros((n,2),np.float32)
    while k<n:
        i=max(k,0);seg=r[i-k:][:n-i];o[i:i+len(seg)]+=seg;k+=len(r)-f
    return o
for i0,i1,c,a,b,db in C.get('beds',[]):
    X=int(.2*SR);j0=int(cuts[i0][3]/FPS*SR);j1=int((cuts[i1][3]+cuts[i1][2])/FPS*SR);last=i1==len(cuts)-1;s0=max(0,j0-X);s1=j1+(2*SR if last else X);o=loop(c,a,b,db,s1-s0);n=2*X
    o[:n]*=np.sqrt(np.linspace(0,1,n))[:,None];z=2*SR if last else n;o[-z:]*=np.sqrt(np.linspace(1,0,z))[:,None];A[s0:s1]+=o
if 'bed' in C:
    c,a,b,db=C['bed'];r=pcm(c+'.mp4')[int(a*SR):int(b*SR)].copy();r*=10**(db/20)/np.sqrt((r**2).mean());f=SR;w=np.sqrt(np.linspace(0,1,f))[:,None];r[:f]*=w;r[-f:]*=w[::-1];k=-f
    end=int((BODY/FPS+2)*SR);bed=np.zeros((end,2),np.float32)
    while k<end:
        i=max(k,0);seg=r[i-k:][:end-i];bed[i:i+len(seg)]+=seg;k+=len(r)-f
    g=np.ones(end,np.float32);q=SR//2;g[:q]=np.linspace(0,1,q);g[-2*SR:]=np.linspace(1,0,2*SR);A[:end]+=bed*g[:,None]
subs=[]
for c,s,f,a,b,txt in C['vo']:
    o=out_t(c,s);x=pcm('vo/'+f+'.mp3',1)[int(a*SR):int(b*SR)]
    e=np.sqrt(np.convolve(x[:,0]**2,np.ones(960)/960,'same'));act=np.where(e>e.max()*.02)[0];x=x[max(0,act[0]-960):act[-1]+4800]
    x=fade(x*(10**(-18/20)/np.sqrt((e[act]**2).mean())),480);j=int(o*SR);A[j:j+len(x)]+=x;d=len(x)/SR
    print(f'{f:18s} {txt:40s} src {s:.2f}-{s+d:.2f}  out {o:.2f}-{o+d:.2f}')
    if not txt.strip():continue      # spoken words already readable in the picture
    parts=[q.split() for q in txt.split('/')];tot=sum(len(w)+1 for q in parts for w in q);z=0      # '/' splits a long subtitle in two
    for ws in parts:
        L=np.cumsum([0]+[len(w)+1 for w in ws])/tot+z/tot;z+=sum(len(w)+1 for w in ws);subs.append([o+d*L[0],o+d*L[-1],ws,[o+d*l for l in L]])
subs.sort(key=lambda s:s[0])
for i,s in enumerate(subs):s[1]=min(s[1]+.3,subs[i+1][0] if i+1<len(subs) else 1e9)
wav=out+'.wav';
import re as _re
def lufs(f):return float(_re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
w=wave.open(wav,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(A[:int(TOT/FPS*SR)]*.8,-1,1)*32767).astype(np.int16).tobytes());w.close()
GAIN=-14.5-lufs(wav);print(f'fixed gain {GAIN:+.1f} dB')      # one constant gain: single-pass loudnorm pumped the background up and down
if len(sys.argv)>4:                # 4th argument = finished video: replace only its sound, keep the picture untouched
    subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[4],'-i',wav,'-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={GAIN:.2f}dB,aresample=48000,alimiter=limit=0.76:level=false','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True);print('sound replaced',TOT/FPS);raise SystemExit
# ---- picture
def fnt(n,s):return ImageFont.truetype(os.path.join(B.FONTS,n),s)
F=fnt('Jost-SemiBold.ttf',50);cache={};GOLD=(247,228,160)
def sub(ws,act):
    k=(tuple(ws),act)
    if k not in cache:
        sp=F.getlength(' ');wd=[F.getlength(x) for x in ws];tw=sum(wd)+sp*(len(ws)-1);im=Image.new('RGBA',(int(tw+60),88),(0,0,0,0));d=ImageDraw.Draw(im)
        d.rounded_rectangle([0,0,im.width-1,87],44,fill=(18,18,22,190));x=30
        for i,(q,u) in enumerate(zip(ws,wd)):d.text((x,43),q,font=F,fill=(GOLD if i==act else (255,255,255))+(255,),anchor='lm');x+=u+sp
        if im.width>800:im=im.resize((800,int(88*800/im.width)),Image.LANCZOS)
        cache[k]=im
    return cache[k]
def text_layer(rows):
    """rows: (y,text,font,size,colour), centred, with a soft shadow"""
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    for y,t,f,s,c in rows:d.text((W//2,y),t,font=fnt(f,s),fill=(0,0,0,235),anchor='mm')
    im=im.filter(ImageFilter.GaussianBlur(9));im=Image.alpha_composite(im,im);d=ImageDraw.Draw(im)
    for y,t,f,s,c in rows:d.text((W//2,y),t,font=fnt(f,s),fill=c+(255,),anchor='mm')
    return im
def paste(im,l,k):im.paste(l,(0,0),l.getchannel('A').point(lambda v:int(v*k)))
TITLE=text_layer([(255,C['title'],'Jost-SemiBold.ttf',84,(255,255,255)),(345,C['sub'],'Jost-SemiBold.ttf',48,GOLD)])
ENDC=text_layer([(800,'Bersambung…','Jost-SemiBold.ttf',84,(255,255,255)),(905,C['next'],'Jost-SemiBold.ttf',50,GOLD)]) if C.get('next') else None
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-vf',f'scale={ww}:{hh}:flags=lanczos','-af',f'volume={GAIN:.2f}dB,aresample=48000,alimiter=limit=0.76:level=false','-c:v','libx264','-crf','18','-preset','medium' if hh>1300 else 'veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out],stdin=subprocess.PIPE)
_,logo=B.load_logos();fi=0;prev=None
XF={int(k):v for k,v in C.get('dissolve',{}).items()}   # {cut index: seconds}: the picture melts into this cut
DIP={int(k):v for k,v in C.get('dip',{}).items()}       # {cut index: seconds}: fade out to dark before this cut and in again after it (time has passed)
for ci,(c,a,n,o) in enumerate(cuts):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{a}','-i',c+'.mp4','-vf',f'fps={FPS},scale=-2:{H}:flags=lanczos,crop={W}:{H},unsharp=5:5:0.4','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);last=None
    for k in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3:last=b
        t=fi/FPS;im=None;d=1.
        if ci in XF and prev and k<XF[ci]*FPS:x=k/(XF[ci]*FPS);im=Image.blend(Image.frombytes('RGB',(W,H),prev),Image.frombytes('RGB',(W,H),last),x*x*(3-2*x))
        if ci in DIP:d=min(d,(k+1)/(DIP[ci]*FPS))
        if ci+1 in DIP:d=min(d,(n-k)/(DIP[ci+1]*FPS))
        if d<1:im=Image.blend(Image.new('RGB',(W,H),(6,7,12)),Image.frombytes('RGB',(W,H),last),max(0,d))
        def im_():return im if im is not None else Image.frombytes('RGB',(W,H),last)
        if t<2.8:im=im_();paste(im,TITLE,min(1,(t+.1)/.3,(2.8-t)/.4))
        for s0,s1,ws,wt in subs:
            if s0<=t<s1:im=im_();sp=sub(ws,max(0,sum(t>=x for x in wt[:-1])-1));im.paste(sp,(int(B.TT_CENTER_X-sp.width/2),1330),sp);break
        q.stdin.write(im.tobytes() if im is not None else last);fi+=1
    p.kill();prev=last
base=Image.frombytes('RGB',(W,H),last);dark=Image.new('RGB',(W,H),(8,9,18))
for k in range(CARD):      # hold the last picture, dim it, show the next episode
    t=k/FPS;im=Image.blend(base,dark,min(.72,t/.8*.72))
    if ENDC:paste(im,ENDC,min(1,max(0,(t-.5)/.4)))
    q.stdin.write(im.tobytes())
for k in range(OUTF):q.stdin.write(B.outro_frame(k/FPS,k,logo).convert('RGB').tobytes())
q.stdin.close();q.wait();os.remove(wav);print('duration',round(TOT/FPS,2),'body',round(BODY/FPS,2),'cuts',[round(o/FPS,2) for *_,o in cuts])
