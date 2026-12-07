set -e
cd "$(dirname "$(readlink -f "$0")")"
D=()
for i in 1 2 3 4 5 6; do x=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/v$i.wav); D+=($(python3 -c "print(round($x+1.0,1))")); done
TOT=$(python3 -c "import sys; print(round(sum(float(x) for x in sys.argv[1:]),1))" ${D[@]}); echo "scene durations: ${D[@]} total=$TOT"
python3 -c "import sys; t=$TOT; sys.exit(0 if 40.5<=t<=57.5 else 1)" || { echo 'DURATION OUT OF RANGE (need 40.5-57.5s): adjust script/voice'; exit 3; }
mkdir -p seg
for i in 1 2 3 4 5 6; do
  d=${D[$((i-1))]}
  case $i in
   1) ZE="1.0+0.12*t/$d"; PX="0.5"; PY="0.5"; EQ=",eq=brightness='0.05*sin(2*PI*2.5*t)':eval=frame";;
   2) ZE="1.14-0.10*t/$d"; PX="t/$d"; PY="0.5"; EQ="";;
   3) ZE="1.0+0.14*t/$d"; PX="0.5"; PY="0.3"; EQ="";;
   4) ZE="1.12-0.08*t/$d"; PX="1-t/$d"; PY="0.5"; EQ="";;
   5) ZE="1.0+0.12*t/$d"; PX="t/$d"; PY="0.2"; EQ="";;
   6) ZE="1.14-0.12*t/$d"; PX="0.5"; PY="0.5"; EQ="";;
  esac
  fo=$(python3 -c "print($d-0.5)"); fe=$(python3 -c "print($d-0.25)")
  ffmpeg -y -loglevel error -loop 1 -framerate 30 -t $d -i assets/s$i.png -loop 1 -framerate 30 -t $d -i assets/cap$i.png -filter_complex \
  "[0:v]scale=w='trunc(1080*($ZE)/2)*2':h='trunc(1920*($ZE)/2)*2':eval=frame:flags=bicubic,crop=1080:1920:x='(in_w-1080)*($PX)':y='(in_h-1920)*($PY)'${EQ},format=yuv420p[b];[1:v]format=rgba,fade=t=in:st=0.5:d=0.4:alpha=1,fade=t=out:st=$fo:d=0.3:alpha=1[c];[b][c]overlay=0:0:format=auto,fade=t=in:st=0:d=0.25,fade=t=out:st=$fe:d=0.25[v]" \
  -map "[v]" -r 30 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p seg/s$i.mp4
done
printf "file 's%s.mp4'\n" 1 2 3 4 5 6 > seg/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i seg/list.txt -c copy seg/video_nocta.mp4
# audio
REEL=${REEL:-1}
for i in 1 2 3 4 5 6; do d=${D[$((i-1))]}; ffmpeg -nostdin -y -loglevel error -i out/v$i.wav -af "aresample=44100,pan=stereo|c0=c0|c1=c0,adelay=400|400,apad=whole_dur=$d,volume=1.25" -t $d seg/a$i.wav; done
printf "file 'a%s.wav'\n" 1 2 3 4 5 6 > seg/alist.txt
ffmpeg -nostdin -y -loglevel error -f concat -safe 0 -i seg/alist.txt -c copy seg/voice.wav
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 seg/voice.wav)
CUTS=$(python3 -c "
D=[float(x) for x in '${D[*]}'.split()]; c=[0];
for d in D[:-1]: c.append(round(c[-1]+d,3))
print(','.join(map(str,c)))")
python3 make_music.py $REEL seg/music.wav $T $CUTS | tee out/music_info.txt
ffmpeg -nostdin -y -loglevel error -i seg/music.wav -i seg/voice.wav -filter_complex "[0]highpass=f=90,lowpass=f=5500,equalizer=f=2200:t=q:w=0.8:g=-3,volume=0.42[m];[1]asplit=2[v][k];[m][k]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=380:makeup=1[d];[v][d]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]" -map "[a]" seg/mix.wav
# CTA overlay on whole timeline
ffmpeg -y -loglevel error -i seg/video_nocta.mp4 -loop 1 -i assets/overlay.png -i seg/mix.wav -filter_complex "[0:v][1:v]overlay=0:0:shortest=1:format=auto[v]" -map "[v]" -map 2:a -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 30 -c:a aac -b:a 160k -ar 44100 -movflags +faststart -shortest out/reel.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of default=nw=1 out/reel.mp4
ls -la out/reel.mp4
