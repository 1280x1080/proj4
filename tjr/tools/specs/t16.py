SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.0; DROP = 4.35
Wt = (255, 255, 255, 255); Gd = (245, 182, 40, 255)
F = 'SF-Pro-Display-Bold.otf'
TEXT_PRE = [dict(font=F, size=66, y=322, segs=[('What they\'re ', Wt), ('chasing', Gd), (':', Wt)])]
TEXT_POST = [dict(font=F, size=66, y=322, segs=[('What we\'re ', Wt), ('chasing', Gd), (':', Wt)])]
CLIPS = [
 dict(start=0.0, src='a5', t0=1.0, crop=(0.5, 0.75, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.5, src='a2', t0=2.0, crop=(0.5, 0.75, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=3.0, src='a9', t0=0.0, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.35, src='b3', t0=8.0, parts=[(None, 1.0, 'warm')]),
 dict(start=5.67, full=5.89, inset=True, src='b2', t0=160.0, parts=[(None, 1.0, 'warm')]),
 dict(start=6.98, src='b5', t0=936.0, parts=[(None, 1.0, 'warm')]),
 dict(start=9.08, full=9.29, inset=True, src='b2', t0=584.0, parts=[(None, 1.0, 'warm')]),
 dict(start=10.39, src='b3', t0=488.0, parts=[(None, 1.0, 'warm')]),
]
