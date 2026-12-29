"""Build inventory.tsv: every candidate entry, with its SUMO match, a draft
action, a target file and a frequency rank.

Inputs (all TSV, produced by the other tools):
  matched   rows from match_entries.py (Wikipedia list entries)
  revs      link target -> canonical title, revision id
  freq      phrase -> corpus count, WordNet tag count (phrase_freq.py)
  gaps      'GAP lemma count' lines from uniclass_gaps.py (lemmas only)

Usage: python3 -I build_inventory.py MATCHED REVS FREQ GAPS CURATION WORDNET_NOUN INDEX_SENSE KIF_DIR... > inventory.tsv

CURATION is the hand-review file (curation.tsv): its action, term, parent,
file and note override the draft for that phrase, and its rows that match no
list entry are added with source 'curation'.  Problems found while merging
(a reused term or parent SUMO lacks, a new name SUMO already defines) are
printed to stderr.

Tiers: 1 the materials and roofing lists (and curation-only rows), 2 the tools
list, 3 coverage-check lemmas only.

The WordNet sense used for a phrase is its first physical sense (one mapped to
a SUMO substance or object); the phrase is ranked by that sense's tag count,
then by its corpus count.

The draft action is a heuristic and every row is reviewed by hand before a
term is written:
  reuse          SUMO already has the term in this sense
  check-sense    SUMO has the name, but WordNet's first sense maps elsewhere
  new            physical thing with no SUMO term
  skip-process   names a process or activity, not a thing
  skip-abstract  names an abstract entity
  skip-noise     a place, person, organization or other off-topic link
  skip-generic   a generic head noun (unit, equipment, section, ...)
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sumo_index import build, kind_of, physical_senses  # noqa: E402

EXCLUDED_SECTIONS = ('Automotive',)
GENERIC = {'unit', 'equipment', 'section', 'support', 'accessory', 'structure', 'control',
           'supply', 'treatment', 'point', 'system', 'product', 'component', 'assembly',
           'kit', 'mechanism', 'material', 'item', 'set', 'device', 'part', 'element',
           'type', 'work', 'purpose', 'feature', 'management', 'production', 'environment',
           'generation', 'distribution', 'protection', 'indication', 'monitoring', 'safety',
           'way', 'run', 'standard', 'size', 'separate', 'hold', 'pass', 'drop', 'push',
           'pull', 'walk', 'wash', 'twin', 'centre', 'con', 'nod'}


def camel(s):
    s = re.sub(r'\(.*?\)', '', s)
    return ''.join(w[:1].upper() + w[1:] for w in re.split(r'[^A-Za-z0-9]+', s) if w)


def singular(w, known):
    for a, b in (('ies', 'y'), ('s', ''), ('es', '')):
        if w.endswith(a) and w[:-len(a)] + b in known:
            return w[:-len(a)] + b
    return w


def main():
    matched, revs, freq, gaps, curation, wn, index_sense = sys.argv[1:8]
    idx = build(sys.argv[8:], wn, index_sense)
    rev = {}
    for line in open(revs):
        p = line.rstrip('\n').split('\t')
        rev[p[0]] = (p[1], p[2])
    fq = {}
    for line in open(freq):
        p, c, t = line.rstrip('\n').split('\t')
        fq[p] = (int(c), int(t))

    rows = collections.OrderedDict()

    def add(phrase, source, wiki=('', '')):
        key = singular(phrase.lower(), idx.lemmas)
        r = rows.setdefault(key, {'phrase': key, 'sources': [], 'wiki': wiki})
        if source not in r['sources']:
            r['sources'].append(source)
        if wiki[0] and not r['wiki'][0]:
            r['wiki'] = wiki

    for line in open(matched):
        p = line.rstrip('\n').split('\t')
        lst, sec, target, disp = p[0], p[1], p[3], p[4]
        if sec.startswith(EXCLUDED_SECTIONS) or target.startswith(':') or not disp or len(disp) > 40:
            continue
        phrase = re.sub(r'\s*\(.*?\)', '', disp).strip()
        short = {'List of building materials': 'wp-materials',
                 'List of tools and equipment': 'wp-tools',
                 'List of commercially available roofing materials': 'wp-roofing'}[lst]
        add(phrase, f'{short}:{sec}', rev.get(target, ('', '')))

    for line in open(gaps):
        if line.startswith('GAP '):
            parts = line.split()
            add(' '.join(parts[1:-1]), f'coverage-check:{parts[-1]}')

    cur = {}
    with open(curation) as f:
        next(f)
        for line in f:
            p = (line.rstrip('\n').split('\t') + [''] * 6)[:6]
            cur[singular(p[0].lower(), idx.lemmas)] = p
    for key in cur:
        if key not in rows:
            add(key, 'curation')
    new_terms = {p[2] for p in cur.values() if p[1] == 'new'}
    for key, (_, action, term, parent, _, _) in cur.items():
        if action == 'new' and idx.defined(term):
            print(f'warning: {key}: new term {term} is already defined', file=sys.stderr)
        if action in ('reuse', 'check-sense') and not idx.defined(term):
            print(f'warning: {key}: reused term {term} is not defined', file=sys.stderr)
        if action in ('alias', 'compositional') and term not in new_terms and not idx.defined(term):
            print(f'warning: {key}: {action} target {term} is neither new nor defined', file=sys.stderr)
        if parent and parent not in new_terms and not idx.defined(parent):
            print(f'warning: {key}: parent {parent} is neither new nor defined', file=sys.stderr)

    print('\t'.join(['rank', 'tier', 'phrase', 'action', 'term', 'parent', 'target_file',
                     'reviewed', 'note', 'wordnet_sense', 'kind', 'corpus_freq', 'sense_tags',
                     'sources', 'wiki_title', 'wiki_revid']))
    out = []
    for key, r in rows.items():
        name = camel(key)
        exact = name if idx.defined(name) else ''
        if not exact:
            tf = sorted(idx.formats.get(key, ()))
            exact = tf[0] if tf else ''
        senses = [s for s in idx.lemmas.get(key, []) if s]
        phys = physical_senses(idx, key)
        first = phys[0] if phys else (senses[0] if senses else None)
        wn_s = f'{first[0]}{first[1]}' if first else ''
        sense_tags = idx.tags[key, first[2]] if first else 0
        if key in GENERIC:
            kind, action = 'generic', 'skip-generic'
        else:
            kind = kind_of(idx, exact) if exact else kind_of(idx, first[0] if first else '')
            if exact and first and first[0] != exact and first[1] == '=':
                action = 'check-sense'
            elif exact and kind not in ('process', 'noise', 'abstract'):
                action = 'reuse'
            elif first and first[1] == '=' and idx.defined(first[0]) and kind in ('object', 'substance'):
                exact, action = first[0], 'reuse'
            elif kind == 'process':
                action = 'skip-process'
            elif kind == 'noise':
                action = 'skip-noise'
            elif kind == 'abstract':
                action = 'skip-abstract'
            else:
                action = 'new'
        srcs = ';'.join(r['sources'])
        if action in ('reuse', 'check-sense', 'skip-noise', 'skip-generic', 'skip-process', 'skip-abstract'):
            target = ''
        elif any(s.startswith('wp-tools') for s in r['sources']):
            target = 'ConstructionTools.kif'
        elif kind == 'substance' or any(s.startswith('wp-roofing') for s in r['sources']):
            target = 'BuildingMaterials.kif'
        else:
            target = 'BuildingComponents.kif'
        c, _ = fq.get(key, (0, 0))
        parent, reviewed, note = '', 'no', ''
        if key in cur:
            _, action, exact, parent, target, note = cur[key]
            reviewed = 'yes'
        if any(s.startswith(('wp-materials', 'wp-roofing', 'curation')) for s in r['sources']):
            tier = 1
        elif any(s.startswith('wp-tools') for s in r['sources']):
            tier = 2
        else:
            tier = 3
        out.append([tier, key, action, exact, parent, target, reviewed, note, wn_s, kind, c,
                    sense_tags, srcs, r['wiki'][0], r['wiki'][1]])
    out.sort(key=lambda x: (x[0], -x[11], -x[10], x[1]))
    for i, row in enumerate(out, 1):
        print('\t'.join(str(v) for v in [i] + row))


main()
