"""Resolve the link targets in an entries TSV to canonical titles and current
revision ids, 50 titles per API call.  Prints target, title, revid, timestamp,
and 'missing' for pages that do not exist."""
import json, sys, time, urllib.parse, urllib.request
titles = sorted({l.split('\t')[3] for l in open(sys.argv[1]) if l.split('\t')[3] and not l.split('\t')[1].startswith('Automotive')})
UA = {'User-Agent': 'sumo-ontology-research/0.1'}
out = {}
for i in range(0, len(titles), 50):
    q = urllib.parse.urlencode({'action': 'query', 'prop': 'revisions', 'rvprop': 'ids|timestamp', 'redirects': 1,
                                'format': 'json', 'formatversion': 2, 'titles': '|'.join(titles[i:i+50])})
    d = json.load(urllib.request.urlopen(urllib.request.Request('https://en.wikipedia.org/w/api.php?' + q, headers=UA)))
    norm = {n['from']: n['to'] for n in d['query'].get('normalized', [])}
    red = {r['from']: r['to'] for r in d['query'].get('redirects', [])}
    pages = {p['title']: p for p in d['query']['pages']}
    for t in titles[i:i+50]:
        c = red.get(norm.get(t, t), norm.get(t, t))
        p = pages.get(c, {})
        r = (p.get('revisions') or [{}])[0]
        out[t] = (c, r.get('revid', ''), r.get('timestamp', ''), 'missing' if p.get('missing') else '')
    time.sleep(0.5)
DASHES = {0x2013: '-', 0x2014: '-'}
for t, v in out.items():
    print('\t'.join([t] + [str(x) for x in v]).translate(DASHES))
