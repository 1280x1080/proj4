SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.35; DROP = 4.0
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=62, y=322, segs=[('Their 2027 goals:', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=62, y=322, segs=[('Our 2027 goals:', Wt)])]
# square (2nd laser zap -> full on 3rd zap) -> normal cut on single laser -> square -> normal cut
CLIPS = [
 dict(start=0.0, src='a3', t0=9.0, crop=(0.5, 0.5, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.0, src='a1', t0=14.8, crop=(0.5, 0.4, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.0, src='b4', t0=179.2, parts=[(None, 1.0, 'warm')]),
 dict(start=5.32, full=5.54, inset=True, src='b5', t0=108.2, crop=(0.42, 0.5, 1.0), parts=[(None, 1.0, 'warm')]),
 dict(start=6.63, src='b3', t0=478.2, parts=[(None, 1.0, 'warm')]),
 dict(start=8.73, full=8.94, inset=True, src='b5', t0=772.1, crop=(0.5, 0.5, 0.78), parts=[(None, 1.0, 'warm')]),
 dict(start=10.04, src='b3', t0=3.0, parts=[(None, 1.0, 'warm')]),
]
STILLS=[0.5,3.0,4.2,5.4,5.6,7.0,8.5,8.8,9.5,10.2,11.0,11.8]
