# Sydeon, QuarterJade & Masayoshi campaign (studied 2026-12-23)
$1 per 1k, min 10k views, max $750 per clip. TikTok, Reels, YouTube Shorts, X. Submit the link within 30 minutes of posting.

## Rules that decide the edit
- Footage only from these VODs, only these times (Twitch): Sydeon 2965361933 (34:00 to end), QuarterJade 2965352724 (45:50 to 2:35:45), Masayoshi 2965367354 (26:50 to 2:34:30).
- On-screen text must name Sydeon, QuarterJade or Masayoshi. #fortnitecreative #uefn in every caption.
- English only, no logos (we crop the game logo out), nothing negative about them / Fortnite / Epic / UEFN, no fake drama.
- AI: the brief bans AI-generated video. The user says the moderator told them it means generated footage (Higgsfield style), and that our editing is ok.

## Viral formats
| # | Length | Layout | Shape |
|---|---|---|---|
| 1 | 11.6 s | facecam top 40 %, game bottom, title on the border | asks to store brainrots, thief walks in, scream, "nice try" |
| 2 | 17.2 s | two facecams 50/50 (Sydeon top, QuarterJade bottom), title on the border | "my sister is 39", V-Bucks for every occasion |

Title: always on the border (camp.py MID), 2nd line light yellow, highlights red / lime / cyan.

## How to sync the VODs
Same moment: QuarterJade time = Sydeon time + 731.9 s, Masayoshi time = Sydeon time - 437.5 s (check with audio cross-correlation, ffmpeg copy-cuts start on a segment border).
Facecams at 1080p: Sydeon x 0-433 y 766-1080, QuarterJade x 0-417 y 465-807, Masayoshi top left. Discord names on Masayoshi's screen show who is talking (Jodi = QuarterJade).

## Music
Allowed (the brief has no music rule). Use MUSIC rel -7 on these streams: -17 came out about 20 dB under the voices and the user heard no music. Check: music 10-12 dB under the voice.
Song: Ts Pmo for both videos (user 2026-12-23).

## Hook into main video (user 2026-12-23)
Riser under the whole hook, its end = first frame of the camera flash, camera flash + its sfx covers the cut to the main video.
camp.py does the sync: `dict(k='riser', t=et(<start>, 1)), dict(k='cflash', t=et(<start>, 1))` with the same t. No colour flash inside the hook (too close to the camera flash).
Swoosh IN at 0.0 always keeps its awkward / ding sfx (CLAUDE.md), also when a riser runs under the hook.

## SFX redone with the sfx-mastery skill (2026-12-23)
Plans with a reason for every sound: `specs/sa_sfxplan.json`, `specs/sb_sfxplan.json`. Silent on purpose: normal cuts, screams, cuts with voice over them.
2026-12-23 (user): kaching instead of correct (01 at 21.3) and money (02 at 15.0), slap sfx + purple flash rgb(161, 20, 222) on the smack (01 at 18.3).
Fixed: money sfx started 1.4 s before its flash (late-peak file), Minecraft hit 0.13 s late, scream caption 0.7 s late, hook now starts on the scream.

## Lip sync fix (2026-12-23)
QuarterJade time = Sydeon time + 731.9 s was measured while Sydeon talks. While QuarterJade talks it is 0.49 s less (each hears the other late), so her lips were 0.49 s early in `2 SYDEON sister vbucks.mp4`,
and the captions "You should" came up to 1 s early (word times fixed in `specs/sb.json`). `streamer_half/B - sister vbucks (Bebas).mp4` has both fixed. Rule: `STREAMER_HALF.md` step 2 and 3.
