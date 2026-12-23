exec(open('gen5.py').read().split('P = {')[0])
P = {
 'sc': dict(t="['%Bro is *21 and joined a', '^SENIOR ^CITIZENS group {1f62d}{1f64f}']",
  segs=[(19.10,21.45),(6.84,14.20),(14.65,34.50)],
  ev=["dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True)",
      "dict(k='cflash', t=et(r(6.86), 1))",
      "dict(k='flash', c='green', t=et(r(8.44), 1))",
      "dict(k='flash', c='red', t=et(r(15.02), 2))",
      "dict(k='flash', c='red', t=et(r(20.64), 2))",
      "dict(k='flash', c='red', t=et(r(25.36), 2))",
      "dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(28.74), 2), sfx='shock sfx.mp3')",
      "dict(k='flash', c='red', t=et(r(33.02), 2))"]),
 'nv': dict(t="['%Bro was vegan for *2 *HOURS', 'and then did ^THIS {1f62d}{1f64f}']",
  segs=[(46.04,47.68),(4.30,6.15),(7.55,12.00),(12.40,14.00),(20.80,23.18),(44.78,49.50),(67.40,71.92),(74.40,76.35),(77.10,79.38),(87.78,89.45)],
  ev=["dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True)",
      "dict(k='cflash', t=et(r(4.32), 1))",
      "dict(k='flash', c='green', t=et(r(9.70), 2))",
      "dict(k='ipop', img='an iq too high.jpeg', t=et(r(11.60), 2), ax=0.0, sfx='vine-boom.mp3')",
      "dict(k='flash', c='red', t=et(r(21.88), 4))",
      "dict(k='flash', c='red', t=et(r(46.54), 5))",
      "dict(k='cflash', t=et(r(67.42), 6))",
      "dict(k='flash', c='green', t=et(r(71.16), 6))",
      "dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(75.92), 7), sfx='shock sfx.mp3')",
      "dict(k='flash', c='red', t=et(r(88.18), 9))"]),
}
for n, d in P.items():
    segs = ''.join(f"    dict(s0=r({a:.2f}), s1=r({b:.2f}), cams=[(r({a:.2f}), (960, 467, 935), 0)]),\n" for a, b in d['segs'])
    ev = ''.join(f"        {e},\n" for e in d['ev'])
    open(f'specs/{n}.py', 'w').write(H.format(n=n, t=d['t']) + 'SEGS = [\n' + segs + ']\ndef events(et):\n    return [\n' + ev + '    ]\n')
    print(n, round(sum(b - a for a, b in d['segs']) / 1.05, 1), 's')
