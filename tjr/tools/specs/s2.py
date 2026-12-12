DUR = 11.0; SONG_START = 41.0; DROP = 3.35; GREEN_FLASH = 0.22; WHITE_FADE = (3.0,)
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=64, y=318, segs=[('The success they want:', Wt)]),
            dict(font='capcut_montserrat.ttf', size=54, y=1530, segs=[('Wait for it...', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=64, y=318, segs=[('The true success:', Wt)])]
CLIPS = [
 dict(start=0.0, src='a1', t0=12.4, crop=(0.5, 0.45, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.8, src='a1', t0=14.6, crop=(0.5, 0.4, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=3.35, src='b2', t0=118.0, crop=(0.5, 0.5, 1.0), parts=[(1.2, 1.0, 'warm'), (None, 0.5, 'warm')]),
 dict(start=5.97, inset=True, src='b1', t0=17.0, crop=(0.5, 0.0, 0.8), parts=[(1.0, 1.0, 'warm'), (None, 0.5, 'warm')]),
 dict(start=8.08, inset=True, src='b4', t0=209.2, crop=(0.5, 0.5, 1.0), parts=[(0.6, 1.0, 'warm'), (None, 0.5, 'warm')]),
 dict(start=9.39, inset=True, src='b3', t0=9.0, crop=(0.5, 0.5, 1.0), parts=[(0.8, 1.0, 'warm'), (None, 0.5, 'warm')]),
]
STILLS=[0.1,1.0,2.5,3.9,4.1,6.0,6.7,6.8,7.5,8.9,9.6,10.1,11.0,11.8]
