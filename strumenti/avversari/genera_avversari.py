"""Uso: genera_avversari.py dump <rango> <adv|env>   → testo inglese compatto da tradurre
        genera_avversari.py md <rango> <adv|env> <traduzioni.txt> <uscita.md>"""
import json, csv, re, sys
B = '/home/furegone/tmp/antro/'
D = json.load(open(B + 'avversari2.json', encoding='utf-8'))
n = lambda s: s.replace('’', "'").replace('“', '"').replace('”', '"').replace('−', '-').replace(' !', '!')
G = [r for r in csv.reader(open('/home/furegone/tmp/antro-testi/glossario/glossario.tsv', encoding='utf-8'), delimiter='\t') if len(r) > 2]
# Nomi: italiano solo se la voce del glossario ha fonte = acheron o nostro; con fonte = inglese, il nome originale.
# Avversari, ambienti, tipi e caratteristiche non sono nel materiale gratuito di Acheron: restano in inglese.
NAMES = {n(r[1]).upper(): (r[1] if len(r) > 4 and r[4] == 'inglese' else r[2]) for r in G if r[0] in ('avversario', 'ambiente')}
KIND = {'Passive': 'Passiva', 'Action': 'Azione', 'Reaction': 'Reazione', 'Fear': 'Paura', 'Evolution': 'Evoluzione'}
RANGE = {'Melee': 'Mischia', 'Very Close': 'Prossima', 'Close': 'Ravvicinata', 'Far': 'Lontana', 'Very Far': 'Remota'}
TYPEDMG = lambda s: s.replace('phy/mag', 'fis/mag').replace('phy', 'fis').replace('direct', 'diretti')
def tmpl(fname, t):
    b = re.sub(r'\s*\(.*\)$', '', fname)
    m = re.match(r"The .+? can be spotlighted up to (two|three|four|five) times per GM turn\. Spend Fear as usual to spotlight (?:them|it|her|him)\.$", t)
    if b == 'Relentless' and m:
        return "Può essere messo sotto i riflettori fino a %s volte per turno del GM. Spendi Paura come al solito per metterlo sotto i riflettori." % {'two': 'due', 'three': 'tre', 'four': 'quattro', 'five': 'cinque'}[m[1]]
    m = re.match(r"The .+? (?:is|are) defeated when (?:it|they) takes? any damage\. For every (\d+) damage a PC deals to the .+?, (?:the PC )?defeats? an additional Minion within range the attack would succeed against\.$", t)
    if b == 'Minion' and m:
        return "È sconfitto quando subisce danni di qualsiasi entità. Per ogni %s danni che un PG gli infligge, il PG sconfigge un altro Minion entro la portata contro cui l'attacco riuscirebbe." % m[1]
    m = re.match(r"Spend a Fear to choose a target and spotlight all .+? within Close range of them\. (?:The .+?|Those Minions) move into Melee range of the target and make one shared attack roll\. On a success, they deal (\S+) (physical|magic) damage each\. Combine this damage\.$", t)
    if b == 'Group Attack' and m:
        return "Spendi una Paura per scegliere un bersaglio e mettere sotto i riflettori tutti gli avversari con questo profilo entro distanza Ravvicinata da lui. Si spostano in Mischia con il bersaglio e fanno un unico tiro d'attacco condiviso. Se riesce, infliggono %s danni %s ciascuno. Somma questi danni." % (m[1], 'fisici' if m[2] == 'physical' else 'magici')
    m = re.match(r"When the .+? makes? a successful attack against a PC, you gain a Fear\.$", t)
    if b == 'Momentum' and m:
        return "Quando questo avversario mette a segno un attacco contro un PG, ottieni una Paura."
    m = re.match(r"When the .+? (?:has|have) marked half or more of (?:their|its) HP, (?:their|its) standard attack deals (\S+) (physical|magic) damage instead\.$", t)
    if b == 'Horde' and m:
        return "Quando ha segnato metà o più dei suoi PF, il suo attacco standard infligge invece %s danni %s." % (m[1], 'fisici' if m[2] == 'physical' else 'magici')
    return None
