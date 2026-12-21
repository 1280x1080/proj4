H = """S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/{n}.mkv'; WORDS = S + '/nico/clips/{n}.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = {t}
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {{}}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
"""

P = {
 'gl': dict(t="['%Bro whacked a *TURKEY', 'for a ^VEGAN class {1f62d}{1f64f}']",
  segs=[(49.70,52.40),(11.55,13.45),(20.50,23.30),(24.55,27.50),(31.15,32.35),(36.80,39.30),(42.10,52.40)],
  ev=["dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(51.98), 0))",
      "dict(k='cflash', t=et(r(11.57), 1))",
      "dict(k='ipop', img='an iq too high.jpeg', t=et(r(23.00), 2), ax=0.0, sfx='vine-boom.mp3')",
      "dict(k='flash', c='red', t=et(r(38.32), 5))",
      "dict(k='flash', c='red', t=et(r(48.28), 6))",
      "dict(k='ipop', img='patrick star water jug head.jpeg', t=et(r(50.68), 6), sfx='windows-error-sound_9PcNR0C.mp3')"]),
 'ft': dict(t="['%Bro got blamed for', 'asking for *THIS {1f62d}{1f64f}']",
  segs=[(35.70,37.75),(13.40,17.60),(19.95,25.10),(25.20,26.00),(27.00,28.40),(31.00,34.10),(34.15,41.40)],
  ev=["dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(37.54), 0))",
      "dict(k='cflash', t=et(r(13.42), 1))",
      "dict(k='flash', c='red', t=et(r(17.24), 1))",
      "dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(24.50), 2), sfx='shock sfx.mp3')",
      "dict(k='flash', c='red', t=et(r(34.96), 6))",
      "dict(k='flash', c='green', t=et(r(38.34), 6))",
      "dict(k='ipop', img='absolute cinema.jpeg', t=et(r(40.18), 6), sfx='vine-boom.mp3')"]),
 'pr': dict(t="['%Bro said his name was', '*THIS in a ^pronoun class {1f62d}{1f64f}']",
  segs=[(96.60,100.60),(16.55,22.40),(26.85,29.30),(30.15,35.70),(88.70,92.40),(101.50,105.95)],
  ev=["dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(99.40), 0))",
      "dict(k='cflash', t=et(r(16.57), 1))",
      "dict(k='ipop', img='an iq too high.jpeg', t=et(r(19.70), 1), ax=0.0, sfx='vine-boom.mp3')",
      "dict(k='flash', c='green', t=et(r(28.12), 2))",
      "dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(35.50), 3), sfx='shock sfx.mp3')",
      "dict(k='flash', c='green', t=et(r(91.88), 4))",
      "dict(k='ipop', img='absolute cinema.jpeg', t=et(r(104.72), 5), sfx='vine-boom.mp3')"]),
 'hj': dict(t="['%Bro made her *SNAP in', 'a ^Zoom meeting {1f62d}{1f64f}']",
  segs=[(123.85,126.90),(17.25,18.30),(20.55,24.30),(63.25,65.85),(66.00,66.95),(79.00,83.50),(98.30,100.15),(115.30,122.10)],
  ev=["dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(126.28), 0))",
      "dict(k='cflash', t=et(r(17.27), 1))",
      "dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(22.90), 2), sfx='shock sfx.mp3')",
      "dict(k='flash', c='red', t=et(r(66.48), 4))",
      "dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(98.30), 6), sfx='vine-boom.mp3')",
      "dict(k='flash', c='red', t=et(r(118.60), 7))"]),
}
for n, d in P.items():
    segs = ''.join(f"    dict(s0=r({a:.2f}), s1=r({b:.2f}), cams=[(r({a:.2f}), (960, 467, 935), 0)]),\n" for a, b in d['segs'])
    ev = ''.join(f"        {e},\n" for e in d['ev'])
    open(f'specs/{n}.py', 'w').write(H.format(n=n, t=d['t']) + 'SEGS = [\n' + segs + ']\ndef events(et):\n    return [\n' + ev + '    ]\n')
    print(n, round(sum(b - a for a, b in d['segs']) / 1.05, 1), 's')
