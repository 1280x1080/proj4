exec(open('gen5.py').read().split('P = {')[0])
P = {
 'bk': dict(t="['%Bro said where he was *REALLY*', 'calling in ^FROM {1f62d}{1f64f}']",
  segs=[(25.75,27.45),(4.15,8.70),(10.55,11.95),(25.75,27.45),(29.15,35.95),(40.25,44.25),(44.28,47.30),(49.30,51.95)],
  ev=["dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True)",
      "dict(k='cflash', t=et(r(4.17), 1))",
      "dict(k='flash', c='red', t=et(r(8.02), 1))",
      "dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(11.51), 2), sfx='shock sfx.mp3')",
      "dict(k='flash', c='red', t=et(r(32.86), 4))",
      "dict(k='flash', c='red', t=et(r(43.38), 5))",
      "dict(k='flash', c='green', t=et(r(46.96), 6))",
      "dict(k='ipop', img='absolute cinema.jpeg', t=et(r(50.95), 7), sfx='vine-boom.mp3')"]),
 'uf': dict(t="['%Bro got *ROASTED* by an', 'old man on ^Zoom {1f62d}{1f64f}']",
  segs=[(82.10,83.30),(6.05,11.98),(20.45,23.95),(40.50,44.50),(54.25,58.50),(74.95,83.30)],
  ev=["dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True)",
      "dict(k='cflash', t=et(r(6.07), 1))",
      "dict(k='flash', c='red', t=et(r(6.66), 1))",
      "dict(k='flash', c='red', t=et(r(20.98), 2))",
      "dict(k='ipop', img='an iq too high.jpeg', t=et(r(22.54), 2), ax=0.0, sfx='vine-boom.mp3')",
      "dict(k='flash', c='green', t=et(r(43.76), 3))",
      "dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(56.92), 4), sfx='shock sfx.mp3')",
      "dict(k='flash', c='red', t=et(r(75.02), 5))",
      "dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(82.14), 5), sfx='shock sfx.mp3')"]),
}
for n, d in P.items():
    segs = ''.join(f"    dict(s0=r({a:.2f}), s1=r({b:.2f}), cams=[(r({a:.2f}), (960, 467, 935), 0)]),\n" for a, b in d['segs'])
    ev = ''.join(f"        {e},\n" for e in d['ev'])
    open(f'specs/{n}.py', 'w').write(H.format(n=n, t=d['t']) + 'SEGS = [\n' + segs + ']\ndef events(et):\n    return [\n' + ev + '    ]\n')
    print(n, round(sum(b - a for a, b in d['segs']) / 1.05, 1), 's')
