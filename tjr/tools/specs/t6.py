SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.35; DROP = 4.0
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=62, y=322, segs=[('Their 2027 goals:', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=62, y=322, segs=[('Our 2027 goals:', Wt)])]
# laser clusters (song 45.67 / 49.08) -> square transition; single laser hits (46.98 / 50.39) -> hard cut
CLIPS = [
 dict(start=0.0, src='a1', t0=0.3, crop=(0.5, 0.45, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.0, src='a1', t0=9.4, crop=(0.5, 0.45, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.0, src='b4', t0=174.6, parts=[(None, 1.0, 'warm')]),
 dict(start=5.32, full=5.54, inset=True, src='b5', t0=86.0, parts=[(None, 1.0, 'warm')]),
 dict(start=6.63, src='b3', t0=3.0, parts=[(None, 1.0, 'warm')]),
 dict(start=8.73, full=8.94, inset=True, src='b2', t0=122.3, parts=[(None, 1.0, 'warm')]),
 dict(start=10.04, src='b3', t0=10.5, parts=[(None, 1.0, 'warm')]),
]
STILLS=[5.2,5.33,5.45,5.57,5.6,5.64,5.7,8.75,8.97,9.0,9.04,9.1]
