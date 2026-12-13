SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 11.0; SONG_START = 41.0; DROP = 3.35
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='SF-Pro-Display-Bold.otf', size=62, y=322, segs=[('Their 2027 plans:', Wt)])]
TEXT_POST = [dict(font='SF-Pro-Display-Bold.otf', size=62, y=322, segs=[('Our 2027 plans:', Wt)])]
CLIPS = [
 dict(start=0.0, src='a3', t0=4.0, crop=(0.5, 0.5, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.7, src='a6', t0=9.5, crop=(0.5, 0.42, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=3.35, src='b3', t0=488.0, parts=[(None, 1.0, 'warm')]),
 dict(start=4.67, full=4.89, inset=True, src='b2', t0=280.0, parts=[(None, 1.0, 'warm')]),
 dict(start=5.98, src='b3', t0=584.0, parts=[(None, 1.0, 'warm')]),
 dict(start=8.08, full=8.29, inset=True, src='b2', t0=120.0, parts=[(None, 1.0, 'warm')]),
 dict(start=9.39, src='b3', t0=568.0, parts=[(None, 1.0, 'warm')]),
]
STILLS=[0.5,2.5,3.6,4.7,5.0,6.5,8.1,8.5,10.0]
