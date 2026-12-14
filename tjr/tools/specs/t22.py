SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 11.0; SONG_START = 41.0; DROP = 3.35
Wt = (255, 255, 255, 255); Gd = (245, 182, 40, 255)
F = 'SF-Pro-Display-Bold.otf'
TEXT_PRE = [dict(font=F, size=66, y=322, segs=[('Them posing next to ', Wt), ('supercars', Gd), (':', Wt)])]
TEXT_POST = [dict(font=F, size=66, y=322, segs=[('Meanwhile ', Wt), ('me and bro', Gd), (':', Wt)])]
CLIPS = [
 dict(start=0.0, src='a7', t0=0.8, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.1, src='a7', t0=5.0, crop=(0.5, 0.72, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.2, src='a9', t0=4.0, crop=(0.5, 0.72, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=3.35, src='b2', t0=280.0, parts=[(None, 1.0, 'warm')]),
 dict(start=4.67, full=4.89, inset=True, src='b5', t0=936.0, parts=[(None, 1.0, 'warm')]),
 dict(start=5.98, src='b3', t0=584.0, parts=[(None, 1.0, 'warm')]),
 dict(start=8.08, full=8.29, inset=True, src='b5', t0=776.0, parts=[(None, 1.0, 'warm')]),
 dict(start=9.39, src='b3', t0=16.0, parts=[(None, 1.0, 'warm')]),
]
