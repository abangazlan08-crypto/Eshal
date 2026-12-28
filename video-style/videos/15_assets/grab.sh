# grab.sh NAME URL t1..t6 : download, times of cuts and speech, six large frames -> NAME_q.jpg
n=$1;u=$2;shift 2; curl -fsS -m 50 -o $n.mp4 "$u"
ffmpeg -nostdin -hide_banner -i $n.mp4 -vf "select='gt(scene,0.25)',showinfo" -an -f null - 2>&1 | grep -oE 'pts_time:[0-9.]+' | tr '\n' ' ' & python3 loud.py $n.mp4 &
for t in "$@";do ffmpeg -nostdin -v error -y -ss $t -i $n.mp4 -frames:v 1 -vf scale=500:-1 q_${n}_$(printf %05.2f $t).png & done;wait
montage q_${n}_*.png -tile 4x -geometry +2+2 ${n}_q.jpg;rm q_${n}_*.png
