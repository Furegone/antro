import React, {useEffect, useMemo, useState} from 'react';
import Layout from '@theme/Layout';
import styles from './styles.module.css';

// Categorie raggruppate per il filtro, con il nome mostrato sul sito.
const GRUPPI = [
  {nome: 'Regole', categorie: [['regola', 'Regola']]},
  {
    nome: 'Personaggi',
    categorie: [
      ['classe', 'Classe'],
      ['sottoclasse', 'Sottoclasse'],
      ['dominio', 'Dominio'],
      ['carta dominio', 'Carta dominio'],
      ['origine', 'Origine'],
      ['comunita', 'Comunità'],
      ['trasformazione', 'Trasformazione'],
      ['privilegio di classe', 'Privilegio di classe'],
      ['privilegio di sottoclasse', 'Privilegio di sottoclasse'],
      ['privilegio di origine', 'Privilegio di origine'],
      ['privilegio di comunità', 'Privilegio di comunità'],
      ['caratteristica di trasformazione', 'Caratteristica di trasformazione'],
      ['forma bestiale', 'Forma bestiale'],
      ['caratteristica di forma bestiale', 'Caratteristica di forma bestiale'],
      ['compagno del ranger', 'Compagno del ranger'],
    ],
  },
  {
    nome: 'Equipaggiamento',
    categorie: [
      ['arma primaria', 'Arma primaria'],
      ['arma secondaria', 'Arma secondaria'],
      ['armatura', 'Armatura'],
      ['caratteristica equip', 'Caratteristica di arma o armatura'],
      ['sedia a rotelle', 'Sedia a rotelle'],
      ['oggetto', 'Oggetto'],
      ['oggetto di classe', 'Oggetto di classe'],
      ['scorta', 'Scorta'],
    ],
  },
  {
    nome: 'Avversari e ambienti',
    categorie: [
      ['avversario', 'Avversario'],
      ['ambiente', 'Ambiente'],
      ['caratteristica avversario', 'Caratteristica ricorrente'],
      ['caratteristica di scheda', 'Caratteristica di avversario o ambiente'],
    ],
  },
];

const ETICHETTE = new Map(GRUPPI.flatMap((g) => g.categorie));
const GRUPPO_DI = new Map(GRUPPI.flatMap((g) => g.categorie.map(([c]) => [c, g.nome])));
const PASSO = 100;

