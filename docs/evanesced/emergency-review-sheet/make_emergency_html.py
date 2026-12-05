"""Builds one self-contained HTML page from content/emergency/*.json, for human review (no network: a little inline
script keeps the review choices, and builds the text to paste back). Each field row of each card has a selector,
"approved" by default, or "comment" (opens a free-text box). The button at the end formats the comments.
Also shows an empty entry form with every field, as a template for a future submit form."""
import json, html, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / '.claude' / 'drafts' / 'emergency-review.html'
e = html.escape
UNKNOWN = '<span class="unk">unknown</span>'


def link(u):
    return f'<a href="{e(u)}">{e(u)}</a>' if u else UNKNOWN


def chips(items):
    return ' '.join(f'<span class="chip">{e(x)}</span>' for x in items) if items else UNKNOWN


def plain(v):
    """The row's value as short plain text, for the formatted output."""
    if isinstance(v, list):
        return ', '.join(v) if v else '(empty)'
    return {True: 'yes', False: 'no', None: 'unknown'}.get(v, v) if not isinstance(v, str) else (v or '(empty)')


class Card:
    def __init__(self, code, s):
        self.code, self.s, self.rows = code, s, []

    def row(self, label, value_html, raw, cls=''):
        rid = f'{self.code}|{self.s["number"]}|{label}'
        ctl = (f'<select data-id="{e(rid)}"><option value="ok">approved</option><option value="c">comment</option></select>'
               f'<textarea data-id="{e(rid)}" placeholder="comment" hidden></textarea>')
        self.rows.append(f'<tr class="{cls}" data-row="{e(rid)}" data-card="{e(self.code)} {e(self.s["number"])} {e(self.s["name"])}" '
                         f'data-label="{e(label)}" data-val="{e(plain(raw))}"><th>{e(label)}</th><td>{value_html}</td><td class="rv">{ctl}</td></tr>')


def card(code, i, s):
    c = Card(code, s)
    free = {True: 'yes', False: 'no', None: None}[s.get('free')]
    c.row('kind', e(s['kind']), s['kind'])
    c.row('number', f'<b class="num">{e(s["number"])}</b>', s['number'])
    c.row('how', chips(s['how']), s['how'])
    c.row('works_from', chips(s['works_from']), s['works_from'])
    c.row('works_from_source', link(s.get('works_from_source')), s.get('works_from_source'), 'src')
    c.row('free', e(free) if free else UNKNOWN, s.get('free'))
    c.row('free_source', link(s.get('free_source')), s.get('free_source'), 'src')
    for lang, words in s['keywords'].items():
        c.row(f'keywords ({lang})', chips(words), words)
    c.row('when', e(s['when']) or UNKNOWN, s['when'])
    srcs = s['source'] if isinstance(s.get('source'), list) else [s.get('source')]
    c.row('source', '<br>'.join(link(x) for x in srcs), ', '.join(srcs), 'src')
    c.row('url', link(s.get('url')) if s.get('url') else '<span class="unk">not set (optional)</span>', s.get('url') or '(not set)')
    awc = s.get('area_whole_country')
    c.row('area_whole_country', e({True: 'yes', False: 'no'}[awc]) if awc is not None else '<span class="unk">not set (optional)</span>',
          'yes' if awc else 'no' if awc is False else '(not set)')
    c.row('area', e(s['area']) if s.get('area') else '<span class="unk">not set (optional)</span>', s.get('area') or '(not set)')
    c.row('checked_on', e(s['checked_on']), s['checked_on'])
    c.row('verified', f'<span class="v {e(s["verified"])}">{e(s["verified"])}</span>', s['verified'])
    return (f'<section class="card"><h3><span class="idx">{i}</span> {e(s["name"])}</h3>'
            f'<table>{"".join(c.rows)}</table></section>')


