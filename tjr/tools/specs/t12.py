SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.35; DROP = 4.0
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='SF-Pro-Display-Bold.otf', size=62, y=322, segs=[('Their dream weekend:', Wt)])]
TEXT_POST = [dict(font='SF-Pro-Display-Bold.otf', size=62, y=322, segs=[('Our dream weekend:', Wt)])]
CLIPS = [
 dict(start=0.0, src='a1', t0=12.4, crop=(0.5, 0.4, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.0, src='a10', t0=4.0, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.0, src='b1', t0=168.0, parts=[(None, 1.0, 'warm')]),
 dict(start=5.32, full=5.54, inset=True, src='b2', t0=584.0, parts=[(None, 1.0, 'warm')]),
 dict(start=6.63, src='b3', t0=168.0, parts=[(None, 1.0, 'warm')]),
 dict(start=8.73, full=8.94, inset=True, src='b2', t0=160.0, parts=[(None, 1.0, 'warm')]),
 dict(start=10.04, src='b3', t0=568.0, parts=[(None, 1.0, 'warm')]),
]
STILLS=[0.5,3.0,4.2,5.4,5.7,7.0,8.8,9.2,10.5]
