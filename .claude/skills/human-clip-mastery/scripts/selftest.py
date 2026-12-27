"""Runs every script of the skill once on a short piece of a real video and says which one breaks.

  python3 selftest.py some_video_with_talking.mp4 [--at 5] [--keep]        about 1 to 2 minutes
"""
import argparse, json, os, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__))


def run(name, cmd, ok=(0,), expect=(), cwd=None):
    t = time.time(); r = subprocess.run([sys.executable, os.path.join(H, name)] + [str(c) for c in cmd], capture_output=True, text=True, cwd=cwd); out = r.stdout + r.stderr
    miss = [e for e in expect if not os.path.exists(os.path.join(cwd or '.', e))]; good = r.returncode in ok and not miss and 'Traceback' not in out
    print(f'{"pass" if good else "FAIL"}  {name:18s} {time.time() - t:5.1f} s  {" ".join(str(c) for c in cmd)[:90]}', flush=True)
    if not good: print('      ' + '\n      '.join(out.strip().split('\n')[-6:]), '| missing:', miss)
    return good, out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('video'); ap.add_argument('--at', type=float, default=0); ap.add_argument('--keep', action='store_true'); a = ap.parse_args(); d = tempfile.mkdtemp(prefix='hcm_test_'); G = []
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(a.at), '-i', a.video, '-t', '20', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', f'{d}/src.mp4'], check=True)
    G.append(run('analyze.py', ['src.mp4', '--out', 'work'], expect=['work/src/story.md', 'work/src/words.json'], cwd=d)); W = json.load(open(f'{d}/work/src/words.json'))
    if len(W) < 8: sys.exit('this piece has fewer than 8 words, choose another video or --at')
    n = min(len(W) - 1, 14); half = n // 2; os.makedirs(f'{d}/edit', exist_ok=True)
    json.dump(dict(name='t', work='../work', src='src', beats=[dict(id='a', role='hook', say=f'w0-w{half}'), dict(id='b', role='payoff', say=f'w{half + 1}-w{n}')], title=dict(text='Self test title'), captions=dict(style='bold')), open(f'{d}/edit/plan.json', 'w'))
    say = lambda p, q: ' '.join(w['w'] for w in W[p:q]); L = W[n]['e'] + .5
    story = dict(name='self test', campaign='test', limits=[1, 30], premise='A tester wants every script to run, BUT one could break, SO all of them are started once', why_fun='because a broken tool is found before a real video needs it', shape='trust then test', angles=[dict(angle='plan', hook='test starts', pattern='mid action'), dict(angle='fail', hook='it breaks', pattern='problem first'), dict(angle='win', hook='it works', pattern='result teased')], picked=0, picked_why='shortest way to the first words', first_frame='face', first_words=say(0, 3), on_mute='somebody talks', title=['Does every script', 'still work'], beats=[dict(t=[0, round(L / 2, 2)], role='hook', join='start', what='first half', words=say(0, half + 1), question='does it run', new='start'), dict(t=[round(L / 2, 2), round(L, 2)], role='payoff', join='but', what='second half', words=say(half + 1, n + 1), question='', new='end')], payoff=dict(t=round(L - .8, 2), what='all green'), why_stop='test', why_stay='test', adds='a check of the whole chain before real footage is touched', quote='all green', send_to='myself', swipe=[dict(t=1, why='x', fix='y')] * 3, broll=[], effects=[], alone=[dict(t=.5, what='talking', why='only a test')], music={})
    json.dump(story, open(f'{d}/story.json', 'w'))
    with ThreadPoolExecutor(3) as ex:      # independent ones together, never more than 3 at once
        J = [ex.submit(run, 'scan.py', ['work/src'], (0,), ['work/src/signals.md'], d), ex.submit(run, 'look.py', ['work/src', '0', '8'], (0,), (), d), ex.submit(run, 'card.py', ['new', 'work/src', '1', '8', '--id', 'C1'], (0,), ['cards/C1.md'], d), ex.submit(run, 'pick.py', ['new', 'c.json'], (0,), ['c.json'], d), ex.submit(run, 'story.py', ['check', 'story.json'], (0,), (), d), ex.submit(run, 'story.py', ['post', 'story.json', 'PLAN.md'], (0,), ['PLAN.md'], d), ex.submit(run, 'catalog.py', ['awkward silence'], (0,), (), d), ex.submit(run, 'results.py', ['add', 'r.csv', 'story.json', '--video', 'v', '--channel', 'c'], (0,), ['r.csv'], d)]
        G += [j.result() for j in J]
    G += [run('card.py', ['check', 'cards/C1.md'], (1,), (), d), run('pick.py', ['table', 'c.json'], (1,), (), d), run('results.py', ['stats', 'r.csv', 'v', '--views', '100', '--stayed', '70'], (0,), (), d), run('results.py', ['report', 'r.csv'], (0,), (), d)]
    G.append(run('cut.py', ['plan.json'], (0, 1), ['cuts.json'], f'{d}/edit')); G.append(run('render.py', ['cuts.json', '--out', 'final.mp4', '--draft'], (0,), ['final.mp4'], f'{d}/edit'))
    if os.path.exists(f'{d}/edit/final.mp4'):
        with ThreadPoolExecutor(2) as ex: G += [j.result() for j in [ex.submit(run, 'check.py', ['final.mp4'], (0, 1), ['final.sheet.jpg'], f'{d}/edit'), ex.submit(run, 'verify.py', ['final.mp4', '--story', '../story.json', '--size', '540x960'], (0, 1), ['final.half.jpg'], f'{d}/edit')]]
        with ThreadPoolExecutor(2) as ex: G += [j.result() for j in [ex.submit(run, 'blind.py', ['viewer', 'edit/final.mp4', 'blind'], (0,), ['blind/pack/heard.txt'], d), ex.submit(run, 'measure.py', ['edit/final.mp4', '--out', 'study', '--no-text'], (0,), ['study/final.md'], d)]]
        G.append(run('blind.py', ['contest', 'duel', 'work/src', '0', '6', 'work/src', '6', '12'], (0,), ['duel/pack_1/clip1.txt', 'duel/key.json'], d))
    bad = sum(not g for g, _ in G); print(f'\n{len(G) - bad} of {len(G)} passed' + (f', {bad} FAILED' if bad else '. Every script runs')); print(d) if a.keep else shutil.rmtree(d, ignore_errors=True); sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
