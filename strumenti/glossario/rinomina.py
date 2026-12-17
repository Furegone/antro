#!/usr/bin/env python3
"""Sostituisce nei testi i nomi italiani con i nomi inglesi (voci del glossario completo, privato, con fonte = inglese),
sistemando articoli e preposizioni articolate: "lo <nome maschile>" → "l'Acid Burrower", "della <nome femminile>" → "dello Skeleton…".
Il genere resta quello del nome italiano (così aggettivi e participi continuano ad accordarsi); i nomi inglesi
restano invariati al plurale ("due Sylvan Soldier").

Uso: rinomina.py <glossario.tsv> <categorie separate da virgola | tutte> [--extra mappa.tsv] [--prova] file...
     --extra: altre coppie "italiano<TAB>inglese" (per esempio i nomi delle caratteristiche degli avversari)
     --prova: non scrive, stampa solo le sostituzioni
"""
import re, sys, collections

def plurale_parola(w):
    if re.search(r'[àèéìòù]$', w) or not re.search(r'[aeiou]$', w):
        return w
    for a, b in (('cia', 'ce'), ('gia', 'ge'), ('ca', 'che'), ('ga', 'ghe'), ('co', 'chi'), ('go', 'ghi'), ('io', 'i')):
        if w.endswith(a):
            return w[:-len(a)] + b
    if w.endswith('a'):
        return w[:-1] + 'e'
    return w[:-1] + 'i'

CONNETTIVI = {'di', 'del', 'della', 'dello', 'dei', 'degli', 'delle', 'dell', 'da', 'dal', 'dalla', 'in', 'con', 'a', 'al', 'alla', 'e', 'senza'}

def plurale(nome):
    parole, out, fermo = nome.split(' '), [], False
    for p in parole:
        if p.lower() in CONNETTIVI or "'" in p:
            fermo = True
        out.append(p if fermo else plurale_parola(p))
    return ' '.join(out)

def inizia_vocale(en):
    return bool(re.match(r'[AEIOUHaeiouh]', en))   # la h inglese è muta come in l'hotel

def impuro(en):   # vuole lo / uno / gli
    return bool(re.match(r'(?:[Ss][^aeiouAEIOU]|[Zz]|[Xx]|[Yy]|[Gg]n|[Pp]s)', en))

PREP = {'de': 'de', 'a': 'a', 'da': 'da', 'ne': 'ne', 'su': 'su'}
def articolo(prep, genere, plur, indet, en):
    if indet:
        if genere == 'f':
            return "un'" if inizia_vocale(en) else 'una '
        return 'uno ' if impuro(en) else 'un '
    if plur:
        art = 'le' if genere == 'f' else ('gli' if inizia_vocale(en) or impuro(en) else 'i')
    elif inizia_vocale(en):
        art = "l'"
    else:
        art = 'la' if genere == 'f' else ('lo' if impuro(en) else 'il')
    if not prep:
        return art if art.endswith("'") else art + ' '
    p = PREP[prep]
    if art == 'il':
        s = p + 'l'
    elif art == 'i':
        s = p + 'i'
    else:
        s = p + 'l' + art           # dello, della, dell', degli, delle
    return s if s.endswith("'") else s + ' '

# articolo davanti al nome: (preposizione)(articolo)
ART_RE = (r"(?P<art>(?:(?P<prep>[Dd]e|[Aa]|[Dd]a|[Nn]e|[Ss]u)(?P<a1>llo|lla|ll'|l|gli|lle|i)"
          r"|(?P<a2>[Ii]l|[Ll]o|[Ll]a|[Ll]'|[Ii]|[Gg]li|[Ll]e|[Uu]n'|[Uu]na|[Uu]no|[Uu]n))\s?)?")

MASCH = {'il', 'lo', 'llo', 'l', 'i', 'gli', 'un', 'uno'}
FEMM = {'la', 'lla', 'le', 'lle', 'una', "un'"}
def genere_da_art(a, nome_it):
    if a in MASCH:
        return 'm'
    if a in FEMM:
        return 'f'
    # l' e ll': dal nome italiano
    return 'f' if nome_it.split(' ')[0].endswith('a') else 'm'

