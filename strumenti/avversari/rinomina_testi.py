#!/usr/bin/env python3
"""Nei file di traduzione testi/tr_*.txt mette i nomi inglesi al posto di quelli italiani: nomi di avversari e ambienti
(tutti i blocchi) e nomi delle caratteristiche (solo nel blocco del loro avversario). Non tocca le righe a: (attacco),
e: (esperienze) e m: (motivazioni, elenchi di verbi), che restano in italiano.
Uso (sul fuserver): rinomina_testi.py <glossario completo.tsv> <avv_feat.tsv> [--prova] testi/tr_*.txt
(i due file tsv stanno nella cartella privata Antro/privato/, fuori dal repo)
Uso (sul fuserver): rinomina_testi.py <glossario.tsv> <avv_feat.tsv> [--prova] testi/tr_*.txt
"""
import sys, re, collections
sys.path.insert(0, '/home/furegone/tmp/antro-testi/strumenti/glossario')
import rinomina as R

args = sys.argv[1:]
prova = '--prova' in args
args = [a for a in args if a != '--prova']
glos, feat, files = args[0], args[1], args[2:]
n = lambda s: s.replace('’', "'").upper()

nomi = R.carica(glos, ['avversario', 'ambiente', 'caratteristica avversario', 'regola'], None)
perblocco = collections.defaultdict(dict)
# forme brevi con cui un profilo parla di sé: "il Demone", "il Tiranno della Cenere", "Berzug"
for it, en in list(nomi.items()):
    brevi = {}
    if ': ' in it and ': ' in en:
        brevi[it.split(': ', 1)[1]] = en.split(': ', 1)[1]
        it0 = it.split(': ', 1)[1]
    else:
        it0 = it
    if ', ' in it0:
        brevi[it0.split(', ', 1)[0]] = en.split(', ', 1)[0] if ', ' in en else en
    else:
        testa = it0.split(' ')[0]
        if len(testa) > 3 and testa != it0:
            brevi[testa] = en.split(': ', 1)[1] if ': ' in en else en
    perblocco[n(en)].update({k: v for k, v in brevi.items() if k != v})
for l in list(open(feat, encoding='utf-8'))[1:]:
    r = l.rstrip('\n').split('\t')
    if len(r) >= 3 and r[2] and r[1] != r[2]:
        perblocco[n(r[0])][r[2]] = r[1]

tot = collections.Counter()
for fn in files:
    out, blocco, rx = [], None, None
    for l in open(fn, encoding='utf-8'):
        if l.startswith('@ '):
            blocco = n(l[2:].strip())
            rx = R.compila({**nomi, **perblocco.get(blocco, {})})
            out.append(l); continue
        if rx is None or l[:2] in ('a:', 'e:', 'm:') or not l.strip():
            out.append(l); continue
        k, v = l.split(':', 1)
        out.append(k + ':' + R.sostituisci(v, rx[0], rx[1], tot))
    if not prova:
        open(fn, 'w', encoding='utf-8').write(''.join(out))
for (it, en), c in tot.most_common():
    print(f'{c:4}  {it} → {en}')
print('totale', sum(tot.values()))
