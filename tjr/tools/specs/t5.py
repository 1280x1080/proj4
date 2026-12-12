DUR = 11.0; SONG_START = 41.0; DROP = 3.35; GREEN_FLASH = 0.22; WHITE_FADE = (3.0,)
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=62, y=250, segs=[('What they call success:', Wt)]),
            dict(font='capcut_montserrat.ttf', size=50, y=330, segs=[('Wait for it...', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=62, y=318, segs=[('What we call success:', Wt)])]
CLIPS = [
 dict(start=0.0, src='a3', t0=4.0, crop=(0.5, 0.5, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.7, src='a6', t0=9.5, crop=(0.5, 0.45, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=3.35, src='b5', t0=108.2, crop=(0.42, 0.5, 1.0), parts=[(None, 1.0, 'warm')]),
 dict(start=4.67, inset=True, src='b4', t0=180.4, parts=[(None, 1.0, 'warm')]),
 dict(start=5.98, src='b5', t0=276.0, crop=(0.5, 0.5, 1.0), parts=[(None, 1.0, 'warm')]),
 dict(start=8.08, inset=True, src='b3', t0=9.0, parts=[(None, 1.0, 'warm')]),
 dict(start=9.39, src='b3', t0=480.0, parts=[(None, 1.0, 'warm')]),
]
STILLS=[0.2,2.5,3.4,4.5,4.8,5.5,6.2,7.5,8.2,9.0,9.6,10.7]
