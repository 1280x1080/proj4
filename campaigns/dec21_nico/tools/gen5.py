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
      "dict(k='ipop', img='an iq too high.jpeg', t=et(r(23.00), 2), ax=0.0, sfx='vine-boom.mp3', db=-10)",
      "dict(k='flash', c='red', t=et(r(38.32), 5))",
      "dict(k='flash', c='red', t=et(r(48.28), 6))",
      "dict(k='ipop', img='patrick star water jug head.jpeg', t=et(r(50.68), 6), sfx='windows-error-sound_9PcNR0C.mp3', db=-9)"]),
 'ft': dict(t="['%Bro got blamed for', 'asking for *THIS {1f62d}{1f64f}']",
  segs=[(35.70,37.75),(13.40,17.60),(19.95,25.10),(25.20,26.00),(27.00,28.40),(31.00,34.10),(34.15,41.40)],
  ev=["dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(37.54), 0))",
      "dict(k='cflash', t=et(r(13.42), 1))",
      "dict(k='flash', c='red', t=et(r(17.24), 1))",
      "dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(24.50), 2), sfx='shock sfx.mp3', db=-9)",
      "dict(k='flash', c='red', t=et(r(34.96), 6))",
      "dict(k='flash', c='green', t=et(r(38.34), 6))",
      "dict(k='ipop', img='absolute cinema.jpeg', t=et(r(40.18), 6), sfx='vine-boom.mp3', db=-10)"]),
 'pr': dict(t="['%Bro said his name was', '*THIS in a ^pronoun class {1f62d}{1f64f}']",
  segs=[(96.60,100.60),(16.55,22.40),(26.85,29.30),(30.15,35.70),(88.70,92.40),(101.50,105.95)],
  ev=["dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(99.40), 0))",
      "dict(k='cflash', t=et(r(16.57), 1))",
      "dict(k='ipop', img='an iq too high.jpeg', t=et(r(19.70), 1), ax=0.0, sfx='vine-boom.mp3', db=-10)",
      "dict(k='flash', c='green', t=et(r(28.12), 2))",
      "dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(35.50), 3), sfx='shock sfx.mp3', db=-9)",
      "dict(k='flash', c='green', t=et(r(91.88), 4))",
      "dict(k='ipop', img='absolute cinema.jpeg', t=et(r(104.72), 5), sfx='vine-boom.mp3', db=-10)"]),
 'an': dict(t="['%Bro stole her *NAME', 'in a ^Zoom class {1f62d}{1f64f}']",
  segs=[(64.85,67.30),(22.30,25.25),(29.35,32.25),(32.44,34.85),(43.05,44.00),(56.30,58.85),(61.50,64.30),(64.85,67.30),(68.90,71.45)],
  ev=["dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(67.04), 0))",
      "dict(k='cflash', t=et(r(22.32), 1))",
      "dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(31.62), 2), sfx='shock sfx.mp3', db=-9)",
      "dict(k='flash', c='green', t=et(r(43.92), 4))",
      "dict(k='flash', c='red', t=et(r(64.06), 6))",
      "dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(67.04), 7), sfx='vine-boom.mp3', db=-10)"]),
}
for n, d in P.items():
    segs = ''.join(f"    dict(s0=r({a:.2f}), s1=r({b:.2f}), cams=[(r({a:.2f}), (960, 467, 935), 0)]),\n" for a, b in d['segs'])
    ev = ''.join(f"        {e},\n" for e in d['ev'])
    open(f'specs/{n}.py', 'w').write(H.format(n=n, t=d['t']) + 'SEGS = [\n' + segs + ']\ndef events(et):\n    return [\n' + ev + '    ]\n')
    print(n, round(sum(b - a for a, b in d['segs']) / 1.05, 1), 's')
