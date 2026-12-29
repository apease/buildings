"""First-pass Uniclass coverage check.

A table title is common-sense when it, or (for a compound) its head noun, is a
WordNet 3.0 noun lemma.  A lemma is covered when SUMO defines a term of that
name, has that termFormat string, maps one of its physical WordNet senses
with '=', or the lemma is already planned from the Wikipedia lists
(PLANNED_FILE, one per line).

Writes the uncovered titles, with their table and code, to OUT_DIR/gaps.tsv
(OUT_DIR must be the gitignored local/ directory: Uniclass content must not be
committed).  Prints only counts and the uncovered WordNet lemmas.

Usage: python3 -I uniclass_gaps.py UNICLASS_DIR WORDNET_NOUN PLANNED_FILE OUT_DIR KIF_DIR...
"""
import collections
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sumo_index import build, physical_senses  # noqa: E402
from xlsx_rows import rows  # noqa: E402

TABLES = ('Ma', 'TE', 'Pr', 'EF')


def camel(s):
    return ''.join(w[:1].upper() + w[1:] for w in re.split(r'[^A-Za-z0-9]+', s) if w)


def singular(w, known):
    for a, b in (('ies', 'y'), ('s', ''), ('es', '')):
        if w.endswith(a) and w[:-len(a)] + b in known:
            return w[:-len(a)] + b
    return w


def main():
    uni, wn, planned_file, out_dir = sys.argv[1:5]
    idx = build(sys.argv[5:], wn)
    planned = {l.strip().lower() for l in open(planned_file) if l.strip()}

    def covered(lemma):
        return (idx.defined(camel(lemma)) or lemma in idx.formats or lemma in planned
                or any(s[1] == '=' for s in physical_senses(idx, lemma)))

    gaps = collections.defaultdict(list)
    stats = collections.Counter()
    for t in TABLES:
        path = glob.glob(os.path.join(uni, f'Uniclass2015_{t}_v*.xlsx'))[0]
        for r in list(rows(path))[3:]:
            if len(r) < 7 or not r[6].strip():
                continue
            title = r[6].strip().lower()
            lemma = singular(title, idx.lemmas)
            kind = 'exact'
            if lemma not in idx.lemmas:
                words = title.split()
                lemma = singular(words[-1], idx.lemmas) if words else ''
                kind = 'head'
                if lemma not in idx.lemmas:
                    stats[t, 'no-wordnet'] += 1
                    gaps['?'].append((t, r[0], r[6], 'no-wordnet'))
                    continue
            if covered(lemma):
                stats[t, kind + '-covered'] += 1
            else:
                stats[t, kind + '-gap'] += 1
                gaps[lemma].append((t, r[0], r[6], kind))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'gaps.tsv'), 'w') as f:
        for lemma, items in sorted(gaps.items()):
            for t, code, title, kind in items:
                f.write(f'{lemma}\t{kind}\t{t}\t{code}\t{title}\n')
    for t in TABLES:
        print(t, {k[1]: v for k, v in sorted(stats.items()) if k[0] == t})
    lemmas = sorted(l for l in gaps if l != '?')
    print('uncovered lemmas', len(lemmas))
    for l in lemmas:
        print('GAP', l, len(gaps[l]))


main()
