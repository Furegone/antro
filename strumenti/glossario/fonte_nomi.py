#!/usr/bin/env python3
"""Riempie la colonna `fonte` di glossario/glossario.tsv.

  acheron  = nome italiano presente nel materiale gratuito di Acheron (carte del set base, schede e guide dei PG,
             schede aggiuntive del GM con l'equipaggiamento iniziale): si usa il nome ufficiale, con l'inglese tra parentesi.
  inglese  = nome proprio non coperto dal materiale gratuito (avversari, ambienti, equipaggiamento oltre quello
             iniziale, contenuti di Hope & Fear, nomi propri del manuale): si usa il nome inglese originale.
  nostro   = termine generico tradotto da noi (testo, non nome proprio).

Uso (sul fuserver): fonte_nomi.py <glossario.tsv> <cartella con i PDF gratuiti>   → riscrive il glossario.
Le eccezioni decise a mano sono negli elenchi qui sotto.
"""
import csv, re, sys, unicodedata, glob, subprocess

GLOS, PDFDIR = sys.argv[1], sys.argv[2]

def norm(s, case=False):
    s = unicodedata.normalize('NFKC', s)
    if not case:
        s = s.lower()
    s = s.replace('’', "'").replace('‐', '-').replace('–', '-')
    s = re.sub(r'-\s*\n\s*', '', s)
    s = re.sub(r"[^\w']+", ' ', s)
    return ' ' + re.sub(r'\s+', ' ', s).strip() + ' '

low, cased = '', ''
for pdf in sorted(glob.glob(PDFDIR + '/*.pdf')):
    for mode in (['-layout'], ['-raw']):
        t = subprocess.run(['pdftotext', *mode, pdf, '-'], capture_output=True, text=True).stdout
        low += norm(t); cased += norm(t, True)

def trovato(it):            # in qualsiasi forma
    return norm(it) in low
def trovato_nome(it):       # come nome: in MAIUSCOLO (titolo) o con le iniziali come nel glossario
    return norm(it.upper(), True) in cased or norm(it, True) in cased

# Equipaggiamento iniziale (Schede aggiuntive, tabelle "armi ... iniziali" e "armature iniziali")
EQUIP_INIZIALE = {
    'Battleaxe', 'Quarterstaff', 'Warhammer', 'Mace', 'Dagger', 'Cutlass', 'Broadsword', 'Longsword', 'Greatsword',
    'Rapier', 'Halberd', 'Spear', 'Shortbow', 'Crossbow', 'Longbow',
    'Hallowed Axe', 'Arcane Gauntlets', 'Glowing Rings', 'Hand Runes', 'Returning Blade', 'Shortstaff', 'Wand',
    'Dualstaff', 'Scepter', 'Greatstaff',
    'Round Shield', 'Tower Shield', 'Shortsword', 'Small Dagger', 'Whip', 'Grappler', 'Hand Crossbow',
    'Gambeson Armor', 'Leather Armor', 'Chainmail Armor', 'Full Plate Armor',
    # caratteristiche
    'Heavy', 'Reliable', 'Massive', 'Quick', 'Cumbersome', 'Returning', 'Versatile', 'Powerful', 'Protective',
    'Barrier', 'Paired', 'Startling', 'Hooked', 'Flexible', 'Very Heavy',
    # scorte delle guide dei PG
    'Minor Health Potion', 'Minor Stamina Potion',
}
# Nomi trovati solo come parole comuni, o di Hope & Fear: sempre in inglese
FORZA_INGLESE = {'Brawler', 'Warborne', 'Dread', 'Ghost'}
# Origini del set base che nel PDF compaiono al singolare
FORZA_ACHERON = {'Elf', 'Giant', 'Human', 'Katari', 'Weapon Specialist'}   # + privilegio trovato solo in minuscolo
# Termini di regola: nomi propri del manuale o di Hope & Fear, coniati, condizioni nuove → inglese
REGOLA_INGLESE = {
    'Witherwild', 'Withered', 'Wither token', 'Corruption from the Witherwild', 'Fanewick', 'Haven', 'Wicklings',
    'Faint Divinities', 'Gods of Fanewick', 'Shepherd of Seasons, Nikta', 'Reaping Eye', 'Sowing Eye',
    'Fulg, Stacker of Stones', 'Hyacynis, They Who Spread Small Blossoms', 'Ikla, the Sky Painter',
    'Oove, the Watcher of the Night Bloom', "Qui'Gar, Whispered Sweetness for a Thorny End", 'Rohkin, the Wandering Horn',
    'Fanewraith', 'Archmage Phylax',
    'Shadow', 'Sacred Bonfire', 'Sacred Torch',
    'Iconic Weapon', 'Iconic Weapon Sheet / Motherboard Module', 'Tech Link', 'Credits',
    'Power Die', 'Siphoning Die / Siphon Die', 'Liminal Clue',
    'Combo Die', "Brawler's Strike", 'Martial Stances', 'Marked for Death', 'Patron Die', 'Glamour', 'Commune',
    'Mortal Realm', 'Hallows Above', 'Forgotten Gods', 'New Gods',
    'Risk It All', 'Avoid Death', 'Blaze of Glory',
    'Frostbitten', 'Nauseated', 'Drained', 'Hexed', 'On Fire', 'Chained', 'Horrified', 'Ignited', 'Ablaze',   # Stunned no: è nelle carte gratuite
    'Cursed',
}
# Termini generici delle schede di avversari e ambienti: restano in italiano
AVV_GENERICI = {'Adversary', 'Environment', 'Attack Modifier', 'Standard Attack', 'Motives & Tactics',
                'Action / Reaction / Passive', 'Fear Feature', 'Battle Points'}

