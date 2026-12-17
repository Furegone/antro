# Aggiornamento all'SRD 2.0: avanzamento

Riscrittura unica (contenuti 2.0 + nomi + "tu" + Rango), secondo `STILE.md`. File e cartelle in italiano, tranne
quelli che portano un nome rimasto in inglese. Fonte inglese: SRD 2.0 (agosto 2026) con l'errata di settembre 2025.

**Nomi (dal 17/12/2026).** In italiano solo i termini che compaiono nel materiale gratuito di Acheron Games (carte
stampabili e schede del Manuale Base) e i termini generici di regola tradotti da noi; tutto il resto (avversari,
ambienti, loro tipi e caratteristiche, equipaggiamento oltre quello iniziale, nomi propri dei modelli di campagna,
Hope & Fear) resta in inglese. Colonna `fonte` del glossario; regole in `STILE.md`. I nomi italiani del manuale stanno
solo nella copia privata `Antro/privato/`, fuori dal repo (`strumenti/glossario/pubblica.py` ricava quella pubblica).

## Fatto

- **Classi** (`3-MATERIALI FONDAMENTALI/1-CLASSI/`): introduzione e tutte le 13 classi, comprese le nuove
  Assassin, Brawler (con le posture), Witch e Warlock; Ladro → Fuorilegge, Serafino → Consacrato.
  Pagina Links (`src/pages/grid.js`) aggiornata.
- **Origini** (`3-MATERIALI FONDAMENTALI/2-ORIGINI/`, prima `2-ASCENDENZE/`): introduzione e 22 origini (NANI.md,
  ELFI.md…), nuove Aetheris, Gnome ed Elemental Kin (un file con Earthkin, Emberkin, Skykin, Tidekin); Ascendenza
  Mista → Origine Mista. Pagina Links e sommario aggiornati.
- **Comunità** (`3-MATERIALI FONDAMENTALI/3-COMUNITA/`): introduzione e 15 comunità (PRIVILEGIATA.md, ERUDITA.md…),
  nuove Duneborne, Freeborne, Frostborne, Hearthborne, Reborne, Warborne. Pagina Links aggiornata.
- **Trasformazioni** (capitolo nuovo, `3-MATERIALI FONDAMENTALI/4-TRASFORMAZIONI/`): introduzione con "Concedere le
  trasformazioni" e le 6 trasformazioni (Demigod, Ghost, Reanimated, Shapeshifter, Vampire, Werewolf) con privilegi
  e domande. Pagina Links (scheda nuova) e sommario aggiornati.
- **Domini e carte** (`0-DOMINI.md` e `6-APPENDICE/7-CARTE DOMINIO/`, prima una pagina unica): 10 domini (Lame,
  Mezzanotte, Saggezza…; nuovo Dread), domini delle 13 classi; le 210 carte, una pagina per dominio, con gli
  incantesimi dei grimori e le condizioni nel glossario. Le 21 carte di Dread restano in inglese.
- **Introduzione e creazione del personaggio** (`02-INTRODUZIONE.md`, `03-CREAZIONE DEL PERSONAGGIO.md`): 13 classi,
  24 origini, 15 comunità, Retaggio, dieci domini, link alle pagine nuove. Pagina d'apertura `0-DAGGERHEART.md`:
  attribuzione SRD 2.0 con "tradotto e modificato", nota sui nomi, link al glossario. Il controllo termini
  segnala "Community" nel nome della licenza: falso positivo, resta in inglese.
- **Meccaniche di base** (`4-MECCANICHE DI BASE/`, file da 01 a 13 e `012-COMBATTIMENTO/`): riscritte sull'SRD 2.0
  (riflettori, mosse finali, Danno Massiccio, soglia Maggiore/Grave, Incosciente, mosse di interludio). Rinominati:
  `04-I RIFLETTORI`, `06-FARE MOSSE E AGIRE`, `5-MAPPE DISTANZE E MOVIMENTO`, `7-INTERLUDIO`, `12-SALIRE DI LIVELLO`;
  sommario aggiornato. Distanze in metri, mappe in cm (foglio A4). Restano nella Guida del GM i rimandi testuali
  a "RIPOSO".
