"""Bad Taste edit specs. Rules (user + EDITING GUIDELINE v2):
- title colours by meaning: green = highlight / important, red = bad news, yellow = numbers
- BOOM (aggressive) pop-up only for images WITH their background; removed-bg images -> swoosh pop, centred and big,
  with swoosh / ding / fah sfx
- sfx picked for what is happening (shorts humour), music under the whole video, always audible
- songs: BYB x Trevor BGSONGS, start points from EDITING GUIDELINE v2"""
import json, subprocess, re
SONGS = '/tmp/claude-0/s/873993270388/scratchpad/res/songs/'
P = json.load(open('/dev/shm/btpub/sfx_peaks.json'))
def dur(n): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/dev/shm/btpub/clips/{n}.mp4']))
def lufs(f):
    o = subprocess.run(['ffmpeg','-i',f,'-af','ebur128','-f','null','-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
def W(n): return json.load(open(f'/dev/shm/bt/{n}.cap.json'))
def at(words, w, k=1):
    c = 0
    for o in words:
        if o['w'].lower() == w.lower():
            c += 1
            if c == k: return o['s']
    raise KeyError(w)
def S(f, t, vol=0.8, len_=3): return {'at': round(t, 3), 'src': 'bt/sfx/' + f, 'peak': P[f]['peak'], 'vol': vol, 'len': len_}
def T(*a): return [{'t': x} if isinstance(x, str) else x for x in a]
def music(n, song, start, below):
    """cut the song part, loop if short, level it `below` dB under the clip's speech, fade the end"""
    d = dur(n); out = f'/dev/shm/btpub/music/{n}.m4a'; target = lufs(f'/dev/shm/btpub/clips/{n}.mp4') - below
    subprocess.run(['ffmpeg','-v','error','-y','-stream_loop','-1','-ss',str(start),'-i',SONGS + song,'-t',str(d + 0.3),
        '-af',f'loudnorm=I={target:.1f}:TP=-3:LRA=11,afade=t=out:st={d - 0.5:.2f}:d=0.5','-ar','48000','-c:a','aac','-b:a','192k',out], check=True)
    return {'src': f'bt/music/{n}.m4a', 'start': 0, 'vol': 1.0}
G, R, Y, WH = '#5BFF1E', '#FF2D2D', '#FFE81E', '#ffffff'
def swoosh(t, img, d=1.3): return {'at': t, 'img': 'bt/meme/' + img, 'kind': 'swoosh', 'dur': d}
specs = {}

w = W('worms'); a = lambda x, k=1: at(w, x, k)
specs['worms'] = dict(
    title=[T('Bro ate ', {'t': 'WORMS', 'c': R}, ' in his chicken'), T('and kept a ', {'t': 'straight face', 'c': G}, ' ', {'e': '1f62d'}, {'e': '1f64f'})],
    sub='(he got the bad taste dish)', subUntil=a('real'),
    music=('Let Me Know on Melodica - Meme Sound Effect [l-YqEViY_xE].mp3', 0, 8),
    flashes=[{'at': a('worms'), 'color': G}, {'at': a('Oh'), 'color': R}],
    sfx=[S('rizz_sfx.mp3', a('baby'), 0.7),                                  # "I ate worms, baby" said like a flex
         S('studio-audience-awwww-sound-fx.mp3', a('life'), 0.55),           # "a real low point in my life"
         S('sudden-suspense-sound-effect.mp3', a('means'), 0.6),             # "Oh, I know what that means"
         S('swoosh-sound-effects.mp3', a('like'), 0.8),                      # pop-up: the worms reveal
         S('akward_sfx.mp3', a('sorry'), 0.7),                               # "I'm so sorry"
         S('anime-wow-sound-effect.mp3', a('Wow'), 0.6)],                    # "Wow, they really were worms"
    pops=[swoosh(a('like'), 'genuinely_shocked.png')],
    zooms=[{'at': a('means') - 0.4, 'dur': 1.4, 'from': 1.0, 'to': 1.18, 'y': 0.4}, {'at': a('sour'), 'dur': 0.3, 'from': 1.0, 'to': 1.12, 'y': 0.4}],
    stickers=[{'at': a('worms', 3), 'dur': 0.9, 'e': '1f62d', 'x': 790, 'y': 300, 'size': 170}],
)
w = W('gag'); a = lambda x, k=1: at(w, x, k)
specs['gag'] = dict(
    title=[T('Bro ', {'t': 'FAKE gagged', 'c': R}, ' to fool'), T('the ', {'t': 'whole table', 'c': G}, ' ', {'e': '1f62d'}, {'e': '1f64f'})],
    sub='(everyone had to act disgusted)', subUntil=a('Well'),
    music=('Ts Pmo.mp3', 0, 8),
    flashes=[{'at': a('horrible'), 'color': R}, {'at': a('Fake'), 'color': Y}],
    sfx=[S('ceeday-huh-sound-effect__1_.mp3', a('microscopic'), 0.7),       # "microscopic amount of gravy"
         S('fahhh_sfx.mp3', a('horrible'), 0.7),                            # "that's bloody horrible"
         S('impostor-sus.mp3', a('Fake'), 0.75),                            # the table calls the fake gag: sus
         S('swoosh-sound-effects.mp3', a('acting'), 0.8),                   # pop-up
         S('akward_sfx.mp3', a('gag', 3) + 0.25, 0.7)],                     # "he does gag at the word gag"
    pops=[swoosh(a('acting'), 'trying_not_to_laugh.png')],
    zooms=[{'at': a('Oh'), 'dur': 2.0, 'from': 1.0, 'to': 1.15, 'y': 0.4}, {'at': a('Fake'), 'dur': 0.3, 'from': 1.0, 'to': 1.12}],
    actions=[{'at': 7.2, 'dur': 1.2, 'text': '*fake gags*', 'y': 0.16}],
    stickers=[{'at': a('gag', 3), 'dur': 0.9, 'e': '1f480', 'x': 820, 'y': 320, 'size': 160}],
)
w = W('bowels'); a = lambda x, k=1: at(w, x, k)
specs['bowels'] = dict(
    title=[T('They tried the ', {'t': '2 MILLION', 'c': Y}), T('scoville ', {'t': 'hot sauce', 'c': R}, ' ', {'e': '1f525'}, {'e': '1f62d'})],
    sub='(after the game ended)', subUntil=a('How'),
    music=('Say Goodbye - Lodoni.mp3', 0, 11),
    flashes=[{'at': a('Wow'), 'color': WH, 'peak': 0.6}, {'at': a('hot'), 'color': R}, {'at': a('awful', 2), 'color': R}, {'at': a('die'), 'color': WH, 'peak': 0.7}],
    sfx=[S('anime-wow-sound-effect.mp3', 0.1, 0.6),                           # first taste
         S('swoosh-sound-effects.mp3', a('evaporate'), 0.8),                  # pop-up: "my bowels are about to evaporate"
         S('metal-gear-solid-alert-sound-effect.mp3', a('hot'), 0.6),         # "it's really hot"
         S('windows-error-sound_9PcNR0C.mp3', a('awful', 2), 0.6),            # "that is awful"
         S('ngeonggg.mp3', a('die'), 0.7)],                                   # "someone can die of that"
    pops=[swoosh(a('evaporate'), 'cooked.png')],
    zooms=[{'at': a('hot'), 'dur': 0.35, 'from': 1.0, 'to': 1.14, 'y': 0.4}, {'at': a('burning'), 'dur': 1.0, 'from': 1.0, 'to': 1.15, 'y': 0.42}],
    stickers=[{'at': a('lips'), 'dur': 1.0, 'e': '1f525', 'x': 560, 'y': 720, 'size': 150},
              {'at': a('die'), 'dur': 0.9, 'e': '1f480', 'x': 820, 'y': 320, 'size': 160}],
)
w = W('reaper'); a = lambda x, k=1: at(w, x, k)
specs['reaper'] = dict(
    title=[T('Bro has a ', {'t': '5K RACE', 'c': G}, ' tomorrow'), T('and they bring out ', {'t': 'THIS', 'c': R}, ' ', {'e': '1f631'}, {'e': '1f940'})],
    sub='(one cake has Carolina Reaper in it)', subUntil=a('Oh'),
    music=('One Piece OST - Mother Sea (First Part) [Extended Version] [o231fOo8cNg] start from 0.50.mp3', 50, 8),
    flashes=[{'at': a('Reaper'), 'color': R}, {'at': a('race'), 'color': G}],
    sfx=[S('metal-gear-solid-alert-sound-effect.mp3', a('Reaper'), 0.6),     # "Carolina Reaper hot sauce"
         S('swoosh-sound-effects.mp3', a('600,000'), 0.8),                    # pop-up: 600,000 scoville
         S('akward_sfx.mp3', a('right'), 0.6),                                # "and the bathroom is there, right?"
         S('ding_sfx.mp3', a('race'), 0.7),                                   # "I've got a race tomorrow"
         S('hd-pew.mp3', a('propel'), 0.7)],                                  # "it might propel you faster"
    pops=[swoosh(a('600,000'), 'shock.png')],
    zooms=[{'at': a('praying'), 'dur': 1.2, 'from': 1.0, 'to': 1.15, 'y': 0.4}, {'at': a('propel'), 'dur': 0.3, 'from': 1.0, 'to': 1.15, 'y': 0.4}],
    stickers=[{'at': a('faster'), 'dur': 0.75, 'e': '1f62d', 'x': 800, 'y': 300, 'size': 160}],
)
w = W('garlic'); a = lambda x, k=1: at(w, x, k)
specs['garlic'] = dict(
    title=[T('Bro bit a ', {'t': 'WHOLE garlic clove', 'c': R}), T('and it ', {'t': "wasn't even peeled", 'c': Y}, ' ', {'e': '1f62d'}, {'e': '1f940'})],
    sub='(he got the bad taste samosa)', subUntil=a('And'),
    music=('wtf u tryna say (official video).mp3', 0, 8),
    flashes=[{'at': a('garlic'), 'color': R}, {'at': a('peeled'), 'color': Y}],
    sfx=[S('correct_sfx.mp3', a('great'), 0.6),                               # "first bite, it was great"
         S('metal-gear-solid-alert-sound-effect.mp3', a('garlic'), 0.6),      # "huge clove of garlic"
         S('ceeday-huh-sound-effect__1_.mp3', a('that'), 0.7),                # "what is that?"
         S('swoosh-sound-effects.mp3', a('peeled'), 0.8),                     # pop-up
         S('akward_sfx.mp3', a('reeking'), 0.7)],                                # "reeking off of me"
    pops=[swoosh(a('peeled'), 'cooked_dog.png')],
    zooms=[{'at': a('huge'), 'dur': 0.9, 'from': 1.0, 'to': 1.16, 'y': 0.4}, {'at': a('train'), 'dur': 1.5, 'from': 1.0, 'to': 1.12, 'y': 0.4}],
    stickers=[{'at': a('reeking'), 'dur': 0.9, 'e': '1f480', 'x': 820, 'y': 320, 'size': 160}],
)
w = W('bowl'); a = lambda x, k=1: at(w, x, k)
specs['bowl'] = dict(
    title=[T('Picking the ', {'t': 'FIRST', 'c': G}, ' bowl when'), T({'t': 'one is sabotaged', 'c': R}, ' ', {'e': '1f62d'}, {'e': '1f940'})],
    sub='(can you spot the bad one?)', subUntil=a('This', 2),
    music=('The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', 0, 8),
    flashes=[{'at': a('bad'), 'color': R}],
    sfx=[S('rizz_sfx.mp3', a('honor'), 0.6),                                  # "such an honour"
         S('sudden-suspense-sound-effect.mp3', 4.3, 0.6),                     # overhead shot of the bowls
         S('swoosh-sound-effects.mp3', a('bad'), 0.8), S('fahhh_sfx.mp3', a('bad') + 0.15, 0.7),   # pop-up, "that's bad" = bad pick
         S('akward_sfx.mp3', a('did'), 0.7)],                                 # "I don't know what I did"
    pops=[swoosh(a('bad'), 'clueless_monkey.png')],
    zooms=[{'at': 3.9, 'dur': 1.4, 'from': 1.0, 'to': 1.15, 'y': 0.5}],
    stickers=[{'at': a('good'), 'dur': 0.8, 'e': '1f62d', 'x': 800, 'y': 300, 'size': 160}],
)
for n, s in specs.items():
    song, start, below = s.pop('music')
    d = dict(dur=round(dur(n), 3), clip=f'bt/clips/{n}.mp4', words=W(n), capSize=96, capY=0.7, music=music(n, song, start, below), **s)
    json.dump(d, open(f'/home/user/ref-texts/src/bt/data/{n}.json', 'w'))
    print(n, d['dur'], [(x['src'].split('/')[-1][:12], x['at']) for x in d['sfx']])
