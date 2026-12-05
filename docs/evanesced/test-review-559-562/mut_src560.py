"""Source mutants of engine/page_tables.py; run the page-tables tests against each, list survivors.
Run from the worktree root: python -B ../mut_src560.py"""
import subprocess, sys, os

P = 'engine/page_tables.py'
ORIG = open(P, encoding='utf-8').read()
MUTANTS = {
    'no offside guard': ('and not stray and not offside', 'and not stray'),
    'no stray guard': ('and not stray and not offside', 'and not offside'),
    'tall unlimited': ('tall <= 3', 'tall <= 99'),
    'everything sure': ('sure = (empty', 'sure = True or (empty'),
    'nothing sure': ('sure = (empty', 'sure = False and (empty'),
    'printed lines also squashed': ('if i not in keep and (rest or not row):', 'if rest or not row:'),
    'printed block drops last line': ("_narrow(lines[t['first']:t['last'] + 1])", "_narrow(lines[t['first']:t['last']])"),
    'printed needs no mixed': ("if not t['sure'] and t['mixed']]", "if not t['sure']]"),
    'farthest row wins': ('d, k = min(dist)', 'd, k = max(dist)'),
    'pair one row down': ("rows[k]['cells'].setdefault", "rows[min(k + 1, len(rows) - 1)]['cells'].setdefault"),
    'offside or': ("not (min(got) < r['a'] and max(got) > r['b'])", "not (min(got) < r['a'] or max(got) > r['b'])"),
    'outside not limited': ('d <= (1 if outside else NEAR)', 'd <= NEAR'),
    'mixed ignores amount order': ('or amount != mine[-1]', ''),
    'down allows two in one': ('or j in seen', ''),
    'clip cuts far back': ('end > lo - 200', 'end > lo - 2000'),
    'clip one short': ('if len(_squash(text[:mid])) <= n', 'if len(_squash(text[:mid])) < n'),
    'clip raw count': ('    if len(_squash(text)) <= n:\n        return text\n', '    return text[:n]\n'),
    'page_text half cap': ('return clip(body.strip(), n)', 'return clip(body.strip(), n // 2)'),
    'page_text squash table pages too': ('if body == _squash(text):', 'if True:'),
    'rebuilt block before table': ("after.setdefault(t['last'], []).append(['Table (one", "after.setdefault(t['first'], []).append(['Table (one"),
    'no header': ('if len({id(b) for b, _ in on}) >= 2:', 'if False:'),
    'label continuation stops': ("elif rows and s[0] - rows[-1]['b'] == 1", "elif False"),
    'no down lines': ("+ _down(segs[t['first']:t['last'] + 1]))", "+ [])"),
    'printed not extended up': ("while part(t['first'] - 1) or", "while False and"),
    'printed not extended down': ("while part(t['last'] + 1) or", "while False and"),
    'merged guard off': ('and not merged', ''),
    'doubled guard off': ('and not doubled', ''),
    'unread guard off': ('and not unread', ''),
    'empty ratio loose': ('empty <= 0.1 *', 'empty <= 0.9 *'),
}
env = dict(os.environ, PYTHONUTF8='0')
for name, (old, new) in MUTANTS.items():
    if ORIG.count(old) != 1:
        print(f'{name:36} NO MATCH ({ORIG.count(old)})')
        continue
    open(P, 'w', encoding='utf-8', newline='').write(ORIG.replace(old, new))
    r = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'app.tests.test_page_tables'], capture_output=True,
                       text=True, encoding='cp1252', errors='replace', env=env)
    tail = r.stderr.strip().splitlines()[-1]
    fails = [l.split('(')[0].replace('FAIL: ', '').replace('ERROR: ', '') for l in r.stderr.splitlines()
             if l.startswith(('FAIL:', 'ERROR:'))]
    print(f'{name:36} {"SURVIVED" if r.returncode == 0 else "killed"}  {tail}  {" ".join(fails)[:120]}')
open(P, 'w', encoding='utf-8', newline='').write(ORIG)
