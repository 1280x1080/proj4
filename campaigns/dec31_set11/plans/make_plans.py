"""Story plans of set 11. The story is written here, every time and every spoken word is read from the edit itself (../specs), so plan and video can never drift apart.
  python3 make_plans.py            -> 01_fri.json ... 05_gab.json (then: story.py check / post)
at = (piece number, second in the source) or a piece number (= its first frame)"""
import sys, os, io, json, contextlib, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); SP = H + '/../specs'; sys.path.insert(0, SP); HALF = '/tmp/claude-0/s/601448848441/scratchpad/dec31/half/'
YT = 'BYB / Backyard Breaks'; CX = 'Clix x Buffalo Wild Wings'; QJ = 'QuarterJade / Sydeon / Masayoshi Fortnite UEFN'; NI = 'NicoIsCold'
B = lambda at, role, join, what, question, new: dict(at=at, role=role, join=join, what=what, question=question, new=new)
A = lambda *x: [dict(angle=a, hook=h, pattern=p) for a, h, p in x]
E = lambda trigger, on, reason: dict(trigger=trigger, on=on, reason=reason)
OPEN = E('story', 'video starts', 'house opening, moves the eye to the first face')
S = {}
S['01_fri'] = dict(name='01 BYB: hug me, brother', campaign=YT, source='BYB_HOOKS "friendship"', shape='promise, then it comes true',
    premise='A breaker hits a card that only exists once but the name on it is covered, BUT he promises his friend a hug if it is the right name, SO when it is, two grown men really hug.',
    why_fun='Everybody has a friend with whom a small silly promise becomes a big moment.',
    angles=A(('mystery', '"This is a SUPERFRACTOR" and the name is covered', 'reaction first, cause hidden'), ('promise', '"If it\'s him, hug me, brother"', 'prediction'), ('scream', 'a man screams into the camera', 'strange behaviour without a cause')), picked=0,
    picked_why='The covered name is a question everybody can read from the picture. The promise comes right before the answer, there it is worth the most.', first_frame='a hand covers a signed card', on_mute='the title says the name is covered, and it is seen',
    beats=[B(0, 'hook', 'start', 'He holds the card. Labels: look behind this card, only 1 exists, name covered. LeBron and Curry could be on it.', 'Whose name is it?', 'one card, hidden name'), B(2, 'setup', 'so', 'Camera flash: both walk around, "we sweat a quarter million, this is why we woke up".', 'Is it really worth that much?', 'the size of the moment'),
           B(3, 'build', 'but', 'He promises: if it is him, hug me, brother.', 'Will they hug?', 'the promise'), B((4, None), 'build', 'so', 'Silence, the card is pushed up slowly, riser.', 'Is it him?', 'the name comes closer'), B((4, 51.02), 'build', 'so', 'Green flash: Dylan Harper.', 'And the hug?', 'the name'), B(5, 'payoff', 'so', 'They jump and hug.', 'How do they feel?', 'promise kept'), B(6, 'reaction', 'so', 'The friend screams into the camera.', '', 'too much joy')],
    payoff=((5, 55.75), 'it is the right name and he really gets the hug', '(shown) the hug'), why_stop='A card that exists once and a hidden name.', why_stay='The name stays covered until second 11 and the hug hangs on it.',
    adds='The original starts with the hug and tells the card in the title. We hide the name first, add what "only 1 exists" means and put the promise directly before the answer.', quote='If it\'s him, hug me, brother', send_to='I would send this to my best friend: this is us when it finally works',
    swipe=[((1, 25.9), 'only a card in a hand', 'two famous names in two seconds, then new picture'), ((3, 46.8), 'another talk part', 'it is the promise and only two seconds long'), ((5, 56.8), 'the hug is over', 'hard cut to the scream')],
    effects=[OPEN, E('cut', 'from the table to the room', 'covers the jump to another place'), E('object', 'the name can be read', 'the answer the whole video waits for'), E('cut', 'from the card to the room', 'the promise is kept now'), E('face', 'the friend screams into the lens', 'his face fills the picture')],
    alone=[((5, 55.5), 'the hug', 'a real hug needs no sound and no flash')], music=dict(file='One Piece - Mother Sea', why='the emotional anime song makes a card and a hug as big as a goodbye at sea', drop_on=''))
