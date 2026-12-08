exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs58/common.py').read())
SRC = S + '/res/byb_src/TREVOR TALKS ABOUT HIS AUTO .mp4'; KSRC = '/dev/shm/k/auto.mp4'; WORDS = S + '/tr/auto.json'
TITLE = ['Why Trevor has the most', 'ELITE autograph 💀']
SEED = 47
GRADE = dict(c=1.16, s=1.20, warm=0.0, b=-2)
MUSIC = ('kai-cenat-suspense.mp3', 0.0, -12)
# hook (flash-forward): "His auto looks like an ant." -> white rewind -> real order: goated pen -> no respect -> Richardson -> ant -> Peyton told him
SEGS = [
    dict(s0=15.18, s1=16.32, cams=[(0, L_CL, 0)]),                                    # hook "His auto looks like an ant."
    dict(s0=3.00, s1=4.76, cams=[(0, L_MED, 0)]),                                     # "You have a Goated pen, also."
    dict(s0=5.98, s1=6.42, cams=[(0, T_MED, 0)]),                                     # "I appreciate it."
    dict(s0=9.26, s1=11.62, cams=[(0, T_MED, 0), (10.38, L_MED, 0)]),                 # "That's a big thing, right?" "Some hobby players have no respect."
    dict(s0=12.26, s1=14.76, cams=[(0, L_MED, 0), (14.48, T_CL, 0)]),                 # "have you ever seen Anthony Richardson's? No disrespect." "I haven't."
    dict(s0=15.18, s1=20.02, cams=[(0, L_MED, 0), (17.0, L_CL, 2.0)]),                # "His auto looks like an ant... that's no respect."
    dict(s0=27.32, s1=29.42, cams=[(0, T_CL, 0)]),                                    # "You know who told me that once?"
    dict(s0=30.80, s1=32.02, cams=[(0, T_CL, 0)]),                                    # "Ironically, Peyton Manning did."
    dict(s0=33.94, s1=36.56, cams=[(0, T_MED, 0), (35.0, T_CL, 1.5)]),                # "He called me about something one time..."
    dict(s0=36.62, s1=37.00, cams=[(0, T_CL, 0)]),                                    # "He's like, you know,"
    dict(s0=37.78, s1=39.45, cams=[(0, T_CL, 0), (38.4, (975, 490, 560), 1.0)]),      # "it's a big deal to have a nice signature."
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='flash', c='red', t=et(16.18, 0), d=0.25, a=0.65), dict(k='sfx', f='fahhh sfx.mp3', t=et(16.18, 0), db=-4),
        dict(k='pop', img='laugh.png', t0=et(16.18, 0), t1=et(16.32, 0) + 0.02, h=0.3, dy=250),
        dict(k='white', t=et(3.00, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(3.00, 1), db=-9),
        dict(k='label', t=et(5.98, 2), d=1.25, head=(0, 0)),
        dict(k='flash', c='green', t=et(6.02, 2), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(6.02, 2), db=-5),
        dict(k='sfx', f='akward sfx.mp3', t=et(12.28, 4), db=-6, start=True),
        dict(k='typed', text='*just an A and an R*', t0=et(17.40, 5), t1=et(20.0, 5)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(17.40, 5), db=-12, start=True, dur=1.0),
        dict(k='white', t=et(27.32, 6)), dict(k='sfx', f='akward sfx.mp3', t=et(27.34, 6), db=-6, start=True),
        dict(k='flash', c='green', t=et(31.58, 7), a=0.6), dict(k='sfx', f='correct sfx.mp3', t=et(31.58, 7), db=-6),
        dict(k='typed', text='*Peyton Manning called him*', t0=et(34.0, 8), t1=et(36.5, 8)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(34.0, 8), db=-12, start=True, dur=1.1),
        dict(k='flash', c='green', t=et(39.02, 10), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(39.02, 10), db=-6),
    ]
