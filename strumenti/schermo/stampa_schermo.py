#!/usr/bin/env python3
"""Crea il PDF da stampare dello schermo del GM (static/scaricabili/schermo-del-gm-antro.pdf).

Prende dalla build del sito la pagina /schermo-gm, ne tiene solo lo schermo e le regole CSS
che lo riguardano (il CSS completo del sito rende WeasyPrint lentissimo), poi aggiunge
l'impaginazione da stampa: un pannello per pagina, A4 verticale, colori chiari.
I titoli dei riquadri restano link alle pagine del sito.

Uso (sul fuserver, dopo `npm run build`):
    python3 strumenti/schermo/stampa_schermo.py build static/scaricabili/schermo-del-gm-antro.pdf
Serve WeasyPrint (con tinycss2) e BeautifulSoup.
"""
import re
import sys
from pathlib import Path

import tinycss2
from bs4 import BeautifulSoup
from weasyprint import HTML

SITO = 'https://furegone.github.io'
FONT = ('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:'
        'ital,wght@0,400;0,600;0,900;1,400&display=swap')

# Impaginazione da stampa. Le classi dei CSS module hanno un suffisso casuale
# (screen_ca7t): i selettori [class^=...] le prendono qualunque sia il suffisso.
STAMPA = '''
@page {
  size: A4 portrait;
  margin: 9mm 9mm 11mm;
  @bottom-left {
    content: "Antro del Furegone · Schermo del GM · Daggerheart SRD 2.0 (DPCGL 2.0, © Critical Role LLC)";
    font: 6.5pt 'Be Vietnam Pro', sans-serif; color: #777;
  }
  @bottom-right {
    content: counter(page) " / " counter(pages);
    font: 6.5pt 'Be Vietnam Pro', sans-serif; color: #777;
  }
}
html { font-size: 17px; }
html, body { margin: 0; padding: 0; background: #fff; }
[class^="small2col_"] { display: flex !important; flex-wrap: wrap; column-gap: 5mm; row-gap: 1mm; }
[class^="small2col_"] > * { width: calc(50% - 2.5mm); break-inside: avoid; }
[class^="screen_"] {
  font-size: 9.2pt !important;
  line-height: 1.32 !important;
  max-width: none !important;
  padding: 0 !important;
  background: #fff !important;
}
[class^="grid_"] { display: block !important; }
[class^="panel_"] {
  break-after: page;
  break-inside: auto !important;
  overflow: visible !important;
  min-height: 274mm;
  border-radius: 0 !important;
}
[class^="panel_"]:last-child { break-after: auto; }
[class^="panelTitle_"] { font-size: 13pt !important; padding: 2.5mm 3.5mm !important; }
[class^="panelBody_"] { padding: 3mm 3.5mm !important; gap: 3mm !important; }
[class^="section_"] { break-inside: avoid; }
[class^="footer_"] { display: none !important; }
a { color: inherit; }
'''


def regole_dello_schermo(css, classi):
    """Tiene le regole CSS che nominano almeno una classe dello schermo (anche dentro @media)."""
    fuori = []
    for regola in tinycss2.parse_stylesheet(css, skip_whitespace=True, skip_comments=True):
        if regola.type == 'qualified-rule':
            selettore = tinycss2.serialize(regola.prelude)
            if set(re.findall(r'\.([\w-]+)', selettore)) & classi:
                fuori.append(regola.serialize())
        elif regola.type == 'at-rule' and regola.at_keyword == 'media' and regola.content:
            dentro = regole_dello_schermo(tinycss2.serialize(regola.content), classi)
            # Le regole per schermi stretti (max-width) qui non servono: l'impaginazione è sotto.
            condizione = tinycss2.serialize(regola.prelude)
            if dentro and 'max-width' not in condizione and 'min-width' not in condizione:
                fuori.append(f'@media {condizione.strip()} {{\n{dentro}\n}}')
    return '\n'.join(fuori)


def main(build, uscita):
    build = Path(build)
    pagina = BeautifulSoup((build / 'schermo-gm' / 'index.html').read_text(encoding='utf-8'), 'html.parser')
    schermo = pagina.find('div', class_=re.compile(r'^screen_'))
    if schermo is None:
        sys.exit('schermo non trovato in schermo-gm/index.html')

    for a in schermo.find_all('a', href=True):
        if a['href'].startswith('/'):
            a['href'] = SITO + a['href']

    classi = {c for tag in [schermo, *schermo.find_all(True)] for c in tag.get('class', [])}
    css = '\n'.join(f.read_text(encoding='utf-8') for f in sorted((build / 'assets' / 'css').glob('*.css')))
    stile = regole_dello_schermo(css, classi)

    documento = f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8">
<title>Schermo del GM — Antro del Furegone</title>
<meta name="author" content="Antro del Furegone">
<link rel="stylesheet" href="{FONT}">
<style>{stile}</style>
<style>{STAMPA}</style>
</head><body>{schermo}</body></html>'''
    Path(uscita).parent.mkdir(parents=True, exist_ok=True)
    HTML(string=documento, base_url=SITO).write_pdf(uscita)
    print('scritto', uscita, f'({len(classi)} classi, {len(stile)} caratteri di CSS)')


if __name__ == '__main__':
    main(*sys.argv[1:3])