def sel(tier, kind): return [d for d in D if d['tier'] == tier and d['kind'] == kind]
def fname(d, f):
    return n(f['name'])
if sys.argv[1] == 'dump':
    for d in sel(int(sys.argv[2]), sys.argv[3]):
        print('@', d['name']); print('d:', d['desc']); print('m:', d['motives'])
        if d['exp']: print('e:', d['exp'])
        if d['atk']: print('a:', d['atk'].split('|')[1].split(':')[0].strip())
        if d['adv']: print('p:', d['adv'])
        for f in d['feats']:
            print('f:', '=' if tmpl(f['name'], f['text']) else '', '[%s - %s] %s' % (f['name'], f['kind'], '' if tmpl(f['name'], f['text']) else f['text']))
        print()
    sys.exit()
tier, kind = int(sys.argv[2]), sys.argv[3]
T = {}; cur = None
for l in open(sys.argv[4], encoding='utf-8'):
    l = l.rstrip('\n')
    if l.startswith('@ '): cur = l[2:].strip(); T[cur] = {'f': []}; continue
    if not l.strip() or cur is None: continue
    k, v = l.split(':', 1); v = v.strip()
    if k == 'f': T[cur]['f'].append(v)
    else: T[cur][k] = v
out = []; err = []
for d in sel(tier, kind):
    t = T.get(d['name'])
    if not t: err.append('manca ' + d['name']); continue
    if len(t['f']) != len(d['feats']): err.append('privilegi %s: %d invece di %d' % (d['name'], len(t['f']), len(d['feats']))); continue
    it = NAMES[n(d['name']).upper()]
    out.append('##### %s' % it.upper())
    en = n(d['name']).title().replace("'S", "'s")
    en = re.sub(r"(?<=[ \-])(Of|The|And|A|In|On|To|O)(?=[ \-']|$)", lambda m: m.group(1).lower(), en)
    rest = (' ' + d['rest'].replace('/HP', '/PF')) if d['rest'] else ''
    out.append('*%s%s, Rango %d*%s  ' % (d['type'], rest, tier, '' if n(it).lower() == n(en).lower() else ' (%s)' % en))
    out.append('%s  ' % t['d'])
    out.append('**%s:** %s  ' % ('Motivazioni e Tattiche' if kind == 'adv' else 'Impulsi', t['m']))
    if kind == 'adv':
        m = re.match(r'Difficulty: (\d+) \| Thresholds: (\S+) \| HP: (\d+) \| Stress: (\w+)', d["stats"])
        out.append('**Difficoltà:** %s | **Soglie:** %s | **PF:** %s | **Stress:** %s  ' % (m[1], m[2].replace('None', 'Nessuna'), m[3], m[4].replace('None', 'Nessuno')))
        a = [x.strip() for x in d['atk'].split('|')]
        out.append('**ATT:** %s | **%s:** %s | %s  ' % (a[0].split(':')[1].strip().replace('−', '−'), t['a'], RANGE[a[1].split(':')[1].strip()], TYPEDMG(a[2])))
    else:
        dd = d['stats'].split(':', 1)[1].strip()
        out.append('**Difficoltà:** %s  ' % (t.get('dif') or dd))
        if t.get('p'): out.append('**Avversari potenziali:** %s  ' % t['p'])
    if t.get('e'): out.append('**Esperienza:** %s  ' % t['e'])
    out.append('')
    out.append('**CARATTERISTICHE**')
    out.append('')
    for f, tf in zip(d['feats'], t['f']):
        if tf == '=':
            tf = tmpl(f['name'], f['text'])
            if tf is None: err.append('modello non valido: %s / %s' % (d['name'], f['name'])); tf = '???'
        out.append(('- ***%s - %s:*** %s' % (fname(d, f), KIND[f['kind']], tf)).replace(' ¶ ', '\n  '))
    out.append('')
if err: print('\n'.join(err)); sys.exit(1)
open(sys.argv[5], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('ok', len(out))
