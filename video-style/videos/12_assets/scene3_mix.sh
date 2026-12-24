# SPLIT = where "lebih," ends in Danial's take. Slows Azlan's speaking shot (3.17-4.17s) x1.6 to fit the calmer voice.
S=${1:?split}
sh(){ :; }
W="between(t,3.15,4.85)+between(t,6.0,6.75)+between(t,7.75,8.95)+between(t,9.15,10.15)"
ffmpeg -v error -y -i s3v2.mp4 -i vo2/3a_azlan.mp3 -i vo2/3b_danial_ijam.mp3 -filter_complex "
[0:v]split=3[v1][v2][v3];
[v1]trim=0:3.1667,setpts=PTS-STARTPTS[a1];[v2]trim=3.1667:4.1667,setpts=1.6*(PTS-STARTPTS)[a2];[v3]trim=start=4.1667,setpts=PTS-STARTPTS[a3];
[a1][a2][a3]concat=n=3:v=1:a=0,fps=24[v];
[0:a]aresample=48000,asplit=3[o1][o2][r];
[o1]atrim=0:3.1667,asetpts=PTS-STARTPTS,apad=pad_dur=1.6,atrim=0:4.7667[p1];[o2]atrim=start=4.1667,asetpts=PTS-STARTPTS[p2];
[p1][p2]concat=n=2:v=0:a=1,volume='if($W,0,1)':eval=frame,volume='if(between(t,0.8,1.1),0.35,1)':eval=frame[bed];
[r]atrim=6.25:7.05,asetpts=PTS-STARTPTS,afade=t=in:d=0.1,afade=t=out:st=0.7:d=0.1,aloop=loop=-1:size=38400,atrim=0:10.7,volume=0.7[room];
[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[z1][z2];
[z1]atrim=0:0.95,asetpts=PTS-STARTPTS,afade=t=out:st=0.9:d=0.05,adelay=3200:all=1[y1];
[z2]atrim=start=1.32,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,adelay=4170:all=1[y2];
[2:a]aresample=48000,aformat=channel_layouts=stereo,asplit=3[d1][d2][d3];
[d1]atrim=0.09:0.47,asetpts=PTS-STARTPTS,afade=t=out:st=0.33:d=0.05,adelay=6090:all=1[e1];
[d2]atrim=0.53:$S,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,adelay=7850:all=1[e2];
[d3]atrim=start=$S,asetpts=PTS-STARTPTS,afade=t=in:d=0.01,adelay=9230:all=1[e3];
[bed][room][y1][y2][e1][e2][e3]amix=inputs=7:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5,aresample=48000[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p -c:a aac -b:a 160k s3_final.mp4
