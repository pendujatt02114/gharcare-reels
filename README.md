# gharcare-reels
Hosting + pipeline for GharCare Agra Instagram Reels and flyer Reels (published via Metricool to gharcare.agra).

- `reel-NN.mp4` – published Reels (keep only the 15 newest). `flyer-NN.mp4` – published flyer Reels (keep only the 10 newest).
- `pipeline/` – render.sh (6-scene Reel -> out/reel.mp4, REEL=<n>), flyer.sh (15 s flyer -> out/flyer.mp4, FLYER=<n>),
  build_overlay.py (logo + WhatsApp CTA + QR on every frame), make_music.py (rotating soft music; 5th arg `peppy` for flyers),
  make_flyer.py (flyer text card from flyer.txt), assets/ (font, logo.jpg, qr.svg -> convert to assets/qr.png with cairosvg 600 px).
- `logs/` – Reel idea log, Reel music log, flyer log, voice research log. Scheduled runs read and append these.
