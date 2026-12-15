"""Gentle Monster x Coreboys clip renderer (ClipFarm brief, refs style).
9:16 1080x1920 black canvas; approved on-screen line (white, black outline) in the top band;
stream clip cropped 4:5 (no chat / platform logos / sub counter) below it; word-by-word stream captions
(Luckiest Guy, colour cycle, black outline) + *ACTION* labels.  30 fps, -14 LUFS.
usage: gm.py spec.py out.mp4"""
import json, subprocess, sys, os
FONTS = '/home/user/ref-texts/public/fonts/luckiestguy'
TF = '/tmp/claude-0/s/873993270388/scratchpad/c5/fonts'
spec = {}; exec(open(sys.argv[1]).read(), spec)
OUT = sys.argv[2]
SRC = spec['SRC']; WORDS = json.load(open(spec['WORDS']))
FIX = spec.get('FIX', {}); SEGS = spec['SEGS']
VY = 300; VW, VH = 1080, 1350   # video box
words = [w for s in WORDS for w in s['w']]

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return '%d:%02d:%05.2f' % (h, m, s)

# ---- build timeline ----
events = []; t = 0.0; fparts = []; aparts = []
COLS = ['&H00FFFFFF', '&H0000F0FF', '&H0050FF5A', '&H00FFE000']
ci = 0
for i, sg in enumerate(SEGS):
    a, b = sg['a'], sg['b']; d = b - a
    x0 = sg.get('x', spec.get('X', 500)); z = sg.get('z', 1.0)
    cw = 864 / z; ch = 1080 / z; cx = x0 + (864 - cw) / 2; cy = sg.get('y', (1080 - ch) / 2)
    fparts.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,crop={cw:.0f}:{ch:.0f}:{cx:.0f}:{cy:.0f},scale={VW}:{VH}:flags=lanczos,setsar=1[v{i}]")
    aparts.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[a{i}]")
    if not sg.get('nocaps'):
        ws = [w for w in words if w[0] >= a - 0.05 and w[0] < b - 0.05]
        for k, w in enumerate(ws):
            st = t + max(0, w[0] - a); en = t + min(d, (ws[k + 1][0] - a) if k + 1 < len(ws) else d)
            txt = w[2].upper().strip(',.?!')
            events.append((st, en, txt))
    for (at, du, txt) in sg.get('act', []):
        events.append((t + at, t + at + du, '#' + txt))
    t += d
TOTAL = t
# phrase fixes on the word stream (multi-word -> single replaced across words)
for k, v in FIX.items():
    ks = k.split(); n = len(ks)
    i = 0
    while i <= len(events) - n:
        if [e[2] for e in events[i:i + n]] == ks:
            vs = v.split()
            new = []
            for j, vv in enumerate(vs):
                src = events[i + min(j, n - 1)]
                new.append((src[0], events[i + n - 1][1] if j == len(vs) - 1 else src[1], vv))
            # spread evenly over the original span
            s0, s1 = events[i][0], events[i + n - 1][1]
            step = (s1 - s0) / len(vs)
            new = [(s0 + j * step, s0 + (j + 1) * step, vv) for j, vv in enumerate(vs)]
            events[i:i + n] = new; i += len(vs)
        else:
            i += 1

ass = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', 'WrapStyle: 0', '',
       '[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       'Style: W,Luckiest Guy,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,7,4,5,40,40,0,1',
       'Style: A,Luckiest Guy,82,&H0050FF5A,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,6,4,5,40,40,0,1',
       'Style: T,Capcut Montserrat,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,5,0,8,60,60,120,1',
       '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
title = spec['TITLE']
ass.append(f'Dialogue: 2,{ts(0)},{ts(TOTAL)},T,,0,0,0,,{title}')
CAPY = VY + int(VH * 0.70); ACTY = VY + int(VH * 0.83)
for st, en, txt in events:
    if en - st < 0.03: continue
    if txt.startswith('#'):
        ass.append(f'Dialogue: 1,{ts(st)},{ts(en)},A,,0,0,0,,{{\\pos(540,{ACTY})\\fad(60,60)}}{txt[1:]}')
    else:
        col = COLS[ci % len(COLS)]; ci += 1
        ass.append(f'Dialogue: 1,{ts(st)},{ts(en)},W,,0,0,0,,{{\\pos(540,{CAPY})\\1c{col}\\fscx70\\fscy70\\t(0,80,\\fscx100\\fscy100)}}{txt}')
open(OUT + '.ass', 'w').write('\n'.join(ass) + '\n')

n = len(SEGS)
fc = ';'.join(fparts + aparts)
fc += ';' + ''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[vc][ac]'
fc += f';color=c=black:s=1080x1920:r=30:d={TOTAL:.3f}[bg];[bg][vc]overlay=0:{VY}:shortest=1,ass={OUT}.ass:fontsdir={TF}[vo]'
fc += ';[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]'
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-filter_complex', fc, '-map', '[vo]', '-map', '[ao]', '-r', '30',
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-g', '30', '-c:a', 'aac', '-b:a', '192k',
       '-movflags', '+faststart', OUT]
subprocess.run(cmd, check=True)
print('%s %.2fs' % (OUT, TOTAL))
# exact -14 LUFS: measure, then gain + limiter (video copied)
import re
o = subprocess.run(['ffmpeg', '-i', OUT, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
tmp = OUT + '.tmp.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT, '-c:v', 'copy', '-af', f'volume={-14 - I:.2f}dB,alimiter=limit=0.89:level=false',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], check=True)
os.replace(tmp, OUT)
