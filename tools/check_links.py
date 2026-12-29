"""Report &% links in documentation strings that do not resolve to a term
defined in SUMO or in the given files (a trailing 's' is allowed).

Usage: python3 -I check_links.py KIF_FILE... -- KIF_DIR...
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sumo_index import DEF_RE, build  # noqa: E402

DOC_RE = re.compile(r'\(documentation (\S+) \S+ "([^"]*)"\)', re.S)
REL_RE = re.compile(r'^\s*\((?:domain|domainSubclass|range|rangeSubclass) (\S+) ', re.M)


def main():
    split = sys.argv.index('--')
    files, dirs = sys.argv[1:split], sys.argv[split + 1:]
    idx = build(dirs, os.devnull)
    defined = set(idx.files)
    for f in files:
        text = open(f).read()
        defined |= {m.group(2) for m in map(DEF_RE.match, text.splitlines()) if m}
        defined |= set(REL_RE.findall(text))
    for d in dirs:
        for path in __import__('glob').glob(os.path.join(os.path.expanduser(d), '**', '*.kif'), recursive=True):
            defined |= set(REL_RE.findall(open(path, encoding='utf-8', errors='replace').read()))
    bad = 0
    for f in files:
        for term, doc in DOC_RE.findall(open(f).read()):
            for link in re.findall(r'&%([A-Za-z0-9_-]+)', doc):
                if link not in defined and not (link.endswith('s') and link[:-1] in defined):
                    print(f'{f}: {term}: unresolved link &%{link}')
                    bad += 1
    sys.exit(1 if bad else 0)


main()
