# Set 9 (user: "another set"): 2 Clix, 1 QuarterJade campaign (Sydeon), 2 Nico, all new moments
- ij: stream 1:42:27 + dunks 1:28:44 and 1:30:10. hl: stream 2:20:03 to 2:22:38. es: Sydeon VOD 1:57:29 + 94 to 153 s. yu: c23 13:44 to 14:24. kn: c23 20:23 to 20:48.
- Mirrored: es (facecam, 2 cuts), yu (1), kn (1). Clix: none, logos in every shot.
- Lesson: hook words that come again later: sort words.json by time (es/make.py), else the cut check reads the wrong last word.
## Still free
Nico: ghost detector 24:06 c23, book club "lowkey mid" 2:47 c22, RSVP "I was Susie's plus one" 19:22 c23.
Clix: "when we were the same age" 1:40:49, breathing / PC shot 2:02:43 + 2:09:24, dunks in N at 206, 254, 295 s, Aaron Gordon talk 1:41:57.
## Lesson: check the peak BEFORE sending
ij came out at +0.7 dBFS (AAC overshoot) and was sent once like that. Always: `ffmpeg -i V -af ebur128=peak=true -f null -`, above -1: `aresample=192000,alimiter=limit=0.8:level=0,aresample=48000`.