def form():
    f = lambda name, hint, tag='input': (f'<label>{name}<small>{hint}</small><textarea disabled></textarea></label>' if tag == 'textarea'
                                         else f'<label>{name}<small>{hint}</small><input disabled></label>')

    def sel(name, hint, opts, multi=False):
        boxes = ' '.join(f'<label class="inl"><input type="{"checkbox" if multi else "radio"}" disabled> {o}</label>' for o in opts)
        return f'<div class="fld"><b>{name}</b><small>{hint}</small>{boxes}</div>'
    return ('<form onsubmit="return false">' + ''.join([
        f('country', 'English name'), f('code', 'ISO 3166-1 alpha-2, capitals'), f('calling_code', '+ and digits'),
        f('languages', "the country's main languages, codes without a region (es, qu, ay), comma separated; required"),
        '<hr>',
        sel('kind', 'one', ['general', 'ambulance', 'fire', 'police', 'poison', 'crisis', 'other']),
        f('name', 'what it is called locally'), f('number', 'digits and spaces; leading + or * allowed'),
        sel('how', 'one or more', ['call', 'sms', 'chat', 'app'], True),
        sel('works_from', 'only what a source says; none = unknown', ['mobile', 'landline', 'voip'], True),
        f('works_from_source', 'required if works_from is not empty; otherwise leave empty'),
        sel('free', 'only if a source says', ['yes', 'no', 'unknown']),
        f('free_source', 'required if free is yes/no; otherwise leave empty'),
        f('keywords (en)', 'lower case, comma separated; required'),
        f('keywords (one per language)', 'one box for every language listed above, the language code as the label; none empty'),
        f('when', 'only what the cited pages say', 'textarea'),
        f('source', 'page the number and name were read from'),
        f('url', 'optional: the service\'s own page'),
        sel('area_whole_country', 'optional: only if a source says', ['yes', 'no', 'not stated']),
        f('area', 'optional, specific place it covers (not when whole country is yes)'),
        f('checked_on', 'YYYY-MM-DD, the day you read it'),
        sel('verified', 'official = seen on an official page', ['official', 'found_online']),
    ]) + '</form>')


parts, total = [], 0
for p in sorted((root / 'content' / 'emergency').glob('*.json')):
    d = json.loads(p.read_text(encoding='utf-8'))
    parts.append(f'<h2>{e(d["country"])} <small>{e(d["code"])} · {e(d["calling_code"])} · general: '
                 f'{e(str(d["general"])) if d["general"] else "none recorded"} · languages: {e(", ".join(d["languages"]))}</small></h2>')
    parts += [card(d['code'], i, s) for i, s in enumerate(d['services'])]

CSS = '''
body{font:15px/1.45 system-ui,sans-serif;max-width:64rem;margin:2rem auto;padding:0 1rem;color:#1b1b1b}
h2 small{font-weight:400;color:#555;font-size:.65em} .card{border:1px solid #ccc;border-radius:8px;margin:1rem 0;padding:.5rem 1rem}
.idx{color:#888} table{border-collapse:collapse;width:100%} th{text-align:left;width:10rem;color:#555;font-weight:500;vertical-align:top;padding:.2rem .5rem .2rem 0}
td{padding:.2rem 0;word-break:break-word;vertical-align:top} td.rv{width:14rem;padding-left:.7rem} td.rv select{font-size:.85em} td.rv textarea{width:100%;box-sizing:border-box;margin-top:.2rem;min-height:3.2rem}
tr.flag{background:#fff6d8} tr.flag th{color:#7a5a00;font-weight:700}
.num{font-size:1.3em} .chip{background:#eef;border-radius:4px;padding:0 .4rem;margin-right:.2rem}
.unk{color:#a60;font-style:italic} tr.src a{font-size:.85em} .v{padding:0 .4rem;border-radius:4px} .official{background:#dfd} .found_online{background:#fed}
form{border:2px dashed #999;border-radius:8px;padding:1rem} form label{display:block;margin:.6rem 0} label small,.fld small{display:block;color:#666}
form input:not([type]),form textarea{width:100%;box-sizing:border-box} .inl{display:inline-block;margin-right:1rem} .fld{margin:.6rem 0}
#bar{position:sticky;top:0;background:#fffe;border-bottom:1px solid #ccc;padding:.4rem 0;z-index:2} button{font:inherit;padding:.3rem .8rem;margin-right:.4rem}
#fmt{width:100%;box-sizing:border-box;min-height:14rem;font:13px/1.4 ui-monospace,monospace}
'''

