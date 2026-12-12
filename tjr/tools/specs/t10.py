SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 12.0; SONG_START = 40.0; DROP = 4.35; GREEN_FLASH = 0.22; WHITE_FADE = (4.0,)
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=62, y=250, segs=[('What they call success:', Wt)]),
            dict(font='capcut_montserrat.ttf', size=50, y=330, segs=[('Wait for it...', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=62, y=318, segs=[('What we call success:', Wt)])]
CLIPS = [
 dict(start=0.0, src='a6', t0=0.3, crop=(0.5, 0.42, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=2.0, src='a10', t0=9.0, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.35, src='b4', t0=203.0, parts=[(None, 1.0, 'warm')]),
 dict(start=5.67, full=5.89, inset=True, src='b2', t0=121.2, parts=[(None, 1.0, 'warm')]),
 dict(start=6.98, src='b3', t0=478.2, parts=[(None, 1.0, 'warm')]),
 dict(start=9.08, full=9.29, inset=True, src='b4', t0=0.0, parts=[(None, 1.0, 'warm')]),
 dict(start=10.39, src='b3', t0=10.5, parts=[(None, 1.0, 'warm')]),
]
STILLS=[0.5,3.0,4.5,5.7,6.0,7.5,8.9,9.15,9.5,10.5,11.2,11.8]
