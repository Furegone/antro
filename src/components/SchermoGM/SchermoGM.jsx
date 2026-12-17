// Schermo del GM di Antro: Daggerheart SRD 2.0 in quattro pannelli.
// Testi e termini come nelle pagine del sito (glossario e STILE.md); stile ripreso dallo schermo di Echi del Codice.

import React from 'react';
import Link from '@docusaurus/Link';
import styles from './SchermoGM.module.css';

const DOC = '/docs/SRD';

// ─── Componenti di base ───────────────────────────────────────

function Panel({ title, children }) {
  return (
    <div className={styles.panel}>
      <div className={styles.panelTitle}>{title}</div>
      <div className={styles.panelBody}>{children}</div>
    </div>
  );
}

function Section({ title, to, children }) {
  return (
    <div className={styles.section}>
      <div className={styles.sectionTitle}>
        {to ? <Link to={to} className={styles.sectionLink}>{title}</Link> : title}
      </div>
      {children}
    </div>
  );
}

function Divider() {
  return <div className={styles.divider} />;
}

function Table({ headers, rows, colClass = [] }) {
  return (
    <table className={styles.table}>
      <thead>
        <tr>{headers.map((h, i) => <th key={i} className={colClass[i] || ''}>{h}</th>)}</tr>
      </thead>
      <tbody>
        {rows.map((row, i) => (
          <tr key={i}>
            {row.map((cell, j) => <td key={j} className={colClass[j] || ''}>{cell}</td>)}
          </tr>
        ))}
      </tbody>
    </table>
  );
}

function Badge({ type = 'accent', children }) {
  const cls = { accent: styles.badgeAccent, gold: styles.badgeGold, warn: styles.badgeWarn }[type];
  return <span className={`${styles.badge} ${cls}`}>{children}</span>;
}

function MoveList({ items }) {
  return (
    <div className={styles.moveList}>
      {items.map((item, i) => <div key={i} className={styles.moveItem}>{item}</div>)}
    </div>
  );
}

function Pairs({ items }) {
  return (
    <div className={styles.inlineGrid}>
      {items.map(([k, v]) => (
        <React.Fragment key={k}>
          <span className={styles.inlineKey}>{k}</span>
          <span>{v}</span>
        </React.Fragment>
      ))}
    </div>
  );
}

// ─── PANNELLO 1 — TIRI ────────────────────────────────────────

