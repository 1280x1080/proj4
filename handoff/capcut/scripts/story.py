"""The story plan: write it, check it, post it. Nothing is edited before this file says READY.

  python3 story.py new story.json            empty form
  python3 story.py check story.json          FIX lines must be solved, LOOK lines need one honest reason
  python3 story.py post story.json [PLAN.md] prints the idea in the fixed format (and adds it to PLAN.md). Then start editing right away

All times are seconds in the finished video."""
import json, os, re, sys

FORM = dict(name='', campaign='', source='', limits=[15, 25], len_ok='',
    premise='X wants or thinks ..., BUT ..., SO ...', why_fun='', shape='',
    angles=[dict(angle='', hook='', pattern=''), dict(angle='', hook='', pattern=''), dict(angle='', hook='', pattern='')], picked=0, picked_why='',
    first_frame='', first_words='', on_mute='what a viewer understands in the first second without sound', title=['line 1', 'line 2'],
    beats=[dict(t=[0, 1.8], role='hook', join='start', what='', words='', question='question in the viewer\'s head at the END of this beat', new='what is new in this beat', src=''), dict(t=[1.8, 6], role='setup', join='but', what='', words='', question='', new='', src=''), dict(t=[6, 16], role='build', join='so', what='', words='', question='', new='', src=''), dict(t=[16, 19], role='payoff', join='but', what='', words='', question='', new='', src=''), dict(t=[19, 20], role='reaction', join='so', what='', words='', question='', new='', src='')],
    payoff=dict(t=17.5, what='', words=''), why_stop='', why_stay='', adds='what we add that the original clip does not have', quote='line or picture people repeat, argue about or send', send_to='I would send this to the friend who ...',
    swipe=[dict(t=0.8, why='', fix=''), dict(t=5, why='', fix=''), dict(t=12, why='', fix='')],
    broll=[], effects=[], alone=[dict(t=0, what='', why='')], music=dict(file='', why='', drop_on='', level='10 to 12 dB under the voice'))
BROLL = dict(t=0, len=1.2, what='', on_word='', job='show | prove | joke by contrast | hide a cut', source='same footage | drive | free library | public clip', link='', credit='')
EFFECT = dict(t=0, what='', sound='', trigger='words | story | face | object | background | sound | beat | cut', on='exactly what triggers it', reason='what the viewer gets from it')
TRIG = {'words', 'story', 'face', 'object', 'background', 'sound', 'beat', 'cut'}; JOBS = {'show', 'prove', 'joke by contrast', 'hide a cut'}
WEAK = re.compile(r"(felt|feels|was|looks?) (empty|boring|flat)|make it (more )?(interesting|fun|engaging|dynamic)|variety|more energy|^because$|keep (them |people )?(watching|engaged)|engagement|looks? (cool|good|better)", re.I)
BEG = re.compile(r"(like|follow|subscribe|comment|share)\s+(and|&|for|below|if)|link in bio|follow (me|us)|smash that", re.I)
COSM = re.compile(r"\b(captions?|subtitles?|music|songs?|bars?|filters?|zooms?|effects?|sfx|sounds?|mirror(ed)?|speed(ed)?|faster|crop(ped)?|titles?|border|background|colou?rs?|fonts?|flash(es)?|transitions?|new|added?|adding|better|nice|with|and|the|a|an|in|on|of|our|we|it|is|are|plus|some|own|different|other)\b", re.I)
STOP = set("a an the and or but so to of in on at for with his her their he she they it is are was were be been this that who what when how why i you we me my your him them his not no do does did just got get gets one from into out up by as".split())
key = lambda s: {w for w in re.findall(r"[a-z0-9']+", s.lower()) if w not in STOP and len(w) > 1}


