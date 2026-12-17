#!/usr/bin/env python3
"""Rigenera AVVERSARI PER RANGO.md e AMBIENTI PER RANGO.md dalle pagine dei profili (titoli ##### e riga del tipo).
Uso: genera_indici.py <glossario.tsv> <cartella "5-GESTIRE UN AVVENTURA">
"""
import re, sys, unicodedata
glos, base = sys.argv[1], sys.argv[2].rstrip('/')
nomi = {}
for l in open(glos, encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if len(r) > 4 and r[0] in ('avversario', 'ambiente'):
        nomi[r[1].upper()] = r[1] if r[4] == 'inglese' else r[2]
        nomi[r[2].upper()] = r[1] if r[4] == 'inglese' else r[2]

def slug(t):   # come github-slugger, usato da Docusaurus
    t = t.lower()
    t = ''.join(c for c in t if unicodedata.category(c)[0] in 'LMN' or c in ' -_')
    return t.replace(' ', '-')

LIV = {1: 'RANGO 1 (LIVELLO 1)', 2: 'RANGO 2 (LIVELLI 2–4)', 3: 'RANGO 3 (LIVELLI 5–7)', 4: 'RANGO 4 (LIVELLI 8–10)'}
for cart, pref in (('8-AVVERSARI', 'AVVERSARI'), ('9-AMBIENTI', 'AMBIENTI')):
    out = ['Questa sezione contiene le seguenti schede.', '']
    for r in (1, 2, 3, 4):
        pag = '%s RANGO %d.md' % (pref, r)
        righe = open('%s/%s/%s' % (base, cart, pag), encoding='utf-8').read().split('\n')
        voci = []
        for i, l in enumerate(righe):
            if l.startswith('##### '):
                tit = l[6:].strip()
                tipo = re.match(r'\*([^,*]+?)(?: \([^)]*\))?, Rango', righe[i + 1]).group(1)
                nome = nomi.get(tit.replace('’', "'"), nomi.get(tit, tit.title()))
                voci.append((nome.lower(), '- [%s](%s#%s) (%s)' % (nome, pag.replace(' ', '%20'), slug(tit), tipo)))
        out.append('##### ' + LIV[r])
        out += [v for _, v in sorted(voci)]
        out.append('')
    open('%s/%s/%s PER RANGO.md' % (base, cart, pref), 'w', encoding='utf-8').write('\n'.join(out))
    print(cart, 'ok')
