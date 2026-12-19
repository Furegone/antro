import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import SchermoGM from '@site/src/components/SchermoGM/SchermoGM';
import styles from '@site/src/components/SchermoGM/SchermoGM.module.css';

export default function PaginaSchermoGM() {
  const pdf = useBaseUrl('/scaricabili/schermo-del-gm-antro.pdf');
  return (
    <Layout
      title="Schermo del GM"
      description="Schermo del GM di Daggerheart in italiano: le regole dell'SRD 2.0 da tenere sott'occhio al tavolo">
      <main style={{padding: '12px'}}>
        <p className={styles.intro} style={{textAlign: 'center'}}>
          Le regole dell'SRD 2.0 da tenere sott'occhio al tavolo, in quattro pannelli. I testi sono riassunti: per
          i dettagli segui i titoli dei riquadri o il <Link to="/docs/SRD/SOMMARIO">sommario</Link>; i termini sono
          nel <Link to="/glossario">glossario</Link>.
          <a className={styles.printButton} href={pdf} download>
            Scarica il PDF da stampare
          </a>
          <span className={styles.pdfNota}>A4 verticale, un pannello per pagina</span>
        </p>
        <SchermoGM />
      </main>
    </Layout>
  );
}
