// GridPage.js aggiornato con baseUrl '/antro/'

import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

export default function GridPage() {
  const columns = [
    [
      {
        title: 'Regole e strumenti',
        text: 'Le pagine da tenere a portata di mano al tavolo.',
        background: '#3a2a12',
        links: [
          { label: 'SCHERMO DEL GM', to: '/antro/schermo-gm' },
          { label: 'GLOSSARIO', to: '/antro/glossario' },
          { label: 'CREAZIONE DEL PERSONAGGIO', to: '/antro/docs/SRD/CREAZIONE%20DEL%20PERSONAGGIO' },
          { label: 'SPERANZA E PAURA', to: '/antro/docs/SRD/MECCANICHE%20DI%20BASE/SPERANZA%20E%20PAURA' },
          { label: 'COMBATTIMENTO', to: '/antro/docs/SRD/MECCANICHE%20DI%20BASE/COMBATTIMENTO/' },
          { label: 'INTERLUDIO', to: '/antro/docs/SRD/MECCANICHE%20DI%20BASE/COMBATTIMENTO/INTERLUDIO' },
          { label: 'SALIRE DI LIVELLO', to: '/antro/docs/SRD/MECCANICHE%20DI%20BASE/SALIRE%20DI%20LIVELLO' },
          { label: 'ARMI PRIMARIE', to: '/antro/docs/SRD/MECCANICHE%20DI%20BASE/ARMI/TABELLE%20DELLE%20ARMI%20PRIMARIE' },
          { label: 'ARMI SECONDARIE', to: '/antro/docs/SRD/MECCANICHE%20DI%20BASE/ARMI/TABELLE%20DELLE%20ARMI%20SECONDARIE' },
          { label: 'ARMATURE', to: '/antro/docs/SRD/MECCANICHE%20DI%20BASE/ARMATURE/TABELLE%20DELLE%20ARMATURE' },
          { label: 'BOTTINO', to: '/antro/docs/SRD/MECCANICHE%20DI%20BASE/BOTTINO' },
          { label: 'CONSUMABILI', to: '/antro/docs/SRD/MECCANICHE%20DI%20BASE/CONSUMABILI' },
          { label: 'GUIDA DEL GM', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/GUIDA%20DEL%20GM/' },
          { label: 'COSTRUIRE GLI INCONTRI', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/AVVERSARI%20E%20AMBIENTI#costruire-incontri-bilanciati' },
        ],
      },
      {
        title: 'Classi',
        text: 'Le tredici classi, con sottoclassi e privilegi.',
        background: '#0f3164ff',
        links: [
          { label: 'ASSASSIN', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/ASSASSIN' },
          { label: 'BARDO', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/BARDO' },
          { label: 'BRAWLER', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/BRAWLER' },
          { label: 'CONSACRATO', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/CONSACRATO' },
          { label: 'DRUIDO', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/DRUIDO' },
          { label: 'FUORILEGGE', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/FUORILEGGE' },
          { label: 'GUARDIANO', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/GUARDIANO' },
          { label: 'GUERRIERO', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/GUERRIERO' },
          { label: 'MAGO', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/MAGO' },
          { label: 'RANGER', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/RANGER' },
          { label: 'STREGONE', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/STREGONE' },
          { label: 'WARLOCK', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/WARLOCK' },
          { label: 'WITCH', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/CLASSI/WITCH' },
        ],
      },
      {
        title: 'Comunità',
        text: 'Dove è cresciuto il personaggio: quindici comunità.',
        background: '#143f27ff',
        links: [
          { label: 'AUSTERA', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/AUSTERA' },
          { label: 'BASSIFONDI', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/BASSIFONDI' },
          { label: 'DUNEBORNE', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/DUNEBORNE' },
          { label: 'ERUDITA', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/ERUDITA' },
          { label: 'FORESTALE', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/FORESTALE' },
          { label: 'FREEBORNE', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/FREEBORNE' },
          { label: 'FROSTBORNE', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/FROSTBORNE' },
          { label: 'HEARTHBORNE', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/HEARTHBORNE' },
          { label: 'MARITTIMA', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/MARITTIMA' },
          { label: 'MONTANARA', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/MONTANARA' },
          { label: 'NOMADE', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/NOMADE' },
          { label: 'PRIVILEGIATA', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/PRIVILEGIATA' },
          { label: 'REBORNE', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/REBORNE' },
          { label: 'SOTTERRANEA', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/SOTTERRANEA' },
          { label: 'WARBORNE', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/COMUNITA/WARBORNE' },
        ],
      },
    ],
    [
      {
        title: 'Origini',
        text: "Le origini dei personaggi e l'origine mista.",
        background: '#3b0a0a',
        links: [
          { label: 'AETHERIS', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/AETHERIS' },
          { label: 'CLANK', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/CLANK' },
          { label: 'DRAKONA', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/DRAKONA' },
          { label: 'NANI', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/NANI' },
          { label: 'ELEMENTAL KIN', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/ELEMENTAL%20KIN' },
          { label: 'ELFI', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/ELFI' },
          { label: 'FATATI', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/FATATI' },
          { label: 'FAUNI', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/FAUNI' },
          { label: 'FIRBOLG', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/FIRBOLG' },
          { label: 'FUNGRIL', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/FUNGRIL' },
          { label: 'GALAPA', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/GALAPA' },
          { label: 'GIGANTI', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/GIGANTI' },
          { label: 'GNOME', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/GNOME' },
          { label: 'GOBLIN', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/GOBLIN' },
          { label: 'HALFLING', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/HALFLING' },
          { label: 'UMANI', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/UMANI' },
          { label: 'INFERNIS', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/INFERNIS' },
          { label: 'KATÀRI', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/KATARI' },
          { label: 'ORCHI', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/ORCHI' },
          { label: 'RIBBET', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/RIBBET' },
          { label: 'SIMIAH', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/SIMIAH' },
          { label: 'ORIGINE MISTA', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/ORIGINI/ORIGINE%20MISTA' },
        ],
      },
      {
        title: 'Trasformazioni',
        text: 'Cambiamenti profondi che il personaggio può subire o scegliere.',
        background: '#2a1640',
        links: [
          { label: 'DEMIGOD', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/TRASFORMAZIONI/DEMIGOD' },
          { label: 'GHOST', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/TRASFORMAZIONI/GHOST' },
          { label: 'REANIMATED', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/TRASFORMAZIONI/REANIMATED' },
          { label: 'SHAPESHIFTER', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/TRASFORMAZIONI/SHAPESHIFTER' },
          { label: 'VAMPIRE', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/TRASFORMAZIONI/VAMPIRE' },
          { label: 'WEREWOLF', to: '/antro/docs/SRD/MATERIALI%20FONDAMENTALI/TRASFORMAZIONI/WEREWOLF' },
        ],
      },
      {
        title: 'Carte Dominio',
        text: 'Tutte le carte dominio, una pagina per dominio.',
        background: '#362847ff',
        links: [
          { label: 'ARCANO', to: '/antro/docs/SRD/APPENDICE/CARTE%20DOMINIO/ARCANO' },
          { label: 'LAME', to: '/antro/docs/SRD/APPENDICE/CARTE%20DOMINIO/LAME' },
          { label: 'OSSA', to: '/antro/docs/SRD/APPENDICE/CARTE%20DOMINIO/OSSA' },
          { label: 'CODICE', to: '/antro/docs/SRD/APPENDICE/CARTE%20DOMINIO/CODICE' },
          { label: 'DREAD', to: '/antro/docs/SRD/APPENDICE/CARTE%20DOMINIO/DREAD' },
          { label: 'GRAZIA', to: '/antro/docs/SRD/APPENDICE/CARTE%20DOMINIO/GRAZIA' },
          { label: 'MEZZANOTTE', to: '/antro/docs/SRD/APPENDICE/CARTE%20DOMINIO/MEZZANOTTE' },
          { label: 'SAGGEZZA', to: '/antro/docs/SRD/APPENDICE/CARTE%20DOMINIO/SAGGEZZA' },
          { label: 'SPLENDORE', to: '/antro/docs/SRD/APPENDICE/CARTE%20DOMINIO/SPLENDORE' },
          { label: 'VALORE', to: '/antro/docs/SRD/APPENDICE/CARTE%20DOMINIO/VALORE' },
        ],
      },
    ],
    [
      {
        title: 'Avversari',
        text: "Gli avversari dei quattro Ranghi, con l'indice per Rango.",
        background: '#512f3f',
        links: [
          { label: 'AVVERSARI RANGO 1', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/AVVERSARI/AVVERSARI%20RANGO%201' },
          { label: 'AVVERSARI RANGO 2', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/AVVERSARI/AVVERSARI%20RANGO%202' },
          { label: 'AVVERSARI RANGO 3', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/AVVERSARI/AVVERSARI%20RANGO%203' },
          { label: 'AVVERSARI RANGO 4', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/AVVERSARI/AVVERSARI%20RANGO%204' },
        ],
      },
      {
        title: 'Ambienti',
        text: "Gli ambienti dei quattro Ranghi, con l'indice per Rango.",
        background: '#1c1327',
        links: [
          { label: 'AMBIENTI RANGO 1', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/AMBIENTI/AMBIENTI%20RANGO%201' },
          { label: 'AMBIENTI RANGO 2', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/AMBIENTI/AMBIENTI%20RANGO%202' },
          { label: 'AMBIENTI RANGO 3', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/AMBIENTI/AMBIENTI%20RANGO%203' },
          { label: 'AMBIENTI RANGO 4', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/AMBIENTI/AMBIENTI%20RANGO%204' },
        ],
      },
      {
        title: 'Campagne',
        text: 'Un modello di campagna e le meccaniche supplementari.',
        background: '#1f3324',
        links: [
          { label: 'LA WITHERWILD', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/LA%20WITHERWILD' },
          { label: 'FAZIONI', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/MECCANICHE%20SUPPLEMENTARI/TRACCIARE%20LE%20FAZIONI' },
          { label: 'EROI COMUNI', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/MECCANICHE%20SUPPLEMENTARI/EQUIPAGGIAMENTO%20DEGLI%20EROI%20COMUNI' },
          { label: 'BANCHETTI', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/MECCANICHE%20SUPPLEMENTARI/BANCHETTI' },
          { label: 'GRIMDARK', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/MECCANICHE%20SUPPLEMENTARI/CAMPAGNE%20GRIMDARK' },
          { label: 'TECNOLOGICHE', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/MECCANICHE%20SUPPLEMENTARI/CAMPAGNE%20TECNOLOGICHE' },
          { label: 'WESTERN', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/MECCANICHE%20SUPPLEMENTARI/CAMPAGNE%20WESTERN' },
          { label: 'COLOSSI', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/MECCANICHE%20SUPPLEMENTARI/AVVERSARI%20COLOSSALI' },
          { label: 'SCUOLA DI MAGIA VOLANTE', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/MECCANICHE%20SUPPLEMENTARI/SCUOLA%20DI%20MAGIA%20VOLANTE' },
          { label: 'FIABESCHE', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/MECCANICHE%20SUPPLEMENTARI/CAMPAGNE%20FIABESCHE' },
          { label: 'CACCIA AI MOSTRI', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/MECCANICHE%20SUPPLEMENTARI/CACCIA%20AI%20MOSTRI' },
          { label: 'HEXCRAWL', to: '/antro/docs/SRD/GESTIRE%20UN%20AVVENTURA/MECCANICHE%20SUPPLEMENTARI/HEXCRAWL' },
        ],
      },
    ],
  ];

  return (
    <Layout title="Links" description="Tutti i contenuti di Antro raggruppati per tipo: classi, origini, comunità, avversari, ambienti, carte dominio, campagne e strumenti per il GM.">
      <main className="grid-container">
        <div className="grid-wrapper">
          {columns.map((col, ci) => (
            <div key={ci} className="grid-column">
              {col.map((item, idx) => (
                <ContentBox key={idx} {...item} />
              ))}
            </div>
          ))}
        </div>
      </main>
    </Layout>
  );
}

function ContentBox({ title, text, background, links }) {
  return (
    <div className="content-box" style={{ background }}>
      <h3 className="content-box-title">{title}</h3>
      <p className="content-box-text">{text}</p>
      <ul className="content-box-links">
        {links?.map((link, i) => (
          <li key={i}>
            <Link className="content-box-link" to={link.to}>
              {link.label}
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
