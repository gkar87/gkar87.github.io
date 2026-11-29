"""Check the links that leave the site: papers, datasets, course sites and profiles.

    python3 tools/check_links.py          # from the site folder (or give the folder as an argument)

check_site.py checks every link inside the site on each push. This script opens every outside
link once (GitHub runs it on the 1st of each month, .github/workflows/check-links.yml) and lists
the ones that are gone: "not found" (404 or 410), a server error, or an address that no longer
answers. It exits with code 1 if any are gone, so GitHub emails the owner.

Some sites refuse automated visitors (LinkedIn, ResearchGate, Google Scholar and some
publishers answer 403, 429 or 999). Those are listed as "could not check" and do not fail the run.
Uses only the Python standard library.
"""
import concurrent.futures
import glob
import os
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser

SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SKIP_DIRS = {'tools', '.git', '.github', 'node_modules'}
OWN = 'https://gkar87.github.io/'
UA = 'Mozilla/5.0 (compatible; site-link-check; +https://gkar87.github.io/)'
REFUSES_BOTS = {401, 403, 405, 406, 418, 429, 503, 999}


class Links(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ('href', 'src'):
            v = a.get(key) or ''
            if v.startswith(('http://', 'https://')) and not v.startswith(OWN):
                self.urls.add(v.split('#')[0])


def outside_links():
    where = {}
    for path in sorted(glob.glob(os.path.join(SITE, '**', '*.html'), recursive=True)):
        rel = os.path.relpath(path, SITE)
        if rel.split(os.sep)[0] in SKIP_DIRS:
            continue
        p = Links()
        with open(path, encoding='utf-8') as f:
            p.feed(f.read())
        for u in p.urls:
            where.setdefault(u, []).append(rel)
    return where


def status(url):
    """The final HTTP status after redirects, or None if the address does not answer."""
    for method in ('HEAD', 'GET'):
        req = urllib.request.Request(url, method=method, headers={'User-Agent': UA, 'Accept': '*/*'})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status
        except urllib.error.HTTPError as e:
            if method == 'HEAD' and e.code in (403, 404, 405, 501):
                continue          # some servers answer HEAD badly; ask again with GET
            return e.code
        except Exception:
            if method == 'HEAD':
                continue
            return None
    return None


def main():
    where = outside_links()
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        codes = dict(zip(where, pool.map(status, where)))
    gone = {u: c for u, c in codes.items() if c is None or c in (404, 410) or (c >= 500 and c not in REFUSES_BOTS)}
    unsure = {u: c for u, c in codes.items() if c in REFUSES_BOTS}
    for title, group in (('Gone', gone), ('Could not check (the site refuses automated visitors)', unsure)):
        if group:
            print(f'{title}: {len(group)}')
            for u in sorted(group):
                print(f'  {group[u] or "no answer"}  {u}\n        on ' + ', '.join(where[u][:4]) + (' ...' if len(where[u]) > 4 else ''))
    print(f'{len(where)} outside links checked: {len(gone)} gone, {len(unsure)} could not be checked')
    return 1 if gone else 0


if __name__ == '__main__':
    sys.exit(main())
