#!/usr/bin/env python3
"""Cerca nei file i nomi italiani rimasti delle voci con fonte = inglese, anche in minuscolo e al plurale.
Uso: residui.py <glossario.tsv> <categorie|tutte> [--extra mappa.tsv] file...
Stampa file:riga, nome italiano trovato, nome inglese. Un nome di una parola sola che è anche una parola comune
(per esempio "Orso") può dare falsi allarmi: si giudica a occhio.
"""
import re, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import rinomina as R

args = sys.argv[1:]
extra = None
if '--extra' in args:
    i = args.index('--extra'); extra = args[i + 1]; del args[i:i + 2]
glos, cats, files = args[0], args[1].split(','), args[2:]
m = R.carica(glos, cats, extra)
forme = {}
for it, en in m.items():
    forme[it] = en; forme[R.plurale(it)] = en
alt = '|'.join(re.escape(k) for k in sorted(forme, key=len, reverse=True))
rx = re.compile(r'(?<![\w])(' + alt + r')(?![\w])', re.I)
for fn in files:
    for i, l in enumerate(open(fn, encoding='utf-8'), 1):
        for mo in rx.finditer(l):
            k = next((x for x in forme if x.lower() == mo.group(1).lower()), mo.group(1))
            print(f'{fn}:{i}: {mo.group(1)}  →  {forme.get(k, "?")}   | {l.strip()[:140]}')
