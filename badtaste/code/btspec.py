import json, subprocess
P = json.load(open('/dev/shm/btpub/sfx_peaks.json'))
def pk(f):
    for k, v in P.items():
        if k == f: return v['peak']
    raise KeyError(f)
def dur(n): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/dev/shm/btpub/clips/{n}.mp4']))
def W(n): return json.load(open(f'/dev/shm/bt/{n}.cap.json'))
def at(words, w, k=1):
    c = 0
    for o in words:
        if o['w'].lower() == w.lower():
            c += 1
            if c == k: return o['s']
    raise KeyError(w)
def S(f, t, vol=0.8, len_=3): return {'at': round(t, 3), 'src': 'bt/sfx/' + f, 'peak': pk(f), 'vol': vol, 'len': len_}
def T(*a): return [{'t': x} if isinstance(x, str) else x for x in a]
G, R, Y = '#5BFF1E', '#FF2D2D', '#FFE81E'
specs = {}

w = W('worms'); a = lambda x, k=1: at(w, x, k)
specs['worms'] = dict(
    title=[T('Bro ate ', {'t': 'WORMS', 'c': G}, ' in his chicken'), T('and kept a straight face ', {'e': '1f62d'}, {'e': '1f64f'})],
    sub='(one of them got the bad taste)', subUntil=a('real'),
    music={'src': 'bt/music/sus.mp3', 'start': 0, 'vol': 0.10},
    flashes=[{'at': a('worms'), 'color': G}, {'at': a('Oh', 2), 'color': R}, {'at': a('worms', 4), 'color': '#ffffff', 'peak': 0.7}],
    sfx=[S('ding_sfx.mp3', a('worms')), S('shock_sfx.mp3', a('like'), 0.9), S('fahhh_sfx.mp3', a('Oh', 2), 0.7),
         S('akward_sfx.mp3', a('sorry'), 0.7), S('pop_7e9Is8L.mp3', a('worms', 4))],
    pops=[{'at': a('like'), 'img': 'bt/meme/genuinely_shocked.png', 'fit': 'contain'}],
    zooms=[{'at': a('sour'), 'dur': 0.35, 'from': 1.0, 'to': 1.15, 'y': 0.4}, {'at': a('know'), 'dur': 1.0, 'from': 1.15, 'to': 1.2, 'y': 0.4}],
    stickers=[{'at': a('low'), 'dur': 1.1, 'e': '1f940', 'x': 820, 'y': 330, 'size': 150},
              {'at': a('worms', 4), 'dur': 1.0, 'e': '1f62d', 'x': 790, 'y': 300, 'size': 170}],
)
w = W('gag'); a = lambda x, k=1: at(w, x, k)
specs['gag'] = dict(
    title=[T('Bro ', {'t': 'FAKE', 'c': R}, ' gagged to fool'), T('the whole table ', {'e': '1f62d'}, {'e': '1f64f'})],
    sub='(they all had to act disgusted)', subUntil=a('Well'),
    music={'src': 'bt/music/chess.mp3', 'start': 0, 'vol': 0.11},
    flashes=[{'at': a('horrible'), 'color': R}, {'at': a('Fake'), 'color': Y}, {'at': a('gag', 3), 'color': G}],
    sfx=[S('bell-miss.mp3', a('microscopic'), 0.6), S('fahhh_sfx.mp3', a('horrible'), 0.7), S('ceeday-huh-sound-effect_1.mp3', a('Fake'), 0.8),
         S('shock_sfx.mp3', a('acting'), 0.85), S('akward_sfx.mp3', a('gag', 3) + 0.35, 0.7)],
    pops=[{'at': a('acting'), 'img': 'bt/meme/trying_not_to_laugh.png'}],
    zooms=[{'at': a('Oh'), 'dur': 2.0, 'from': 1.0, 'to': 1.18, 'y': 0.4}, {'at': a('Fake'), 'dur': 0.3, 'from': 1.0, 'to': 1.12}],
    actions=[{'at': 9.3, 'dur': 1.1, 'text': '*gags*', 'y': 0.16}],
    stickers=[{'at': a('gag', 3), 'dur': 1.2, 'e': '1f480', 'x': 820, 'y': 320, 'size': 160}],
)
w = W('bowels'); a = lambda x, k=1: at(w, x, k)
specs['bowels'] = dict(
    title=[T('They tried the ', {'t': '2 MILLION', 'c': R}), T('scoville hot sauce ', {'e': '1f525'}, {'e': '1f62d'})],
    sub='(after the game ended)', subUntil=a('How'),
    music={'src': 'bt/music/funk.mp3', 'start': 0, 'vol': 0.10},
    flashes=[{'at': a('god'), 'color': R}, {'at': a('evaporate'), 'color': Y}, {'at': a('awful', 2), 'color': R}, {'at': a('die'), 'color': '#ffffff', 'peak': 0.75}],
    sfx=[S('anime-wow-sound-effect.mp3', a('god'), 0.6), S('shock_sfx.mp3', a('bowels'), 0.85), S('metal-gear-solid-alert-sound-effect.mp3', a('awful', 2), 0.6),
         S('ngeonggg.mp3', a('die'), 0.75)],
    pops=[{'at': a('bowels'), 'img': 'bt/meme/cooked_dog.png'}],
    zooms=[{'at': a('hot'), 'dur': 0.4, 'from': 1.0, 'to': 1.14, 'y': 0.4}, {'at': a('burning'), 'dur': 1.0, 'from': 1.0, 'to': 1.15, 'y': 0.42}],
    stickers=[{'at': a('lips'), 'dur': 1.2, 'e': '1f525', 'x': 560, 'y': 720, 'size': 150},
              {'at': a('die'), 'dur': 1.0, 'e': '1f480', 'x': 820, 'y': 320, 'size': 160}],
)
w = W('reaper'); a = lambda x, k=1: at(w, x, k)
specs['reaper'] = dict(
    title=[T('Bro has a ', {'t': '5K RACE', 'c': G}, ' tomorrow'), T('and they bring out THIS ', {'e': '1f631'}, {'e': '1f940'})],
    sub='(Carolina Reaper hot sauce)', subUntil=a('Oh'),
    music={'src': 'bt/music/suspense.mp3', 'start': 0, 'vol': 0.10},
    flashes=[{'at': a('Reaper'), 'color': R}, {'at': a('600,000'), 'color': Y}, {'at': a('race'), 'color': G}, {'at': a('faster'), 'color': '#ffffff', 'peak': 0.7}],
    sfx=[S('metal-gear-solid-alert-sound-effect.mp3', a('Reaper'), 0.6), S('shock_sfx.mp3', a('600,000'), 0.85), S('ding_sfx.mp3', a('race'), 0.7),
         S('ceeday-huh-sound-effect_1.mp3', a('faster'), 0.75), S('akward_sfx.mp3', a('bathroom', 2) + 0.05, 0.7)],
    pops=[{'at': a('600,000'), 'img': 'bt/meme/shock.png', 'fit': 'contain'}],
    zooms=[{'at': a('praying'), 'dur': 1.2, 'from': 1.0, 'to': 1.15, 'y': 0.4}, {'at': a('bathroom', 2), 'dur': 0.6, 'from': 1.0, 'to': 1.15, 'y': 0.4}],
    stickers=[{'at': a('bathroom', 2), 'dur': 1.0, 'e': '1f62d', 'x': 800, 'y': 300, 'size': 160}],
)
for n, s in specs.items():
    d = dict(dur=round(dur(n), 3), clip=f'bt/clips/{n}.mp4', words=W(n), capSize=96, capY=0.7, **s)
    json.dump(d, open(f'/home/user/ref-texts/src/bt/data/{n}.json', 'w'))
    print(n, d['dur'], [(x['src'].split('/')[-1], x['at']) for x in d['sfx']])
