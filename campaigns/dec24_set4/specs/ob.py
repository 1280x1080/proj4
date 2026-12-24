# Nico: joins a meeting -> "I don't believe in breathing the air" -> Joe asks who everybody voted for in 2020 -> "I went for Obama" "that was 2008" -> "I filled out a form, sent a couple emails" -> host gives up
import sys, json, os; D = '/home/user/proj4/campaigns/dec24_set4/specs/'; sys.path.insert(0, D); from flow import setup
HQ = '/tmp/claude-0/s/601448848441/scratchpad/nico/'   # c23 = the 2023 compilation (18:35 to 19:07)
S = '/tmp/claude-0/s/873993270388/scratchpad'
JJ, MAN, JOE = (1180, 435, 868), (900, 435, 868), (800, 435, 868)
A = [(1136.38, 'I'), (1136.6, 'went'), (1136.86, 'for'), (1137.06, 'OBAMA.'), (1137.56, 'Okay,'), (1137.92, 'that'), (1138.2, 'was'), (1138.44, '2008.')]
PIECES = [
 ('c23', 1136.35, 1139.14, 1.0, [(1136.35, JJ, 0), (1137.533, MAN, 0), (1137.967, JOE, 0)], A),
 ('c23', 1115.62, 1119.34, 1.0, [(1115.62, (1000, 370, 620), 0), (1116.367, (940, 390, 740), 0), (1118.167, (970, 390, 740), 0)], [(1115.7, 'I'), (1115.78, "don't"), (1115.92, 'believe'), (1116.16, 'in'), (1116.44, 'BREATHING'), (1116.7, 'the'), (1116.94, 'air.'), (1117.1, 'I'), (1117.2, 'think'), (1117.36, 'the'), (1117.5, 'air'), (1117.7, 'is'), (1117.86, 'actually'), (1118.14, 'formatted'), (1118.56, 'by'), (1118.76, 'the'), (1118.92, 'GOVERNMENT.')]),
 ('c23', 1131.72, 1135.84, 1.0, [(1131.72, (960, 440, 868), 0), (1131.95, (780, 435, 868), 0), (1134.133, JOE, 0)], [(1131.78, 'I'), (1132.0, 'feel'), (1132.14, 'like'), (1132.24, 'we'), (1132.36, 'should'), (1132.46, 'just'), (1132.6, 'say'), (1132.8, 'who'), (1133.0, 'we'), (1133.16, 'all'), (1133.32, 'VOTED'), (1133.56, 'for'), (1133.76, 'in'), (1133.92, 'the'), (1134.14, '2020'), (1134.56, 'presidential'), (1135.08, 'election'), (1135.48, 'as'), (1135.66, 'well.')]),
 ('c23', 1135.86, 1147.40, 1.0, [(1135.86, MAN, 0), (1136.333, JJ, 0), (1137.533, MAN, 0), (1137.967, JOE, 0), (1139.167, (960, 435, 868), 0), (1139.567, (1010, 435, 868), 0), (1142.7, (1380, 290, 460), 0), (1143.633, (960, 435, 868), 0), (1144.133, (860, 435, 868), 0), (1144.633, (500, 290, 460), 0), (1145.6, (960, 435, 868), 0), (1146.067, (1180, 685, 290), 0)],
  [(1135.9, 'Okay.')] + A + [(1139.4, 'Yeah,'), (1139.86, 'but'), (1140.02, 'I'), (1140.16, 'filled'), (1140.34, 'out'), (1140.5, 'a'), (1140.62, 'whole'), (1140.8, 'FORM,'), (1141.14, 'sent'), (1141.4, 'a'), (1141.54, 'couple'), (1141.7, 'EMAILS,'), (1142.1, 'I'), (1142.34, 'got'), (1142.46, 'my'), (1142.6, 'way.'), (1142.78, 'I'), (1142.9, 'voted'), (1143.1, 'OBAMA.'), (1143.66, 'Okay.'), (1144.14, 'Alright,'), (1144.62, 'just'), (1144.94, 'leave'), (1145.1, 'it'), (1145.2, 'at'), (1145.34, 'that.'), (1145.7, 'Okay.'), (1146.0, 'Yeah,'), (1146.36, "that's"), (1146.6, 'it.'), (1146.9, "That's"), (1147.1, 'me.')]),
]
T, SEGS = setup('ob', PIECES)
KSRC = SRC = '/dev/shm/k/ob.mkv'; WORDS = D + 'ob.json'
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 62
TITLE = ['%Bro said he voted for *OBAMA', 'in the ^2020 election {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
SEED = 14; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # the source already has music
CAPCOL = {T(3, 1137.06): (255, 60, 60), T(3, 1143.1): (130, 255, 20)}
def events(et):
    t = lambda i, a: et(T(i, a), i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=t(1, 1115.62)), dict(k='cflash', t=t(1, 1115.62)),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(1, 1119.24), rel=-7.0, dur=.9),
        dict(k='flash', c='red', t=t(3, 1137.08), sfx='fahhh sfx.mp3'),
        dict(k='hit', f='bell-miss.mp3', t=t(3, 1138.98), rel=-7.0),
        dict(k='flash', c='green', t=t(3, 1143.12), sfx='correct sfx.mp3', rel=-7.0),
        dict(k='hit', f='akward sfx.mp3', t=t(3, 1146.72), rel=-5.0)]