JS = '''
const KEY = 'emergency-review-v1';
let state = {};
try { state = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
const rows = [...document.querySelectorAll('tr[data-row]')];
function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
function paint(tr) {
  const id = tr.dataset.row, st = state[id] || { v: 'ok', t: '' };
  const sel = tr.querySelector('select'), ta = tr.querySelector('textarea');
  sel.value = st.v; ta.value = st.t; ta.hidden = st.v !== 'c';
  tr.classList.toggle('flag', st.v === 'c');
}
function count() {
  const n = rows.filter(r => (state[r.dataset.row] || {}).v === 'c').length;
  document.getElementById('count').textContent = n + ' comment' + (n === 1 ? '' : 's') + ' of ' + rows.length + ' rows; the rest approved';
}
rows.forEach(tr => {
  paint(tr);
  tr.querySelector('select').addEventListener('change', ev => {
    const id = tr.dataset.row; state[id] = state[id] || { v: 'ok', t: '' };
    state[id].v = ev.target.value; save(); paint(tr); count();
    if (state[id].v === 'c') tr.querySelector('textarea').focus();
  });
  tr.querySelector('textarea').addEventListener('input', ev => {
    const id = tr.dataset.row; state[id] = state[id] || { v: 'c', t: '' };
    state[id].t = ev.target.value; save();
  });
});
count();
function format() {
  const flagged = rows.filter(r => (state[r.dataset.row] || {}).v === 'c');
  const lines = ['Hand review of content/emergency (from the review sheet)',
    flagged.length + ' comment(s) on ' + rows.length + ' rows. Every row not listed is APPROVED as it is.', ''];
  let last = '';
  flagged.forEach(r => {
    if (r.dataset.card !== last) { last = r.dataset.card; lines.push('## ' + last); }
    const t = (state[r.dataset.row].t || '').trim() || '(no text: look at this row)';
    lines.push('- ' + r.dataset.label + ' [now: ' + r.dataset.val + ']: ' + t);
  });
  if (!flagged.length) lines.push('Nothing to change: all rows approved.');
  const out = document.getElementById('fmt'); out.value = lines.join('\\n'); out.select();
}
document.getElementById('format').onclick = format;
document.getElementById('copy').onclick = () => { format(); try { navigator.clipboard.writeText(document.getElementById('fmt').value); } catch (e) { document.execCommand('copy'); } };
document.getElementById('reset').onclick = () => { if (confirm('Approve every row and clear all comments?')) { state = {}; save(); rows.forEach(paint); count(); } };
'''

page = f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Emergency numbers, review</title>
<style>{CSS}</style>
<div id="bar"><b>Review sheet</b> &nbsp; <span id="count"></span> &nbsp; <a href="#end">go to the format button</a></div>
<h1>Emergency numbers: review sheet</h1>
<p>Generated from <code>content/emergency/*.json</code> on the current branch. Every row starts as <b>approved</b>; pick <b>comment</b> to write what is wrong. Your choices are kept in this browser. Orange italic <span class="unk">unknown</span> = empty or null by design. This page loads nothing from the network.</p>
{''.join(parts)}
<h2 id="end">Format the review</h2>
<p><button id="format">Format for Claude</button><button id="copy">Format and copy</button><button id="reset">Approve all / clear</button></p>
<textarea id="fmt" placeholder="The formatted review appears here: paste it back to the session."></textarea>
<h2>Empty entry (template for a submit form)</h2>
<p>Every field, in the same order as above, with the rule for each. Country fields first, then one service.</p>
{form()}
<script>{JS}</script>
</html>'''
out.write_text(page, encoding='utf-8')
print(out)
