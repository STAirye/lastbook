import os, subprocess, sys
from pathlib import Path
W = Path(sys.argv[1])
def git(*a): subprocess.run(['git', '-C', str(W), *a], check=True, capture_output=True)
def run(commit, path, old, new, test, timeout=200):
    git('checkout', '-q', '--detach', '-f', commit)
    p = W / path; t = p.read_text(encoding='utf-8')
    assert t.count(old) == 1, (commit, path, old, t.count(old))
    p.write_text(t.replace(old, new), encoding='utf-8')
    env = dict(os.environ, PYTHONUTF8='0')
    try:
        r = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'app.tests.' + test], cwd=W, capture_output=True,
                           text=True, encoding='utf-8', errors='replace', env=env, timeout=timeout)
        last = [l for l in r.stderr.splitlines() if l.startswith(('OK', 'FAILED'))]
        print(f'{commit} {test}: {old[:40]!r} -> {last}')
    except subprocess.TimeoutExpired:
        print(f'{commit} {test}: {old[:40]!r} -> TIMEOUT')
    git('checkout', '-q', '-f', commit)
for c in ('e0cad33', '55133e7'):
    run(c, 'app/tests/test_wiki_routes.py', 'const L=text.split(/' + chr(92) + 'r?' + chr(92) + 'n/)', 'const L=text.split("' + chr(92) + 'n")', 'test_wiki_routes', timeout=150)
WR = 'app/tests/test_wiki_routes.py'
for c in ('e0cad33', '55133e7'):
    git('checkout', '-q', '-f', c)
    t = (W / WR).read_text(encoding='utf-8')
    old = "json.dumps(articles)],capture_output=True,text=True,encoding='utf-8',check=True)"
    run(c, WR, old, old.replace(",encoding='utf-8'", ''), 'test_wiki_routes')
