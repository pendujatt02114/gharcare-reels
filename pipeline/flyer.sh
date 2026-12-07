#!/bin/bash
# Flyer Reel: FLYER=<flyer number> bash flyer.sh  -> out/flyer.mp4 (15 s, 1080x1920, H.264 + AAC, peppy music)
# Needs: assets/bg.png (1080x1920 scene), flyer.txt, assets/logo.jpg, assets/qr.png, assets/NotoSansDevanagari-Bold.ttf
set -e
cd "$(dirname "$(readlink -f "$0")")"
export PYTHONUTF8=1 LC_ALL=C.UTF-8
FLYER=${FLYER:-1}; D=15
[ -f caps.txt ] || echo "GharCare" > caps.txt
mkdir -p out seg
python3 make_flyer.py
python3 make_music.py $FLYER seg/fmusic.wav $D 0,3.75,7.5,11.25 peppy | tee out/flyer_music_info.txt
ffmpeg -nostdin -y -loglevel error -loop 1 -framerate 30 -t $D -i assets/bg.png -loop 1 -framerate 30 -t $D -i assets/card.png -loop 1 -framerate 30 -t $D -i assets/overlay.png -i seg/fmusic.wav -filter_complex \
"[0:v]scale=w='trunc(1080*(1.0+0.10*t/$D)/2)*2':h='trunc(1920*(1.0+0.10*t/$D)/2)*2':eval=frame:flags=bicubic,crop=1080:1920:x='(in_w-1080)/2':y='(in_h-1920)*0.35',format=yuv420p[b];\
[1:v]format=rgba,fade=t=in:st=0.4:d=0.5:alpha=1[c];[b][c]overlay=0:'max(0,60-120*(t-0.4))':format=auto[bc];[bc][2:v]overlay=0:0:format=auto,fade=t=in:st=0:d=0.3,fade=t=out:st=$(python3 -c "print($D-0.4)"):d=0.4[v];\
[3:a]volume=0.9,afade=t=in:d=0.6,afade=t=out:st=$(python3 -c "print($D-1.2)"):d=1.2,alimiter=limit=0.95[a]" \
 -map "[v]" -map "[a]" -t $D -r 30 -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 44100 -movflags +faststart out/flyer.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of default=nw=1 out/flyer.mp4
ls -la out/flyer.mp4
