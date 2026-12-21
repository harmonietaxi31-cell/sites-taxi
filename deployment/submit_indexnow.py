"""Notify IndexNow only after the public publication guards pass."""
import argparse
import json
import urllib.request
import xml.etree.ElementTree as ET

from check_sites import ROOT, NS, SITES, verify

parser = argparse.ArgumentParser()
parser.add_argument('--sites', nargs='+', choices=SITES, default=list(SITES))
args = parser.parse_args()
keys = json.loads((ROOT / 'deployment' / 'indexnow.json').read_text())
for slug in args.sites:
    if slug == 'clinique-union':
        continue
    verify(slug, public=True)
    host = SITES[slug][0]
    urls = [x.text for x in ET.parse(ROOT / slug / 'sitemap.xml').findall('s:url/s:loc', NS)]
    payload = {'host': host, 'key': keys[slug], 'keyLocation': 'https://' + host + '/' + keys[slug] + '.txt', 'urlList': urls}
    request = urllib.request.Request('https://api.indexnow.org/indexnow', data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json; charset=utf-8', 'User-Agent': 'Taxi-publication-verification/1.0'})
    with urllib.request.urlopen(request, timeout=45) as response:
        print(json.dumps({'site': slug, 'status': response.status, 'submitted_urls': len(urls), 'meaning': 'accepted notification, not proof of indexing'}), flush=True)
