import sys
from pathlib import Path
code = Path(sys.argv[1]); sec = sys.argv[2]
sys.path.insert(0, str(code / 'tools' / 'search_eval'))
import score
server, assistant, sem = score.start(code, 'keyword', sec)
from engine import typos
words = typos.words_for()
for w in ('epi', 'im', 'epinephrine', 'adrenaline', 'epipen', 'anaphylaxis'):
    print(f'pages with {w!r}: {words.get(w) if hasattr(words, "get") else "?"}')
for q in ['give im epi', 'give im epinephrine', 'give im adrenaline', 'give epipen']:
    print(f'\n== {q!r}  groups={server.query_groups(q)[1]}')
    for i, r in enumerate(server.find(q).get('results', [])[:8], 1):
        print(f'    {i}. {r["title"]}')