def check(d):
    FIX, LOOK, OK = [], [], []; L = float(d['beats'][-1]['t'][1]) if d.get('beats') else 0; pay = d.get('payoff', {}); pt = float(pay.get('t') or 0); title = ' '.join(d['title']) if isinstance(d.get('title'), list) else str(d.get('title', ''))
    need = lambda k, why: FIX.append(f'{k} is empty: {why}') if not str(d.get(k) or '').strip() or d.get(k) == FORM.get(k) else None
    P = d.get('premise', ''); (OK if re.search(r'\bbut\b', P, re.I) and re.search(r'\bso\b', P, re.I) and '...' not in P else FIX).append('premise: ' + (P if '...' not in P else 'write it as "X wants or thinks ..., BUT ..., SO ..."'))
    for k, why in (('why_fun', 'one sentence why this is entertaining'), ('first_frame', 'works like a thumbnail'), ('first_words', 'exact words, or "(no words)"'), ('on_mute', 'the first second must be clear without sound'), ('why_stop', 'why do they stop'), ('why_stay', 'why do they stay'), ('quote', 'one thing to quote, argue about or send'), ('send_to', 'name the friend: I would send this to the friend who ...'), ('shape', 'see references/story.md')): need(k, why)
    A = [a for a in d.get('angles', []) if a.get('hook')]
    if len(A) < 3 or len({a['hook'].lower() for a in A}) < 3: FIX.append('write 3 angles with 3 really different hooks, then choose')
    elif len({a.get('pattern', '').lower() for a in A}) < 2: LOOK.append('all 3 hooks use the same pattern. Is that a real choice?')
    if not d.get('picked_why'): FIX.append('say why the picked angle is better than the other two')
    B = d.get('beats', []); lim = d.get('limits') or [15, 25]
    if B and abs(B[0]['t'][0]) > .01: FIX.append('the first beat must start at 0')
    for i, b in enumerate(B):
        n = f'beat {i} ({b["t"][0]}-{b["t"][1]} s)'
        if i and abs(b['t'][0] - B[i - 1]['t'][1]) > .11: FIX.append(f'{n}: hole or overlap to the beat before')
        for k, why in (('what', 'what do we see'), ('question', 'which question is in the viewer\'s head now'), ('new', 'what is new here? nothing new = delete the beat')):
            if (not str(b.get(k) or '').strip() or b.get(k) == FORM['beats'][0].get(k)) and not (k == 'question' and i == len(B) - 1): FIX.append(f'{n}: "{k}" is empty ({why})')
        if i and b.get('join') not in ('but', 'so'): (FIX if sum(x.get('join') not in ('but', 'so', 'start') for x in B) > 1 else LOOK).append(f'{n}: joined with "{b.get("join")}". Beats are joined with "but" or "so", "and then" is dead weight')
        if b['t'][1] - b['t'][0] > 7 and b.get('role') not in ('payoff',): LOOK.append(f'{n}: {b["t"][1] - b["t"][0]:.1f} s for one idea. What new thing comes inside it?')
    q = [str(b.get('question', '')).lower().strip() for b in B if b.get('question')]
    if len(q) != len(set(q)): LOOK.append('the same question stands in two beats: open the next question before the last one is answered')
    if L and not lim[0] - .01 <= L <= lim[1] + .01: (LOOK if d.get('len_ok') else FIX).append(f'length {L:.1f} s, allowed {lim[0]} to {lim[1]} s' + (f' (reason: {d["len_ok"]})' if d.get('len_ok') else '. Take a whole beat out or a campaign rule into "len_ok"'))
    if not pay.get('what') or not pt: FIX.append('payoff: what exactly, at which second?')
    else:
        if L and pt / L < .55: LOOK.append(f'payoff at {pt / L:.0%} of the video. What keeps people after it?')
        if L - pt > 6: FIX.append(f'{L - pt:.1f} s after the payoff. Hits up to 30 s end 2.4 s after it')
        elif L - pt > 4: LOOK.append(f'{L - pt:.1f} s after the payoff: is every second of it reaction?')
        else: OK.append(f'payoff at {pt:.1f} s, out {L - pt:.1f} s later')
        t, p = key(title), key(str(pay.get('words') or pay['what']))
        if p and len(t & p) / len(p) >= .5: FIX.append(f'the title gives the ending away ({", ".join(sorted(t & p))}). Give the situation, not the ending')
    if not title.strip() or title == 'line 1 line 2': FIX.append('no on-screen title')
    elif len(title.split()) > 14: LOOK.append(f'title has {len(title.split())} words, nobody reads that in 2 s')
    if BEG.search(title): FIX.append('the title begs for likes, follows or comments')
    S = [s for s in d.get('swipe', []) if s.get('why') and s.get('fix')]
    if len(S) < 3: FIX.append(f'only {len(S)} of 3 swipe-away spots have a reason and a fix')
    a = str(d.get('adds', '')); rest = [w for w in re.findall(r"[A-Za-z']{3,}", COSM.sub(' ', a))]
    if not a.strip() or a == FORM['adds']: FIX.append('what do we add that the original does not have? No answer means no video')
    elif len(rest) < 4: FIX.append('"adds" lists only cosmetics (captions, music, zooms). Platforms count that as a copy: add a story order, a contrast, an own point of view')
    E = sorted(d.get('effects', []), key=lambda e: e['t']); prev = None
    for e in E:
        n = f'effect at {e["t"]} s ({e.get("what")})'; r = str(e.get('reason', '')); ris = 'riser' in str(e.get('what', '')).lower() or 'silence' in str(e.get('what', '')).lower() or 'music' in str(e.get('what', '')).lower()
        if e.get('trigger') not in TRIG: FIX.append(f'{n}: trigger must be one of {", ".join(sorted(TRIG))}')
        if not str(e.get('on', '')).strip(): FIX.append(f'{n}: what exactly triggers it? No trigger = no effect')
        if len(r.split()) < 3 or WEAK.search(r): FIX.append(f'{n}: "{r}" is not a reason')
        if prev is not None and not ris:
            if str(prev.get('what', '')).lower().strip() == str(e.get('what', '')).lower().strip() and not e.get('same_result'): FIX.append(f'{n}: same effect twice in a row (allowed only for a repeated result: "same_result": "fail, fail, win")')
            if 0.03 < e['t'] - prev['t'] < 1.0: FIX.append(f'{n}: only {e["t"] - prev["t"]:.1f} s after the last one')
        if pt and pt - 1.2 < e['t'] < pt - .05 and not ris: FIX.append(f'{n}: comes {pt - e["t"]:.1f} s before the payoff. Keep quiet before the big moment')
        for z in d.get('alone', []):
            if z.get('what') and abs(float(z['t']) - e['t']) < .4: FIX.append(f'{n}: sits on a moment that is left alone on purpose ({z["what"]})')
        if not ris: prev = e
    if L and len(E) / L * 10 > 6: LOOK.append(f'{len(E) / L * 10:.1f} effects per 10 s. Hits have about 2, the loudest house style about 5')
    if not [z for z in d.get('alone', []) if z.get('what') and z.get('why')]: FIX.append('name at least one strong moment that gets NO effect (42 of 46 hits have one)')
    for b in d.get('broll', []):
        n = f'b-roll at {b["t"]} s ({b.get("what")})'
        if b.get('job') not in JOBS: FIX.append(f'{n}: needs one job: {", ".join(sorted(JOBS))}')
        if not b.get('on_word'): FIX.append(f'{n}: on which word does it land?')
        if not .5 <= float(b.get('len', 0)) <= 2.01: LOOK.append(f'{n}: {b.get("len")} s long, usual is 0.5 to 2 s')
        if pt and b['t'] < pt + 1.0 and b['t'] + float(b.get('len', 0)) > pt - .3: FIX.append(f'{n}: covers the payoff or the reaction')
        if b.get('source') not in ('same footage', 'drive') and not (b.get('link') and b.get('credit')): FIX.append(f'{n}: write link and creator down for the credit')
    m = d.get('music') or {}
    if m.get('file') and not m.get('why'): FIX.append('why this song? Feeling and moment')
    return FIX, LOOK, OK


