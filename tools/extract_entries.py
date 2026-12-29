"""Extract bullet and table entries (list, section, depth, link target, display
text) from Wikipedia API JSON files given on the command line.  Sections that
are off-topic for construction are skipped."""
import json, re, sys
SKIP = {'Automotive', 'Farming tools and equipment', 'Garden tools and equipment', 'Sewing tools and equipment', 'See also', 'References', 'External links', 'Sources', 'Further reading', 'Notes'}
def ascii_fold(s):
    """Replace typographic dashes and quotes with ASCII ones."""
    for a, b in (('\u2013', '-'), ('\u2014', '-'), ('\u2018', "'"), ('\u2019', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return s


def clean(s):
    return re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
for f in sys.argv[1:]:
    p = json.load(open(f))['query']['pages'][0]
    c = p['revisions'][0]['slots']['main']['content']
    sec = ''
    for line in c.splitlines():
        m = re.match(r'^(=+)\s*(.*?)\s*=+\s*$', line)
        if m: sec = clean(m.group(2)).replace("'", ''); continue
        if sec in SKIP: continue
        m = re.match(r'^([*#]+)\s*(.*)', line)
        if not m: continue
        depth = len(m.group(1)); body = m.group(2)
        links = re.findall(r'\[\[([^|\]#]+)(?:#[^|\]]*)?(?:\|([^\]]*))?\]\]', body)
        if not links:
            txt = re.sub(r'<[^>]+>|\{\{[^}]*\}\}', '', body).strip()
            if txt: print(ascii_fold('\t'.join([p['title'], sec, str(depth), '', txt[:80]])))
        for tgt, disp in links:
            if tgt.lower().startswith(('category:', 'file:', 'image:')): continue
            print(ascii_fold('\t'.join([p['title'], sec, str(depth), tgt.strip(), (disp or tgt).strip()])))
    for line in c.splitlines():
        if line.startswith('|') and not line.startswith(('|-', '|}')) and '[[' in line \
                and not line.lstrip('|').lstrip().startswith('*'):
            for tgt, disp in re.findall(r'\[\[([^|\]#]+)(?:#[^|\]]*)?(?:\|([^\]]*))?\]\]', line):
                if not tgt.lower().startswith((':category', 'category', 'file')):
                    print(ascii_fold('\t'.join([p['title'], 'Catalog groups', '0', tgt.strip(), (disp or tgt).strip()])))
