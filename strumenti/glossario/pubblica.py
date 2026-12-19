#!/usr/bin/env python3
"""Crea la copia pubblica del glossario, quella che sta nel repo.

Il glossario completo (con i nomi italiani del Manuale Base e di Hope & Fear
anche per le voci che sul sito restano in inglese) è privato e non va nel
repo. Questo script ne ricava la versione pubblica:
- le righe con fonte "inglese" (voci che sul sito restano col nome originale)
  non entrano: nella colonna italiano avrebbero solo il nome inglese;
- nelle note, i nomi italiani di quelle voci diventano il nome inglese
  e spariscono i rimandi "nome ITA da ...".

Uso (sul fuserver): pubblica.py <glossario_completo.tsv> <glossario.tsv in uscita>
"""
import re
import sys

NOTE_FISSE = [
    ('; nel manuale dentro Cinque Stendardi in Fiamme', '; nel manuale dentro un modello di campagna'),
    (' (Cinque Stendardi in Fiamme)', ''),
    ('; nel manuale "I Ristoranti Da Berry"', ''),
    ("; nel manuale L'Era di Umbra", '; nel manuale è un modello di campagna'),
    ('; nel manuale La Scheda Madre', '; nel manuale è un modello di campagna'),
    (' (La Scheda Madre)', ''),
    ('; nel manuale Il Colosso delle Terre Aride', '; nel manuale è un modello di campagna'),
    ('; in Hope & Fear Il Regno del Drago Mannaro', '; in Hope & Fear è il modello Reign of the Weredragon'),
    ("; in Hope & Fear Il Cammino Verso l'Orizzonte", '; in Hope & Fear è il modello Journey to Horizon'),
    (' ("Cartucce")', ''),
    (' ("Dispersione")', ''),
    (': stesso testo, due nomi nel manuale', ': stesso testo'),
]


def main(entrata, uscita):
    righe = open(entrata, encoding='utf-8').read().rstrip('\n').split('\n')
    testa, dati = righe[0], [r.split('\t') for r in righe[1:]]

    # nome italiano -> nome inglese, per le sole voci che restano in inglese
    mappa = {}
    for c in dati:
        if len(c) >= 5 and c[4] == 'inglese' and c[2] and c[2] != c[1]:
            mappa.setdefault(c[2], c[1])
    nomi = sorted(mappa, key=len, reverse=True)
    regex = re.compile(r'(?<![\w’\'])(' + '|'.join(re.escape(n) for n in nomi) + r')(?![\w’\'])')

    # tipi di avversario e ambiente scritti in minuscolo all'inizio delle note
    tipi = {c[2].lower(): c[1] for c in dati
            if len(c) >= 5 and c[0] in ('avversario', 'ambiente') and c[3] == 'tipo'}
    tipi.update({'contesto sociale': 'Social', 'controparte': 'Social'})
    regex_tipo = re.compile(r'^(' + '|'.join(re.escape(t) for t in sorted(tipi, key=len, reverse=True)) + r')(?=,|$)')

    def pulisci_nota(nota):
        # nomi italiani dei modelli di campagna e simili citati nelle note
        for vecchio, nuovo in NOTE_FISSE:
            nota = nota.replace(vecchio, nuovo)
        nota = re.sub(r',?\s*nome ITA da [^,;]*', '', nota)
        nota = re.sub(r';?\s*nel manuale Il Banchetto delle Bestie', '', nota)
        nota = re.sub(r'\(Il Banchetto delle Bestie\)|\(Banchetto delle Bestie\)', '(banchetti)', nota)
        nota = regex_tipo.sub(lambda m: tipi[m.group(1)], nota)
        nota = regex.sub(lambda m: mappa[m.group(1)], nota)
        nota = re.sub(r'\s*,\s*$', '', nota).strip()
        return nota

    fuori = [testa]
    cambiati = 0
    for c in dati:
        c = c + [''] * (5 - len(c))
        if 'solo nel manuale' in c[3]:
            continue  # voce che non è nell'SRD: non serve al sito
        if c[4] == "inglese":
            cambiati += 1
            continue  # resta in inglese sul sito: niente traduzione da mostrare
        c[2] = c[2].replace(' (Il Banchetto delle Bestie)', ' degli Eroi Comuni')
        c[3] = pulisci_nota(c[3])
        fuori.append('\t'.join(c))
    open(uscita, 'w', encoding='utf-8').write('\n'.join(fuori) + '\n')
    print('righe:', len(dati), 'voci in inglese tolte:', cambiati)


if __name__ == '__main__':
    main(*sys.argv[1:3])
