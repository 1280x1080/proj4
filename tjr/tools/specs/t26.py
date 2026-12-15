SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.35; DROP = 4.0
Wt = (255, 255, 255, 255); Gd = (245, 182, 40, 255)
F = 'SF-Pro-Display-Bold.otf'
TEXT_PRE = [dict(font=F, size=66, y=322, segs=[('Them living for the ', Wt), ('weekend', Gd), (':', Wt)])]
TEXT_POST = [dict(font=F, size=66, y=322, segs=[('Me and bro ', Wt), ('every day', Gd), (':', Wt)])]
CLIPS = [
 dict(start=0.0, src='a4', t0=5.0, crop=(0.5, 0.6, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.3, src='a2', t0=14.0, crop=(0.5, 0.75, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.6, src='a5', t0=7.0, crop=(0.5, 0.75, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.0, src='b3', t0=8.0, parts=[(None, 1.0, 'warm')]),
 dict(start=5.32, full=5.54, inset=True, src='b2', t0=120.0, parts=[(None, 1.0, 'warm')]),
 dict(start=6.63, src='b3', t0=568.0, parts=[(None, 1.0, 'warm')]),
 dict(start=8.73, full=8.94, inset=True, src='b5', t0=776.0, parts=[(None, 1.0, 'warm')]),
 dict(start=10.04, src='b1', t0=168.0, parts=[(None, 1.0, 'warm')]),
]
