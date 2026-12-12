SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.0; DROP = 4.35; GLITCH = True
G = (245, 184, 0, 255); Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=66, y=322, segs=[('Their ', Wt), ('success', G), (':', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=66, y=322, segs=[('Our ', Wt), ('success', G), (':', Wt)])]
# square (next clip small over the previous one on the 2nd laser zap, direct cut to full on the 3rd zap)
# -> normal hard cut on the single laser hit -> square -> normal cut
CLIPS = [
 dict(start=0.0, src='a6', t0=0.3, crop=(0.5, 0.42, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.2, src='a6', t0=6.5, crop=(0.5, 0.45, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.35, src='b5', t0=772.1, crop=(0.5, 0.5, 0.78), parts=[(None, 1.0, 'warm')]),
 dict(start=5.67, full=5.89, inset=True, src='b4', t0=0.0, parts=[(None, 1.0, 'warm')]),
 dict(start=6.98, src='b5', t0=277.2, crop=(0.55, 0.5, 1.0), parts=[(None, 1.0, 'warm')]),
 dict(start=9.08, full=9.29, inset=True, src='b4', t0=180.4, parts=[(None, 1.0, 'warm')]),
 dict(start=10.39, src='b3', t0=478.2, parts=[(None, 1.0, 'warm')]),
]
STILLS=[0.5,3.0,4.4,5.6,5.75,6.0,7.0,8.5,9.15,9.5,10.5,11.7]
