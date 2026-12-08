S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
TITLE = ['This pick is ELITE', 'ball knowledge 💀']
SEED = 11
GRADE = dict(c=1.14, s=1.25, warm=0.02)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('kai-cenat-suspense.mp3', 0.0, -12)
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
D = [(0, (960, 540, 1080), 0)]
# hook (ref b4_4): hype b-roll "Come on, that's the best player of all time!" -> white flash into the talk.
# talk stays in real order: ask -> question -> Trevor repeats -> greatest of all time -> think -> answer -> laugh -> tension
SEGS = [
    dict(hook='cmon thats the best player oat.mp4', s0=2.20, s1=4.95, cams=D, fy=0.40),
    dict(s0=0.00, s1=1.80, cams=[(0, T_MED, 0)]),                                   # host asks, we see Trevor (label)
    dict(mirror=True, s0=2.15, s1=3.65, cams=[(0, R_MED, 0), (3.2, T_CL, 0)]),                    # "Who is your NBA goat?"
    dict(s0=4.30, s1=5.35, cams=[(0, T_CL, 0)]),                                     # Trevor: "NBA goat?"
    dict(s0=5.55, s1=10.70, cams=[(0, R_MED, 0), (6.6, WIDE, 0.3), (7.6, T_MED, 0), (9.1, T_CL, 1.4)]),
    dict(mirror=True, s0=12.95, s1=18.78, cams=[(0, T_CL, 0), (14.9, WIDE, 0.35)]),
]
EXTRA_CAPS = []
def events(et):
    h = lambda t: t - 2.20          # hook clip time -> edit time
    for w, a, b in [('Come', 2.3, 2.7), ('on', 2.7, 3.3), ("that's", 3.4, 3.5), ('the', 3.5, 3.6), ('best', 3.6, 3.9),
                    ('player', 3.9, 4.2), ('of', 4.2, 4.4), ('all', 4.4, 4.6), ('time!', 4.6, 4.95)]:
        EXTRA_CAPS.append((w, h(a), h(b)))
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='flash', c='red', t=h(3.4), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=h(3.4), db=-8),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='flash', c='green', t=et(0.30, 1), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30, 1), db=-5),
        dict(k='label', t=et(0.30, 1), d=1.3, head=(0, 0)),
        dict(k='pop', img='goats no bg.png', t0=et(2.78), t1=et(3.65) + 0.02, h=0.95, maxw=1.0),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(2.78), db=-9),
        dict(k='white', t=et(5.55)),
        dict(k='flash', c='green', t=et(5.60), a=0.5), dict(k='sfx', f='correct sfx.mp3', t=et(5.60), db=-7),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(7.5), db=-8, start=True),
        dict(k='typed', text='*bros thinking hard*', t0=et(7.6), t1=et(10.6)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.6), db=-12, start=True, dur=1.1),
        dict(k='flash', c='red', t=et(14.45), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(14.45), db=-3),
        dict(k='pop', img='delly no bg.png', t0=et(14.45), t1=et(16.45), h=0.62, anchor='bottom', slide=True),
        dict(k='typed', text='*Do you agree?*', t0=et(16.6), t1=et(18.7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.6), db=-12, start=True, dur=0.8),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75), et(16.45)))
    return ev
