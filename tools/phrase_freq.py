"""Offline frequency of English phrases: counts in the NLTK-data Brown,
Gutenberg and Reuters corpora (read from ~/nltk_data/corpora/*.zip) (lowercased n-grams, n <= 4), plus WordNet 3.0 sense-tag
counts of the phrase as a lemma.

Usage: python3 -I phrase_freq.py WORDNET_INDEX_SENSE < phrases.txt
Prints: phrase TAB corpus_count TAB wordnet_tag_count
"""
import collections
import os
import re
import sys
import zipfile

CORPORA = os.path.expanduser('~/nltk_data/corpora')
TOKEN = re.compile(r"[a-z0-9']+")


def texts():
    for name in ('brown', 'gutenberg', 'reuters'):
        path = os.path.join(CORPORA, name + '.zip')
        if not os.path.exists(path):
            continue
        with zipfile.ZipFile(path) as z:
            for member in z.namelist():
                if member.endswith('/') or 'README' in member or member.endswith(('cats.txt', 'stopwords')):
                    continue
                text = z.read(member).decode('latin-1').lower()
                if name == 'brown':
                    text = re.sub(r'/[^\s]+', '', text)
                yield text


def words():
    for text in texts():
        yield from TOKEN.findall(text)


def main():
    phrases = [p.strip().lower() for p in sys.stdin if p.strip()]
    wanted = {tuple(re.findall(r"[a-z0-9']+", p)) for p in phrases}
    sizes = {len(w) for w in wanted if w}
    counts = collections.Counter()
    window = collections.deque(maxlen=max(sizes or {1}))
    for w in words():
        window.append(w)
        for n in sizes:
            if len(window) >= n:
                g = tuple(list(window)[-n:])
                if g in wanted:
                    counts[g] += 1
    tags = collections.Counter()
    with open(sys.argv[1], encoding='latin-1') as f:
        for line in f:
            key, _, _, tag = line.split()[:4]
            if '%1:' in key:
                tags[key.split('%')[0].replace('_', ' ')] += int(tag)
    for p in phrases:
        g = tuple(re.findall(r"[a-z0-9']+", p))
        sing = tuple(list(g[:-1]) + [g[-1][:-1]]) if g and g[-1].endswith('s') else g
        c = counts[g] + (counts[sing] if sing != g else 0)
        print(f"{p}\t{c}\t{tags[p]}")


main()
