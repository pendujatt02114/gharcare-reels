# GharCare Reel pipeline (run in the cloud workspace)

Folder on the PC: Downloads\Ghar Care Agra\reel-pipeline\

Build layout in the workspace (copy this folder to /home/claude/reel):
  assets/s1..s6.png            six 1080x1920 scene images (Canva, downloaded through the built-in browser)
  assets/NotoSansDevanagari-Bold.ttf, assets/logo.jpg, assets/qr.svg -> assets/qr.png (cairosvg, 600px)
  caps.txt                     one on-screen caption per scene (\n = line break)
  out/v1..v6.wav               voiceover, one file per scene: Kokoro (Apache-2.0), one of hm_psi / hf_alpha / hm_omega / hf_beta
                               per Reel in rotation; write WhatsApp as 'वॉट्स ऐप' in the TTS text
Run:  python3 build_overlay.py   (makes assets/overlay.png + assets/cap1..6.png)
      REEL=<reel number> bash render.sh   -> out/GharCare-Reel-NN.mp4
render.sh: scene length = voice length + 1.0 s, refuses totals outside 40.5-57.5 s, builds music with make_music.py
(style, key and tempo rotate with the reel number; chord changes land on the scene cuts), ducks the music under the
voice, then overlays the logo + WhatsApp CTA + QR on the whole timeline so every frame carries them.
Always run with: export PYTHONUTF8=1 LC_ALL=C.UTF-8
In shell loops that call ffmpeg, use ffmpeg -nostdin (otherwise it swallows the loop's input).

## Retention rules for the 8 AM Reel (added 13 Dec 2026; goal: 10 s watched)
- Before scripting, read the newest section of logs/GharCare-Weekly-Research.md and take the next unused concept (A = गलती ढूँढो first).
- 0 s: give the viewer a task or open question in large text; hold the answer until after 10 s.
- A visible change every 2-3 s for the first 10 s; the first frame must make sense muted; hook text in the top half; no brand intro.
- Priced Reels also show: पुर्ज़े अलग • कम से कम बिल ₹499 • ₹99 बुकिंग बिल में से कटती है. Until 15 Dec say visits start 15 December.
- AI stills of faults or results carry the label "चित्रण".
- Canva Cora and Adobe "highlight reels": not in use yet (see the research log).
