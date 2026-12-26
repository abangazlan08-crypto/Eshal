import subprocess
F='/home/user/Eshal/video-style/assets/fonts/Jost-SemiBold.ttf'
dur=lambda p:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
inp=[];f='';t=0;lab=[]
for i,(w,n) in enumerate([(w,n) for w in('osman','zainab','farid') for n in(1,2,3)]):
    p=f'vt/{w}_{n}.mp3';d=dur(p)+.9;inp+=['-i',p];f+=f'[{i}:a]aformat=sample_rates=44100:channel_layouts=mono,loudnorm=I=-16:TP=-2,aresample=44100,adelay=300,apad,atrim=0:{d},asetpts=N/SR/TB[a{i}];';lab.append((f'{w.upper()}  {n}',t,t+d));t+=d
f+=''.join(f'[a{i}]' for i in range(9))+f'concat=n=9:v=0:a=1[a];color=c=0x0c1020:s=1080x1080:r=24:d={t}'
for l,s,e in lab:f+=f",drawtext=fontfile={F}:text='{l}':fontsize=120:fontcolor=0xF7E4A0:x=(w-tw)/2:y=(h-th)/2:enable='between(t,{s},{e-.04})'"
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',f+'[v]','-map','[v]','-map','[a]','-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','Pilihan_Suara_Seratus_Gram.mp4'],check=True)
print([(l,round(s),round(e)) for l,s,e in lab])
