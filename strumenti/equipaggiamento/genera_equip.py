import json, csv, re, sys
sys.path.insert(0, '/home/furegone/tmp/antro')
from trad_equip import T
G = '/home/furegone/tmp/antro-testi/glossario/glossario.tsv'
rows = [r for r in csv.reader(open(G, encoding='utf-8'), delimiter='\t') if len(r) > 2]
ap = lambda s: s.replace('’', "'")
# Nome italiano solo per l'equipaggiamento iniziale (fonte = acheron); il resto con il nome originale dell'SRD.
nome = lambda r: r[1] if len(r) > 4 and r[4] == 'inglese' else r[2]
NAMES = {ap(r[1]): nome(r) for r in rows if r[0] in ('arma primaria', 'arma secondaria', 'armatura', 'sedia a rotelle')}
NAMES.update({'Severed Dragon Claw': 'Severed Dragon Claw', 'Fighting Cloak': 'Fighting Cloak'})
FEAT = {ap(r[1]): nome(r) for r in rows if r[0] == 'caratteristica equip'}
TRAIT = {'Agility': 'Agilità', 'Strength': 'Forza', 'Finesse': 'Astuzia', 'Instinct': 'Istinto', 'Presence': 'Presenza',
         'Knowledge': 'Conoscenza', 'Spellcast': 'Incantatore'}
RANGE = {'Melee': 'Mischia', 'Very Close': 'Prossima', 'Close': 'Ravvicinata', 'Far': 'Lontana', 'Very Far': 'Remota'}
BURDEN = {'One-Handed': 'A una mano', 'Two-Handed': 'A due mani'}
TYPE = {'phy': 'fis', 'mag': 'mag', 'phy/mag': 'fis/mag'}
miss = set()
def body(b):
    b = b.strip()
    m = re.match(r'This weapon can also be used with these statistics—(\w+), (Melee|Very Close|Close|Far|Very Far), (d\d+(?:\+\d+)?)(?: phy)?\.$', b)
    if m: return "Quest'arma si può usare anche con queste statistiche: %s, %s, %s." % (TRAIT[m[1]], RANGE[m[2]], m[3])
    m = re.match(r'\+(\d) to primary weapon damage to targets within (Melee|Very Close) range$', b)
    if m: return "+%s ai danni dell'arma primaria contro bersagli %s." % (m[1], 'in Mischia' if m[2]=='Melee' else 'entro distanza Prossima')
    m = re.match(r'\+(\d) to (?:your )?Armor Score$', b)
    if m: return '+%s al Punteggio di Armatura.' % m[1]
    m = re.match(r"\+(\d) to Armor Score; −1 to Evasion\.?$", b)
    if m: return "+%s al Punteggio di Armatura; −1 all'Evasione." % m[1]
    m = re.match(r'\+(\d) to damage thresholds$', b)
    if m: return '+%s alle soglie di danno.' % m[1]
    b2 = b.replace("'", '’')
    for k in (b, b2, b.rstrip('.'), b2.rstrip('.')):
        if k in T: return T[k]
    miss.add(b); return '**DA TRADURRE** ' + b
def feat(f):
    if f in ('—', ''): return '—'
    name, b = f.split(': ', 1)
    it = FEAT.get(name)
    if not it: miss.add('NOME: ' + name); it = name
    return '**%s:** %s' % (it, body(b))
def dmg(d):
    return '%s %s' % (d['dmg'].replace(' ', ''), TYPE.get(d['type'], d['type']))
D = json.load(open('/home/furegone/tmp/antro/equip2.json', encoding='utf-8'))
for d in D:
    if d['name'] not in NAMES: miss.add('ARMA: ' + d['name'])
LIV = {1: 'LIVELLO 1', 2: 'LIVELLI 2–4', 3: 'LIVELLI 5–7', 4: 'LIVELLI 8–10'}
def armi(sec):
    out = []
    for t in (1, 2, 3, 4):
        for k, tit in (('fisica', 'Armi fisiche'), ('magica', 'Armi magiche')):
            sel = [d for d in D if d['sec'] == sec and d['tier'] == t and d['kind'] == k]
            if not sel: continue
            out.append('### RANGO %d (%s): %s\n' % (t, LIV[t], tit.upper()))
            if k == 'magica': out.append('> Tutte le armi magiche richiedono un Tratto da Incantatore (Spellcast Trait).\n')
            out.append('| Nome | Tratto | Portata | Danno | Impugnatura | Caratteristica |')
            out.append('| --- | :-: | --- | :-: | :-: | --- |')
            for d in sel:
                out.append('| %s | %s | %s | %s | %s | %s |' % (NAMES.get(d['name'], d['name']), TRAIT[d['trait']], RANGE[d['range']], dmg(d), BURDEN[d['burden']], feat(d['feat'])))
            out.append('')
    return '\n'.join(out)
def sedie(kind):
    out = ['| Nome | Rango | Tratto | Portata | Danno | Impugnatura | Caratteristica |', '| --- | :-: | :-: | --- | :-: | :-: | --- |']
    for d in D:
        if d['sec'] == 'sedia' and d['kind'] == kind:
            out.append('| %s | %d | %s | %s | %s | %s | %s |' % (NAMES.get(d['name'], d['name']), d['tier'], TRAIT[d['trait']], RANGE[d['range']], dmg(d), BURDEN[d['burden']], feat(d['feat'])))
    return '\n'.join(out)
def armature():
    out = []
    for t in (1, 2, 3, 4):
        out.append('### RANGO %d (%s)\n' % (t, LIV[t]))
        out.append('| Nome | Soglie base | Punteggio base | Caratteristica |')
        out.append('| --- | :-: | :-: | --- |')
        for d in D:
            if d['sec'] == 'armatura' and d['tier'] == t:
                out.append('| %s | %s / %s | %s | %s |' % (NAMES.get(d['name'], d['name']), d['t1'], d['t2'], d['score'], feat(d['feat'])))
        out.append('')
    return '\n'.join(out)
import os
os.makedirs('/home/furegone/tmp/antro/gen', exist_ok=True)
for fn, txt in (('primarie.md', armi('primaria')), ('secondarie.md', armi('secondaria')), ('sedia_light.md', sedie('Light')),
                ('sedia_heavy.md', sedie('Heavy')), ('sedia_arcane.md', sedie('Arcane')), ('armature.md', armature())):
    open('/home/furegone/tmp/antro/gen/' + fn, 'w', encoding='utf-8').write(txt + '\n')
print('mancanti:', len(miss)); [print(' ', m) for m in sorted(miss)]
