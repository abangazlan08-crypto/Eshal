W="between(t,3.15,4.25)+between(t,5.4,6.15)+between(t,7.15,8.35)+between(t,8.55,9.55)"
ffmpeg -v error -y -i s3v2.mp4 -i vo/3a_azlan.mp3 -i vo/3b_danial.mp3 -filter_complex "
[0:a]aresample=48000,asplit=2[o][r];
[o]volume='if($W,0,1)':eval=frame,volume='if(between(t,0.8,1.1),0.35,1)':eval=frame[bed];
[r]atrim=6.25:7.05,asetpts=PTS-STARTPTS,afade=t=in:d=0.1,afade=t=out:st=0.7:d=0.1,aloop=loop=-1:size=38400,atrim=0:10.1,volume=0.7[room];
[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay=3175:all=1,volume=1[az];
[2:a]aresample=48000,aformat=channel_layouts=stereo,asplit=3[d1][d2][d3];
[d1]atrim=0.07:0.60,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=0.48:d=0.05,adelay=5450:all=1[e1];
[d2]atrim=0.68:1.78,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=1.05:d=0.05,adelay=7220:all=1[e2];
[d3]atrim=1.84:2.76,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=0.87:d=0.05,adelay=8600:all=1[e3];
[bed][room][az][e1][e2][e3]amix=inputs=6:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5,aresample=48000[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k scene3_your_voice.mp4