function PannelloTiri() {
  return (
    <Panel title="01 ◈ Tiri">
      <Section title="Tiro azione" to={`${DOC}/MECCANICHE%20DI%20BASE/FARE%20MOSSE%20E%20AGIRE`}>
        <div className={styles.steps}>
          {[
            'Scegli il tratto adatto',
            'Stabilisci la Difficoltà e di\' che cosa si rischia',
            <>Esperienze (1 Speranza l'una), <Badge>+d6 vantaggio</Badge> <Badge type="warn">−d6 svantaggio</Badge>: prima di tirare</>,
            <>Tira i <strong>Dadi Dualità</strong> (2d12, Speranza e Paura) + modificatori</>,
            <>Il giocatore dice "[totale] con Speranza/Paura"; risolvete insieme</>,
          ].map((s, i) => (
            <div key={i} className={styles.step}>
              <span className={styles.stepNum}>{'①②③④⑤'[i]}</span>
              <span>{s}</span>
            </div>
          ))}
        </div>
      </Section>

      <Section title="Esiti">
        {[
          ['crit', 'Successo Critico', 'dadi uguali: riesce con un bonus, +1 Speranza, rimuove 1 Stress; in attacco, danni critici'],
          ['sper', 'Successo con Speranza', '"Sì, e…": ottiene ciò che vuole e una Speranza; i riflettori restano ai giocatori'],
          ['paur', 'Successo con Paura', '"Sì, ma…": riesce con un costo o una complicazione; il GM prende 1 Paura e i riflettori'],
          ['sper', 'Fallimento con Speranza', '"No, ma…": conseguenza minore, +1 Speranza; riflettori al GM'],
          ['paur', 'Fallimento con Paura', '"No, e…": conseguenza grave, il GM prende 1 Paura e i riflettori'],
        ].map(([type, label, text]) => (
          <div key={label} className={styles.outcome}>
            <span className={`${styles.outcomeLabel} ${styles[type]}`}>{label}</span>
            <span>{text}</span>
          </div>
        ))}
      </Section>

      <Divider />

      <Section title="Vantaggio e svantaggio" to={`${DOC}/MECCANICHE%20DI%20BASE/VANTAGGIO%20E%20SVANTAGGIO`}>
        <div className={styles.xs}>
          Mai più di un dado vantaggio o svantaggio; si annullano uno a uno. <strong>Aiutare un Alleato</strong>{' '}
          (1 Speranza): ogni aiutante tira il suo d6, si tiene solo il più alto.
          Meglio dare vantaggio o svantaggio che cambiare la Difficoltà.
        </div>
      </Section>

      <Divider />

      <Section title="Tiri speciali" to={`${DOC}/MECCANICHE%20DI%20BASE/TIRI%20SPECIALI`}>
        <div className={styles.small2col}>
          <div><strong>Reazione:</strong> non dà Speranza né Paura, nessuna mossa del GM, niente aiuti. Critico: ignora l'effetto.</div>
          <div><strong>Di gruppo:</strong> uno guida, gli altri tirano reazione: +1 per ogni successo, −1 per ogni fallimento.</div>
          <div><strong>Tiro Combinato</strong> <Badge>1/sessione</Badge>: 3 Speranze, due tiri, se ne sceglie uno per entrambi. Con Paura: 1 Paura per PG.</div>
          <div><strong>Tiro del Fato:</strong> il giocatore tira un solo Dado Dualità; il GM dice prima come leggerlo.</div>
        </div>
      </Section>

      <Divider />

      <Section title="Difficoltà di riferimento" to={`${DOC}/GESTIRE%20UN%20AVVENTURA/GUIDA%20DEL%20GM/MECCANICHE%20DI%20BASE%20DEL%20GM`}>
        <Table
          headers={['Diff.', 'Esempi']}
          colClass={[styles.tc, '']}
          rows={[
            [<strong>5</strong>, 'saltare con rincorsa ~90 cm · sollevare una sedia · imbrogliare un conoscente'],
            [<strong>10</strong>, 'saltare la tua altezza · aprire uno scrigno a rompicapo · imbrogliare uno sconosciuto'],
            [<strong>15</strong>, 'sfondare una porta di legno · disattivare una trappola comune · decifrare un codice comune'],
            [<strong>20</strong>, 'sfondare un muro di pietra · imbrogliare un cortigiano esperto · notare un assassino vicino'],
            [<strong>25</strong>, 'sollevare un cavallo · imbrogliare un capo delle spie · ammissione a una corte fatata'],
            [<strong>30</strong>, 'spezzare la presa di un dio · imbrogliare un dio · trappola mortale sensibilissima'],
          ]}
        />
        <div className={`${styles.dim} ${styles.xs}`}>
          Contro un avversario: la sua Difficoltà (+ un'Esperienza pertinente, se c'è).
        </div>
      </Section>
    </Panel>
  );
}

// ─── PANNELLO 2 — PG, DANNI E STATO ───────────────────────────

function PannelloPG() {
  const comb = `${DOC}/MECCANICHE%20DI%20BASE/COMBATTIMENTO`;
  return (
    <Panel title="02 ◈ PG, danni e stato">
      <Section title="Attacchi e danni" to={`${comb}/ATTACCARE`}>
        <div className={styles.xs}>
          Tiro d'attacco contro la Difficoltà dell'avversario (contro un PG: la sua <strong>Evasione</strong>).
          Dadi di danno dell'arma × <strong>Competenza</strong>, il modificatore si somma una volta.
          Senz'armi: [Competenza]d4. <strong>Critico:</strong> aggiungi il massimo dei dadi di danno.
          Danni <strong>fis</strong> o <strong>mag</strong>; <strong>resistenza</strong> dimezza, <strong>immunità</strong> annulla;
          i <strong>danni diretti</strong> non si riducono con l'armatura. Più fonti nello stesso momento: si sommano.
        </div>
      </Section>

      <Divider />

      <Section title="Punti Ferita e soglie" to={`${comb}/PUNTI%20FERITA%20E%20SOGLIE%20DI%20DANNO`}>
        <Table
          headers={['Danno finale', 'PF segnati']}
          colClass={['', styles.tc]}
          rows={[
            ['0 o meno', <strong>0</strong>],
            ['sotto la soglia Maggiore', <strong>1</strong>],
            ['da Maggiore a sotto Grave', <strong>2</strong>],
            ['Grave o più', <strong>3</strong>],
            [<span className={styles.dim}>Danno Massiccio (facoltativo): doppio della Grave</span>, <strong>4</strong>],
          ]}
        />
        <div className={styles.xs} style={{ marginTop: 2 }}>
          Soglie del PG = soglie dell'armatura + livello. Senza armatura: Maggiore = livello, Grave = 2 × livello.
          Quando subisci danni puoi segnare <strong>1 Casella Armatura</strong> per ridurne la gravità di una soglia.
        </div>
      </Section>

      <Divider />

      <Section title="Stress" to={`${comb}/STRESS`}>
        <div className={styles.small2col}>
          <div>Ultimo Stress segnato → <strong>Vulnerabile</strong> finché non ne rimuove almeno 1.</div>
          <div>Deve segnare Stress ma non può → segna invece <strong>1 PF</strong>.</div>
        </div>
      </Section>

      <Divider />

      <Section title="Condizioni" to={`${comb}/CONDIZIONI`}>
        <Table
          headers={['Condizione', 'Effetto']}
          rows={[
            [<strong>Nascosto</strong>, 'tiri contro di lui con svantaggio; finisce se lo vedono o se attacca'],
            [<strong>Trattenuto</strong>, 'non può muoversi, ma può agire da dove si trova'],
            [<strong>Vulnerabile</strong>, 'tiri contro di lui con vantaggio'],
          ]}
        />
        <div className={`${styles.dim} ${styles.xs}`} style={{ marginTop: 2 }}>
          <strong>Temporanea:</strong> si toglie con una mossa (PG: tiro azione; avversario: va sotto i riflettori, senza tiro).
          Copertura parziale: attacchi a distanza con svantaggio.
        </div>
      </Section>

      <Divider />

      <Section title="Mosse finali (ultimo PF)" to={`${comb}/MORTE`}>
        <Pairs
          items={[
            ['Blaze of Glory', 'un\'ultima azione, con l\'ok del GM è un Successo Critico; poi muore.'],
            ['Avoid Death', 'sviene (Incosciente) e la situazione peggiora; tira il Dado Speranza: se ≤ livello, cicatrice (−1 casella Speranza per sempre).'],
            ['Risk It All', 'tira i Dadi Dualità: Speranza più alto → rimuove PF/Stress pari al Dado Speranza; Paura più alto → muore; uguali → rimuove tutto.'],
          ]}
        />
      </Section>

      <Divider />

      <Section title="Speranza" to={`${DOC}/MECCANICHE%20DI%20BASE/SPERANZA%20E%20PAURA`}>
        <div className={styles.xs}>
          Massimo 6, si parte con 2. Si spende per <strong>Aiutare un Alleato</strong>, <strong>Utilizzare un'Esperienza</strong>,
          il <strong>Tiro Combinato</strong> (3) e i <strong>Privilegi della Speranza</strong> (di classe: 3).
        </div>
      </Section>

      <Divider />

      <Section title="Distanze" to={`${comb}/MAPPE%20DISTANZE%20E%20MOVIMENTO`}>
        <div className={styles.distStrip}>
          {[
            ['Mischia', '~1 m', '1 q'],
            ['Prossima', '1,5–3 m', '3 q'],
            ['Ravvicinata', '3–9 m', '6 q'],
            ['Lontana', '9–30 m', '12 q'],
            ['Remota', '30–90 m', '13+ q'],
          ].map(([n, m, q]) => (
            <div key={n} className={styles.distCell}>
              <span className={styles.distName}>{n}</span>
              <span className={styles.distMetri}>{m}</span>
              <span className={styles.distQuad}>{q}</span>
            </div>
          ))}
        </div>
        <div className={`${styles.dim} ${styles.xs}`} style={{ marginTop: 2 }}>
          q = caselle da 2,5 cm (regola facoltativa). Sotto pressione: un PG che agisce si sposta entro Ravvicinata;
          oltre, serve un tiro di Agilità. Area d'effetto: bersagli entro Prossima da un punto.
        </div>
      </Section>
    </Panel>
  );
}

// ─── PANNELLO 3 — IL GM ───────────────────────────────────────

function PannelloGM() {
  const gm = `${DOC}/GESTIRE%20UN%20AVVENTURA/GUIDA%20DEL%20GM/MECCANICHE%20DI%20BASE%20DEL%20GM`;
  return (
    <Panel title="03 ◈ Il GM">
      <Section title="Quando fare una mossa" to={gm}>
        <MoveList
          items={[
            'un giocatore tira con Paura',
            'un tiro azione fallisce',
            'un PG fa qualcosa con conseguenze inevitabili',
            'ti offrono un\'occasione d\'oro',
            'ti guardano per sapere che cosa succede adesso',
          ]}
        />
        <div className={`${styles.dim} ${styles.xs}`} style={{ marginTop: 2 }}>
          Mosse <strong>morbide</strong> sui tiri con Speranza, <strong>dure</strong> sui tiri con Paura.
        </div>
      </Section>

      <Divider />

      <Section title="Esempi di mosse del GM">
        <div className={styles.small2col}>
          {[
            'Mostrare come reagisce il mondo',
            'Fare una domanda e usare la risposta',
            'Far agire un PNG secondo le sue motivazioni',
            'Mettere un PG davanti ai suoi obiettivi',
            'Segnalare una minaccia fuori scena',
            'Rivelare una verità sgradita',
            'Dividere il gruppo',
            'Far segnare Stress a un PG',
            'Una mossa che i PG non vedono',
            'Mostrare i danni collaterali',
            'Togliere una condizione a un avversario',
            'Cambiare l\'ambiente',
            'Mettere sotto i riflettori un avversario',
            'Catturare qualcuno o qualcosa',
            'Usare contro un PG il suo passato',
            'Togliere un\'occasione per sempre',
          ].map((m) => <div key={m} className={styles.moveItem}>{m}</div>)}
        </div>
      </Section>

      <Divider />

      <Section title="Paura">
        <div className={styles.xs}>
          Massimo 12, resta tra le sessioni; si parte con 1 per PG. Il GM la prende con ogni tiro con Paura e con i riposi.
        </div>
        <MoveList
          items={[
            'interrompere i giocatori e fare una mossa',
            'fare una mossa del GM in più',
            'mettere sotto i riflettori un altro avversario',
            'usare un Privilegio della Paura (avversario o ambiente)',
            'aggiungere a un tiro un\'Esperienza dell\'avversario',
          ]}
        />
        <Table
          headers={['Scena', 'Paura']}
          colClass={['', styles.tc]}
          rows={[
            ['Di passaggio (incontri, mercato, riposo)', '0–1'],
            ['Minore (viaggio, piccola schermaglia)', '1–3'],
            ['Normale (battaglia impegnativa, incontro teso)', '2–4'],
            ['Importante (Solo o Leader, svolta di un PG)', '4–8'],
            ['Culminante (scontro finale dell\'arco)', '6–12'],
          ]}
        />
        <div className={`${styles.dim} ${styles.xs}`} style={{ marginTop: 2 }}>
          Troppa Paura? Spendila in fretta, spesso e in grande.
        </div>
      </Section>

      <Divider />

      <Section title="Dado del GM (d20)">
        <div className={styles.xs}>
          <strong>Attacco:</strong> d20 + modificatore d'attacco contro l'Evasione; più bersagli: un tiro solo.
          <strong> 20 naturale:</strong> riesce e aggiunge il massimo dei dadi di danno.
          <strong> Vantaggio/svantaggio:</strong> un d20 in più, tieni il più alto/basso.
          Le altre azioni degli avversari di solito riescono senza tiro: per farle fallire, fai tirare una reazione ai PG.
        </div>
      </Section>

      <Divider />

      <Section title="Sotto i riflettori, un avversario…" to={`${DOC}/MECCANICHE%20DI%20BASE/AZIONI%20DEGLI%20AVVERSARI`}>
        <MoveList
          items={[
            'si sposta entro Ravvicinata e attacca',
            'si sposta entro Ravvicinata e usa un\'azione',
            'rimuove una condizione temporanea',
            'corre fino a Lontana o Remota',
            'fa ciò che la storia richiede',
          ]}
        />
      </Section>
    </Panel>
  );
}

// ─── PANNELLO 4 — AVVERSARI, RIPOSI E TEMPO ───────────────────

function PannelloAvversari() {
  const gestire = `${DOC}/GESTIRE%20UN%20AVVENTURA`;
  return (
    <Panel title="04 ◈ Avversari, riposi e tempo">
      <Section title="Punti Battaglia" to={`${gestire}/AVVERSARI%20E%20AMBIENTI`}>
        <div className={styles.formula}>(3 × PG) + 2</div>
        <div className={styles.small2col}>
          <div>
            <strong>−1</strong> più facile o breve<br />
            <strong>−2</strong> 2+ avversari Solo<br />
            <strong>−2</strong> +1d4 (o +2) ai danni di tutti<br />
            <strong>+1</strong> un avversario di Rango inferiore<br />
            <strong>+1</strong> niente Bruiser, Horde, Leader, Solo<br />
            <strong>+2</strong> più difficile o lungo
          </div>
          <div>
            <strong>1</strong> gruppo di Minion (quanti i PG)<br />
            <strong>1</strong> Social · Support<br />
            <strong>2</strong> Horde · Ranged · Skulk · Standard<br />
            <strong>3</strong> Leader<br />
            <strong>4</strong> Bruiser<br />
            <strong>5</strong> Solo
          </div>
        </div>
      </Section>

      <Divider />

      <Section title="Valori per Rango">
        <Table
          headers={['', 'R1', 'R2', 'R3', 'R4']}
          colClass={['', styles.tc, styles.tc, styles.tc, styles.tc]}
          rows={[
            ['Livelli PG', '1', '2–4', '5–7', '8–10'],
            ['Mod. attacco', '+1', '+2', '+3', '+4'],
            ['Difficoltà', '11', '14', '17', '20'],
            ['Soglie', '7/12', '10/20', '20/32', '25/45'],
            ['Danni avv.', '1d6+2 – 1d12+4', '2d6+3 – 2d12+4', '3d8+3 – 3d12+5', '4d8+10 – 4d12+15'],
            ['Danni amb.', '1d6+1 – 1d8+3', '2d6+3 – 2d10+2', '3d8+3 – 3d10+1', '4d8+3 – 4d10+10'],
          ]}
        />
      </Section>

      <Divider />

      <Section title="Riposi" to={`${DOC}/MECCANICHE%20DI%20BASE/COMBATTIMENTO/INTERLUDIO`}>
        <div className={styles.xs}>Due mosse di interludio per PG (anche la stessa due volte); dopo tre riposi brevi, il successivo è lungo.</div>
        <Table
          headers={['Mossa', 'Breve (~1 ora)', 'Lungo']}
          rows={[
            ['Curare Ferite', '1d4+Rango PF', 'tutti i PF'],
            ['Rimuovere Stress', '1d4+Rango', 'tutto'],
            ['Riparare Armature', '1d4+Rango caselle', 'tutte'],
            ['Prepararsi', '+1 Speranza (in gruppo: +2 a testa)', 'idem'],
            ['Lavorare a un Progetto', '—', 'avanza il conto alla rovescia'],
          ]}
        />
        <div className={`${styles.dim} ${styles.xs}`} style={{ marginTop: 2 }}>
          Paura al GM: breve <strong>1d4</strong>; lungo <strong>1d4 + 1 per PG</strong> e può far avanzare un conto alla rovescia a lungo termine.
        </div>
      </Section>

      <Divider />

      <Section title="Conti alla rovescia" to={`${gestire}/GUIDA%20DEL%20GM/CONTI%20ALLA%20ROVESCIA`}>
        <div className={styles.xs}>Standard: −1 a ogni tiro azione. Dinamici:</div>
        <Table
          headers={['Esito', 'Progresso', 'Conseguenza']}
          colClass={['', styles.tc, styles.tc]}
          rows={[
            ['Fallimento con Paura', '—', '−3'],
            ['Fallimento con Speranza', '—', '−2'],
            ['Successo con Paura', '−1', '−1'],
            ['Successo con Speranza', '−2', '—'],
            ['Successo Critico', '−3', '—'],
          ]}
        />
      </Section>

      <Divider />

      <Section title="Cadute, urti, acqua" to={`${gestire}/GUIDA%20DEL%20GM/MECCANICHE%20OPZIONALI%20DEL%20GM`}>
        <Pairs
          items={[
            ['Prossima', '1d10+3 fis'],
            ['Ravvicinata', '1d20+5 fis'],
            ['Lontana+', '1d100+15 fis, o la morte'],
            ['Urto', '1d20+5 fis diretti'],
            ['Sott\'acqua', 'attacchi con svantaggio; fiato: conto alla rovescia (3), poi 1 Stress per azione'],
          ]}
        />
      </Section>

      <Divider />

      <Section title="Oro" to={`${DOC}/MECCANICHE%20DI%20BASE/ORO`}>
        <div className={styles.xs}>
          10 manciate = 1 sacco · 10 sacchi = 1 forziere (massimo 1). Locanda o pasti per il gruppo: 1 manciata;
          equipaggiamento R1: 1–5 manciate · R2: 1–2 sacchi · R3: 5–10 sacchi · R4: 1–2 forzieri.
        </div>
      </Section>
    </Panel>
  );
}

// ─── SCHERMO ─────────────────────────────────────────────────

export default function SchermoGM() {
  return (
    <div className={styles.screen}>
      <div className={styles.scrollHint}>4 PANNELLI · I TITOLI SOTTOLINEATI PORTANO ALLE PAGINE DELLE REGOLE</div>
      <div className={styles.grid}>
        <PannelloTiri />
        <PannelloPG />
        <PannelloGM />
        <PannelloAvversari />
      </div>
      <div className={styles.footer}>
        Antro · Schermo del GM · Daggerheart SRD 2.0 · © Critical Role, LLC, licenza DPCGL · traduzione amatoriale
      </div>
    </div>
  );
}
