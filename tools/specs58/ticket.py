exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs58/common.py').read())
SRC = S + '/res/byb_src/10.20 GRANT GIFTS TREVOR TICKET.mp4'; KSRC = '/dev/shm/k/ticket.mp4'; WORDS = S + '/tr/ticket.json'
TITLE = ['He gifted Trevor his OWN', 'signed ticket 💀']
SEED = 23
GRADE = dict(c=1.12, s=1.22, warm=0.02)
MUSIC = ('Ts Pmo.mp3', 0.0, -12)
WORDFIX = {76.22: '2,000', 76.4: None}
# straight hook (the gift line), real order: gift -> "it's weird, it's you" -> the ticket -> "what is this for me?" -> worth -> "Wow"
SEGS = [
    dict(s0=9.80, s1=11.62, cams=[(0, WIDE, 0), (11.4, L_MED, 0.2)]),                 # "So look I actually brought you a gift"
    dict(s0=13.92, s1=17.32, cams=[(0, L_MED, 0), (15.6, L_CL, 1.4)]),                # "It's kind of weird cuz it's you... gifting you with you"
    dict(s0=21.55, s1=29.42, cams=[(0, L_MED, 0), (25.5, L_CL, 2.0)]),                # "this is a signed ticket from your national championship game..."
    dict(s0=29.42, s1=33.25, cams=[(0, T_CL, 0), (32.28, L_MED, 0), (32.70, T_CL, 0)]),   # "That's sweet. So what is this for me?" "That's for you." "Thank you."
    dict(s0=72.45, s1=78.25, cams=[(0, L_MED, 0), (75.4, L_CL, 1.5)]),                # "That's a 101 NFL. That's one of one Clemson. ~2,000 bucks compared to potentially"
    dict(s0=79.50, s1=82.00, cams=[(0, L_CL, 0), (80.62, T_CL, 0)]),                  # "500 to a million." "Wow, that's nice"
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='flash', c='green', t=et(10.25), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(10.25), db=-5),
        dict(k='label', t=et(10.25), d=1.15, head=(0, 0)),
        dict(k='white', t=et(13.92)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(13.92), db=-9),
        dict(k='typed', text='*gifting Trevor to Trevor*', t0=et(15.55), t1=et(17.3)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(15.55), db=-12, start=True, dur=1.1),
        dict(k='white', t=et(21.55)),
        dict(k='flash', c='green', t=et(22.48), a=0.6), dict(k='sfx', f='correct sfx.mp3', t=et(22.48), db=-7),
        dict(k='flash', c='green', t=et(25.66), a=0.5), dict(k='sfx', f='ding sfx.mp3', t=et(25.66), db=-6),
        dict(k='sfx', f='akward sfx.mp3', t=et(30.44), db=-6, start=True),
        dict(k='white', t=et(72.45)), dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(72.45), db=-9),
        dict(k='flash', c='green', t=et(74.10), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(74.10), db=-5),
        dict(k='pop', img='card1.png', t0=et(74.10), t1=et(76.0), h=0.6, dy=-40),
        dict(k='flash', c='green', t=et(76.22), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(76.22), db=-5),
        dict(k='flash', c='green', t=et(80.42), a=0.65), dict(k='sfx', f='money sfx.mp3', t=et(80.42), db=-4),
        dict(k='typed', text='*priceless memory*', t0=et(80.7), t1=et(82.0)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(80.7), db=-12, start=True, dur=0.9),
    ]
