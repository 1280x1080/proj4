S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TITLE = ["Trevor didn't know THIS", 'about redemptions 💀']
SEED = 41
GRADE = dict(c=1.14, s=1.24, warm=0.02)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('Leaving [7kyfGV7a1xo] start from 1.00.mp3', 1.0, -12)
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
# hook: Trevor's question first -> white rewind to the price -> answer in real order
SEGS = [
    dict(s0=6.95, s1=9.60, cams=[(0, T_CL, 0)]),                                      # "why do you have to redeem it and get it here?"
    dict(s0=0.00, s1=2.85, cams=[(0, T_MED, 0), (2.05, TWO0, 0.3)]),                  # rewind: "Call this card, I promise you 20,000$. What is it now?"
    dict(mirror=True, s0=4.70, s1=6.00, cams=[(0, R_MED, 0)]),                       # "500$, maybe."
    dict(s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),                   # "Because sometimes the players... sign on time?"
    dict(s0=13.85, s1=14.45, cams=[(0, T_CL, 0)]),                                    # "I see."
    dict(mirror=True, s0=17.10, s1=20.88, cams=[(0, L_MED, 0), (18.6, WIDE, 0.35), (20.4, T_CL, 0)]),   # "So if they don't finish on time..." "I got it."
    dict(s0=24.14, s1=28.15, cams=[(0, LT, 0), (27.15, T_CL, 0)]),                    # "...dislike that in the hobby." "Oh really?" "Yeah."
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='pop', img='think.png', t0=et(8.8, 0), t1=et(9.6, 0), h=0.28, dy=250),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='flash', c='green', t=et(1.25), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(1.25), db=-6),
        dict(k='label', t=et(0.30, 1), d=1.2, head=(0, 0)),
        dict(k='flash', c='red', t=et(5.06), d=0.25, a=0.7), dict(k='sfx', f='windows-error-sound_9PcNR0C.mp3', t=et(5.06), db=-5),
        dict(k='pop', img='crying sob.png', t0=et(5.08), t1=et(6.0), h=0.3, dy=250),
        dict(k='typed', text='*the hobby explained*', t0=et(9.8), t1=et(12.3)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.8), db=-12, start=True, dur=1.1),
        dict(k='flash', c='green', t=et(14.02), a=0.45), dict(k='sfx', f='ding sfx.mp3', t=et(14.02), db=-6),
        dict(k='white', t=et(24.14)),
        dict(k='flash', c='red', t=et(25.94), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94), db=-6),
        dict(k='typed', text='*did you know this?*', t0=et(26.5), t1=et(28.15)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(26.5), db=-12, start=True, dur=0.8),
    ]
    return ev
