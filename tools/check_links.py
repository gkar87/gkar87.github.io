"""Check the links that leave the site: papers, datasets, course sites and profiles.

    python3 tools/check_links.py          # from the site folder (or give the folder as an argument)

check_site.py checks every link inside the site on each push. This script opens every outside
link once (GitHub runs it on the 1st of each month, .github/workflows/check-links.yml) and lists
the ones that are gone: "not found" (404 or 410), a page that now sends visitors to the site's
home page, a server that keeps answering with an error, or a host name that no longer exists.
It exits with code 1 if any are gone, so GitHub emails the owner.

Some sites refuse automated visitors (LinkedIn, ResearchGate, Google Scholar and some
publishers answer 403, 429 or 999). Those are listed as "could not check" and do not fail the run.
A doi.org link is checked with the DOI registry itself (doi.org/api/handles/...), because most
publishers refuse automated visitors after the redirect; a DOI that the registry does not know is
listed as gone. An address that times out, or answers with an error, is tried again after a pause.
A site that still times out is listed as "could not reach" and does not fail the run, because some
university and conference servers do not answer GitHub's machines at all (Nov 29, 2026: NeurIPS
proceedings and ICSI timed out from GitHub but load in a browser). Open those by hand if they
stay on the list for months.
Uses only the Python standard library.
"""
import concurrent.futures
import glob
import json
import os
import socket
import sys
import time
import urllib.parse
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


NO_HOST = 'no such host'        # the host name no longer exists: counts as gone
TO_HOME = 'sent to home page'   # a deep link that now lands on the site's front page: counts as gone


def _home(url, final):
    """True when a link to a page inside a site was redirected to that site's front page."""
    a, b = urllib.parse.urlsplit(url), urllib.parse.urlsplit(final)
    return a.path.strip('/') != '' and b.path.strip('/') in ('', 'index.html', 'index.php') and not b.query


def status(url):
    """The final HTTP status after redirects, TO_HOME, NO_HOST, or None if the address does not answer."""
    for method in ('HEAD', 'GET'):
        req = urllib.request.Request(url, method=method, headers={'User-Agent': UA, 'Accept': '*/*'})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return TO_HOME if _home(url, r.geturl()) else r.status
        except urllib.error.HTTPError as e:
            if method == 'HEAD' and e.code in (403, 404, 405, 501):
                continue          # some servers answer HEAD badly; ask again with GET
            return e.code
        except urllib.error.URLError as e:
            if isinstance(e.reason, socket.gaierror):
                return NO_HOST
            if method == 'HEAD':
                continue
            return None
        except Exception:
            if method == 'HEAD':
                continue
            return None
    return None


def doi_status(url):
    """200 if the DOI registry knows the DOI in a doi.org link, 404 if it does not, None if it does not answer."""
    doi = urllib.parse.unquote(urllib.parse.urlsplit(url).path.lstrip('/'))
    api = 'https://doi.org/api/handles/' + urllib.parse.quote(doi, safe='/')
    req = urllib.request.Request(api, headers={'User-Agent': UA, 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return 200 if json.load(r).get('responseCode') == 1 else 404
    except urllib.error.HTTPError as e:
        return 404 if e.code == 404 else e.code
    except Exception:
        return None


def _retry(code):
    return code is None or code == 429 or (isinstance(code, int) and code >= 500)


def check(url):
    is_doi = urllib.parse.urlsplit(url).netloc.lower() in ('doi.org', 'dx.doi.org')
    for attempt in range(3):
        code = doi_status(url) if is_doi else status(url)
        if not _retry(code):
            return code
        time.sleep(10 * (attempt + 1))
    return code


def main():
    where = outside_links()
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        codes = dict(zip(where, pool.map(check, where)))
    gone = {u: c for u, c in codes.items()
            if c in (NO_HOST, TO_HOME, 404, 410) or (isinstance(c, int) and c >= 500 and c not in REFUSES_BOTS)}
    unsure = {u: c for u, c in codes.items() if c in REFUSES_BOTS}
    silent = {u: c for u, c in codes.items() if c is None}
    lines = []
    for title, group in (('Gone', gone), ('Could not check (the site refuses automated visitors)', unsure),
                         ('Could not reach (timed out three times; open by hand)', silent)):
        if group:
            lines.append(f'{title}: {len(group)}')
            for u in sorted(group):
                lines.append(f'  {group[u] or "no answer"}  {u}\n        on ' + ', '.join(where[u][:4]) + (' ...' if len(where[u]) > 4 else ''))
    lines.append(f'{len(where)} outside links checked: {len(gone)} gone, {len(unsure)} could not be checked, '
                 f'{len(silent)} could not be reached')
    print('\n'.join(lines))
    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:   # the same list on the run's page on GitHub
        with open(summary, 'a', encoding='utf-8') as f:
            f.write('```\n' + '\n'.join(lines) + '\n```\n')
    return 1 if gone else 0


if __name__ == '__main__':
    sys.exit(main())
