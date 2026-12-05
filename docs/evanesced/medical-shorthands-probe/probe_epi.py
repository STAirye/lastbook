import sys, os
from pathlib import Path
code = Path(sys.argv[1]); sec = sys.argv[2]
sys.path.insert(0, str(code / 'tools' / 'search_eval'))
import score
server, assistant, sem = score.start(code, 'hybrid', sec)
print('semantic', sem)
from engine import typos
for q in ['give im epi', 'give im epinephrine', 'give im adrenaline', 'give epipen']:
    print(f'\n== {q!r}  corrected={typos.correct(q)!r}')
    for name, fn in (('keyword', lambda q: [r['title'] for r in server.query_groups(q)[:8]] if isinstance(server.query_groups(q), list) else server.query_groups(q)),
                     ('hybrid', lambda q: [r.get('title') for r in assistant.hybrid(q, 8)])):
        try:
            res = fn(q)
        except Exception as e:
            res = f'ERR {type(e).__name__}: {e}'
        print(f'  {name}:')
        if isinstance(res, list):
            for i, t in enumerate(res, 1): print(f'    {i}. {t}')
        else: print('   ', str(res)[:600])
