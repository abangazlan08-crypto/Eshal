# retime.py SRC DST a b factor : picture between a and b plays factor x faster (<1 = slower); sound is left alone
import subprocess,sys
s,d,a,b,f=sys.argv[1:]
subprocess.run(['ffmpeg','-v','error','-y','-i',s+'.mp4','-filter_complex',f"[0:v]split=3[a][b][c];[a]trim=0:{a},setpts=PTS-STARTPTS[a1];[b]trim={a}:{b},setpts=(PTS-STARTPTS)/{f}[b1];[c]trim={b},setpts=PTS-STARTPTS[c1];[a1][b1][c1]concat=n=3:v=1,fps=24[v]",'-map','[v]','-map','0:a','-c:v','libx264','-crf','12','-preset','fast','-c:a','copy',d+'.mp4'],check=True)
