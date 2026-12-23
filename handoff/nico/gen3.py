import re
P = {
 'nt': dict(segs=[(659.60,661.70),(680.95,683.35),(591.50,595.05),(558.00,560.80),(605.95,609.40),(638.80,641.05),(648.00,650.95),(653.60,655.15),(670.50,673.80),(662.90,664.80)],
  ev=["dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(682.11), 1))",
      "dict(k='cflash', t=et(r(591.52), 2))",
      "dict(k='flash', c='green', t=et(r(593.19), 2))",
      "dict(k='sfx', f='money sfx.mp3', t=et(r(594.51), 2), db=-12, start=True)",
      "dict(k='flash', c='green', t=et(r(609.03), 4))",
      "dict(k='sfx', f='akward sfx.mp3', t=et(r(648.56), 6), db=-12, start=True)",
      "dict(k='flash', c='red', t=et(r(671.93), 8))",
      "dict(k='sfx', f='vine-boom.mp3', t=et(r(664.19), 9), db=-11, start=True)"]),
 'nj': dict(segs=[(1524.25,1528.95),(1401.90,1404.25),(1458.25,1460.75),(1496.55,1499.60),(1500.85,1505.60),(1505.70,1509.25),(1518.10,1520.50),(1566.75,1569.75)],
  ev=["dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(1527.62), 0))",
      "dict(k='cflash', t=et(r(1401.92), 1))",
      "dict(k='flash', c='red', t=et(r(1498.72), 3))",
      "dict(k='sfx', f='vine-boom.mp3', t=et(r(1508.00), 5), db=-11, start=True)",
      "dict(k='flash', c='green', t=et(r(1519.76), 6))",
      "dict(k='flash', c='red', t=et(r(1568.44), 7))"]),
 'ng': dict(segs=[(1048.35,1050.35),(129.90,131.60),(136.25,138.70),(144.00,147.15),(151.85,152.50),(891.85,892.40),(896.50,899.30),(917.95,920.95),(952.45,954.50),(982.05,983.65),(1039.35,1040.75),(1055.30,1058.15)],
  ev=["dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(1049.70), 0))",
      "dict(k='cflash', t=et(r(129.92), 1))",
      "dict(k='flash', c='green', t=et(r(146.81), 3))",
      "dict(k='sfx', f='money sfx.mp3', t=et(r(152.10), 4), db=-12, start=True)",
      "dict(k='cflash', t=et(r(891.87), 5))",
      "dict(k='sfx', f='vine-boom.mp3', t=et(r(953.40), 8), db=-11, start=True)",
      "dict(k='flash', c='red', t=et(r(982.72), 9))",
      "dict(k='flash', c='green', t=et(r(1039.62), 10))",
      "dict(k='sfx', f='bell-miss.mp3', t=et(r(1057.20), 11), db=-11, start=True)"]),
 'nz': dict(segs=[(729.40,731.85),(732.40,735.00),(712.00,713.10),(713.80,717.50),(719.60,720.75),(724.05,725.65),(727.40,728.85),(756.50,761.40),(762.55,769.45)],
  ev=["dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True)",
      "dict(k='flash', c='red', t=et(r(731.26), 0))",
      "dict(k='sfx', f='windows-error-sound_9PcNR0C.mp3', t=et(r(733.20), 1), db=-12, start=True)",
      "dict(k='cflash', t=et(r(712.02), 2))",
      "dict(k='flash', c='red', t=et(r(716.84), 3))",
      "dict(k='sfx', f='huh sfx.mp3', t=et(r(720.44), 4), db=-12, start=True)",
      "dict(k='sfx', f='shock sfx.mp3', t=et(r(728.18), 6), db=-12, start=True)",
      "dict(k='cflash', t=et(r(756.52), 7))",
      "dict(k='flash', c='green', t=et(r(760.36), 7))",
      "dict(k='sfx', f='vine-boom.mp3', t=et(r(768.62), 8), db=-11, start=True)"]),
}
for n, d in P.items():
    s = open(f'v3old/{n}.py').read()
    head = s[:s.index('SEGS = [')]
    segs = ''.join(f"    dict(s0=r({a:.2f}), s1=r({b:.2f}), cams=[(r({a:.2f}), (960, 467, 935), 0)]),\n" for a, b in d['segs'])
    ev = ''.join(f"        {e},\n" for e in d['ev'])
    open(f'specs/{n}.py', 'w').write(head + 'SEGS = [\n' + segs + ']\ndef events(et):\n    return [\n' + ev + '    ]\n')
    tot = sum(b - a for a, b in d['segs']) / 1.05
    print(n, round(tot, 1), 's')
