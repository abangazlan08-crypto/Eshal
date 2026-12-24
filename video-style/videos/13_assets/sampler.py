import json,subprocess
font='/home/user/Eshal/video-style/assets/fonts/Jost-SemiBold.ttf'
S=[('HAKIM  1','hakim_faizal_v3',[1,5]),('HAKIM  2','hakim_adli_v3',[1,5]),('HAKIM  3','hakim_imran_v3',[1,5]),
('LINA  1','lina_shazrina_v3',[0,2]),('LINA  2','lina_athira_v3',[0,2]),('LINA  3','lina_endun_v3',[0,2]),
('ADAM  1','adam_aisyah_v3',[0,1]),('ADAM  2','adam_athira_v3',[0,1])]
f='';inp=[];lab=[];t=0;n=0
for name,file,idx in S:
    C=json.load(open(file+'.json'))['cuts'];i=len(inp)//2;inp+=['-i',file+'.mp3'];s=t;f+=f'[{i}:a]asplit=2[x{i}0][x{i}1];'
    for k,q in enumerate(idx):
        a,b,_=C[q];a=max(0,a-.05);b+=.15;d=b-a+(.7 if k==0 else 1.2)
        kid=',asetrate=44100*1.15,aresample=44100,atempo=0.9' if file=='adam_athira_v3' else '';d*=1/(1.15*.9) if kid else 1
        f+=f'[x{i}{k}]atrim={a}:{b},asetpts=N/SR/TB,afade=t=in:d=0.03{kid},aformat=sample_rates=44100:channel_layouts=mono,volume=1,adelay=250,apad=whole_dur={d+.25}[a{n}];';n+=1;t+=d+.25
    lab.append((name,s,t))
f+=''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,dynaudnorm=f=400:g=9,loudnorm=I=-15:TP=-1.5[a];color=c=0x0c1020:s=1080x1080:r=24:d={t}'
for l,s,e in lab:f+=f",drawtext=fontfile={font}:text='{l}':fontsize=120:fontcolor=0xF7E4A0:x=(w-tw)/2:y=(h-th)/2:enable='between(t,{s},{e-.04})'"
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',f+'[v]','-map','[v]','-map','[a]','-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','../pilihan_suara_2.mp4'],check=True)
print([(l,round(s,1),round(e,1)) for l,s,e in lab])
