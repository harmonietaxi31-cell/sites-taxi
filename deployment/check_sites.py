"""Publication guards for the five authorized sites."""
import argparse
import concurrent.futures
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SITES = {
    'purpan': ('taxi-purpan.top', '+33582951886'),
    'carcassonne': ('taxi-carcassonne-toulouse.top', '+33448230367'),
    'oncopole': ('taxi-oncopole.top', '+33582951857'),
    'rangueil': ('taxi-rangueil.top', '+33582951885'),
    'clinique-union': ('taxi-clinique-union.top', '+33582951872'),
}
BING = '788B7946F4E35B71C7D0623A93683F59'
NS = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}


def get(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'Taxi-publication-verification/1.0'})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status, response.read().decode('utf-8'), dict(response.headers)
    except urllib.error.HTTPError as error:
        return error.code, error.read().decode('utf-8', errors='replace'), dict(error.headers)


def clean(body):
    body = re.sub(r'<script[^>]+(?:cloudflareinsights|beacon\.min\.js)[^>]*>.*?</script>', '', body, flags=re.S).strip()
    # Cloudflare delivery can leave an extra blank line before the closing body.
    # Normalize only that boundary; keep all content and in-page whitespace exact.
    return re.sub(r'\n(?:[ \t]*\n)*(?=</body>)', '', body)


def tree(value):
    if isinstance(value, dict):
        yield value
        for item in value.values():
            yield from tree(item)
    elif isinstance(value, list):
        for item in value:
            yield from tree(item)


def check_homepage(homepage, origin, folder, phone):
    # Keep both paths to a call available, including the native anchor without JS.
    for selector in ('.header-call', '.callbar-home a', '.hero-copy > a', '#reservation a'):
        assert homepage.select_one(f'{selector}[href="tel:{phone}"]'), f'{origin}: missing phone in {selector}'
    assert homepage.select_one('.callbar-home a[href="#reservation"]'), f'{origin}: missing booking link'
    assert len(homepage.select('#reservation')) == 1, f'{origin}: ambiguous booking target'

    nodes = [node for script in homepage.select('script[type="application/ld+json"]')
             for node in tree(json.loads(script.get_text()))]
    sites = [node for node in nodes if node.get('@type') == 'WebSite']
    assert len(sites) == 1 and sites[0]['url'] == origin + '/', f'{origin}: site URL'
    og_name = homepage.select_one('meta[property="og:site_name"]')['content']
    display_name = homepage.select_one('header strong').get_text(strip=True)
    assert sites[0]['name'] == og_name == display_name, f'{origin}: site name'
    assert any(node.get('@type') == 'WebPage' and node.get('isPartOf', {}).get('@id') == sites[0]['@id']
               for node in nodes), f'{origin}: missing WebPage link to WebSite'
    assert homepage.select_one('.intro img[srcset], .photo-grid img[srcset]'), f'{origin}: missing responsive image'
    for img in homepage.select('img[srcset]'):
        assert img.get('sizes'), f'{origin}: missing sizes'
        for candidate in img['srcset'].split(','):
            path, width = candidate.strip().split()
            assert re.fullmatch(r'[1-9]\d*w', width), f'{origin}: invalid size {width}'
            assert path.startswith('/assets/') and (folder / path[1:]).is_file(), f'{origin}: missing {path}'


