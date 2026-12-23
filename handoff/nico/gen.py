S='/tmp/claude-0/s/873993270388/scratchpad'
V={
'nt':dict(O=550,music=('joyful - chess (slowed).mp3',0.0,-13),title=['She ate *MEAT* for $250','and never got paid {1f62d}{1f64f}'],
 segs=[(659.60,664.50),(553.60,556.50),(593.50,595.00),(562.75,563.95),(605.95,609.35),(636.10,644.00),(648.00,658.30),(667.35,673.55),(680.95,682.45)],
 ev=[('sfx','ding sfx.mp3',0),('flash','red',664.19,0),('cflash',553.62,1),('flash','green',555.56,1),('sfx','money sfx.mp3',594.51,2),
     ('sfx','akward sfx.mp3',563.00,3),('sfx','vine-boom.mp3',609.03,4),('cflash',636.12,5),('sfx','anime-wow-sound-effect.mp3',640.2,5),
     ('flash','red',653.22,6),('sfx','bell-miss.mp3',654.02,6),('sfx','windows-error-sound_9PcNR0C.mp3',672.07,7),('flash','red',682.11,8),('sfx','vine-boom.mp3',682.11,8)]),
'nj':dict(O=1398,music=('Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3',0.0,-13),title=['He brought his *DEAD* *DOG*','to a vegan cooking class {1f62d}{1f64f}'],
 segs=[(1524.30,1528.25),(1401.95,1405.75),(1409.85,1411.30),(1450.10,1454.15),(1456.80,1460.60),(1463.00,1464.30),(1468.55,1469.95),(1488.85,1489.45),(1495.55,1499.45),(1500.90,1505.20),(1505.75,1508.50),(1513.80,1517.80),(1566.80,1568.60)],
 ev=[('sfx','akward sfx.mp3',0),('flash','red',1527.62,0),('cflash',1401.97,1),('sfx','shock sfx.mp3',1405.32,1),('flash','green',1453.68,3),
     ('sfx','ceeday-huh-sound-effect (1).mp3',1469.58,6),('flash','red',1498.72,8),('sfx','vine-boom.mp3',1498.72,8),('sfx','anime-wow-sound-effect.mp3',1507.68,10),
     ('flash','green',1515.72,11),('flash','red',1568.44,12),('sfx','bell-miss.mp3',1568.44,12)]),
'ng':dict(O=125,music=('Let Me Know Meme - Best Part Looped (Slowed).mp3',0.0,-13),title=['He won *$10K* and refused','to split it with them {1f62d}{1f64f}'],
 segs=[(1048.40,1049.80),(1055.30,1058.70),(130.20,138.30),(139.70,147.20),(151.90,152.25),(887.65,890.95),(891.90,894.55),(896.55,901.60),(918.00,924.35),(948.90,954.10),(982.10,983.15),(1039.35,1042.35),(1073.40,1076.50)],
 ev=[('sfx','akward sfx.mp3',0),('flash','red',1057.78,1),('cflash',130.22,2),('flash','green',138.03,2),('flash','red',146.81,3),('sfx','money sfx.mp3',152.10,4),
     ('cflash',887.67,5),('flash','green',891.94,6),('flash','red',896.88,7),('sfx','studio-audience-awwww-sound-fx.mp3',922.70,8),('sfx','shock sfx.mp3',953.02,9),
     ('flash','red',982.72,10),('sfx','ceeday-huh-sound-effect (1).mp3',1041.86,11),('flash','green',1076.37,12),('sfx','vine-boom.mp3',1076.37,12)]),
'nz':dict(O=700,music=('sinking tung.mp3',0.0,-14),title=['He *ZOOM* *BOMBED* a karaoke class','and blamed it on Jo {1f62d}{1f64f}'],
 segs=[(728.80,736.90),(712.00,728.70),(737.00,743.00),(746.55,751.50),(753.20,766.30)],
 ev=[('sfx','ding sfx.mp3',0),('flash','red',731.26,0),('sfx','windows-error-sound_9PcNR0C.mp3',733.20,0),('cflash',712.02,1),('sfx','metal-gear-solid-alert-sound-effect.mp3',713.0,1),
     ('sfx','ceeday-huh-sound-effect (1).mp3',716.20,1),('flash','red',722.28,1),('sfx','shock sfx.mp3',728.18,1),('cflash',746.57,3),('flash','green',750.50,3),
     ('flash','red',760.36,4),('sfx','vine-boom.mp3',765.82,4)]),
}
for n,v in V.items():
    O=v['O']; L=[]
    for e in v['ev']:
        if e[0]=='sfx' and len(e)==3 and e[2]==0 and e[1] in('ding sfx.mp3','akward sfx.mp3'): L.append(f"        dict(k='sfx', f='{e[1]}', t=0.0, db=-10, start=True),"); continue
        if e[0]=='sfx': L.append(f"        dict(k='sfx', f='{e[1]}', t=et(r({e[2]}), {e[3]}), db=-11, start=True),")
        elif e[0]=='flash': L.append(f"        dict(k='flash', c='{e[1]}', t=et(r({e[2]}), {e[3]})),")
        else: L.append(f"        dict(k='cflash', t=et(r({e[1]}), {e[2]})),")
    segs='\n'.join(f"    dict(s0=r({a:.2f}), s1=r({b:.2f}), cams=[(0, C(960), 0)])," for a,b in v['segs'])
    open(f'specs/{n}.py','w').write(f"""S = '{S}'
SRC = KSRC = '/dev/shm/k/{n}.mkv'; WORDS = S + '/nico/clips/{n}.json'
O = {O}.0
def r(t): return round(t - O, 3)
CAP_Y = 1060
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = {v['title']!r}
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {{}}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = {v['music']!r}
def C(cx, h=900, cy=470): return (cx, cy, h)   # crop above Nico's burned-in subtitles (y>930)
SEGS = [
{segs}
]
def events(et):
    return [
""" + '\n'.join(L) + "\n    ]\n")
print('ok')
