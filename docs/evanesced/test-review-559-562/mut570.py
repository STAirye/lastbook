"""Sweep: the 29 mutants of mut_src560.py plus mutants of the new guards. Keeps the file's own line ends.
Run from the worktree root."""
import os, re, subprocess, sys

src = open(r'<scratchpad of the #560 review session>\mut_src560.py',
           encoding='utf-8').read()
ns = {}
exec(src.split('env = dict')[0].replace("ORIG = open(P, encoding='utf-8').read()", ''), ns)
MUTANTS = dict(ns['MUTANTS'])
MUTANTS.update({
    'labelled continuation': (' and s[0] not in labelled', ''),
    'caption continuation': ('\n              and not CAPTION.match(s[3])):', '):'),
    'beyond off': (' or s[0] in beyond:', ':'),
    'stacked off': (' and not stacked)', ')'),
    'footnote marks not caption': ('\\b|[*\u2020\u2021]', '\\b'),
    'continuation past bottom': ('s[0] <= bottom + 1 and', 's[0] <= bottom + 9 and'),
})
P = 'engine/page_tables.py'
RAW = open(P, 'rb').read()
ORIG = RAW.decode('utf-8').replace('\r\n', '\n')
crlf = b'\r\n' in RAW
env = dict(os.environ, PYTHONUTF8='0')
try:
    for name, (old, new) in MUTANTS.items():
        if ORIG.count(old) != 1:
            print(f'{name:36} NO MATCH ({ORIG.count(old)})')
            continue
        m = ORIG.replace(old, new)
        open(P, 'wb').write((m.replace('\n', '\r\n') if crlf else m).encode('utf-8'))
        r = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'app.tests.test_page_tables'], capture_output=True,
                           text=True, encoding='cp1252', errors='replace', env=env)
        fails = [l.split('(')[0].replace('FAIL: ', '').replace('ERROR: ', '') for l in r.stderr.splitlines()
                 if l.startswith(('FAIL:', 'ERROR:'))]
        print(f'{name:36} {"SURVIVED" if r.returncode == 0 else "killed"}  {" ".join(fails)[:110]}')
finally:
    open(P, 'wb').write(RAW)
