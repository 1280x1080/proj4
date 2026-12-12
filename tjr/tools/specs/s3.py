DUR = 12.0; SONG_START = 40.0; DROP = 4.35; GREEN_FLASH = 0.22; WHITE_FADE = (4.0,)
Wt = (255, 255, 255, 255)
TEXT_PRE = [dict(font='capcut_montserrat.ttf', size=60, y=890, shadow=True, segs=[('Everyone follows the', Wt)]),
            dict(font='capcut_montserrat.ttf', size=60, y=962, shadow=True, segs=[('same success while...', Wt)]),
            dict(font='capcut_montserrat.ttf', size=54, y=1530, segs=[('Wait for it...', Wt)])]
TEXT_POST = [dict(font='capcut_montserrat.ttf', size=60, y=926, shadow=True, segs=[('We wrote our own success', Wt)])]
CLIPS = [
 dict(start=0.0, src='a10', t0=4.0, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=1.5, src='a10', t0=9.0, crop=(0.5, 0.55, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=3.0, src='a3', t0=10.0, crop=(0.5, 0.5, 1.0), parts=[(None, 1.0, 'p1')]),
 dict(start=4.35, src='b4', t0=174.6, crop=(0.5, 0.5, 1.0), parts=[(1.0, 1.0, 'warm'), (None, 0.5, 'bw')]),
 dict(start=6.97, inset=True, src='b5', t0=277.2, crop=(0.55, 0.5, 1.0), parts=[(0.9, 1.0, 'warm'), (None, 0.5, 'bw')]),
 dict(start=9.08, inset=True, src='b4', t0=203.1, crop=(0.5, 0.5, 1.0), parts=[(0.6, 1.0, 'warm'), (None, 0.5, 'bw')]),
 dict(start=10.39, inset=True, src='b2', t0=121.3, crop=(0.5, 0.5, 1.0), parts=[(0.8, 1.0, 'warm'), (None, 0.5, 'bw')]),
]
STILLS=[0.1,1.0,2.5,3.9,4.1,6.0,6.7,6.8,7.5,8.9,9.6,10.1,11.0,11.8]
