"""Count Uniclass 2015 titles by WordNet / SUMO coverage.

Usage: python3 -I uniclass_coverage.py UNICLASS_DIR WordNetMappings30-noun.txt

Prints counts only; it never writes Uniclass content anywhere.
"""
import os, sys, glob, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xlsx_rows import rows
lem = collections.defaultdict(list)
for line in open(sys.argv[2], encoding='latin-1'):
    p = line.split()
    if line[:1].isdigit() and len(p) > 4:
        m = re.search(r'&%(\S+?)([=+@])\s*$', line)
        n = int(p[3], 16)
        for i in range(n):
            lem[p[4+2*i].lower().replace('_',' ')].append(m.groups() if m else None)
def sing(w):
    for a, b in (('ies','y'),('s',''),('es','')):
        if w.endswith(a) and w[:-len(a)]+b in lem: return w[:-len(a)]+b
    return w
tot = collections.Counter()
for t in ['Ma','TE','Pr','EF','SL','En','Co','Ss']:
    f = glob.glob(f"{sys.argv[1]}/Uniclass2015_{t}_v*.xlsx")[0]
    titles = {r[6].strip().lower() for r in list(rows(f))[3:] if len(r) > 6 and r[6].strip()}
    c = collections.Counter()
    for x in titles:
        s = sing(x)
        if s in lem and lem[s][0]:
            c['exact=' if lem[s][0][1] == '=' else 'subsumed+'] += 1
        elif s in lem: c['lemma-nomap'] += 1
        else:
            head = sing(x.split()[-1])
            c['headnoun-only' if head in lem else 'no-wordnet'] += 1
    print(t, len(titles), dict(c)); tot.update(c)
print('total', dict(tot))