def verify(slug, public=False):
    host, phone = SITES[slug]
    folder = ROOT / slug
    origin = 'https://' + host
    config = json.loads((ROOT / 'deployment' / slug / 'wrangler.json').read_text())
    assert config['vars']['SITE_HOST'] == host
    assert {route['pattern'] for route in config['routes']} == {host, 'www.' + host}
    if slug == 'clinique-union':
        assert config['main'] == './offline.mjs' and 'assets' not in config
        assert config['workers_dev'] is False and config['preview_urls'] is False
        assert (ROOT / 'deployment' / slug / 'offline.mjs').is_file()
        urls = [x.text for x in ET.parse(folder / 'sitemap.xml').findall('s:url/s:loc', NS)]
        assert urls and all(url.startswith(origin + '/') for url in urls)
        paths = {urllib.parse.urlsplit(url).path for url in urls}
        paths.update(['/', '/robots.txt', '/sitemap.xml', '/assets/macaron-taxi-conventionne.webp'])
        if public:
            def check_removed(url):
                status, body, headers = get(url)
                tags = {k.lower(): val.lower() for k, val in headers.items()}
                assert status == 410 and not body and 'noindex' in tags.get('x-robots-tag', ''), (url, status)
            with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
                list(pool.map(check_removed, ['https://' + prefix + host + path
                                              for prefix in ('', 'www.') for path in sorted(paths)]))
        return {'site': slug, 'mode': 'public' if public else 'local',
                'status': 'removed', 'checked_urls': 2 * len(paths) if public else 0}
    assert (ROOT / 'deployment' / slug / config['assets']['directory']).resolve() == folder
    sitemap = (folder / 'sitemap.xml').read_text()
    urls = [x.text for x in ET.fromstring(sitemap).findall('s:url/s:loc', NS)]
    assert urls and len(urls) == len(set(urls)), 'Empty/duplicate sitemap'
    if public:
        status, body, _ = get(origin + '/sitemap.xml')
        assert status == 200 and body.strip() == sitemap.strip(), 'Public sitemap mismatch'
        status, body, _ = get(origin + '/robots.txt')
        assert status == 200 and body.strip() == (folder / 'robots.txt').read_text().strip()
    indexed = set(urls)
    expected = set()
    for file in folder.rglob('*.html'):
        path = '/' + file.relative_to(folder).as_posix().removesuffix('index.html')
        local = file.read_text()
        assert not re.search(r'\((\d{5})\)\s*\(\1\)', local), f'{file}: repeated postal code'
        soup = BeautifulSoup(local, 'html.parser')
        meta = soup.select_one('meta[name="robots"]')
        blocked = meta is not None and 'noindex' in meta.get('content', '').lower()
        assert len(soup.select('h1')) == 1, str(file) + ': H1'
        if file.name != '404.html':
            assert soup.title and soup.select_one('meta[name="description"]'), str(file) + ': metadata'
        if slug == 'carcassonne':
            assert not re.search(r'\bvsl\b|véhicule sanitaire léger|\bambulances?\b', local, flags=re.I), str(file) + ': forbidden term'
        if slug == 'clinique-union':
            retired_ids = ('17115700597086707127', 'ChIJBcoW4nejrhIRt11LmwIvh-0')
            assert not any(key in local for key in retired_ids), str(file) + ': retired Google listing'
        for link in soup.select('a[href^="tel:"]'):
            assert link['href'] == 'tel:' + phone, str(file) + ': phone changed'
            digits = re.sub(r'\D', '', link.get_text())
            assert digits in ('0' + phone[3:], phone[1:]), str(file) + ': displayed phone mismatch'
        for script in soup.select('script[type="application/ld+json"]'):
            for item in tree(json.loads(script.get_text())):
                if item.get('@type') == 'Question':
                    summary = next((s for s in soup.select('summary') if s.get_text(' ', strip=True) == item['name']), None)
                    assert summary is not None, str(file) + ': FAQ question mismatch'
                    normalize = lambda value: re.sub(r'[^\w]', '', value.lower())
                    visible = ' '.join(p.get_text(' ', strip=True) for p in summary.parent.select('p'))
                    assert normalize(visible) == normalize(item['acceptedAnswer']['text']), str(file) + ': FAQ answer mismatch'
        for tag in soup.select('[href], [src]'):
            value = tag.get('href') or tag.get('src')
            ref = urllib.parse.urlparse(urllib.parse.urljoin(origin + path, value))
            if ref.netloc != host:
                continue
            target = folder / urllib.parse.unquote(ref.path).lstrip('/')
            if ref.path.endswith('/'):
                target /= 'index.html'
            assert target.is_file(), str(file) + ': missing ' + str(target)
            if ref.fragment and target.suffix == '.html':
                assert BeautifulSoup(target.read_text(), 'html.parser').find(id=urllib.parse.unquote(ref.fragment)), str(file) + ': missing anchor'
        if file.name == '404.html':
            assert blocked, '404 must remain noindex'
            continue
        canonical = soup.select_one('link[rel="canonical"]')
        assert canonical and canonical['href'] == origin + path, str(file) + ': canonical'
        if not blocked:
            expected.add(origin + path)
    assert indexed == expected, f'{slug}: sitemap and indexable pages differ'
    homepage = BeautifulSoup((folder / 'index.html').read_text(), 'html.parser')
    check_homepage(homepage, origin, folder, phone)
    assert homepage.select_one('meta[name="msvalidate.01"]')['content'] == BING
    key = json.loads((ROOT / 'deployment' / 'indexnow.json').read_text())[slug]
    assert (folder / (key + '.txt')).read_text().strip() == key
    if public:
        def verify_url(url):
            status, body, headers = get(url)
            local = (folder / urllib.parse.urlparse(url).path.lstrip('/') / 'index.html').read_text()
            remote_html, local_html = clean(body), clean(local)
            if status != 200 or remote_html != local_html:
                difference = next((i for i, (a, b) in enumerate(zip(local_html, remote_html)) if a != b), min(len(local_html), len(remote_html)))
                start = max(0, difference - 80)
                detail = {
                    'url': url, 'status': status,
                    'expected_length': len(local_html), 'received_length': len(remote_html),
                    'first_difference': difference,
                    'expected': local_html[start:difference + 160],
                    'received': remote_html[start:difference + 160],
                    'cache': {name: value for name, value in headers.items() if name.lower() in {'cf-cache-status', 'age', 'cf-mitigated', 'content-type'}},
                }
                raise AssertionError('Public HTML mismatch: ' + json.dumps(detail, ensure_ascii=False))
            assert not any('noindex' in value.lower() for name, value in headers.items() if name.lower() == 'x-robots-tag'), 'Public noindex: ' + url
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
            list(executor.map(verify_url, urls))
        status, body, _ = get(origin + '/' + key + '.txt')
        assert status == 200 and body.strip() == key, 'Public IndexNow key mismatch'
        status, _, _ = get(origin + '/__publication_missing__/')
        assert status == 404
    return {'site': slug, 'mode': 'public' if public else 'local', 'pages': len(urls), 'status': 'verified'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--sites', nargs='+', choices=SITES, default=list(SITES))
    parser.add_argument('--public', action='store_true')
    args = parser.parse_args()
    try:
        for slug in args.sites:
            print(json.dumps(verify(slug, args.public), ensure_ascii=False), flush=True)
    except Exception as error:
        print(str(error), file=sys.stderr)
        sys.exit(1)
