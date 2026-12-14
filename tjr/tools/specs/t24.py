SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.0; DROP = 4.35
Wt = (255, 255, 255, 255); Gd = (245, 182, 40, 255)
F = 'SF-Pro-Display-Bold.otf'
TEXT_PRE = [dict(font=F, size=66, y=322, segs=[('Them at a ', Wt), ('GTA 6', Gd), (' car meet:', Wt)])]
TEXT_POST = [dict(font=F, size=60, y=322, segs=[('Me and bro in real life ', Wt), ('Vice City', Gd), (':', Wt)])]
CLIPS = [
 dict(start=0.0, src='a7', t0=0.3, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.4, src='a7', t0=6.5, crop=(0.5, 0.72, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.9, src='a9', t0=6.5, crop=(0.5, 0.72, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.35, src='b4', t0=203.0, parts=[(None, 1.0, 'warm')]),
 dict(start=5.67, full=5.89, inset=True, src='b2', t0=160.0, parts=[(None, 1.0, 'warm')]),
 dict(start=6.98, src='b5', t0=32.0, parts=[(None, 1.0, 'warm')]),
 dict(start=9.08, full=9.29, inset=True, src='b2', t0=584.0, parts=[(None, 1.0, 'warm')]),
 dict(start=10.39, src='b3', t0=568.0, parts=[(None, 1.0, 'warm')]),
]