- **Equipaggiamento** (file da 14 a 19 di `4-MECCANICHE DI BASE`, `15-ARMI/`, `16-ARMATURE/`): 230 armi primarie,
  73 secondarie, 12 sedie a rotelle, 69 armature, 120 oggetti e 120 consumabili (set base + Hope & Fear), con
  Rango e distanze. Nomi e caratteristiche in italiano solo per l'equipaggiamento iniziale di Rango 1 e le pozioni
  minori; il resto in inglese. Tabelle generate dagli script in `strumenti/equipaggiamento/` (vedi il suo LEGGIMI).

- **Guida del GM** (`5-GESTIRE UN AVVENTURA/`: introduzione, `6-GUIDA DEL GM/`, guida aggiuntiva, schemi di campagna):
  principi, buone pratiche e insidie; mosse morbide e dure; tabella della Paura per scena; nuove tabelle delle
  Difficoltà di riferimento per i sei tratti; conti alla rovescia (standard, dinamici, varianti); Costi Medi in
  Ranghi; privilegi dei PNG; Tiro del Fato, cadute, sott'acqua, conflitti tra PG; obiettivi casuali, battaglie a
  fasi, interludio esteso. `10-GESTIRE GLI NPC DEL GM` → `10-GESTIRE I PNG DEL GM`. Glossario: Spotlight = riflettori.

- **Avversari e ambienti** (`7-AVVERSARI E AMBIENTI.md`, `8-AVVERSARI/`, `9-AMBIENTI/`): 264 avversari e
  47 ambienti dei quattro Ranghi (set base + Hope & Fear), con nomi, tipi e caratteristiche in inglese;
  `AVVERSARI TIER n` → `AVVERSARI RANGO n`, `PER TIER` → `PER RANGO` (indici con link alle schede). Pagine generate da
  `strumenti/avversari/` (vedi il suo LEGGIMI): le traduzioni sono in `testi/tr_<rango>_<adv|env>.txt`.
  Pagina introduttiva con i tipi (Bruiser, Leader, Skulk, Social…), riserva ed evoluzione. Pagina Links aggiornata.

- **Modelli di campagna e Witherwild** (`9-MODELLI DI CAMPAGNA.md`, prima `9-SCHEMI`; `10-LA WITHERWILD.md`,
  prima `10-THE WITHERWILD`): "modello di campagna" e "livello di complessità"; nomi propri in inglese (Serpent's
  Sickness, crimson lady's veil, Shepherd of Seasons, Fanewraith, Withered, Wither token).
- **Meccaniche Supplementari** (capitolo nuovo, `11-MECCANICHE SUPPLEMENTARI/`): fazioni, equipaggiamento degli eroi
  comuni, banchetti, grimdark, tecnologiche (Iconic Weapon, Tech Link, Credits), western, colossi, scuola di magia
  volante e campagne meno letali, fiabesche, caccia ai mostri, hexcrawl. Modelli di campagna citati col nome
  originale (The Motherboard, Reign of the Weredragon, Colossus of the Drylands, Journey to Horizon). Pagina Links
  (scheda "Campagne") e sommario aggiornati.
  Scelte da confermare: "Dado di Accumulo" e "Dado del Potere" per i dadi del colosso finale; tabella
  PF→ingredienti con "11+" (l'SRD scrive "12+" e lascia scoperto l'11); esagono di circa 40 km (24 miglia).

## Da fare

Build di prova completa.

Dopo ogni blocco: `python3 strumenti/controlla_termini.py [--privato ../privato/glossario_completo.tsv] <file>`
(sul fuserver), aggiornare i link in `grid.js`, commit. Alla fine: build di prova completa.