S['02_omg'] = dict(name='02 BYB: yum yum sauce', campaign=YT, source='BYB_HOOKS "omg we cant be hotter"', shape='lightning strikes twice',
    premise='A breaker pulls a card that exists only once, BUT a few boxes later the back of a card shows the same mark again, SO he can only describe it with fried rice.',
    why_fun='He has one of the best moments of his job and the only words he finds are fried rice with extra yum yum sauce.',
    angles=A(('first card', '"ICE! It\'s cold when you feel the heat"', 'stakes first'), ('food', '"It\'s like fried rice with extra yum yum sauce!"', 'strange behaviour without a cause'), ('two', '"Two papas in one case"', 'reaction first, cause hidden')), picked=0,
    picked_why='The first card shows how rare it is, so the second one counts. The rice line is the best line, it belongs behind the second card.', first_frame='a pink card is turned to the front', on_mute='the title says he did it twice, both cards are seen with "only 1 exists"',
    beats=[B(0, 'hook', 'start', 'Trae Young, only 1 exists. He plays it cool: "it\'s cold when you feel the heat".', 'What can beat this?', 'the first big card'), B(1, 'setup', 'but', 'Camera flash, a few boxes later: "two papas in one case". Label: papa = only 1 exists.', 'Is it really a second one?', 'the same mark on the back'),
           B(2, 'build', 'so', 'He sees it first: "there is a tectonic shift".', 'Who is on it?', 'he already knows'), B((3, 51.10), 'build', 'so', 'The card is turned on the green flash: Cedric Coward, only 1 exists.', 'What does he say now?', 'the second one'), B((4, None), 'payoff', 'so', '"It\'s like FRIED RICE with extra YUM YUM SAUCE!"', 'What does the buyer say?', 'the strangest comparison'), B(5, 'reaction', 'so', '"How\'s your yum yum?"', '', 'he asks the buyer')],
    payoff=((4, 56.89), 'the best moment of his job sounds like a menu', 'it\'s like FRIED RICE with extra YUM YUM SAUCE!'), why_stop='A pink card with the words "only 1 exists".', why_stay='The title promises a second one, it is only turned at second 11.',
    adds='The original says "2 papas in one case" in the first second. We show the first one, explain the word papa and keep the second one and the rice line for the end.', quote='It\'s like fried rice with extra yum yum sauce', send_to='I would send this to the friend who compares everything with food',
    swipe=[((0, 18.4), 'the first card is over', 'camera flash and the label "a few boxes later"'), ((2, 47.6), 'he only talks', 'he gets louder and sees something we do not see'), ((4, 56.2), 'he walks around', 'the rice line starts there')],
    effects=[OPEN, E('words', '"COLD"', 'he sums up the first win'), E('cut', 'a few boxes later', 'time has passed'), E('object', 'the card is turned', 'the prize is seen'), E('cut', 'from the table to the room', 'new place, the reaction starts'), E('words', '"YUM YUM"', 'the strangest word of the video'), E('words', '"how\'s your YUM YUM?"', 'nobody can answer that question')],
    alone=[((3, 49.8), 'the card is only seen from the back', 'quiet before the big moment')], music=dict(file='Ts Pmo (loop)', why='a baby song under a grown man who yells about fried rice', drop_on=''))
