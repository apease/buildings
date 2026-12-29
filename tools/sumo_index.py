"""Index SUMO terms for matching: term -> defining files and parents,
English termFormat string -> terms, WordNet noun lemma -> (term, flag, offset)
per sense in WordNet order, and (lemma, offset) -> sense tag count.

Usage as a module: idx = build(kif_dirs, wordnet_noun_file[, index_sense_file]).
"""
import collections
import glob
import os
import re

DEF_RE = re.compile(r'^\s*\((subclass|instance|subAttribute|subrelation) (\S+) (\S+?)\)')
TF_RE = re.compile(r'\(termFormat EnglishLanguage (\S+) "([^"]*)"\)')
WN_RE = re.compile(r'&%(\S+?)([=+@])\s*$')


class Index:
    def __init__(self):
        self.files = collections.defaultdict(set)
        self.parents = collections.defaultdict(set)
        self.formats = collections.defaultdict(set)
        self.lemmas = collections.defaultdict(list)
        self.tags = collections.Counter()

    def defined(self, term):
        return term in self.files


NOISE_ROOTS = {'Agent', 'Region', 'GeographicArea', 'Organization', 'Human', 'GroupOfPeople',
               'Proposition', 'ContentBearingObject', 'Plan'}


def ancestors(idx, term):
    """All classes reachable from term by subclass / instance / subAttribute edges."""
    seen, todo = set(), [term]
    while todo:
        for p in idx.parents.get(todo.pop(), ()):
            if p not in seen:
                seen.add(p)
                todo.append(p)
    return seen


def kind_of(idx, term):
    """Coarse kind of a SUMO term: substance, object, process, noise, abstract or unknown."""
    if not term or not idx.defined(term):
        return 'unknown'
    anc = ancestors(idx, term) | {term}
    if anc & NOISE_ROOTS:
        return 'noise'
    if 'Process' in anc:
        return 'process'
    if anc & {'Substance', 'Mixture'}:
        return 'substance'
    if anc & {'Object', 'Artifact', 'Physical'}:
        return 'object'
    return 'abstract'


def physical_senses(idx, lemma):
    """Senses of lemma whose SUMO mapping is a substance or object, in WordNet order."""
    return [s for s in idx.lemmas.get(lemma, []) if s and kind_of(idx, s[0]) in ('substance', 'object')]


def build(kif_dirs, wordnet_noun, index_sense=None):
    idx = Index()
    for d in kif_dirs:
        for path in glob.glob(os.path.join(os.path.expanduser(d), '**', '*.kif'), recursive=True):
            name = os.path.relpath(path, os.path.expanduser(d))
            with open(path, encoding='utf-8', errors='replace') as f:
                for line in f:
                    m = DEF_RE.match(line)
                    if m:
                        idx.files[m.group(2)].add(name)
                        idx.parents[m.group(2)].add(m.group(3))
                    for t, s in TF_RE.findall(line):
                        idx.formats[s.lower()].add(t)
    with open(wordnet_noun, encoding='latin-1') as f:
        for line in f:
            p = line.split()
            if not line[:1].isdigit() or len(p) < 5:
                continue
            m = WN_RE.search(line)
            for i in range(int(p[3], 16)):
                idx.lemmas[p[4 + 2 * i].lower().replace('_', ' ')].append(
                    m.groups() + (p[0],) if m else None)
    if index_sense:
        with open(index_sense, encoding='latin-1') as f:
            for line in f:
                key, offset, _, tag = line.split()[:4]
                if '%1:' in key:
                    idx.tags[key.split('%')[0].replace('_', ' '), offset] += int(tag)
    return idx