PERSONAGGIO = {'classe', 'sottoclasse', 'origine', 'comunita', 'dominio', 'carta dominio', 'privilegio di classe',
               'privilegio di sottoclasse', 'privilegio di origine', 'privilegio di comunità', 'incantesimo di grimorio',
               'forma bestiale', 'caratteristica di forma bestiale', 'compagno del ranger'}
EQUIP = {'arma primaria', 'arma secondaria', 'armatura', 'caratteristica equip', 'sedia a rotelle', 'scorta', 'oggetto'}

def fonte(cat, en, it, note):
    hf = 'Hope & Fear' in note
    if 'termine di regola' in note or en == 'Mixed Ancestry':   # concetto generico, non nome
        return 'acheron' if trovato(it) else 'nostro'
    if cat in PERSONAGGIO:
        if en in FORZA_INGLESE or hf:
            return 'inglese'
        if en in FORZA_ACHERON:
            return 'acheron'
        if cat == 'carta dominio' and note.startswith('Terrore'):
            return 'inglese'
        return 'acheron' if (trovato_nome(it) or (cat == 'carta dominio' and trovato(it))) else 'inglese'
    if cat == 'oggetto di classe':
        return 'acheron' if trovato(it) else 'nostro'
    if cat in EQUIP:
        return 'acheron' if en in EQUIP_INIZIALE else 'inglese'
    if cat in ('avversario', 'ambiente'):
        return 'nostro' if en in AVV_GENERICI else 'inglese'
    if cat in ('caratteristica avversario', 'trasformazione', 'caratteristica di trasformazione'):
        return 'nostro' if en == 'Transformation' else 'inglese'
    if cat == 'regola':
        if en in REGOLA_INGLESE:
            return 'inglese'
        return 'acheron' if trovato(it) else 'nostro'
    return 'nostro'

rows = [l.rstrip("\n").split("\t") for l in open(GLOS, encoding="utf-8") if l.strip()]
head = rows[0][:4] + ['fonte']
out, conta = [head], {}
for r in rows[1:]:
    r = (r + ['', '', '', ''])[:4]
    f = fonte(r[0], r[1].strip(), r[2].strip(), r[3])
    conta[(r[0], f)] = conta.get((r[0], f), 0) + 1
    out.append(r + [f])
uso = set(REGOLA_INGLESE | EQUIP_INIZIALE | FORZA_INGLESE | FORZA_ACHERON | AVV_GENERICI)
mai = uso - {r[1].strip() for r in rows[1:]}
if mai:
    print('ATTENZIONE, eccezioni che non corrispondono a nessuna voce:', sorted(mai))
with open(GLOS, 'w', encoding='utf-8', newline='') as fh:
    fh.writelines("\t".join(r) + "\n" for r in out)
for (c, f), n in sorted(conta.items()):
    print(f'{c:34} {f:8} {n}')
