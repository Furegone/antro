#!/usr/bin/env python3
"""Testo dell'SRD 2.0 in un solo flusso, per leggere i profili di avversari e ambienti.

Uso (sul fuserver): srd_flusso.py <srd-layout.txt> <avv_stream.txt>
  - srd-layout.txt: l'SRD 2.0 estratto con `pdftotext -layout` (pagine separate da \\f)
  - avv_stream.txt: una riga per riga di testo, prima la colonna sinistra e poi la destra di ogni pagina

Usa solo l'SRD inglese. `estrai_avversari.py` importa da qui TIER_RE e NAME_RE.
"""
import re
import sys
from collections import Counter
from pathlib import Path

ADV_TYPES = ['Standard', 'Bruiser', 'Minion', 'Leader', 'Horde', 'Ranged', 'Skulk', 'Social', 'Solo', 'Support']
ENV_TYPES = ['Exploration', 'Traversal', 'Event', 'Social']
# cifre nei caratteri privati del font dell'SRD
PUA = {chr(0xE540 + n): str(n) for n in range(1, 10)}
PUA[chr(0xE53F)] = '0'
TIER_RE = re.compile(r'^Tier\s*([1-4])\s+(' + '|'.join(ADV_TYPES + ENV_TYPES) + r')\b(.*)$')
NAME_RE = re.compile(r"^[A-Z0-9][A-Z0-9 ,:’'\-–()&.!]+$")


def split_columns(page):
    """Divide una pagina a due colonne: restituisce (righe sinistra, righe destra)."""
    lines = page.split('\n')
    starts = Counter()
    for ln in lines:
        for m in re.finditer(r'\s{2,}(\S)', ln):
            c = m.start(1)
            if 45 <= c <= 100:
                starts[c] += 1
    if not starts:
        return lines, []
    # la colonna destra parte alla posizione più frequente (con tolleranza ±2 per i rientri)
    best = max(starts, key=lambda c: sum(starts[c + d] for d in range(-1, 3)))
    if sum(starts[best + d] for d in range(-1, 3)) < 5:
        return lines, []
    left, right = [], []
    for ln in lines:
        if len(ln) <= best - 1:
            left.append(ln)
            right.append('')
            continue
        # spazio vuoto (2+ spazi) che finisce vicino a best
        cut = None
        for m in re.finditer(r'\s{2,}', ln):
            if best - 4 <= m.end() <= best + 3:
                cut = m
                break
        if cut:
            left.append(ln[:cut.start()])
            right.append(ln[cut.end():])
        elif not ln[:best - 1].strip():
            left.append('')
            right.append(ln.strip())
        else:
            left.append(ln)
            right.append('')
    return left, right


def flusso(path):
    text = Path(path).read_text(encoding='utf-8')
    for k, v in PUA.items():
        text = text.replace(k, v)
    stream = []
    for page in text.split('\f'):
        l, r = split_columns(page)
        stream += [x.strip() for x in l] + [x.strip() for x in r]
    return [x for x in stream if x]


if __name__ == '__main__':
    Path(sys.argv[2]).write_text('\n'.join(flusso(sys.argv[1])), encoding='utf-8')
