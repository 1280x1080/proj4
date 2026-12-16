W='/tmp/claude-0/s/873993270388/scratchpad/c5/w4/'; G='/tmp/claude-0/s/873993270388/scratchpad/c5/gmsrc/'; E='/tmp/claude-0/s/873993270388/scratchpad/wv2/emoji/ios160/'; M='/tmp/claude-0/s/873993270388/scratchpad/wv2/meme/'; P='/tmp/claude-0/s/873993270388/scratchpad/c5/pop/'
A=G+'Lacy_02-40-45_1420_translation.mp4'; WA=W+'Lacy_02-40-45.json'
B=G+'Lacy_02-42-03_1422_translation.mp4'; WB=W+'Lacy_02-42-03.json'
TITLE='they really had a {G}full conversation{W} in {B}French{W}'
MUSIC=('Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', 0.0, 0.5)
FIX={}
SEGS=[dict(src=A,words=WA,a=3.92,b=8.80,x=570,arrow=[(0.2,1.6,380,410,135)],pop=[(1.0,0.9,P+'france.png',300,0,0)]),
      dict(src=A,words=WA,a=24.98,b=26.30,x=290),
      dict(src=A,words=WA,a=28.40,b=31.56,x=290,flip=1,pop=[(1.1,1.0,E+'1f914.png',160,0,0)],fl=[(0.15,'green',('ding sfx.mp3',0.45))]),
      dict(src=B,words=WB,a=7.04,b=8.38,x=470,fl=[(0.1,'red',('ceeday-huh-sound-effect (1).mp3',0.45))]),
      dict(src=B,words=WB,a=8.38,b=9.33,x=410,punch=[(0.4,0.12)],pop=[(0.45,1.0,M+'genuinely_shocked.png',560,540,620,'slam')],fl=[(0.45,'red',('fahhh sfx.mp3',0.4))]),
      dict(src=B,words=WB,a=15.20,b=16.80,x=300,pop=[(0.6,1.0,E+'1f62d.png',160,0,0)])]
