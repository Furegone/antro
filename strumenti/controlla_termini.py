#!/usr/bin/env python3
"""Segnala nelle pagine di Antro i termini vecchi o non ufficiali.

Uso: python3 strumenti/controlla_termini.py [--privato glossario_completo.tsv] [file.md ...]
Senza file controlla tutte le pagine in docs/. Va lanciato dalla cartella principale del repo.
Con --privato (il glossario completo, che non sta nel repo) segnala anche i nomi italiani
del Manuale Base e di Hope & Fear delle voci che in Antro restano in inglese.
"""
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent

# Termini vecchi della traduzione 1.0 o forme da evitare: (espressione, suggerimento).
VIETATI = [
    (r"\bTier\b", "Rango"),
    (r"\bMolto Vicin[ao]\b", "Prossima (Very Close)"),
    (r"\bMolto Lontan[ao]\b", "Remota (Very Far)"),
    (r"\bdistanza Vicina\b|\ba Vicina\b|\bVicina\b", "Ravvicinata (Close)"),
    (r"\bRadunare\b", "Chiamata a Raccolta (Rally)"),
    (r"\bCARATTERISTICA (SPERANZA|DI CLASSE)\b|\bCaratteristica Speranza\b", "Privilegio della Speranza / Privilegi di Classe"),
    (r"\bTRATTO INCANTESIMI\b|\bTratto Incantesimi\b", "Tratto da Incantatore"),
    (r"\bCARATTERISTICHE? BASE\b", "Privilegi Base"),
    (r"\bCARATTERISTICA DI (SPECIALIZZAZIONE|MAESTRIA)\b", "Specializzazione / Maestria"),
    (r"\bSerafin[oi]\b", "Consacrato (Seraph)"),
    (r"\bAscendenz[ae]\b", "Origine (Ancestry)"),
    (r"\b[Cc]ancell\w* (?:\d+ |uno |una |tutto lo |lo )?Stress\b", "rimuovi Stress"),
    (r"\b[Mm]arc(a|are|arne|hi)\b", "segnare (segna, segni)"),
    (r"\b(Spendete|Ottenete|Potete|Effettuate|Marcate|Tirate)\b", "si dà del tu (forma del manuale ufficiale)"),
]

# Nomi inglesi che in Antro hanno un nome italiano (fonte acheron o nostro).
CATEGORIE_NOMI = {"classe", "sottoclasse", "dominio", "origine", "comunita", "trasformazione"}
# Nomi inglesi che sono anche parole italiane comuni ("Percezione Arcana"): non si segnalano.
IGNORA = {"Arcana"}


def nomi_inglesi():
    nomi = []
    righe = (RADICE / "glossario" / "glossario.tsv").read_text(encoding="utf-8").splitlines()[1:]
    for riga in righe:
        campi = riga.split("\t")
        if len(campi) >= 3 and campi[0] in CATEGORIE_NOMI and campi[1] != campi[2] and campi[1] not in IGNORA:
            nomi.append((campi[1], campi[2]))
    return nomi


def nomi_italiani_privati(percorso):
    """Nomi italiani ufficiali delle voci che in Antro restano in inglese (dal glossario completo)."""
    righe = [r.split("\t") for r in Path(percorso).read_text(encoding="utf-8").splitlines()[1:]]
    ammessi = {c[2] for c in righe if len(c) >= 5 and c[4] != "inglese"}
    nomi = {}
    for c in righe:
        if len(c) >= 5 and c[4] == "inglese" and c[2] != c[1] and c[2][:1].isupper() \
                and len(c[2]) > 3 and c[2] not in ammessi:
            nomi.setdefault(c[2], c[1])
    if not nomi:
        return None, {}
    ordinati = sorted(nomi, key=len, reverse=True)
    return re.compile(r"(?<![\w-])(" + "|".join(re.escape(n) for n in ordinati) + r")(?![\w-])"), nomi


def dentro_nome_lungo(riga, inizio, fine):
    """Vero se la parola è attaccata (con uno spazio o ’s) a un'altra parola maiuscola."""
    articoli = {"Il", "Lo", "La", "I", "Gli", "Le", "Un", "Uno", "Una", "Ogni", "Questo", "Questa", "Un'", "L'"}
    prima = re.search(r"([A-Z][\w’']*)(?:’s|'s)? $", riga[:inizio])
    dopo = re.match(r"(?:’s|'s)? ([A-Z][\w’']*)", riga[fine:])
    if prima and prima.group(1).capitalize() in articoli:
        prima = None
    return bool(prima or dopo)


def tra_parentesi(riga, inizio):
    """Vero se la posizione è dentro una parentesi aperta sulla stessa riga."""
    prima = riga[:inizio]
    return prima.count("(") > prima.count(")")


def controlla(percorso, nomi, privati=(None, {})):
    avvisi = []
    for n, riga in enumerate(percorso.read_text(encoding="utf-8").splitlines(), 1):
        if riga.lstrip().startswith(("![", "<img")):
            continue
        for espressione, consiglio in VIETATI:
            for m in re.finditer(espressione, riga):
                # L'inglese tra parentesi è voluto: "Rango (Tier)".
                if not tra_parentesi(riga, m.start()):
                    avvisi.append((n, m.group(0), consiglio))
        for inglese, italiano in nomi:
            for m in re.finditer(r"(?<![\w-])" + re.escape(inglese) + r"(?![\w-])", riga, re.IGNORECASE):
                # Parte di un nome inglese più lungo ("Giant Brawler", "Midnight Vine"): va bene così.
                if dentro_nome_lungo(riga, m.start(), m.end()):
                    continue
                if not tra_parentesi(riga, m.start()):
                    avvisi.append((n, m.group(0), italiano))
        regex, mappa = privati
        if regex:
            for m in regex.finditer(riga):
                avvisi.append((n, m.group(0), mappa[m.group(1)] + " (resta in inglese)"))
    return avvisi


def main():
    argomenti = sys.argv[1:]
    privati = (None, {})
    if argomenti[:1] == ["--privato"]:
        privati = nomi_italiani_privati(argomenti[1])
        argomenti = argomenti[2:]
    file = [Path(a) for a in argomenti] or sorted((RADICE / "docs").rglob("*.md"))
    nomi = nomi_inglesi()
    totale = 0
    for percorso in file:
        for n, trovato, consiglio in controlla(percorso, nomi, privati):
            print(f"{percorso}:{n}: «{trovato}» → {consiglio}")
            totale += 1
    print(f"{totale} avvisi in {len(file)} file", file=sys.stderr)
    return 1 if totale else 0


if __name__ == "__main__":
    sys.exit(main())
