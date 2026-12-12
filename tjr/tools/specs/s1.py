DUR = 12.0; SONG_START = 40.35; DROP = 4.0; GLITCH = True
G = (245, 184, 0, 255); Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=66, y=322, segs=[('Their ', Wt), ('success', G), (':', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=66, y=322, segs=[('Our ', Wt), ('success', G), (':', Wt)])]
# laser clusters (song 45.67 / 49.08) -> square transition; single laser hits (46.98 / 50.39) -> hard cut
CLIPS = [
 dict(start=0.0, src='a6', t0=0.3, crop=(0.5, 0.42, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.0, src='a6', t0=5.6, crop=(0.5, 0.45, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.0, src='b5', t0=772.1, crop=(0.5, 0.5, 0.78), parts=[(None, 1.0, 'warm')]),
 dict(start=5.32, inset=True, src='b4', t0=174.6, parts=[(None, 1.0, 'warm')]),
 dict(start=6.63, src='b5', t0=84.2, crop=(0.42, 0.5, 1.0), parts=[(None, 1.0, 'warm')]),
 dict(start=8.73, inset=True, src='b4', t0=179.2, parts=[(None, 1.0, 'warm')]),
 dict(start=10.04, src='b3', t0=478.2, parts=[(None, 1.0, 'warm')]),
]
STILLS=[0.2,2.5,4.1,5.0,5.45,6.0,6.7,8.0,8.85,9.6,10.5,11.6]
