DUR = 12.0; SONG_START = 40.35; DROP = 4.0; GLITCH = True
G = (245, 184, 0, 255); Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=66, y=322, segs=[('Their ', Wt), ('success', G), (':', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=66, y=322, segs=[('Our ', Wt), ('success', G), (':', Wt)])]
CLIPS = [
 dict(start=0.0, src='a6', t0=0.3, crop=(0.5, 0.42, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.0, src='a6', t0=5.6, crop=(0.5, 0.45, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.0, src='b5', t0=772.1, crop=(0.5, 0.5, 0.78), parts=[(1.2, 1.0, 'warm'), (None, 0.5, 'warm')]),
 dict(start=6.62, inset=True, src='b4', t0=174.6, crop=(0.5, 0.5, 1.0), parts=[(1.0, 1.0, 'warm'), (None, 0.5, 'warm')]),
 dict(start=8.73, inset=True, src='b5', t0=84.2, crop=(0.42, 0.5, 1.0), parts=[(0.6, 1.0, 'warm'), (None, 0.5, 'warm')]),
 dict(start=10.04, inset=True, src='b3', t0=478.2, crop=(0.5, 0.5, 1.0), parts=[(0.9, 1.0, 'warm'), (None, 0.5, 'warm')]),
]
STILLS=[0.1,1.0,2.5,3.9,4.1,6.0,6.7,6.8,7.5,8.9,9.6,10.1,11.0,11.8]
