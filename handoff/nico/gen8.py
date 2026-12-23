exec(open('gen5.py').read().split('P = {')[0])
P = {
 'ct': dict(t="['%Bro asked if this Zoom', 'was a *CULT and they said ^THIS {1f62d}{1f64f}']",
  segs=[(36.40,37.95),(8.30,11.98),(13.85,14.75),(16.55,17.35),(36.40,43.62),(45.60,51.42),(81.55,83.98),(87.66,89.10)],
  ev=["dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True)",
      "dict(k='cflash', t=et(r(8.32), 1))",
      "dict(k='flash', c='red', t=et(r(14.20), 2))",
      "dict(k='flash', c='red', t=et(r(36.90), 4))",
      "dict(k='ipop', img='an iq too high.jpeg', t=et(r(42.40), 4), ax=0.0, sfx='vine-boom.mp3')",
      "dict(k='flash', c='green', t=et(r(48.50), 5))",
      "dict(k='cflash', t=et(r(81.55), 6))",
      "dict(k='flash', c='red', t=et(r(88.40), 7))"]),
 'vz': dict(t="['%Bro said he lives in a city', 'that does *NOT ^EXIST {1f62d}{1f64f}']",
  segs=[(40.48,42.12),(4.05,6.92),(27.85,29.95),(30.25,36.90),(36.90,42.12),(42.12,44.98),(45.10,52.85)],
  ev=["dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True)",
      "dict(k='cflash', t=et(r(4.07), 1))",
      "dict(k='flash', c='red', t=et(r(29.46), 2))",
      "dict(k='flash', c='green', t=et(r(36.42), 3))",
      "dict(k='flash', c='red', t=et(r(40.95), 4))",
      "dict(k='cflash', t=et(r(45.12), 6))",
      "dict(k='flash', c='red', t=et(r(52.35), 6))"]),
}
for n, d in P.items():
    segs = ''.join(f"    dict(s0=r({a:.2f}), s1=r({b:.2f}), cams=[(r({a:.2f}), (960, 467, 935), 0)]),\n" for a, b in d['segs'])
    ev = ''.join(f"        {e},\n" for e in d['ev'])
    open(f'specs/{n}.py', 'w').write(H.format(n=n, t=d['t']) + 'SEGS = [\n' + segs + ']\ndef events(et):\n    return [\n' + ev + '    ]\n')
    print(n, round(sum(b - a for a, b in d['segs']) / 1.05, 1), 's')
