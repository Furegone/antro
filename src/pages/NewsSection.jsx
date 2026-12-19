import React, { useState } from "react";
import styles from "./NewsSection.module.css";

export default function NewsSection() {
  const newsList = [
    {
      title: "Antro aggiornato all'SRD 2.0",
      content:
        "Tutto il sito segue ora l'SRD 2.0 di Daggerheart, con l'errata: tredici classi, ventiquattro origini, quindici comunità, il nuovo capitolo delle trasformazioni, le 210 carte dominio, 264 avversari e 47 ambienti, le tabelle complete dell'equipaggiamento e le meccaniche supplementari (banchetti, campagne grimdark, tecnologiche, western, colossi, caccia ai mostri, hexcrawl e altre). I termini italiani seguono il materiale gratuito di Acheron Games; i nomi che quel materiale non copre restano in inglese, come nell'SRD.",
    },
    {
      title: "Nuovi: schermo del GM e glossario",
      content:
        "Lo schermo del GM raccoglie in quattro pannelli le regole da tenere sott'occhio al tavolo (tiri, danni, condizioni, Paura, Punti Battaglia, riposi, conti alla rovescia) e si può scaricare in PDF da stampare (A4, un pannello per pagina). Il glossario elenca i termini tradotti con il loro nome inglese, e si può cercare in tutte e due le lingue.",
    },
    {
      title: "In lavorazione: un VTT per Daggerheart",
      content:
        "Dietro le quinte sta prendendo forma un tavolo virtuale pensato apposta per Daggerheart, da usare al tavolo e a distanza. Per ora non posso dire di più: le novità arriveranno qui.",
    },
    {
      title: "Modulo per Foundry VTT: non più aggiornato",
      content:
        "Il Modulo Compendio in italiano per Foundry VTT, basato sulla prima versione dell'SRD, non è più aggiornato: è uscita la versione ufficiale in inglese di Daggerheart per Foundry e al momento non ci sono piani per tradurla.",
    },
  ];

  return (
    <section className={styles.newsContainer}>
      <h2 className={styles.newsTitle}>News del momento</h2>

      {newsList.map((news, index) => (
        <ExpandableNews key={index} news={news} />
      ))}
    </section>
  );
}

function ExpandableNews({ news }) {
  const [open, setOpen] = useState(false);

  return (
    <div className={styles.newsItem}>
      <button
        className={`${styles.newsHeader} ${open ? styles.open : ""}`}
        onClick={() => setOpen(!open)}
      >
        <h3>{news.title}</h3>
        <span className={styles.arrow} />
      </button>

      <div
        className={`${styles.newsContent} ${open ? styles.open : ""}`}
      >
        <p>{news.content}</p>
      </div>
    </div>
  );
}
