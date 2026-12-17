#!/usr/bin/env python3
"""Mette nelle pagine le tabelle rigenerate: cerca nella pagina il blocco identico alla tabella vecchia
(gen_old/<nome>.md) e lo sostituisce con quella nuova (gen/<nome>.md).
Uso: sostituisci_tabelle.py <cartella gen_old> <cartella gen> pagina.md...
"""
import os, sys
old_dir, new_dir, pagine = sys.argv[1], sys.argv[2], sys.argv[3:]
usate = set()
for p in pagine:
    t = open(p, encoding='utf-8').read()
    for f in sorted(os.listdir(old_dir)):
        a = open(os.path.join(old_dir, f), encoding='utf-8').read().rstrip('\n')
        b = open(os.path.join(new_dir, f), encoding='utf-8').read().rstrip('\n')
        if a in t:
            assert t.count(a) == 1, (p, f)
            t = t.replace(a, b); usate.add(f)
            print(p, '←', f)
    open(p, 'w', encoding='utf-8').write(t)
print('non usate:', sorted(set(os.listdir(old_dir)) - usate))
