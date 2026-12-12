DUR = 12.0; SONG_START = 40.0; DROP = 4.35; GREEN_FLASH = 0.22; WHITE_FADE = (4.0,)
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=56, y=196, segs=[('Everyone follows the', Wt)]),
            dict(font='capcut_montserrat.ttf', size=56, y=262, segs=[('same success while...', Wt)]),
            dict(font='capcut_montserrat.ttf', size=46, y=338, segs=[('Wait for it...', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=56, y=326, segs=[('We wrote our own success', Wt)])]
CLIPS = [
 dict(start=0.0, src='a10', t0=4.0, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.5, src='a10', t0=9.0, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=3.0, src='a3', t0=10.0, crop=(0.5, 0.5, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.35, src='b4', t0=0.0, parts=[(None, 1.0, 'warm')]),
 dict(start=5.68, inset=True, src='b5', t0=277.2, crop=(0.55, 0.5, 1.0), parts=[(None, 1.0, 'warm')]),
 dict(start=6.98, src='b2', t0=121.2, parts=[(None, 1.0, 'warm')]),
 dict(start=9.08, inset=True, src='b4', t0=203.1, parts=[(None, 1.0, 'warm')]),
 dict(start=10.39, src='b3', t0=484.0, parts=[(None, 1.0, 'warm')]),
]
STILLS=[0.2,2.5,4.1,5.0,5.45,6.0,6.7,8.0,8.85,9.6,10.5,11.6]