S['03_fr'] = dict(name='03 QuarterJade: we are friends', campaign=QJ, half="fr", source='Sydeon VOD 1:36:28', shape='wish, then the opposite one second later',
    premise='Sydeon explains a game with a glass floor and only asks not to be shot, BUT the floor breaks one second later, SO QuarterJade blames the guy above.',
    why_fun='Everybody has this friend, and the excuse is worse than the shot.',
    angles=A(('question', '"Should I shoot them or just the high ground?"', 'trap question'), ('accusation', '"You literally shot me!"', 'direct accusation at the viewer'), ('promise', '"Don\'t shoot me because we\'re friends, okay?"', 'prediction')), picked=0,
    picked_why='The question gives the rule of the game in three seconds, so the betrayal is understood without a word from us.', first_frame='Sydeon smiles, QuarterJade asks', on_mute='title: do not shoot me, we are friends. Everybody knows what comes next',
    beats=[B(0, 'hook', 'start', 'QuarterJade asks who to shoot.', 'Whom does she hit?', 'a sniper and a question'), B((0, 5.11), 'setup', 'so', 'Sydeon: shoot the floor, the glass has to break. The game is seen.', 'What happens to Sydeon?', 'the rule of the game'), B((0, 9.83), 'build', 'but', '"But don\'t shoot me because we\'re friends, okay?"', 'Does it hold?', 'the only wish'),
           B((0, 14.39), 'build', 'but', 'The floor breaks, red flash: "she literally shot me!" "No, I didn\'t!"', 'Who was it?', 'friendship lasted one second'), B(1, 'payoff', 'but', '"Me? No, I shooted the guy above you."', 'Does anybody believe that?', 'the excuse'), B(2, 'reaction', 'so', '"And I did not shoot you."', '', 'one more denial')],
    payoff=((1, 20.15), 'the excuse is worse than the shot', 'I SHOOTED the GUY ABOVE you.'), why_stop='Two faces and a question about shooting.', why_stay='The title makes everybody wait for the betrayal.',
    adds='In the stream it is 20 seconds inside a two hour video with one view. We show both friends and the breaking floor at the same time.', quote='No, I shooted the guy above you', send_to='I would send this to my gaming friend: you did exactly this to me',
    swipe=[((0, 7.0), 'an explanation', 'the game is seen while she explains'), ((0, 11.9), 'a pause', 'the floor breaks in that pause, label "1 second later"'), ((1, 19.0), 'the argument goes on', 'only the two best excuses stay')],
    effects=[E('words', '"DON\'T"', 'the wish that everything hangs on'), E('words', '"SHOT"', 'the accusation, the friendship is over'), E('words', '"ABOVE"', 'the excuse lands'), E('words', '"I did NOT shoot you"', 'makes fun of how smart the excuse is')],
    alone=[((0, 12.4), 'the floor breaks', 'the game sound is enough')], music=dict(file='wtf u tryna say (loop)', why='lazy beat under a friendly fight', drop_on=''))
S['04_cult'] = dict(name='04 Nico: is this a cult?', campaign=NI, source='c23 34:32', shape='slow confession',
    premise='A guy asks if an online group is a cult, BUT every answer of the host makes it sound more like one, SO in the end the host says it and wants half of his trust fund.',
    why_fun='The host gives up the defence step by step and makes the best cult joke of the whole call.',
    angles=A(('question', '"So this is a CULT, essentially?"', 'trap question'), ('confession', '"Let\'s say it\'s a cult"', 'reaction first, cause hidden'), ('price', '"Half of your trust fund"', 'stakes first')), picked=0,
    picked_why='The question opens everything at once and every later line answers it a little more.', first_frame='a guy with a hood close to the camera', on_mute='the title says one question in a self help group, the word CULT is on the screen',
    beats=[B(0, 'hook', 'start', 'He asks if this is a cult.', 'Is it?', 'the forbidden question'), B(1, 'setup', 'but', 'The host: no, we only started today, how can it be a cult?', 'Is that a good answer?', 'the group is one day old'), B(2, 'build', 'but', '"It seems like a cult to me." "I\'m trying to join."', 'Why would he join?', 'they want in'), B(4, 'build', 'but', '"Here\'s one of the TEN COMMANDMENTS."', 'Will the host admit it?', 'the group has commandments'),
           B(5, 'build', 'so', '"Let\'s just say it\'s a cult." The host laughs: "let\'s say it\'s a cult."', 'What does it cost?', 'the host says it'), B((8, 79.03), 'payoff', 'so', '"HALF of your TRUST FUND."', 'And the guys?', 'the price'), B((8, 81.10), 'reaction', 'so', 'You have been removed.', '', 'they are thrown out')],
    payoff=((8, 79.63), 'the host names the price like a real cult', 'HALF of your TRUST FUND'), why_stop='Somebody asks a stranger if this is a cult.', why_stay='The answers get worse and worse.',
    adds='One of many calls in a long video becomes one line: from no to yes to the price. The kick message stays long enough to read.', quote='Let\'s just say it\'s a cult', send_to='I would send this to a friend with a strange new hobby group',
    swipe=[((2, 34.0), 'the question is answered', 'he does not believe it'), ((4, 43.9), 'the host explains', 'she says commandments'), ((6, 73.0), 'she already said it', 'now it is about a contract and money')],
    effects=[OPEN, E('words', '"COMMANDMENTS"', 'worst possible word for the defence'), E('cut', 'later in the call', 'time has passed'), E('words', '"CULT" from the host', 'marks the second in which the host gives up'), E('words', '"TRUST FUND"', 'the money joke lands on this word'), E('object', 'the message "removed"', 'computer sound for a computer message')],
    alone=[((5, 55.7), 'the host laughs', 'a real laugh')], music=dict(file='sus', why='awkward piano for awkward answers', drop_on=''))
