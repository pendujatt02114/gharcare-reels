# GharCare Weekly Research
Read the newest section before writing a Reel script.

## 2026-12-13

### Goal
Viewers stay at least 10 seconds.

### 1. Reel concepts (structure only; no one else's footage, characters or branding)
Sources are vendor and agency blogs. None publishes measured retention for Hindi or home-service Reels, so treat each "why" as a hypothesis and compare average watch time after publishing.
Facts and prices below: https://gharcareagra.in (stored copy read 13 Dec; "prices as on 10 December 2026"). The site says visits start 15 December 2026, so say that on screen until then. AI stills must carry "चित्रण"; never present them as a real GharCare job.
Every priced Reel also shows: पुर्ज़े अलग (MRP या उससे कम) • कम से कम बिल ₹499 • ₹99 बुकिंग बिल में से कटती है.

A. गलती ढूँढो (spot the fault) - BEST, use next.
   Why it may hold 10 s: the viewer gets a task at 0 s and the third answer comes only after 10 s. Works muted.
   0-1 s: "इस घर में 3 गड़बड़ियाँ हैं। ढूँढिए!" over one kitchen/bathroom still with a 10 s ring timer.
   3 s: circle 1, टपकता नल ₹99/नल. 7 s: circle 2, स्विचबोर्ड में स्पार्किंग ₹149/बोर्ड. 11 s: circle 3, फ्लश टैंक (बाहर वाला PVC) ₹179.
   End: "तीनों एक ही विज़िट में। कम से कम बिल ₹499." Then WhatsApp 74550 37397.

B. बिल का मीटर (running total in a WhatsApp list)
   Why: a number that keeps climbing leaves the total unresolved (the escalation structure G liked on 11 Dec, applied to a bill instead of a tank).
   नल लीक ₹99 → एंगल वाल्व ₹149 → पंखे की आवाज़ ₹199 → स्विच बदलना ₹99 = ₹546 (labour). "इसमें से ₹99 बुकिंग में, बाक़ी ₹447 काम के बाद UPI से।"
   Hook: "चार छोटे काम... कुल कितना?" Hide the total until 11 s.

C. अंदाज़ा लगाइए (guess the rate)
   Why: a 3-2-1 countdown before each answer; the next question starts before the viewer can leave.
   पंखा डगमगाता है (₹199) → गीज़र गरम नहीं करता, जाँच व छोटी मरम्मत (₹249) → छत की टंकी 501-1,000 ली. (₹649). Hook: "इसे ठीक कराने का रेट बताइए... 3, 2, 1".

D. पहले "बाद" की झलक (after first, then before)
   Why: a 0.5 s glimpse of the finished result raises "how did it get there?".
   0-0.5 s: neat switchboard. Hard cut to a sparking board: "ये ऐसा कैसे हुआ ठीक?" Steps revealed one at a time; rate ₹149/बोर्ड at the end. Label चित्रण.

E. शर्मा जी, भाग 2 (two-part story, follows Reel 10)
   Why: an unfinished story; part 1 ends on a question answered in the next Reel (only publish part 1 if part 2 is ready).
   "नल तो ठीक हुआ... पर ये दूसरी आवाज़ कहाँ से आ रही है?" → फ्लश टैंक मरम्मत, बाहर वाला PVC (₹179).

Checked against Reels 5-10 (school rush, winter geyser, phone-book plumbers, baraat plumber, tank depth counter, news channel): none used a spot-the-fault task, a running total or a guess game. B's ticking list is close to the checklists in Reels 8 and 10, so lead with the hidden total.

Trend pages read: https://insights.vaizle.com/instagram-reel-trends/ , https://newengen.com/insights/instagram-trends/ , https://slidycreator.com/blog/instagram-reel-trends-2026/ , https://www.truefan.ai/blogs/instagram-reels-hooks-india , https://www.buzzincontent.com/insight/punch-to-spotify-wrapped-up-10-instagram-trends-that-kept-india-scrolling-in-2026-12898134 , https://www.biondocreative.com/2026/09/video-marketing-for-home-service-businesses-how-to-get-more-jobs-with-simple-videos/

### 2. Canva and Adobe Express
Gmail: no Canva or Adobe email matched in the last 8 days.
| Feature | Covered by current plans? | Action |
|---|---|---|
| Canva Cora, AI assistant (announced 8 Dec) | Canva Help says Free, Pro and Business, rolling out gradually; it says this account does not show it yet | Not tried. Check again next week |
| Adobe Express "Make highlight reels" (December; beat-timed cuts) | Plan and credit cost not stated | Not tried: the workspace cannot upload to Adobe storage (at.adobe.com blocked). Do not rely on it until the credit cost is known |
| Adobe Express "Document to video" (beta) | Plan and credit cost not stated | Not useful for Reels yet |
No feature was confirmed as needing a paid upgrade. Nothing bought, no plan changed, no AI credits used by this run.
Sources: https://techcrunch.com/2026/12/08/canva-launches-cora-a-new-ai-assistant-after-layoffs-and-slowing-growth/ , https://helpx.adobe.com/express/web/whats-new/whats-new.html (December items read through a summary)

### 3. Free Hindi voices
Current rotation stays: Kokoro hm_psi, hf_alpha, hm_omega, hf_beta - Apache-2.0, https://huggingface.co/hexgrad/Kokoro-82M (the voice-data notes on the model card were not re-read this run).
Candidate (not added): Mithi v1 Flash, voices satvik (male) and charvi (female) - weights Apache-2.0, https://huggingface.co/Oomni/mithi-v1-flash . Card lists its components as Apache-2.0/MIT but states NO licence for the training or voice data, so it fails "verified". Card also asks to keep licence and credits with copies of the model. Runs on CPU. (Mithi v1 Edge, same terms, 10 voices: https://huggingface.co/Oomni/mithi-v1-edge , not sampled.)
Samples: logs/voice-samples/2026-12-13/ (3 lines; line 3 with "WhatsApp" = -en and "वॉट्स ऐप" = -hi).
Machine check only (Whisper large-v3-turbo transcription; nobody has listened): Mithi satvik read WhatsApp correctly in both spellings and "499" cleanly; charvi with Latin "WhatsApp" came out "वाट्साप"; Mithi "रुपये" transcribed "रुपे". Kokoro with "वॉट्स ऐप" came out "वाट्स एप"; keep that spelling.
Rejected or not tested: indic-tiny-tts-hindi (CC-BY-4.0, needs credit, https://huggingface.co/sulabhkatiyar/indic-tiny-tts-hindi ); hinglish-tts (restricted IndicF5 weights, https://github.com/harrrshall/hinglish-tts ); Svara, Veena, IndicF5, Indic Parler (licence unclear per https://github.com/Sanyam35/hindi-voice-bench ); Vyom-TTS (MIT tag, gated, base and data terms not shown, https://huggingface.co/atx-labs/Vyom-TTS-Hindi-3B ); Futurix Hindi-TTS (MIT, data licence not stated, needs a reference clip, https://huggingface.co/Futurix-AI/Hindi-TTS ); Chatterbox Hindi (MIT, needs a reference clip, not tested, https://huggingface.co/ResembleAI/Chatterbox-Multilingual-hi ); VoxCPM2 (Apache-2.0, 5 GB, slow, not tested, https://huggingface.co/openbmb/VoxCPM2 ).

### What changed
This log created; pipeline/README.md got retention rules and current voice notes; 16 voice samples added. No publishing, ads or plan changes.
