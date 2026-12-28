import subprocess,concurrent.futures as cf
F='/home/user/Eshal/video-style/assets/fonts/Jost-SemiBold.ttf'
N={'haziq':'HAZIQ','nadia':'NADIA','iman':'IMAN DEWASA','kecil':'IMAN KECIL'}
def seg(c):
    w,n=c;D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'vt/{w}_{n}.mp3'],capture_output=True,text=True).stdout)+.9;o=f'vt/seg_{w}{n}.mp4'
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','lavfi','-i','color=c=0x0c1020:s=1080x1080:r=24','-i',f'vt/{w}_{n}.mp3','-filter_complex',f"[0:v]drawtext=fontfile={F}:text='{N[w]}  {n}':fontsize=110:fontcolor=0xF7E4A0:x=(w-tw)/2:y=(h-th)/2[v];[1:a]silenceremove=start_periods=1:start_threshold=-45dB,aformat=sample_rates=44100:channel_layouts=mono,loudnorm=I=-16:TP=-2,aresample=44100,adelay=300,apad[a]",'-map','[v]','-map','[a]','-t',str(D),'-c:v','libx264','-preset','ultrafast','-tune','stillimage','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k',o],check=True);return o
if __name__=='__main__':
    C=[('haziq',1),('haziq',2),('haziq',3),('nadia',1),('nadia',2),('nadia',3),('iman',1),('iman',2),('iman',3),('kecil',1),('kecil',2)]
    with cf.ThreadPoolExecutor(4) as x:s=list(x.map(seg,C))
    i=sum((['-i',p] for p in s),[])
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*i,'-filter_complex',''.join(f'[{k}:v][{k}:a]' for k in range(len(s)))+f'concat=n={len(s)}:v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:v','libx264','-preset','ultrafast','-tune','stillimage','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','Pilihan_Suara_Siri15.mp4'],check=True)
