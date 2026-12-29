"""Match source-list entries against SUMO.

Input: TSV rows (list, section, depth, link target, display text) on stdin.
Output: TSV with added columns: name match, termFormat match, WordNet match.

Usage: python3 -I match_entries.py WORDNET_NOUN_FILE KIF_DIR... < entries.tsv
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sumo_index import build  # noqa: E402


def camel(s):
    s = re.sub(r'\(.*?\)', '', s)
    return ''.join(w[:1].upper() + w[1:] for w in re.split(r'[^A-Za-z0-9]+', s) if w)


def singular(w, known):
    for a, b in (('ies', 'y'), ('s', ''), ('es', '')):
        if w.endswith(a) and w[:-len(a)] + b in known:
            return w[:-len(a)] + b
    return w


def main():
    idx = build(sys.argv[2:], sys.argv[1])
    for line in sys.stdin:
        row = line.rstrip('\n').split('\t')
        text = row[4] if row[4] and len(row[4]) < 40 else row[3]
        names = []
        for cand in {row[3], row[4]}:
            c = camel(cand)
            for v in (c, c[:-1] if c.endswith('s') else c):
                if v and idx.defined(v):
                    names.append(v + '[' + ','.join(sorted(idx.files[v]))[:40] + ']')
        low = re.sub(r'\s*\(.*?\)', '', text).strip().lower()
        low = singular(low, idx.lemmas)
        tf = sorted(idx.formats.get(low, []))
        wn = idx.lemmas.get(low, [])
        wn_s = ','.join(x[0] + x[1] for x in wn[:3] if x) if wn else ''
        print('\t'.join(row + [';'.join(sorted(set(names))), ','.join(tf), wn_s]))


main()
