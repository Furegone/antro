// Plugin del glossario: al momento della build legge i file TSV in glossario/
// e crea la pagina /glossario con i dati già pronti (nessun file generato in git).
const fs = require('fs');
const path = require('path');

function leggiTsv(file) {
  const righe = fs.readFileSync(file, 'utf8').replace(/\r/g, '').split('\n');
  return righe.slice(1).filter((r) => r.trim()).map((r) => r.split('\t'));
}

module.exports = function glossarioPlugin(context) {
  const cartella = path.join(context.siteDir, 'glossario');
  const principale = path.join(cartella, 'glossario.tsv');
  const caratteristiche = path.join(cartella, 'avversari_caratteristiche.tsv');

  return {
    name: 'glossario',

    getPathsToWatch() {
      return [principale, caratteristiche];
    },

    async loadContent() {
      const voci = leggiTsv(principale).map(([categoria, inglese, italiano, note]) => ({
        c: categoria,
        en: inglese,
        it: italiano,
        n: note || '',
      }));

      // Nome italiano di avversari e ambienti, per indicare a quale scheda
      // appartiene ogni caratteristica.
      const nomiSchede = new Map(
        voci.filter((v) => v.c === 'avversario' || v.c === 'ambiente').map((v) => [v.en, v.it]),
      );

      // Tabella facoltativa: i nomi delle caratteristiche delle schede restano in
      // inglese sul sito, quindi di solito non c'è (resta nella copia privata).
      const delleSchede = (fs.existsSync(caratteristiche) ? leggiTsv(caratteristiche) : []).map(([scheda, inglese, italiano]) => ({
        c: 'caratteristica di scheda',
        en: inglese,
        it: italiano,
        n: nomiSchede.has(scheda) ? `${nomiSchede.get(scheda)} (${scheda})` : scheda,
      }));

      return voci.concat(delleSchede);
    },

    async contentLoaded({content, actions}) {
      const datiPath = await actions.createData('glossario.json', JSON.stringify(content));
      actions.addRoute({
        path: path.posix.join(context.baseUrl, 'glossario'),
        component: '@site/src/components/Glossario/index.js',
        modules: {voci: datiPath},
        exact: true,
      });
    },
  };
};
