f=$1; ffprobe -v error -show_entries format=duration -of csv=p=0 $f; ffmpeg -hide_banner -i $f -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2; python3 env.py $f
