"""Name-label samples: ONE generic preset (deagzzz_name_light_glow) recoloured with color=<main colour>."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bz_common import *
globals().update(BASE_BZ)
NAME = 'bzs'
SRC = 'footage/byb/goat.mp4'
SRC_STATIC = 'xs/bzs_g/00.mp4'
STEMS = [('footage/byb/goat_stem.wav', 0.0, 18.8)]
WORDS = [('footage/byb/goat.words.json', 0.0)]
SEGS = [F(7.30, 10.30, [(990, 500, 0.95, None)], nocaps=True,
          fx=[dict(kind='action', at=0.0, dur=3.0, text='\u201cTREVOR LAWRENCE\u201d', preset='deagzzz_name_light_glow', color=c, size=64, y=y)
              for c, y in [('#3cf03c', 420), ('#28ebe1', 640), ('#46b4ff', 860), ('#b9f528', 1080), ('#ff6ec8', 1300)]])]
SFX = []
finalize(globals())
