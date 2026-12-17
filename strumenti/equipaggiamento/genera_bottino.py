import json, csv
G = '/home/furegone/tmp/antro-testi/glossario/glossario.tsv'
# Nome italiano solo con fonte = acheron (le due pozioni minori); il resto con il nome originale dell'SRD.
g = {(r[0], r[1].replace('’', "'")): (r[1] if len(r) > 4 and r[4] == 'inglese' else r[2])
     for r in csv.reader(open(G, encoding='utf-8'), delimiter='\t') if len(r) > 2}
D = json.load(open('/home/furegone/tmp/antro/bottino2.json', encoding='utf-8'))
def tr(fn):
    t = {}
    for l in open(fn, encoding='utf-8'):
        s, r, x = l.rstrip('\n').split('\t'); t[(s, int(r))] = x
    return t
T = {'oggetto': tr('/home/furegone/tmp/antro/trad_oggetti.tsv'), 'scorta': tr('/home/furegone/tmp/antro/trad_scorte.tsv')}
for cat in ('oggetto', 'scorta'):
    for src in ('core', 'hf'):
        out = ['| Tiro | Nome | Descrizione |', '| :-: | --- | --- |']
        for d in D:
            if d['cat'] == cat and d['src'] == src:
                out.append('| %02d | **%s** | %s |' % (d['roll'], g[(cat, d['name'])], T[cat][(src, d['roll'])]))
        open('/home/furegone/tmp/antro/gen/%s_%s.md' % (cat, src), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('ok')
