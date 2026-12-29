"""Minimal stdlib xlsx reader: yields rows of the first sheet as lists of strings."""
import zipfile, re, sys, glob
import xml.etree.ElementTree as ET
NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def rows(path):
    z = zipfile.ZipFile(path)
    ss = []
    if 'xl/sharedStrings.xml' in z.namelist():
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si', NS):
            ss.append(''.join(t.text or '' for t in si.iter('{%s}t' % NS['m'])))
    sheet = sorted(n for n in z.namelist() if re.match(r'xl/worksheets/sheet\d+\.xml', n))[0]
    for r in ET.fromstring(z.read(sheet)).iter('{%s}row' % NS['m']):
        out = []
        for c in r.findall('m:c', NS):
            col = re.match(r'[A-Z]+', c.get('r')).group(0)
            idx = 0
            for ch in col: idx = idx * 26 + ord(ch) - 64
            while len(out) < idx - 1: out.append('')
            v = c.find('m:v', NS); t = c.get('t')
            if t == 's' and v is not None: out.append(ss[int(v.text)])
            elif t == 'inlineStr': out.append(''.join(x.text or '' for x in c.iter('{%s}t' % NS['m'])))
            else: out.append(v.text if v is not None else '')
        yield out
