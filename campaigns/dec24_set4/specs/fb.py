# Nico: joins a UFO meeting -> "be careful, there's definitely FBI agents in this call" -> a man tells about the silver object -> "he knows too much. Over." -> "what's going on with the over?" -> "oh sorry, was I unmuted?"
import sys, json, os; D = '/home/user/proj4/campaigns/dec24_set4/specs/'; sys.path.insert(0, D); from flow import setup
HQ = '/tmp/claude-0/s/601448848441/scratchpad/nico/'   # c23 = the 2023 compilation (4:25 to 5:46)
S = '/tmp/claude-0/s/873993270388/scratchpad'
def C(x): return (x, 435, 868)
JT = (953, 212, 300)   # JJ's small picture in the gallery (no names)
U = 329.0   # c23b starts at 329.0, see sub.sh
K = [(337.7, 'Yep.'), (338.4, 'He'), (338.56, 'KNOWS'), (338.74, 'too'), (338.92, 'MUCH.'), (339.12, 'Over.')]
PIECES = [
 ('c23', 337.64, 339.46, 1.0, [(337.64, C(1130), 0), (338.5, (960, 474, 868), 0)], K),
 ('c23', 264.92, 274.04, 1.0, [(264.92, JT, 0), (266.4, C(900), 0), (269.6, C(1300), 0), (270.5, C(1080), 0), (271.567, C(950), 0), (273.167, JT, 0)],
  [(264.96, 'Yeah,'), (265.25, 'we'), (265.45, 'gotta'), (265.62, 'be'), (265.76, 'CAREFUL'), (265.98, 'what'), (266.08, 'we'), (266.18, 'say,'), (266.34, "'cause"), (266.46, "there's"), (266.74, 'definitely'), (266.98, 'some'), (267.3, 'FBI'), (267.9, 'AGENTS'), (268.22, 'in'), (268.36, 'this'), (268.52, 'call'), (268.76, 'undercover.'), (269.28, 'You'), (269.42, 'know?'), (269.8, 'Oh'), (270.6, 'REALLY?'), (271.14, 'Okay.'), (271.58, "They're"), (271.84, 'already'), (272.06, 'ON'), (272.22, 'me'), (272.36, 'for'), (272.5, 'a'), (272.62, 'couple'), (272.78, 'things.'), (273.24, "That's"), (273.5, 'for'), (273.66, 'another'), (273.86, 'time.')]),
 ('c23b', 0.980, 10.460, 1.0, [(0.980, C(1110), 0), (2.233, C(980), 0), (3.667, C(960), 0), (5.367, C(1180), 0), (6.567, C(1000), 0), (7.500, C(1130), 0), (8.633, C(1130), 0), (9.500, (960, 474, 868), 0)],
  [(1.020, 'I'), (1.220, 'was'), (1.400, 'in'), (1.600, 'a'), (1.760, 'FIELD.'), (2.180, 'A'), (2.560, 'SILVER'), (3.040, 'object'), (3.560, 'came'), (3.920, 'up'), (4.200, 'overhead'), (4.780, 'and'), (5.100, 'I'), (5.220, 'can'), (5.400, 'FEEL'), (5.720, 'the'), (5.980, 'occupants'), (6.600, 'and'), (7.700, 'the'), (8.020, 'object.')] + [(t - U, w) for t, w in K]),
 ('c23b', 12.360, 17.420, 1.0, [(12.360, C(1370), 0), (13.130, C(650), 0), (13.633, C(1090), 0), (15.267, C(1050), 0), (16.967, C(900), 0)],
  [(12.400, 'Alright,'), (12.640, "what's"), (12.980, 'going'), (13.200, 'on'), (13.440, 'with'), (13.580, 'the'), (13.800, 'OVER'), (14.140, 'and'), (14.460, 'all'), (14.620, 'that'), (14.860, 'stuff?'), (15.300, 'Oh'), (15.600, 'SORRY,'), (16.200, 'was'), (16.320, 'I'), (16.460, 'UNMUTED?')]),
]
T, SEGS = setup('fb', PIECES)
AF = {3: "volume=0:enable='gte(t,5.13)',"}   # the next sentence starts at 345.90: muted, room for the last sound
KSRC = SRC = '/dev/shm/k/fb.mkv'; WORDS = D + 'fb.json'
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 64
TITLE = ['%Bro told a ^UFO meeting the', '*FBI was watching {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
SEED = 18; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # the source already has music
CAPCOL = {T(1, 267.3): (255, 60, 60), T(2, 9.560): (255, 60, 60)}
def events(et):
    t = lambda i, a: et(T(i, a), i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=t(1, 264.92)), dict(k='cflash', t=t(1, 264.92)),
        dict(k='flash', c='red', t=t(1, 267.32), sfx='metal-gear-solid-alert-sound-effect.mp3', rel=-5.0),
        dict(k='hit', f='bell-miss.mp3', t=t(1, 272.98), rel=-7.0),
        dict(k='hit', f='sudden-suspense-sound-effect.mp3', t=t(2, 2.600), rel=-7.0),
        dict(k='flash', c='red', t=t(2, 9.580), sfx='fahhh sfx.mp3'),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(3, 15.040), rel=-7.0, dur=.9),
        dict(k='hit', f='akward sfx.mp3', t=t(3, 16.860), rel=-4.0)]
