# GharCare Reel pipeline (run in the cloud workspace)

Folder on the PC: Downloads\Ghar Care Agra\reel-pipeline\

Build layout in the workspace (copy this folder to /home/claude/reel):
  assets/s1..s6.png            six 1080x1920 scene images (Canva, downloaded through the built-in browser)
  assets/NotoSansDevanagari-Bold.ttf, assets/logo.jpg, assets/qr.svg -> assets/qr.png (cairosvg, 600px)
  caps.txt                     one on-screen caption per scene (\n = line break)
  out/v1..v6.wav               Piper voiceover, one file per scene (see the prompt for the voice settings)
Run:  python3 build_overlay.py   (makes assets/overlay.png + assets/cap1..6.png)
      REEL=<reel number> bash render.sh   -> out/GharCare-Reel-NN.mp4
render.sh: scene length = voice length + 1.0 s, refuses totals outside 40.5-57.5 s, builds music with make_music.py
(style, key and tempo rotate with the reel number; chord changes land on the scene cuts), ducks the music under the
voice, then overlays the logo + WhatsApp CTA + QR on the whole timeline so every frame carries them.
Always run with: export PYTHONUTF8=1 LC_ALL=C.UTF-8
In shell loops that call ffmpeg, use ffmpeg -nostdin (otherwise it swallows the loop's input).
