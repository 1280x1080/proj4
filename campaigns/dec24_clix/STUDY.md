# Clix rigged the game (user's own flow, 2026-12-24)
Flow: offers the ref $1,000 credit -> The Professor "clean game, no cheating" -> 1v1, faked out -> cut + zoom on his face (slow-mo 0.3x, red flash + fah) -> ball goes in -> "I don't think the ref can save me" -> "show me a move" -> dunked on (red flash + fah) -> "did I just get dunked, bro?" "yeah you did" -> handshake.
Source: Dec 9 stream, 0:53:20, 0:53:32, 0:54:52 to 0:55:07, 1:16:12, 1:16:26, 1:16:35 to 1:16:41. 21.9 s.
Build: `bash specs/slow.sh HQ_DIR` (S.mkv = slow-mo face, X.mkv = ending with the next sentence muted), `python3 specs/build.py specs/rg.py`, then camp.py.
Lessons:
- A face that shows for only 0.4 s after a fake-out: play it at 0.3x with the sound at normal speed, so the zoom can be seen after the red flash.
- The last sound needs 0.4 s of video after it: hold the reaction and mute the next sentence.
- `impostor-sus` gets loud 0.8 s after its start, too late for a fast cut. Use `shock sfx`.
- Version 2 (user): green flash + kaching on "credit", green flash + ding when The Professor comes into view (clip starts 0.5 s earlier, Clix's back hides him, then he steps aside), green flash + kaching when his shot goes in (rim camera).
- Version 3 (user): Night-view Color + Sharpen Edges on the picture (`FILTER = 'nightview'` in the spec), under text, logo and colour flashes. The filter darkens, so dark footage needs a light lift first (`GRADE g=1.3`), and compressed stream footage needs cleaning before the sharpening (`PRE` = deblock + hqdn3d in build.py), else the compression squares show.
- Version 4 (user): "I don't think the ref can save ME": red flash + fah on "me" and his smile after it in 0.35x slow-mo (Y.mkv in slow.sh), so there is time for it. Riser under the dunk, it ends on the first frame of the red flash. 22.9 s.