def post(d):
    t = d['title'] if isinstance(d['title'], str) else ' / '.join(d['title']); B = '\n'.join(f'- {b["t"][0]:g} to {b["t"][1]:g} s ({b["role"]}{"" if b["join"] == "start" else ", " + b["join"].upper()}): {b["what"]}' + (f' "{b["words"]}"' if b.get('words') else '') + (f'  *Viewer asks: {b["question"]}*' if b.get('question') else '') for b in d['beats'])
    br = '; '.join(f'{b["t"]:g} s {b["what"]} on "{b["on_word"]}" ({b["job"]})' for b in d.get('broll', [])) or 'none, the footage shows everything'
    return f'''### IDEA: {d["name"]}

**Premise:** {d["premise"]}
**First frame and first words:** {d["first_frame"]}. {d["first_words"]}
**Beats:**
{B}
**Payoff ({d["payoff"]["t"]:g} s):** {d["payoff"]["what"]}
**Why they stop:** {d["why_stop"]}
**Why they stay:** {d["why_stay"]}
**What we add:** {d["adds"]}
**B-roll:** {br}
**Title:** {t}
'''


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ('new', 'check', 'post'): sys.exit(__doc__)
    cmd, p = sys.argv[1:3]
    if cmd == 'new': json.dump(FORM, open(p, 'x', encoding='utf8'), indent=1, ensure_ascii=False); print(p, '\none b-roll entry:', json.dumps(BROLL), '\none effect entry:', json.dumps(EFFECT)); return
    d = json.load(open(p, encoding='utf8')); F, K, O = check(d)
    if cmd == 'check' or F:
        print(('NOT READY' if F else 'READY') + f': {d.get("name")}'); [print('FIX  ', x) for x in F]; [print('LOOK ', x) for x in K]; [print('ok   ', x) for x in O]
        if cmd == 'post': print('solve the FIX lines first, then post')
        sys.exit(1 if F else 0)
    x = post(d); print(x)
    if len(sys.argv) > 3: open(sys.argv[3], 'a', encoding='utf8').write(x + '\n'); print('added to', sys.argv[3])


if __name__ == '__main__': main()
