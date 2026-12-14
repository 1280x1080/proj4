SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.35; DROP = 4.0
Wt = (255, 255, 255, 255); Gd = (245, 182, 40, 255)
F = 'SF-Pro-Display-Bold.otf'
TEXT_PRE = [dict(font=F, size=66, y=322, segs=[('Them waiting for ', Wt), ('GTA 6', Gd), (':', Wt)])]
TEXT_POST = [dict(font=F, size=62, y=322, segs=[('Me and bro already ', Wt), ('living it', Gd), (':', Wt)])]
CLIPS = [
 dict(start=0.0, src='a9', t0=0.0, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.3, src='a5', t0=5.0, crop=(0.5, 0.75, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.6, src='a2', t0=11.0, crop=(0.5, 0.75, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.0, src='b4', t0=201.6, parts=[(None, 1.0, 'warm')]),
 dict(start=5.32, full=5.54, inset=True, src='b2', t0=280.0, parts=[(None, 1.0, 'warm')]),
 dict(start=6.63, src='b5', t0=936.0, parts=[(None, 1.0, 'warm')]),
 dict(start=8.73, full=8.94, inset=True, src='b3', t0=8.0, parts=[(None, 1.0, 'warm')]),
 dict(start=10.04, src='b2', t0=120.0, parts=[(None, 1.0, 'warm')]),
]