S['05_gab'] = dict(name='05 Nico: wrong meeting', campaign=NI, source='c22 13:27', shape='wrong place, nobody lets you go',
    premise='Gabby opens the wrong Zoom link and wants to leave politely, BUT the strangers insist that this is the right place, SO they ask about the Industrial Revolution and Gabby is gone.',
    why_fun='The only normal person in the room is treated like the guest of honour of a meeting that makes no sense.',
    angles=A(('welcome', '"Hey GABBY, welcome to our meeting"', 'misunderstanding'), ('mistake', '"I think I\'m in the wrong meeting"', 'reaction first, cause hidden'), ('question', '"What do you think about the Industrial Revolution?"', 'trap question')), picked=0,
    picked_why='The nonsense words come first, so everybody understands at once why she thinks she is wrong here.', first_frame='a serious young man with a headset', on_mute='the title says wrong Zoom and cannot leave, her confused face is seen',
    beats=[B(0, 'hook', 'start', 'They greet her: "we\'re hovering over the analysis of the hyper probabilities".', 'What is this meeting?', 'nonsense with a serious face'), B(1, 'setup', 'but', '"I think I\'m in the wrong meeting. Sorry about that."', 'Do they let her go?', 'she wants out'), B(2, 'build', 'but', '"No no no, you\'re in the right space. This is a safe place."', 'What do they want?', 'they keep her'),
           B(3, 'build', 'so', 'The question about foreign policy and the Industrial Revolution.', 'What does she answer?', 'the exam'), B((3, 134.4), 'build', 'but', 'She only stares.', 'Will she say something?', 'silence'), B((3, 135.80), 'payoff', 'so', 'Her picture is gone, the troll smiles. Label: she left the call.', '', 'her answer')],
    payoff=((3, 135.80), 'her answer is to disappear', '(shown) her picture is gone'), why_stop='A serious man says something that makes no sense.', why_stay='We want to know how she gets out.',
    adds='In the original it is a small part of a long nonsense talk with bad jokes. We tell it from her side, and the label shows that she really left.', quote='You\'re in the right space', send_to='I would send this to a coworker: me in every meeting',
    swipe=[((0, 109.6), 'long sentence', 'her confused face, then his hands'), ((2, 119.5), 'they repeat themselves', 'the second time her face is seen'), ((3, 131.0), 'a long question', 'every word makes it more absurd')],
    effects=[OPEN, E('words', '"WRONG"', 'her mistake becomes clear'), E('words', '"SAFE"', 'the creepiest calming word'), E('words', '"REVOLUTION"', 'end of the most absurd question'), E('object', 'her picture disappears', 'computer sound for a person who logs off')],
    alone=[((3, 134.6), 'she stares', 'silence is her answer')], music=dict(file='joyful - chess (slowed)', why='smart chess music for people who only sound smart', drop_on=''))

def edit(n, d):
    """-> out(piece, source time), pieces, words, events, title, length"""
    q = d.get('half')
    if q:
        s = json.load(open(f'{HALF}{q}/spec.json')); P = [(a, b) for a, b, *_ in s['segments']]; W = json.load(open(f'{HALF}{q}/words.json')); T = s['title']; X = [dict(k='sfx', t=0)] + ([dict(k='cflash', seg=1, at=P[1][0])] if s.get('hook_flash', True) else []) + [dict(k='cflash', seg=i, at=P[i][0]) for i in s.get('camera_flash', [])]; X += [dict(e, k=e.get('popup') and 'ipop' or e.get('flash') and 'flash' or 'hit', c=e.get('flash'), f=e.get('sfx'), img=e.get('popup')) for e in s['events']]
        W = [[(w[0], w[2]) for w in W if a <= w[0] < b] for a, b in P]
    else:
        k = n.split('_')[1]; sys.argv = ['x', f'{SP}/{k}.py']; z = importlib.util.spec_from_file_location(k, f'{SP}/{k}.py'); m = importlib.util.module_from_spec(z)
        with contextlib.redirect_stderr(io.StringIO()): z.loader.exec_module(m)
        P = [(p[1], p[2]) for p in m.PIECES[:len(m.SEGS)]]; W = [p[5] for p in m.PIECES[:len(m.SEGS)]]; T = m.TITLE; O = [sum(b - a for a, b in P[:i]) for i in range(len(P) + 1)]
        X = [e for e in m.events(lambda t, i: O[i] + t - m.SEGS[i]['s0']) if e['k'] not in ('track', 'mup')]; X = [dict(e, out=e['t'] / 1.05) for e in X]
    O = [sum(b - a for a, b in P[:i]) for i in range(len(P) + 1)]; out = lambda i, t=None: round((O[i] + (0 if t is None else t - P[i][0])) / 1.05, 2)
    for e in X: e['out'] = round(e['out'], 2) if 'out' in e else out(e['seg'], e['at']) if 'seg' in e else 0.0
    return out, P, W, sorted(X, key=lambda e: e['out']), T, round(O[-1] / 1.05, 2), [] if q else [(round(e[1] / 1.05, 2), e[0]) for e in getattr(m, 'EXTRA_CAPS', [])]


