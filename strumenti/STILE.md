# Guida di stile dei testi di Antro

Regole per scrivere e riscrivere le pagine dell'SRD in `docs/`. Valgono per ogni file, così il sito resta coerente
anche se è scritto in momenti diversi.

## Fonte

- Si traduce dall'**SRD 2.0 inglese** (agosto 2026) con l'**errata** di settembre 2025 già applicata.
- Il testo è scritto **con parole nostre**: chiaro e vicino al senso dell'originale, ma **non** copiato dalla traduzione
  italiana ufficiale.
- **Nomi (dal 17/12/2026):** Acheron non dà un permesso libero sulla sua traduzione. Si usano i nomi italiani ufficiali
  **solo se compaiono nel materiale che Acheron pubblica gratis** (carte stampabili del set base, schede e guide dei
  personaggi, schede aggiuntive del GM con l'equipaggiamento iniziale): classi, sottoclassi, origini, comunità, domini e
  carte del set base, privilegi, forme bestiali, grimorio, compagno del ranger, equipaggiamento di Rango 1, termini di
  regola delle schede. **Tutto il resto ha il nome originale inglese**, senza traduzione: avversari, ambienti, loro tipi
  e caratteristiche, equipaggiamento dei Ranghi 2–4, oggetti e consumabili, contenuti di Hope & Fear, nomi propri del
  manuale (Witherwild, Fanewick, i loro dèi…). I termini generici che non sono nomi propri si traducono con parole nostre.
- La colonna `fonte` del glossario dice quale caso vale per ogni voce: `acheron`, `inglese`, `nostro`. La riempie
  `strumenti/glossario/fonte_nomi.py` confrontando il glossario con i PDF gratuiti (`Antro/scaricabili/`).
- **Il repo è pubblico: i nomi italiani del manuale non ci vanno**, nemmeno nel glossario o negli script. Il glossario
  completo (con i nomi del manuale anche per le voci `inglese`, utile per riconoscerli), le tabelle e gli script che li
  hanno ricavati da `Regole_ITA` stanno in `Antro/privato/`, fuori da git. Dopo ogni modifica al glossario completo,
  `strumenti/glossario/pubblica.py <completo> glossario/glossario.tsv` rifà la copia pubblica (dal 19/12/2026 senza
  le voci `inglese`, che sul sito non hanno traduzione). `controlla_termini.py --privato <completo>` segnala i nomi del manuale
  rimasti nelle pagine (molti falsi allarmi su parole comuni: si guardano a occhio).
- Le frasi già presenti in Antro si riusano se sono corrette e dicono la stessa cosa del 2.0.

## Termini

- Il nome di ogni termine sta nel glossario completo (`Antro/privato/`; la copia pubblica è `glossario/glossario.tsv`).
  Se un termine non c'è, si aggiunge lì prima di usarlo, con la sua `fonte`, e si rifà la copia pubblica.
- I nomi con `fonte` = `inglese` si scrivono solo in inglese, senza parentesi: `**Patron's Boon:**`, `l'Acid Burrower`.
  Articoli e preposizioni seguono il suono inglese ("l'Harpy", "lo Skeleton Dredge", "dell'Open Water") e il genere
  del nome italiano corrispondente; al plurale il nome resta invariato ("tre Tangle Bramble"). I sostantivi comuni
  in minuscolo restano italiani ("un vampiro", "le streghe").
- **Inglese tra parentesi** (solo per i nomi italiani):
  - nei nomi propri di gioco (classe, sottoclasse, privilegio, carta, oggetto, arma, avversario, ambiente) la prima
    volta che compaiono in una pagina, di solito nel titolo o nel grassetto: `**Chiamata a Raccolta (Rally):**`;
  - nei termini di regola la prima volta che compaiono in una pagina: `distanza Ravvicinata (Close)`.
  - Dopo la prima volta, solo l'italiano.
- **Rango**, mai "Tier". Distanze: Mischia, Prossima, Ravvicinata, Lontana, Remota.
- Caselle, Stress, Punti Ferita: si **segnano** ("segna uno Stress", "segnare una Casella Armatura"), mai "marcare".
- Maiuscole come nel manuale italiano: Speranza, Paura, Stress, Punti Ferita, Evasione, Soglie, condizioni
  (Nascosto, Trattenuto, Vulnerabile), nomi delle distanze, tratti (Agilità, Forza, Astuzia, Istinto, Presenza,
  Conoscenza). Plurali: "2 Speranze", "3 Paure", "2 Stress", "2 Punti Ferita" (PF).

## Voce

- Si dà del **tu** a chi legge: "Spendi 3 Speranze", "puoi", "il tuo personaggio".
- Le parti per il GM si rivolgono al GM sempre con il tu.
- Frasi brevi e concrete; niente parole inglesi dove c'è l'italiano.

## Impaginazione

- Titoli in maiuscolo come nelle pagine esistenti (`### SOTTOCLASSI DEL BARDO`).
- Etichette delle classi: Privilegio della Speranza, Privilegi di Classe, Sottoclassi, Tratto da Incantatore,
  Privilegi Base, Specializzazione, Maestria, Domande sul Background, Legami.
- Nomi di file e cartelle in italiano (`NANI.md`, `AVVERSARI RANGO 1.md`). Se si rinomina un file, si aggiornano i
  link che lo citano (pagina Links in `src/pages/grid.js` e link interni).

## Controllo

`strumenti/controlla_termini.py` segnala i termini vecchi o non ufficiali rimasti nelle pagine. Si lancia sul file
appena riscritto prima del commit.
