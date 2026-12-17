import React from 'react';
import Layout from '@theme/Layout';
import NewsSection from "@site/src/pages/NewsSection";
import HomepageFeatures from '@site/src/components/HomepageFeatures';
import styles from './index.module.css';

export default function Home() {
  return (
    <Layout
      title="Daggerheart in italiano"
      description="Antro del Furegone: traduzione amatoriale in italiano dell'SRD 2.0 di Daggerheart, con glossario e schermo del GM">
      
      <main className={styles.mainContainer}>
        <NewsSection />
        {/* Le due colonne (affiancate su desktop, verticali su mobile) */}
        <section className={styles.quickLinks}>
  <div className={styles.buttonsRow}>
    <a className={styles.quickButton} href="/antro/docs/SRD/DAGGERHEART">Daggerheart SRD</a>
    <a className={styles.quickButton} href="/antro/glossario">Glossario</a>
    <a className={styles.quickButton} href="/antro/schermo-gm">Schermo GM</a>
    <a className={styles.quickButton} href="/antro/grid">Links</a>
     <a className={styles.quickButton} href="/antro/modulo">Modulo Foundry</a>
  </div>
</section>
        <section className={styles.columnsContainer}>

<div className={styles.authorColumn}>
  <h2>Chi sono</h2>
  <p>
    Ciao! La mia avventura nel mondo dei giochi di ruolo è iniziata negli anni Ottanta, con la leggendaria scatola rosa di Dungeons & Dragons. Da allora, il suono dei dadi è diventato una costante: nel corso del tempo ho esplorato un’infinità di sistemi, ricoprendo con entusiasmo i ruoli sia di Master che di giocatore.
  </p>
  <p>
    Amo progettare strumenti – digitali e cartacei – che rendano l’esperienza al tavolo più scorrevole e intuitiva. Che si tratti di semplificare una scheda, riorganizzare una tabella o adattare una regola, metto volentieri mano a tutto ciò che può alleggerire il lavoro dietro lo schermo (e non solo).
  </p>
  <p>
Sono anche un grande appassionato di informatica, tecnologia e cultura nerd in generale. Mi auguro che le risorse che condivido possano rivelarsi utili durante le vostre sessioni… magari aiutando qualche Master a cavarsela nei momenti più imprevedibili.
  </p>
  <p>
    Buon gioco a tutti!<br /><br />
    <h6><b>Furegone</b></h6>
  </p>
</div>

          <div className={styles.missionColumn}>
            <h2>Missione Editoriale</h2>
            <ul>
              <li>Tradurre in italiano il materiale che Darrington Press rilascia con licenza libera (la <a href="https://www.darringtonpress.com/license" target="_blank" rel="noopener noreferrer">DPCGL</a>), a partire dall'<a href="https://www.daggerheart.com/srd/" target="_blank" rel="noopener noreferrer">SRD di Daggerheart</a>. Altri contenuti, come l'Homebrew Kit e i materiali di The Void, sono pubblicati gratuitamente da Darrington Press ma senza indicazioni di licenza: per questo, al momento, non è possibile tradurli e pubblicarli qui.</li>
              <li>Organizzare il materiale tradotto in un unico punto di riferimento, facilmente consultabile sia da computer che da dispositivi mobili.</li>
              <li>Fornire conversioni da unità imperiali a metriche inline per una migliore comprensione.</li>
            </ul>

            <h3>Obiettivi</h3>
            <ul>
              <li>Aggiornare costantemente la raccolta con le novità del <a href="https://www.daggerheart.com/srd/" target="_blank" rel="noopener noreferrer">Daggerheart SRD</a> e le Errata ufficiali.</li>
              <li>Fornire una traduzione italiana dei sistemi e dei moduli SRD per Foundry VTT.</li>
              <li>Completare lo <a href="/antro/schermo-gm">schermo del GM</a> in italiano: la versione digitale è online e si stampa dal browser; manca il PDF impaginato.</li>
            </ul>
<p className={styles.editorNote}>
  Se ti va di supportare questo lavoro, puoi offrire un <a href="https://ko-fi.com/furegone" target="_blank" rel="noopener noreferrer">☕ Ko-fi a Furegone</a>!
</p>
<p className={styles.editorNote}>
  Se hai bisogno di contattarmi mi trovi su Telegram: <a href="https://t.me/Furegone" target="_blank" rel="noopener noreferrer">@Furegone</a>
</p>
          </div>

        </section>

        {/* Features */}
        <section>
          <HomepageFeatures />
        </section>

      </main>
    </Layout>
  );
}