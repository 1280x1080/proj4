W='/tmp/claude-0/s/873993270388/scratchpad/c5/w4/'; G='/tmp/claude-0/s/873993270388/scratchpad/c5/gmsrc/'; E='/tmp/claude-0/s/873993270388/scratchpad/wv2/emoji/ios160/'; M='/tmp/claude-0/s/873993270388/scratchpad/wv2/meme/'; P='/tmp/claude-0/s/873993270388/scratchpad/c5/pop/'
A=G+'StableRonaldo_02-51-14_1406_translation.mp4'; WA=W+'StableRonaldo_02-51-14_1406_translation.json'
TITLE='these {G}Gentle Monster{W} glasses translate {Y}in real time{W}'
MUSIC=('The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', 0.0, 0.5)
FIX={'MELMO':'MALMÖ','DE NERO':'DINERO'}
SEGS=[dict(src=A,words=WA,a=4.40,b=8.10,x=520),
      dict(src=A,words=WA,a=19.70,b=24.00,x=688,z=1.2,y=180,act=[(0.1,1.6,'*MARLON SPEAKS SWEDISH*')],arrow=[(0.2,1.8,860,385,45)],pop=[(2.9,0.9,P+'sweden.png',300,0,0)]),
      dict(src=A,words=WA,a=29.06,b=31.70,x=628,z=1.2,y=180,act=[(0.1,1.4,'*GLASSES TRANSLATED IT*')]),
      dict(src=A,words=WA,a=33.20,b=35.40,x=628,z=1.2,y=180,fl=[(0.3,'green',('correct sfx.mp3',0.45))],pop=[(0.9,0.9,E+'1f92f.png',160,0,0)]),
      dict(src=A,words=WA,a=39.45,b=40.55,x=470),
      dict(src=A,words=WA,a=43.35,b=44.95,x=300,flip=1,act=[(0.05,1.2,'*SPANISH TEST*')],pop=[(0.9,0.7,E+'1f4b0.png',160,0,0)]),
      dict(src=A,words=WA,a=45.95,b=48.10,x=430,pop=[(1.1,1.0,M+'clueless_monkey.png',560,540,620,'slam')],fl=[(1.1,'red',('fahhh sfx.mp3',0.4))],punch=[(1.7,0.12)])]
