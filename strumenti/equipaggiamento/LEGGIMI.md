# Tabelle dell'equipaggiamento

Le tabelle di armi, sedie a rotelle, armature, oggetti e consumabili in `docs/SRD/4-MECCANICHE DI BASE/` sono
generate da questi script, che girano sul fuserver in `~/tmp/antro/` (i percorsi sono scritti lì dentro).

1. `estrai_equip.py` e `estrai_bottino.py` leggono `srd2-layout.txt` (`pdftotext -layout` dell'SRD 2.0) e scrivono
   `equip2.json` e `bottino2.json`.
2. `genera_equip.py` e `genera_bottino.py` prendono i nomi dal glossario (`~/tmp/antro-testi/glossario`) e i testi da
   `trad_equip.py` (privilegi di armi e armature), `trad_oggetti.tsv` e `trad_scorte.tsv` (descrizioni), e scrivono
   le tabelle in `gen/`.
3. I testi introduttivi delle pagine sono in `testi/`; i segnaposto `@@...@@` si sostituiscono con le tabelle.

Per correggere una descrizione si cambia il file di traduzione e si rigenera, non la pagina a mano.
Per rimettere le tabelle nelle pagine: `sostituisci_tabelle.py <gen_old> <gen> pagine…` cerca nella pagina la tabella
generata prima (salvata in `gen_old/`) e la sostituisce con quella nuova.

**Nomi (dal 17/12/2026).** In italiano solo l'equipaggiamento iniziale del set base, che Acheron pubblica gratis nelle
schede aggiuntive (armi primarie e secondarie di Rango 1, le quattro armature, le loro caratteristiche, le due pozioni
minori): voci del glossario con `fonte` = `acheron`. Tutto il resto (armi e armature dei Ranghi 2–4, sedie a rotelle,
oggetti, consumabili, Hope & Fear) ha il nome originale dell'SRD. Le descrizioni restano in italiano.
