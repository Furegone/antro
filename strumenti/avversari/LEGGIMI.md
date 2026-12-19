# Profili di avversari e ambienti

Le pagine `AVVERSARI RANGO n.md` e `AMBIENTI RANGO n.md` in `docs/SRD/5-GESTIRE UN AVVENTURA/` sono generate da questi
script, che girano sul fuserver in `~/tmp/antro/` (i percorsi sono scritti lì dentro).

1. `avv_stream.txt` è il testo dell'SRD 2.0 in un solo flusso, con le due colonne già separate (`srd_flusso.py <srd-layout.txt> avv_stream.txt`,
   che usa solo l'SRD). `estrai_avversari.py` ne legge i profili, da "TIER 1 ADVERSARIES" a "ADDITIONAL GM", e
   scrive `avversari2.json` (311 profili: statistiche, attacco, esperienze, privilegi in inglese).
2. `genera_avversari.py dump <rango> <adv|env>` stampa l'inglese nel formato del file di traduzione, con `f: =` sui
   privilegi che hanno un testo standard (Relentless, Minion, Group Attack, Momentum, Horde).
3. `genera_avversari.py md <rango> <adv|env> testi/tr_<rango>_<adv|env>.txt <uscita.md>` costruisce la pagina:
   nomi dal glossario (`~/tmp/antro-testi/glossario`), testi dal file di traduzione.
4. `genera_indici.py <glossario.tsv> <cartella 5-GESTIRE UN AVVENTURA>` rifà `AVVERSARI PER RANGO.md` e
   `AMBIENTI PER RANGO.md` dalle pagine (nomi, ancore, tipi).

**Nomi in inglese (dal 17/12/2026).** Nomi di avversari e ambienti, tipi (Bruiser, Minion, Skulk…) e nomi delle
caratteristiche non sono nel materiale gratuito di Acheron: restano quelli originali dell'SRD (glossario, colonna
`fonte` = `inglese`). In italiano restano descrizioni, motivazioni, esperienze, nomi degli attacchi e testi.
I nomi italiani del manuale non stanno nel repo: il glossario completo, `avv_feat.tsv` e gli script `abbina_*.py`
che li hanno ricavati da `Regole_ITA` sono nella cartella privata `Antro/privato/`, fuori da git (vedi
`strumenti/glossario/pubblica.py`). `rinomina_testi.py`, che nei file di traduzione ha messo i nomi inglesi al posto
di quelli italiani (con articoli e preposizioni sistemati, vedi `strumenti/glossario/rinomina.py`), si lancia con
quei file privati.
**Dal 19/12/2026** il glossario pubblico (`glossario/glossario.tsv`) non contiene più le voci con fonte `inglese`, quindi
nemmeno i nomi di avversari e ambienti: gli script di questa cartella vanno lanciati col glossario completo
(`~/tmp/antro-testi/glossario/glossario.tsv` sul fuserver, copia di `Antro/privato/glossario_completo.tsv`).

Formato del file di traduzione (un blocco per profilo, privilegi nell'ordine dell'SRD):

```
@ NOME INGLESE
d: descrizione
m: motivazioni e tattiche (impulsi, per gli ambienti)
e: esperienze
a: nome dell'attacco
p: avversari potenziali (solo ambienti)
dif: difficoltà speciale (facoltativa, solo ambienti)
f: testo del privilegio, oppure "=" per il testo standard; " ¶ " va a capo dentro il privilegio
```

Attenzione all'estrazione: negli ambienti, gli elenchi puntati possono avere pezzi della colonna accanto. Il testo
giusto si controlla su `srd2-layout.txt` (`pdftotext -layout`).

Per correggere un profilo si cambia il file di traduzione e si rigenera, non la pagina a mano.
