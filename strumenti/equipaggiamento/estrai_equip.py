import re, sys, json
L = open('/home/furegone/tmp/antro/srd2-layout.txt', encoding='utf-8').read().split('\n')
TRAITS = 'Agility|Strength|Finesse|Instinct|Presence|Knowledge|Spellcast'
ROW = re.compile(r'^(?P<name>\s*\S.*?)\s+(?:(?P<tier>[1-4])\s+)?(?P<trait>' + TRAITS + r')\s+(?P<range>Very Close|Very Far|Melee|Close|Far)\s+(?P<dmg>d\d+(?:\s*\+\s*\d+)?)\s+(?:(?P<type>phy/mag|phy|mag)\s+)?(?P<burden>One-Handed|Two-Handed)\s*(?P<feat>.*)$')
AROW = re.compile(r'^(?P<name>\s*\S.*?)\s{2,}(?P<t1>\d+)\s*/\s*(?P<t2>\d+)\s+(?P<score>\d+)\s+(?P<feat>.*)$')
start = next(i for i,l in enumerate(L) if l.strip()=='PRIMARY WEAPON TABLES')
end = next(i for i,l in enumerate(L) if i>start and l.strip()=='LOOT')
sec='primaria'; tier=None; kind=None; out=[]; cur=None; featcol=None; mode='w'
def flush():
    global cur
    if cur: out.append(cur); cur=None
for i in range(start, end):
    l = L[i]; s = l.strip()
    if s == 'SECONDARY WEAPON TABLES': flush(); sec='secondaria'; continue
    if s == 'Combat Wheelchair': flush(); sec='sedia'; continue
    if s == 'ARMOR TABLES': flush(); sec='armatura'; mode='a'; continue
    m = re.match(r'TIER (\d)', s)
    if m: flush(); tier=int(m.group(1)); continue
    if s in ('Physical Weapons','Magic Weapons'): flush(); kind = 'fisica' if s.startswith('Phys') else 'magica'; continue
    if re.match(r'(Light|Heavy|Arcane) Frame Models', s): flush(); kind=s.split()[0]; continue
    if 'Daggerheart SRD' in l or not s: flush(); continue
    if re.match(r'^Name\s+(Trait|Thresholds)|^Name\s+Tier|^Base\s+Base', s):
        flush(); featcol = l.index('Feature') if 'Feature' in l else None; continue
    if sec=='sedia' and featcol is None: continue
    m = (ROW if mode=='w' else AROW).match(l)
    if m and (mode=='w' or sec=='armatura'):
        flush(); d = m.groupdict(); d['name']=d['name'].strip(); d.update(sec=sec, tier=int(d.get('tier') or tier) if mode=='w' else tier, kind=kind)
        d['featstart'] = l.index(d['feat']) if d['feat'] else None
        cur = d; continue
    if cur:
        # continuazione: parte nome (colonna iniziale) e/o parte privilegio
        fs = cur['featstart'] or 40
        left = l[:fs-2].strip(); right = l[fs-2:].strip()
        if left and len(l) - len(l.lstrip()) < 12: cur['name'] += ' ' + left
        elif left: right = (left + ' ' + right).strip()
        if right: cur['feat'] += ' ' + right
for d in out:
    if d["sec"] in ("primaria","secondaria"):
        if not d.get("type"):
            m2 = re.search(r"\b(phy/mag|phy|mag)\b", d["name"] + " " + d["feat"]); d["type"] = m2.group(1) if m2 else "?"
            d["feat"] = re.sub(r"\s*\bphy/mag\b\s*", " ", d["feat"]); d["name"] = re.sub(r"\s*\bphy/mag\b", "", d["name"])
        d["kind"] = "fisica" if d["type"]=="phy" else "magica"
    d.pop('featstart', None)
    d['feat'] = re.sub(r'\s+', ' ', d['feat']).replace('‑','-').strip()
    d['name'] = d['name'].replace('’',"'")
json.dump(out, open('/home/furegone/tmp/antro/equip2.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
from collections import Counter
print(len(out), Counter((d['sec'],d['tier'],d['kind']) for d in out))
