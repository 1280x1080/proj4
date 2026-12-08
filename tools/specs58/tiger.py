exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs58/common.py').read())
SRC = S + '/res/byb_src/GRANT GIVES TREVOR THE TIGER WOODS SLAB .mp4'; KSRC = '/dev/shm/k/tiger.mp4'; WORDS = S + '/tr/tiger.json'
TITLE = ["Trevor got Tiger Woods'", 'game worn AUTO 💀']
SEED = 31
GRADE = dict(c=1.14, s=1.24, warm=0.025)
MUSIC = ('joyful - chess (slowed).mp3', 2.0, -12)
# straight hook ("4 years in my PC"), real order: the slab -> what's on it -> care package -> "that's for me?" -> golfer -> signature
SEGS = [
    dict(s0=2.62, s1=4.12, cams=[(0, WIDE, 0)]),                                      # "I've had this in my PC for four years."
    dict(s0=4.50, s1=5.95, cams=[(0, L_MED, 0)]),                                     # "This is exquisite,"
    dict(s0=6.52, s1=7.05, cams=[(0, L_CL, 0)]),                                      # "Tiger,"
    dict(s0=8.02, s1=11.15, cams=[(0, L_MED, 0), (9.6, L_CL, 1.4)]),                  # "game worn, patch auto, nine five on a booklet too."
    dict(s0=17.96, s1=23.30, cams=[(0, L_MED, 0), (20.3, L_CL, 1.6), (22.95, T_CL, 0)]),  # "that's Tiger's auto... glove and cap." "Wow."
    dict(s0=24.05, s1=29.20, cams=[(0, L_MED, 0), (25.96, T_CL, 0), (26.80, L_MED, 0), (28.84, T_CL, 0)]),  # care package / "That's for me?" / golfer / "That's awesome."
    dict(s0=29.20, s1=31.98, cams=[(0, T_CL, 0), (30.5, T_MED, 1.2)]),                # "His signature's sick, dude. I know his signature."
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='flash', c='green', t=et(3.0), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(3.0), db=-5),
        dict(k='label', t=et(3.0), d=1.1, head=(0, 0)),
        dict(k='flash', c='green', t=et(6.62), a=0.6), dict(k='sfx', f='correct sfx.mp3', t=et(6.62), db=-7),
        dict(k='white', t=et(8.02)),
        dict(k='flash', c='green', t=et(9.14), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(9.14), db=-5),
        dict(k='white', t=et(17.96)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(17.96), db=-9),
        dict(k='typed', text='*shirt, glove AND cap*', t0=et(19.9), t1=et(22.9)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(19.9), db=-12, start=True, dur=1.1),
        dict(k='sfx', f='akward sfx.mp3', t=et(26.0), db=-6, start=True),
        dict(k='flash', c='green', t=et(28.32), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(28.32), db=-6),
        dict(k='pop', img='rizz.png', t0=et(30.0), t1=et(31.4), h=0.3, dy=250),
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(30.0), db=-8),
    ]
