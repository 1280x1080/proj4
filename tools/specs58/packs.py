exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs58/common.py').read())
SRC = S + '/res/byb_src/10.23 GRANT TELLS TREVOR ABOUT BACKYARD PACKS.mp4'; KSRC = '/dev/shm/k/packs.mp4'; WORDS = S + '/tr/packs.json'
TITLE = ['Every pack has a Trevor', 'Lawrence card INSIDE 💀']
SEED = 59
GRADE = dict(c=1.13, s=1.25, warm=0.015)
MUSIC = ('wtf u tryna say (official video).mp3', 0.0, -12)
WORDFIX = {4.54: 'backyardpacks.com', 5.22: None, 16.22: 'T-LAW', 16.24: None, 18.42: 'T-LAW', 18.66: None}
# b-roll hook "This product is unbelievable, bro." -> white flash -> real order: the site -> shipped home -> "Got it" -> T-Law packs -> "every card?"
SEGS = [
    dict(hook='this product is unbelievable.mp4', s0=2.40, s1=4.25, cams=[(0, (960, 540, 1080), 0)], fy=0.33),
    dict(s0=2.60, s1=7.32, cams=[(0, WIDE, 0), (3.9, L_MED, 0.35)]),                  # "we have a digital repacks called backyardpacks.com where you can just rip these"
    dict(s0=8.32, s1=10.95, cams=[(0, L_MED, 0), (9.5, L_CL, 1.3)]),                  # "but get them shipped to your house. So you don't have to rip the wax box."
    dict(s0=11.55, s1=11.95, cams=[(0, T_CL, 0)]),                                    # "Got it."
    dict(s0=15.54, s1=21.05, cams=[(0, L_MED, 0), (19.2, L_CL, 1.5)]),                # "I think the T-law pack should be live... every pack you open would be a Trevor Lawrence."
    dict(s0=21.60, s1=24.75, cams=[(0, L_CL, 0), (22.62, T_CL, 0)]),                  # "Would be you." "It's kind of weird. Like every card? Like every card?"
    dict(s0=28.06, s1=29.20, cams=[(0, L_MED, 0)]),                                   # "So we were ripping it with him."
]
EXTRA_CAPS = []
def events(et):
    h = lambda t: t - 2.40
    for w, a, b in [('This', 2.46, 2.54), ('product', 2.54, 2.86), ('is', 2.86, 3.12), ('unbelievable', 3.12, 3.72), ('bro', 3.72, 4.2)]:
        EXTRA_CAPS.append((w, h(a), h(b)))
    return [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='flash', c='green', t=h(3.12), a=0.55), dict(k='sfx', f='shock sfx.mp3', t=h(3.12), db=-8),
        dict(k='white', t=et(2.60, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(2.60, 1), db=-9),
        dict(k='label', t=et(2.65, 1), d=1.2, head=(0, 0)),
        dict(k='typed', text='*backyardpacks.com*', t0=et(4.55), t1=et(7.3)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(4.55), db=-12, start=True, dur=1.0),
        dict(k='flash', c='green', t=et(8.74), a=0.5), dict(k='sfx', f='ding sfx.mp3', t=et(8.74), db=-6),
        dict(k='white', t=et(15.54)),
        dict(k='pop', img='card1.png', t0=et(16.38), t1=et(18.9), h=0.62, dy=-40),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(16.38), db=-8),
        dict(k='flash', c='green', t=et(20.76), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(20.76), db=-5),
        dict(k='sfx', f='akward sfx.mp3', t=et(23.26), db=-6, start=True),
        dict(k='pop', img='laugh.png', t0=et(22.70), t1=et(24.6), h=0.3, dy=250),
        dict(k='white', t=et(28.06)),
    ]
