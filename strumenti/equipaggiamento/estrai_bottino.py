import re, json
L = open('/home/furegone/tmp/antro/srd2-layout.txt', encoding='utf-8').read().split('\n')
a = next(i for i,l in enumerate(L) if l.strip()=='Core Set Items')
c = next(i for i,l in enumerate(L) if l.strip()=='Core Set Consumables')
z = next(i for i,l in enumerate(L) if i>c and l.strip()=='RUNNING AN ADVENTURE')
def parse(lines, cat):
    out=[]; cur=None; dcol=None; src='core'
    for l in lines:
        s=l.strip()
        if s in ('Additional Items', 'Additional Consumables'): continue
        if not s or 'Daggerheart SRD' in s or re.match(r'(ROLL|Roll)\s', s) or s.startswith('The following') or s.endswith('Set Items') or s.endswith('Consumables'):
            continue
        m = re.match(r'^(\s*)(\d{1,2})\s+(\S.*?)\s{2,}(\S.*)$', l)
        if m:
            src = 'hf' if (out and int(m[2]) <= out[-1]['roll']) or src=='hf' else 'core'; cur={'cat':cat,'src':src,'roll':int(m[2]),'name':m[3],'desc':m[4]}; out.append(cur); dcol=l.index(m[4], m.end(3)); continue
        if cur is None: continue
        left=l[:dcol-1].strip(); right=l[dcol-1:].strip()
        if left: cur['name']+=' '+left
        if right: cur['desc']+=' '+right
    for o in out:
        o['name']=re.sub(r'\s*\w*\s*Expansion Set\.?$','',re.sub(r'\s+',' ',o['name'])).replace('’',"'"); o['desc']=re.sub(r'\s+',' ',o['desc']).replace('‑','-')
    return out
c0 = next(i for i,l in enumerate(L) if i>a and l.strip()=='CONSUMABLES'); items = parse(L[a:c0], 'oggetto')
# consumabili: due colonne; il confine è la posizione del secondo ROLL nell'intestazione
left=[]; right=[]; cut=None
for l in L[c:z]:
    if re.search(r'ROLL.*ROLL', l): cut=l.index('ROLL', l.index('ROLL')+4)
    if 'GOLD' in l[ (cut or 999): ]: cut_gold=True
    if cut is None: left.append(l); continue
    left.append(l[:cut]); right.append(l[cut:])
# unisco per pagina: ogni pagina ha colonna sinistra poi destra; separo con i piè di pagina
def pages(ls):
    pg=[[]]
    for l in ls:
        pg[-1].append(l)
        if 'Daggerheart SRD' in l: pg.append([])
    return pg
lp=pages([l for l in L[c:z]])
seq=[]; cut=None
for p in lp:
    lcol=[];rcol=[]
    for l in p:
        if re.search(r'ROLL.*ROLL', l): cut=l.index('ROLL', l.index('ROLL')+4)
        if cut is None or 'Daggerheart SRD' in l: lcol.append(l); continue
        lcol.append(l[:cut]); rcol.append(l[cut:])
    seq += lcol + rcol
# taglio il riquadro GOLD nella colonna destra dell'ultima pagina
k = next((i for i,l in enumerate(seq) if l.strip().startswith('GOLD')), len(seq))
cons = parse(seq[:k], 'scorta')
json.dump(items+cons, open('/home/furegone/tmp/antro/bottino2.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
import csv
g={r[1].replace('’',"'"):r[2] for r in csv.reader(open('/home/furegone/tmp/antro-testi/glossario/glossario.tsv',encoding='utf-8'),delimiter='\t') if len(r)>2 and r[0] in ('oggetto','scorta')}
for lst,nm in ((items,'oggetti'),(cons,'consumabili')):
    print(nm, len(lst), [ (o['src'],o['roll']) for o in lst if False])
    print(' rolls', [o['roll'] for o in lst])
    print(' senza nome ITA', [o['name'] for o in lst if o['name'] not in g])
