W='/tmp/claude-0/s/873993270388/scratchpad/c5/w3/'; G='/dev/shm/gmx/Lacy/'
A=G+'Lacy_02-43-22_1423_gemini.mp4'; WA=W+'Lacy_02-43-22_1423_gemini.json'
B=G+'Lacy_02-44-54_1425_gemini.mp4'; WB=W+'Lacy_02-44-54_1425_gemini.json'
C=G+'Lacy_02-45-24_1425_gemini.mp4'; WC=W+'Lacy_02-45-24_1425_gemini.json'
TITLE='Lacy asked {Y}Gemini{W} a question and {G}Gentle Monster{W} eyewear {R}answered{W}'
MUSIC=('joyful - chess (slowed).mp3', 0.0, 0.16)
FIX={'SEND ME I\'M A WIN BIG TONIGHT':'DOES THAT MEAN I\'M GONNA WIN BIG TONIGHT'}
SEGS=[dict(src=A,words=WA,a=16.50,b=17.9,x=400,pop=[(0.1,1.5,'/tmp/claude-0/s/873993270388/scratchpad/c5/pop/fortune.png',380,780,760,'round')],sfx=[(0.95,'sudden-suspense-sound-effect.mp3',0.4)]),
      dict(src=B,words=WB,a=3.15,b=7.66,x=480,push=0.02,act=[(0.0,1.2,'*GEMINI READS HIS CARDS*')],
           fl=[(0.15,'red',('shock sfx.mp3',0.35))],sfx=[(0.52,'akward sfx.mp3',0.45)],pop=[(2.5,1.6,'/tmp/claude-0/s/873993270388/scratchpad/wv2/emoji/ios160/1f62d.png',160,830,300)]),
      dict(src=B,words=WB,a=24.30,b=26.0,x=520,fl=[(0.84,'green',('money sfx.mp3',0.4))],pop=[(0.8,1.2,'/tmp/claude-0/s/873993270388/scratchpad/wv2/emoji/ios160/1f4b0.png',160,540,700)]),
      dict(src=C,words=WC,a=44.25,b=47.10,x=430,z=1.15,punch=[(0.2,0.12)],hold=1.1,
           pop=[(3.1,1.1,'/tmp/claude-0/s/873993270388/scratchpad/wv2/meme/clueless_monkey.png',700,540,620,'slam')],fl=[(3.1,'red',('ceeday-huh-sound-effect (1).mp3',0.45))],sfx=[(3.35,'akward sfx.mp3',0.45)])]