def carica(glos, cats, extra):
    m = {}
    for l in open(glos, encoding='utf-8'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 5 or r[4] != 'inglese':
            continue
        if cats != ['tutte'] and r[0] not in cats:
            continue
        it, en = r[2].strip(), r[1].strip()
        if it and en and it != en and '/' not in it:
            m[it] = en
    if extra:
        for l in open(extra, encoding='utf-8'):
            r = l.rstrip('\n').split('\t')
            if len(r) >= 2 and r[0] and r[1] and r[0] != r[1]:
                m[r[0]] = r[1]
    return m

def compila(m):
    forme = {}
    for it, en in m.items():
        forme[it] = (en, False, it)
        pl = plurale(it)
        if pl != it and pl not in m:
            forme.setdefault(pl, (en, True, it))
    alt = '|'.join(re.escape(k) for k in sorted(forme, key=len, reverse=True))
    return re.compile(r"(?<![\w'])" + ART_RE + r"(?P<nome>" + alt + r")(?![\w])"), forme

_COPPIE = {}
def coppie(testo, m, conta):
    """"Nome Italiano (English Name)" → "English Name"; anche nei titoli in maiuscolo."""
    if id(m) not in _COPPIE:
        ap = lambda s: re.sub("['’]", "['’]", re.escape(s))
        _COPPIE[id(m)] = [(it, en, re.compile(r"(?<![\w'])" + ap(it) + r"\s*\(\s*" + ap(en) + r"\s*\)", re.I))
                          for it, en in sorted(m.items(), key=lambda x: -len(x[0]))]
    for it, en, pat in _COPPIE[id(m)]:
        if en.lower()[:4] not in testo.lower():
            continue
        def f(mo):
            conta[(it, en)] += 1
            return en.upper() if mo.group(0).isupper() else en
        testo = pat.sub(f, testo)
    return testo

def sostituisci(testo, rx, forme, conta):
    def f(mo):
        nome = mo.group('nome')
        en, plur_nome, it = forme[nome]
        art = mo.group('art')
        conta[(it, en)] += 1
        if not art:
            return en
        a = (mo.group('a1') or mo.group('a2'))
        prep = (mo.group('prep') or '').lower() or None
        al = a.lower()
        indet = al.startswith('un')
        plur = plur_nome or al in ('i', 'gli', 'le', 'lle')
        gen = genere_da_art(al, it)
        nuovo = articolo(prep, gen, plur, indet, en)
        if art[0].isupper():
            nuovo = nuovo[0].upper() + nuovo[1:]
        return nuovo + en
    return rx.sub(f, testo)

if __name__ == '__main__':
    args = sys.argv[1:]
    prova = '--prova' in args
    args = [a for a in args if a != '--prova']
    extra = None
    if '--extra' in args:
        i = args.index('--extra'); extra = args[i + 1]; del args[i:i + 2]
    escludi = set()
    if '--escludi' in args:   # nomi italiani da non toccare (parole comuni come "Base", "Orso"), separati da virgola
        i = args.index('--escludi'); escludi = set(args[i + 1].split(',')); del args[i:i + 2]
    glos, cats, files = args[0], args[1].split(','), args[2:]
    m = {k: v for k, v in carica(glos, cats, extra).items() if k not in escludi}
    rx, forme = compila(m)
    tot = collections.Counter()
    for fn in files:
        t = open(fn, encoding='utf-8').read()
        conta = collections.Counter()
        n = sostituisci(coppie(t, m, conta), rx, forme, conta)
        tot.update(conta)
        if n != t and not prova:
            open(fn, 'w', encoding='utf-8').write(n)
        print(f'{fn}: {sum(conta.values())} sostituzioni')
    if prova:
        for (it, en), c in tot.most_common():
            print(f'  {c:4}  {it} → {en}')
