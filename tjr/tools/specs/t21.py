SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.0; DROP = 4.35
Wt = (255, 255, 255, 255); Gd = (245, 182, 40, 255)
F = 'SF-Pro-Display-Bold.otf'
TEXT_PRE = [dict(font=F, size=66, y=322, segs=[('Them posting the ', Wt), ('same dance', Gd), (':', Wt)])]
TEXT_POST = [dict(font=F, size=66, y=322, segs=[('Meanwhile ', Wt), ('me and bro', Gd), (':', Wt)])]
CLIPS = [
 dict(start=0.0, src='a2', t0=8.0, crop=(0.5, 0.75, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.5, src='a4', t0=2.0, crop=(0.5, 0.6, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=3.0, src='a8', t0=9.0, crop=(0.5, 0.42, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.35, src='b3', t0=568.0, parts=[(None, 1.0, 'warm')]),
 dict(start=5.67, full=5.89, inset=True, src='b5', t0=32.0, parts=[(None, 1.0, 'warm')]),
 dict(start=6.98, src='b2', t0=120.0, parts=[(None, 1.0, 'warm')]),
 dict(start=9.08, full=9.29, inset=True, src='b3', t0=8.0, parts=[(None, 1.0, 'warm')]),
 dict(start=10.39, src='b1', t0=168.0, parts=[(None, 1.0, 'warm')]),
]