// Minuscole, senza accenti, apostrofi uniformati: "Comunità" trova anche "comunita".
function normalizza(testo) {
  return testo
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/[’‘`]/g, "'")
    .toLowerCase();
}

function leggiParametri() {
  if (typeof window === 'undefined') return {q: '', cat: ''};
  const p = new URLSearchParams(window.location.search);
  return {q: p.get('q') || '', cat: p.get('cat') || ''};
}

export default function Glossario({voci}) {
  const [ricerca, setRicerca] = useState('');
  const [filtro, setFiltro] = useState('');
  const [ordine, setOrdine] = useState('it');
  const [mostrate, setMostrate] = useState(PASSO);
  const [pronto, setPronto] = useState(false);

  // Ricerca e filtro si possono condividere con un link (?q=...&cat=...).
  useEffect(() => {
    const {q, cat} = leggiParametri();
    setRicerca(q);
    setFiltro(cat);
    setPronto(true);
  }, []);

  useEffect(() => {
    if (!pronto) return;
    const p = new URLSearchParams();
    if (ricerca) p.set('q', ricerca);
    if (filtro) p.set('cat', filtro);
    const coda = p.toString();
    window.history.replaceState(null, '', window.location.pathname + (coda ? `?${coda}` : ''));
    setMostrate(PASSO);
  }, [ricerca, filtro, pronto]);

  const indice = useMemo(
    () =>
      voci.map((v) => ({
        ...v,
        enN: normalizza(v.en),
        itN: normalizza(v.it),
        tutto: normalizza(`${v.en} ${v.it} ${v.n}`),
      })),
    [voci],
  );

  // Nel filtro solo le categorie che hanno almeno una voce.
  const gruppiPresenti = useMemo(() => {
    const presenti = new Set(voci.map((v) => v.c));
    return GRUPPI.map((g) => ({...g, categorie: g.categorie.filter(([c]) => presenti.has(c))})).filter(
      (g) => g.categorie.length > 0,
    );
  }, [voci]);

  const risultati = useMemo(() => {
    const parole = normalizza(ricerca).split(/\s+/).filter(Boolean);
    const frase = parole.join(' ');
    let elenco = indice.filter((v) => {
      if (filtro.startsWith('gruppo:')) {
        if (GRUPPO_DI.get(v.c) !== filtro.slice(7)) return false;
      } else if (filtro && v.c !== filtro) return false;
      return parole.every((p) => v.tutto.includes(p));
    });
    const chiave = ordine === 'it' ? 'itN' : 'enN';
    // Prima le corrispondenze esatte, poi quelle che iniziano con la ricerca, poi il resto.
    const peso = (v) => {
      if (!frase) return 0;
      if (v.itN === frase || v.enN === frase) return 0;
      if (v.itN.startsWith(frase) || v.enN.startsWith(frase)) return 1;
      return 2;
    };
    elenco = elenco
      .map((v) => [peso(v), v])
      .sort((a, b) => a[0] - b[0] || a[1][chiave].localeCompare(b[1][chiave], 'it'))
      .map(([, v]) => v);
    return elenco;
  }, [indice, ricerca, filtro, ordine]);

  return (
    <Layout
      title="Glossario"
      description="Glossario inglese-italiano dei termini di Daggerheart usati in Antro">
      <main className={styles.pagina}>
        <h1>Glossario inglese-italiano</h1>
        <p className={styles.intro}>
          Qui trovi i termini dell'SRD di Daggerheart tradotti in Antro: regole, classi, carte
          dominio, privilegi, forme bestiali e parte dell'equipaggiamento. Dove esiste, è il nome
          usato nel materiale gratuito di Acheron Games. I nomi propri e gli elementi che quel
          materiale non copre (avversari, ambienti, quasi tutto l'equipaggiamento, Hope &amp; Fear)
          restano col nome originale inglese e per questo non sono elencati qui. Puoi cercare in
          italiano o in inglese; la ricerca guarda anche le note.
        </p>

        <div className={styles.controlli}>
          <input
            type="search"
            className={styles.ricerca}
            placeholder="Cerca un termine, es. Evasion o Speranza"
            value={ricerca}
            onChange={(e) => setRicerca(e.target.value)}
            aria-label="Cerca nel glossario"
            autoFocus
          />
          <select
            className={styles.scelta}
            value={filtro}
            onChange={(e) => setFiltro(e.target.value)}
            aria-label="Categoria">
            <option value="">Tutte le categorie</option>
            {gruppiPresenti.map((g) => (
              <optgroup key={g.nome} label={g.nome}>
                {g.categorie.length > 1 && <option value={`gruppo:${g.nome}`}>{g.nome}: tutto</option>}
                {g.categorie.map(([c, etichetta]) => (
                  <option key={c} value={c}>
                    {etichetta}
                  </option>
                ))}
              </optgroup>
            ))}
          </select>
          <select
            className={styles.scelta}
            value={ordine}
            onChange={(e) => setOrdine(e.target.value)}
            aria-label="Ordine">
            <option value="it">Ordina per italiano</option>
            <option value="en">Ordina per inglese</option>
          </select>
        </div>

        <p className={styles.conteggio}>
          {risultati.length === 1 ? '1 termine' : `${risultati.length} termini`}
        </p>

        {risultati.length > 0 ? (
          <div className={styles.contenitore}>
            <table className={styles.tabella}>
              <thead>
                <tr>
                  <th>Italiano</th>
                  <th>Inglese</th>
                  <th>Categoria</th>
                  <th>Note</th>
                </tr>
              </thead>
              <tbody>
                {risultati.slice(0, mostrate).map((v, i) => (
                  <tr key={`${v.c}|${v.en}|${v.n}|${i}`}>
                    <td className={styles.italiano} data-titolo="Italiano">{v.it}</td>
                    <td data-titolo="Inglese">{v.en}</td>
                    <td data-titolo="Categoria">
                      <span className={styles.categoria}>{ETICHETTE.get(v.c) || v.c}</span>
                    </td>
                    <td className={styles.note} data-titolo="Note">{v.n}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p className={styles.vuoto}>Nessun termine trovato. Prova con meno parole o un'altra categoria.</p>
        )}

        {risultati.length > mostrate && (
          <button className={styles.altri} onClick={() => setMostrate(mostrate + PASSO)}>
            Mostra altri {Math.min(PASSO, risultati.length - mostrate)}
          </button>
        )}
      </main>
    </Layout>
  );
}
