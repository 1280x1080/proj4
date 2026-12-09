S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
D = [(0, (960, 540, 1080), 0)]
TITLE = ["This product had Trevor's", 'BIGGEST sale ever 💀']
SEED = 83
GRADE = dict(c=1.14, s=1.24, warm=0.02)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('Say Goodbye - Lodoni.mp3', 8.0, -12)
# b-roll hook "This product is unbelievable" -> "this product we just ripped had your most expensive sale ever" -> white rewind -> redemptions
SEGS = [
    dict(hook='this product is unbelievable.mp4', s0=0.00, s1=1.45, cams=D, fy=0.40),
    dict(s0=28.55, s1=33.10, cams=[(0, L_MED, 0), (29.6, WIDE, 0.35), (31.9, T_MED, 0.3)]),
    dict(s0=0.00, s1=2.85, cams=[(0, T_MED, 0), (2.05, TWO0, 0.3)]),
    dict(s0=4.70, s1=6.00, cams=[(0, R_MED, 0)]),
    dict(mirror=True, s0=6.95, s1=9.60, cams=[(0, T_CL, 0)]),
    dict(s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),
    dict(mirror=True, s0=24.14, s1=27.55, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
]
EXTRA_CAPS = []
def events(et):
    for w, a, b in [('This', 0.0, 0.24), ('product', 0.24, 0.56), ('is', 0.56, 0.8), ('unbelievable', 0.8, 1.4)]:
        EXTRA_CAPS.append((w, a, b))
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(28.55), db=-9),
        dict(k='pop', img='card1.png', t0=et(29.6), t1=et(31.85), h=0.62, dy=-40),
        dict(k='flash', c='green', t=et(31.88), a=0.65), dict(k='sfx', f='money sfx.mp3', t=et(31.88), db=-4),
        dict(k='white', t=et(0.0, 2)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 2), db=-9),
        dict(k='flash', c='green', t=et(0.30, 2), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30, 2), db=-5),
        dict(k='label', t=et(0.30, 2), d=1.2, head=(0, 0)),
        dict(k='flash', c='red', t=et(5.06), d=0.25, a=0.7), dict(k='sfx', f='windows-error-sound_9PcNR0C.mp3', t=et(5.06), db=-5),
        dict(k='pop', img='crying sob.png', t0=et(5.08), t1=et(6.0), h=0.3, dy=250),
        dict(k='typed', text='*so why redeem it?*', t0=et(7.1), t1=et(9.5)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.1), db=-12, start=True, dur=1.0),
        dict(k='white', t=et(24.14)),
        dict(k='flash', c='red', t=et(25.94), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94), db=-6),
        dict(k='sfx', f='akward sfx.mp3', t=et(27.2), db=-6, start=True),
    ]
    return ev
