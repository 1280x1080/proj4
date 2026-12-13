SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.35; DROP = 4.0
Wt = (255, 255, 255, 255); Gd = (245, 182, 40, 255)
F = 'SF-Pro-Display-Bold.otf'
TEXT_PRE = [dict(font=F, size=66, y=322, segs=[('Their ', Wt), ('priorities', Gd), (':', Wt)])]
TEXT_POST = [dict(font=F, size=66, y=322, segs=[('Our ', Wt), ('priorities', Gd), (':', Wt)])]
CLIPS = [
 dict(start=0.0, src='a8', t0=1.0, crop=(0.5, 0.42, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.0, src='a7', t0=0.2, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.0, src='b5', t0=32.0, parts=[(None, 1.0, 'warm')]),
 dict(start=5.32, full=5.54, inset=True, src='b2', t0=280.0, parts=[(None, 1.0, 'warm')]),
 dict(start=6.63, src='b3', t0=584.0, parts=[(None, 1.0, 'warm')]),
 dict(start=8.73, full=8.94, inset=True, src='b5', t0=776.0, parts=[(None, 1.0, 'warm')]),
 dict(start=10.04, src='b3', t0=568.0, parts=[(None, 1.0, 'warm')]),
]
