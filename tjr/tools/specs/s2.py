DUR = 11.0; SONG_START = 41.0; DROP = 3.35; GREEN_FLASH = 0.22; WHITE_FADE = (3.0,)
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=64, y=250, segs=[('The success they want:', Wt)]),
            dict(font='capcut_montserrat.ttf', size=50, y=330, segs=[('Wait for it...', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=64, y=318, segs=[('The true success:', Wt)])]
CLIPS = [
 dict(start=0.0, src='a1', t0=12.4, crop=(0.5, 0.45, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.8, src='a1', t0=14.6, crop=(0.5, 0.4, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=3.35, src='b2', t0=118.0, parts=[(None, 1.0, 'warm')]),
 dict(start=4.67, inset=True, src='b1', t0=17.0, crop=(0.5, 0.0, 0.8), parts=[(None, 1.0, 'warm')]),
 dict(start=5.98, src='b4', t0=179.2, parts=[(None, 1.0, 'warm')]),
 dict(start=8.08, inset=True, src='b3', t0=9.0, parts=[(None, 1.0, 'warm')]),
 dict(start=9.39, src='b3', t0=12.0, parts=[(None, 1.0, 'warm')]),
]
STILLS=[0.2,2.5,4.1,5.0,5.45,6.0,6.7,8.0,8.85,9.6,10.5,11.6]
