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
 'ba': dict(t="['%Bro joined a *SATANIC class', 'with a ^BIBLE {1f62d}{1f64f}']",
  segs=[(104.40,107.70),(35.70,38.05),(40.10,43.35),(66.80,69.35),(70.60,75.30),(117.95,124.20),(134.30,138.20)],
  ev=["dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(106.56), 0))",
      "dict(k='cflash', t=et(r(35.72), 1))",
      "dict(k='flash', c='red', t=et(r(41.70), 2))",
      "dict(k='flash', c='green', t=et(r(73.68), 4))",
      "dict(k='flash', c='red', t=et(r(123.34), 5))",
      "dict(k='sfx', f='bell-miss.mp3', t=et(r(137.44), 6), db=-11, start=True)"]),
 'bs': dict(t="['%Bro got *SUED by a Satanist', 'and still went ^BACK {1f62d}{1f64f}']",
  segs=[(19.60,21.35),(78.30,81.95),(84.05,86.40),(86.85,91.30),(104.85,109.00),(110.30,114.35),(114.30,117.80),(121.30,123.80)],
  ev=["dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='sfx', f='vine-boom.mp3', t=et(r(20.00), 0), db=-12, start=True)",
      "dict(k='flash', c='red', t=et(r(78.99), 1))",
      "dict(k='cflash', t=et(r(84.07), 2))",
      "dict(k='flash', c='red', t=et(r(108.53), 4))",
      "dict(k='flash', c='green', t=et(r(112.72), 5))",
      "dict(k='sfx', f='vine-boom.mp3', t=et(r(122.60), 7), db=-11, start=True)"]),
 'vm': dict(t="['%Bro put *MEAT on a', '^VEGAN livestream {1f62d}{1f64f}']",
  segs=[(92.00,95.85),(23.30,26.10),(50.60,53.95),(59.80,63.30),(64.10,65.25),(72.20,76.10),(78.95,82.45),(88.30,90.25),(111.80,114.20)],
  ev=["dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(95.22), 0))",
      "dict(k='cflash', t=et(r(23.32), 1))",
      "dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(r(25.52), 1), db=-12, start=True)",
      "dict(k='flash', c='red', t=et(r(53.06), 2))",
      "dict(k='sfx', f='shock sfx.mp3', t=et(r(64.18), 4), db=-12, start=True)",
      "dict(k='flash', c='green', t=et(r(75.62), 5))",
      "dict(k='sfx', f='bell-miss.mp3', t=et(r(112.60), 8), db=-11, start=True)"]),
 'bd': dict(t="['%Bro joined a ^SPIRITUAL circle', 'and said *THIS {1f62d}{1f64f}']",
  segs=[(93.70,95.60),(68.00,71.55),(73.00,80.85),(83.60,88.05),(97.90,101.95),(104.05,106.75)],
  ev=["dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(94.97), 0))",
      "dict(k='cflash', t=et(r(68.02), 1))",
      "dict(k='flash', c='green', t=et(r(75.23), 2))",
      "dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(r(80.15), 2), db=-12, start=True)",
      "dict(k='flash', c='red', t=et(r(98.95), 4))",
      "dict(k='sfx', f='shock sfx.mp3', t=et(r(105.35), 5), db=-11, start=True)"]),
}
for n, d in P.items():
    segs = ''.join(f"    dict(s0=r({a:.2f}), s1=r({b:.2f}), cams=[(r({a:.2f}), (960, 467, 935), 0)]),\n" for a, b in d['segs'])
    ev = ''.join(f"        {e},\n" for e in d['ev'])
    open(f'specs/{n}.py', 'w').write(H.format(n=n, t=d['t']) + 'SEGS = [\n' + segs + ']\ndef events(et):\n    return [\n' + ev + '    ]\n')
    print(n, round(sum(b - a for a, b in d['segs']) / 1.05, 1), 's')
