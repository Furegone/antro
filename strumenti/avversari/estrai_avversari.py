import re, json, sys
sys.path.insert(0, '/home/furegone/tmp/antro')
import srd_flusso as A
S = open('/home/furegone/tmp/antro/avv_stream.txt', encoding='utf-8').read().split('\n')
start = next(i for i, x in enumerate(S) if x == 'TIER 1 ADVERSARIES (LEVEL 1)')
end = next(i for i, x in enumerate(S) if i > start and x.startswith('ADDITIONAL GM'))
FEAT = re.compile(r'^(.{2,60}?) - (Passive|Action|Reaction|Fear|Evolution)\b([^:]*):\s*(.*)$')
items = []; cur = None; field = None
skip = re.compile(r'^(Daggerheart SRD|\d+$|TIER \d (ADVERSARIES|ENVIRONMENTS)|.*Daggerheart SRD$)')
for i in range(start, end):
    ln = S[i]
    if skip.match(ln): continue
    m = A.TIER_RE.match(ln)
    if m and A.NAME_RE.match(S[i-1]) and S[i-1] != 'FEATURES':
        name = S[i-1]
        if A.NAME_RE.match(S[i-2]) and (name.startswith(('&', '-')) or S[i-2].endswith((':', '-', '&', ','))):
            name = S[i-2] + ' ' + name
        if cur and cur['_last'] and cur['_last'][-1].strip() == name: pass
        cur = {'name': re.sub(r'\s+', ' ', name), 'tier': int(m[1]), 'type': m[2], 'rest': m[3].strip(), 'desc': '', 'motives': '',
               'diff': '', 'stats': '', 'atk': '', 'exp': '', 'adv': '', 'feats': [], '_last': None}
        items.append(cur); field = 'desc'; continue
    if cur is None: continue
    if A.NAME_RE.match(ln) and i+1 < end and A.TIER_RE.match(S[i+1]): continue
    if A.NAME_RE.match(ln) and i+2 < end and A.TIER_RE.match(S[i+2]) and A.NAME_RE.match(S[i+1]): continue
    if ln == 'FEATURES': field = None; continue
    if re.match(r'^(Motives & Tactics|Impulses):', ln): cur['motives'] = ln.split(':', 1)[1].strip(); cur['mlabel'] = ln.split(':')[0]; field = 'motives'; continue
    if ln.startswith('Difficulty:'): cur['stats'] = ln; field = None; continue
    if ln.startswith('ATK:'): cur['atk'] = ln; field = None; continue
    if ln.startswith('Experience:'): cur['exp'] = ln.split(':', 1)[1].strip(); field = 'exp'; continue
    if ln.startswith('Potential Adversaries:'): cur['adv'] = ln.split(':', 1)[1].strip(); field = 'adv'; continue
    m = FEAT.match(ln)
    if m:
        cur['feats'].append({'name': m[1].strip(), 'kind': m[2], 'extra': m[3].strip(), 'text': m[4]}); field = 'feat'; continue
    if field == 'feat': cur['feats'][-1]['text'] += ' ' + ln
    elif field in ('desc', 'motives', 'exp', 'adv'): cur[field] = (cur[field] + ' ' + ln).strip()
def clean(s):
    s = re.sub(r'(\w)- (\w)', lambda m: m[1] + '-' + m[2] if m[1].isupper() else m[1] + m[2], s)
    return re.sub(r'\s+', ' ', s).replace('’', "'").replace('‑', '-').strip()
for it in items:
    it.pop('_last')
    it['kind'] = 'env' if it['type'] in ('Exploration', 'Traversal', 'Event') or (it['type'] == 'Social' and not it['atk'] and 'Thresholds' not in it['stats']) else 'adv'
    for k in ('desc', 'motives', 'exp', 'adv'): it[k] = clean(it[k])
    for f in it['feats']: f['text'] = clean(f['text'])
json.dump(items, open('/home/furegone/tmp/antro/avversari2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(items), Counter((i['kind'], i['tier']) for i in items))
print('caratteri testo:', {t: sum(len(i['desc'])+len(i['motives'])+sum(len(f['text']) for f in i['feats']) for i in items if i['tier']==t) for t in (1,2,3,4)})
print('senza statistiche:', [i['name'] for i in items if i['kind']=='adv' and not i['atk']])
print('senza privilegi:', [i['name'] for i in items if not i['feats']])
