"""python3 handoff/capcut/src/make_md.py OUT.md : packs Part 1 + all files into the single MD for the CapCut chat"""
import os, sys, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); rd = lambda f: open(f'{R}/{f}', encoding='utf8').read()
F = [f'scripts/{n}' for n in ('ce.py', 'cuts.py', 'pick.py', 'story.py', 'catalog.py', 'check_titles.py', 'norms.json', 'results.py')] + ['learned.txt', 'used_moments.txt'] + sorted('references/' + os.path.basename(p) for p in glob.glob(R + '/references/*.md'))
o = rd('src/part1.md').rstrip() + '\n\n# PART 2: packed files. STOP READING HERE. The unpack command in section 1 writes them to disk.\n'
for f in F:
    s = rd(f).replace('\r', '').strip('\n'); assert '<<<END>>>' not in s and '<<<FILE ' not in s, f
    o += f'\n<<<FILE {f}>>>\n{s}\n<<<END>>>\n'
open(sys.argv[1], 'w', encoding='utf8', newline='\n').write(o); print(len(F), 'files', len(o.encode()) // 1024, 'KB, Part 1:', len(rd('src/part1.md').split('\n')), 'lines', len(rd('src/part1.md')) // 1024, 'KB')