def build(n, d):
    out, P, W, X, T, L, XC = edit(n, d); at = lambda x: out(*(x if isinstance(x, tuple) else (x,))); clean = lambda s: ' '.join(w[1:] if w[:1] in '^*%' else w for w in s.split() if not w.startswith('{')); say = sorted([(out(i, t), w) for i, ws in enumerate(W) for t, w in ws] + XC)
    j = dict(name=d['name'], campaign=d['campaign'], source=d['source'], limits=[15.5 if d['campaign'] == YT else 15, 25], len_ok='', title=[clean(x) for x in T], broll=[])
    j |= {k: d[k] for k in ('premise', 'why_fun', 'shape', 'angles', 'picked', 'picked_why', 'first_frame', 'on_mute', 'why_stop', 'why_stay', 'adds', 'quote', 'send_to', 'music')}; j['music']['level'] = '10 to 12 dB under the voice'
    t = [at(b['at']) for b in d['beats']] + [L]; j['beats'] = [dict(t=[t[i], t[i + 1]], **{k: b[k] for k in ('role', 'join', 'what', 'question', 'new')}, words=' '.join(w for q, w in say if t[i] - .02 <= q < t[i + 1] - .02)) for i, b in enumerate(d['beats'])]
    j['first_words'] = '"' + ' '.join(w for q, w in say if q < 2.2) + '"'; p = d['payoff']; j['payoff'] = dict(t=at(p[0]), what=p[1], words=p[2]); j['swipe'] = [dict(t=at(a), why=w, fix=f) for a, w, f in d['swipe']]; j['alone'] = [dict(t=at(a), what=w, why=y) for a, w, y in d['alone']]
    name = lambda e: {'sfx': 'swoosh in', 'cflash': 'camera flash', 'riser': 'riser', 'hit': 'sound only'}.get(e['k']) or (f'{e["c"]} flash' if e['k'] == 'flash' else f'pop-up {e["img"].rsplit(".", 1)[0]}'); R = [e for e in d['effects'] if e]; j['effects'] = []
    X = [e for e in X if e['k'] != 'riser']
    if d.get('half'): R = [OPEN] + ([E('cut', 'later in the stream', 'shows that time has passed')] * sum(e['k'] == 'cflash' for e in X)) + R; X = [e for e in X if e['k'] == 'sfx'] + [e for e in X if e['k'] == 'cflash'] + [e for e in X if e['k'] not in ('sfx', 'cflash')]
    assert len(R) == len(X), (n, len(R), len(X), [name(e) for e in X])
    for e, r in zip(X, R): j['effects'].append(dict(t=e['out'], what=name(e) + ('' if e['k'] != 'hit' else f': {e["f"].rsplit(".", 1)[0]}'), sound=(e.get('sfx') or e.get('f') or 'shutter').rsplit('.', 1)[0], **r))
    j['effects'].sort(key=lambda e: e['t'])
    for a, b in zip(j['effects'], j['effects'][1:]):
        if a['what'] == b['what'] == 'camera flash': b['same_result'] = 'owner rule: every change of scene gets the camera flash'
    json.dump(j, open(f'{H}/{n}.json', 'w'), indent=1, ensure_ascii=False); return j


if __name__ == '__main__':
    for n in sorted(S): j = build(n, S[n]); print(n, j['beats'][-1]['t'][1], 's, payoff', j['payoff']['t'], [e['t'] for e in j['effects']])
