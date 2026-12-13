SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.0; DROP = 4.35
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='SF-Pro-Display-Bold.otf', size=62, y=322, segs=[('What they call a flex:', Wt)])]
TEXT_POST = [dict(font='SF-Pro-Display-Bold.otf', size=62, y=322, segs=[('What we call a flex:', Wt)])]
CLIPS = [
 dict(start=0.0, src='a1', t0=9.4, crop=(0.5, 0.4, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.0, src='a6', t0=6.5, crop=(0.5, 0.42, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.35, src='b3', t0=8.0, parts=[(None, 1.0, 'warm')]),
 dict(start=5.67, full=5.89, inset=True, src='b5', t0=96.0, parts=[(None, 1.0, 'warm')]),
 dict(start=6.98, src='b5', t0=776.0, parts=[(None, 1.0, 'warm')]),
 dict(start=9.08, full=9.29, inset=True, src='b2', t0=280.0, parts=[(None, 1.0, 'warm')]),
 dict(start=10.39, src='b3', t0=16.0, parts=[(None, 1.0, 'warm')]),
]
