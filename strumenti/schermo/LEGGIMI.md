# PDF dello schermo del GM

`static/scaricabili/schermo-del-gm-antro.pdf` è ricavato dalla pagina `/schermo-gm` del sito: quando cambia
`src/components/SchermoGM/`, si rifà il PDF e si ripubblica.

Sul fuserver (sul PC non c'è node), in una copia del repo:

1. `npm run build`
2. `python3 strumenti/schermo/stampa_schermo.py build static/scaricabili/schermo-del-gm-antro.pdf` (~1,5 minuti)
3. controllare le pagine (`pdfinfo`: devono essere **4**, una per pannello; `pdftoppm -r 60 -png` per vederle)
4. riportare il PDF nel repo del PC, commit, poi pubblicare (il PDF entra nel sito solo con una nuova build)

Lo script tiene solo lo schermo e il suo CSS: con tutto il CSS del sito WeasyPrint impiega più di 5 minuti.
Se un pannello sfora in una quinta pagina, si scende con `html { font-size }` in `STAMPA` (ora 17px) o si accorcia
il testo del pannello.
