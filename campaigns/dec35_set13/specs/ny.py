# CoCo "what day is it": off a plane -> fitting -> rehearsal, GRATEFUL -> traffic, SAD, makeup in the car -> "wrap for day one ... I don't know what DAY it is"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'
W = lambda s, d: [(round(float(x.split('@')[1]) - d, 3), x.split('@')[0].replace('_', ' ')) for x in s.split()]
# vlog ep 4 (2560x1440): p1 from 0:00, p2 from 2:28
PIECES = [
    piece('p1', W("okay@1.43 were_in@1.75 NEW_YORK@2.07 I@2.55 LOOK@2.79 CRAZY@2.95 I@3.51 just@3.59 CAME@3.75 from@3.99 a@4.23 PLANE@4.39", 0), [(0, (900, 800, 1240), 0), (3.3, (1130, 800, 1240), .7)], limit=4.76),
    piece('p1', W("we@10.95 have_to@11.11 go_to@11.27 a@11.51 FITTING@11.67 right@12.07 NOW@12.23", 0), [(0, (1060, 810, 1240), 0)], limit=12.53),
    piece('p2', W("REHEARSALS@149.99 are@150.63 OVER@150.79 GRATEFUL@151.11 GRATEFUL@151.59 GRATEFUL@152.07 we@152.55 finished@152.63 a_little@152.95 bit@153.11 EARLY@153.27", 148), [(0, (1700, 750, 1240), 0), (3.0, (1400, 750, 1240), .8)], limit=5.93),
    piece('p2', W("SAD@153.99 SAD@154.39 SAD@154.79 TRAFFIC@155.27 is@155.67 BAD@155.83 im@156.31 going_to@156.47 make_it@156.71 to@156.95 donovans@157.11 thing@157.75 so_im@157.99 just@158.31 going_to@158.47 do_the@158.63 REST@158.79 of_my@158.95 HAIR@159.19 and@159.43 MAKEUP@159.51 in_the@159.91 CAR@160.23", 148), [(0, (1400, 660, 1240), 0), (7.0, (1250, 660, 1240), .8), (9.0, (1700, 660, 1240), 1), (11.0, (1300, 660, 1240), 1)], limit=12.76),
    piece('p2', W("ANYWAY@168.47 okay@168.87 thats@169.11 a_WRAP@169.35 for@169.75 DAY_ONE@169.91 yall@170.63 WELL@171.03 I@171.27 DONT@171.35 know@171.51 what@171.67 DAY@171.75 it_is@171.91", 148), [(0, (1420, 680, 1240), 0), (22.0, (1600, 680, 1100), .8)], limit=24.2)]
T, SEGS = setup('ny', PIECES)
KSRC = SRC = '/dev/shm/k/ny.mkv'; WORDS = D + 'ny.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 111; SPD, PITCH = 1.05, 1.07
TITLE = ['%CoCo %Jones is so ^BUSY she', '*FORGOT what day it is {1f480}']; TITLE_SIZE = 62
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = ('Subway Surfers.mp3', 0.0, -8.0)
JUMPS = (); CUT_OK = {}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)), dict(k='cflash', t=c(2)), dict(k='cflash', t=c(3)), dict(k='cflash', t=c(4)),
        lab(2, '*hours later*', 95, SEGS[2]['s0'], SEGS[2]['s1']),
        dict(k='flash', c='green', t=t(2, 3.11), sfx='ding sfx.mp3', rel=-7.0), dict(k='flash', c='red', t=t(3, 7.83), sfx='fahhh sfx.mp3', rel=-4.0), dict(k='flash', c='purple', t=t(4, 23.75), sfx='bell-miss.mp3', rel=-11.5)]
