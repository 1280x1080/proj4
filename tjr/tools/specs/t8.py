SQUARE_MODE = 'self'; INSET_SIZE = 0.5
DUR = 11.0; SONG_START = 41.0; DROP = 3.35; GREEN_FLASH = 0.22; WHITE_FADE = (3.0,)
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=64, y=250, segs=[('The success they want:', Wt)]),
            dict(font='capcut_montserrat.ttf', size=50, y=330, segs=[('Wait for it...', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=64, y=318, segs=[('The true success:', Wt)])]
CLIPS = [
 dict(start=0.0, src='a10', t0=4.0, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.7, src='a1', t0=14.6, crop=(0.5, 0.4, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=3.35, src='b2', t0=118.0, parts=[(None, 1.0, 'warm')]),
 dict(start=4.67, full=4.89, inset=True, src='b1', t0=17.0, crop=(0.5, 0.0, 0.8), parts=[(None, 1.0, 'warm')]),
 dict(start=5.98, src='b4', t0=174.6, parts=[(None, 1.0, 'warm')]),
 dict(start=8.08, full=8.29, inset=True, src='b5', t0=86.0, parts=[(None, 1.0, 'warm')]),
 dict(start=9.39, src='b3', t0=9.0, parts=[(None, 1.0, 'warm')]),
]
STILLS=[0.5,2.5,3.4,4.6,4.75,5.0,6.0,7.5,8.15,8.5,9.5,10.8]
