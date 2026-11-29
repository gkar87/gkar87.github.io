"""Group the Demos page by research direction and link the demos and the research pages both ways.

    python3 build_demos.py           # rewrite tryit.html's demo section and the demo links on research.html
    python3 build_demos.py --check   # only report whether either is out of date (exit 1 if so)

site_upkeep.py runs it after build_map.py. What it writes (Nov 29, 2026):
- tryit.html: one section per research direction, in the order research.html lists the directions
  and their projects. Each card names its project and, for published work, the paper the demo
  illustrates (PAPER below), with links to both. The demo window's data comes from DEMOS in
  build_projects.py, so every Play button opens its demo in place.
- research.html: under each direction's project cards, a button to that direction's demos
  (between <!-- demos-N:start --> and <!-- demos-N:end -->).
The cards' icons and one-line texts are kept from tryit.html itself; edit them there.
"""
import html
import json
import os
import re
import sys

import build_map
import build_projects as bp
from chrome import SITE

# anchor on tryit.html for each direction (research.html calls them dir-1 ... dir-4)
ANCHOR = bp.DEMO_ANCHOR

# the paper each published demo illustrates: id on publications.html, short venue
PAPER = {
    'vehicles': ('kar2014detection', 'ACM CCS, 2014'),
    'perception': ('qiu2017augmented', 'HotMobile, 2017'),
    'driver-behavior': ('kar2019scotto', 'IEEE VTC2019-Spring, 2019'),
    'quantum-ids': ('sridevi2025unified', 'EPJ Quantum Technology, 2025'),
    'quantum-spectra': ('dutta2025quanvolutional', 'IEEE Access, 2025'),
    'iot-identity': ('aksoy2024comparative', 'ICISSP, 2024'),
    'side-channels': ('liu2015snooping', 'ACM MobiCom, 2015'),
    'applied-ai': ('aydogan2025attrition', 'Expert Systems, 2025'),
    'wireless-ffr': ('kar2011performance', 'M.S. thesis, Bilkent University, 2011'),
}

e = html.escape


def _read(name):
    with open(os.path.join(SITE, name), encoding='utf-8') as f:
        return f.read()


def paper_titles():
    s = _read('publications.html')
    out = {}
    for pid, _ in PAPER.values():
        m = re.search(r'<li id="' + pid + r'"[^>]*>.*?<div class="pt">(.*?)(?:<span|</div>)', s, re.S)
        if not m:
            raise SystemExit(f'build_demos: no paper {pid} on publications.html')
        out[pid] = html.unescape(m.group(1).strip())
    return out


def old_cards(page):
    """slug -> (icon svg, card title, one-line text), read from the cards already on tryit.html."""
    out = {}
    for m in re.finditer(r'<article class="tcard[^"]*"[^>]*>(.*?)</article>', page, re.S):
        c = m.group(1)
        slug = re.search(r'data-slug="([^"]+)"', c).group(1)
        out[slug] = (re.search(r'<svg class="ico".*?</svg>', c, re.S).group(0),
                     re.search(r'<h3>(.*?)</h3>', c, re.S).group(1),
                     re.search(r'<p>(.*?)</p>', c, re.S).group(1))
    return out


def what(cls):
    s = _read('research.html')
    m = re.search(r'<article class="dir2 ' + cls + r'".*?<p class="what">(.*?)</p>', s, re.S)
    return m.group(1).strip()


def card(slug, cls, old, titles):
    ico, h3, txt = old[slug]
    demo = bp.DEMOS[slug][0]
    planned = slug.startswith('planned-')
    proj = bp._plain(bp._title(slug))
    rows = f'<dt>Project</dt><dd><a href="research/{slug}.html">{e(proj)}</a></dd>'
    if slug in PAPER:
        pid, venue = PAPER[slug]
        rows += (f'<dt>{"Thesis" if "thesis" in venue else "Paper"}</dt>'
                 f'<dd><a href="publications.html#{pid}">{e(titles[pid])}</a> <span class="tv"><span class="vh">, </span>{e(venue)}</span></dd>')
    else:
        rows += '<dt>Paper</dt><dd class="tnone">None yet: open to new graduate students</dd>'
    return (f'<article class="tcard {cls}" data-k="{"open" if planned else "pub"}">\n'
            f'      {ico}\n'
            f'      <span class="tk">{"Open project" if planned else "Published work"}</span>\n'
            f'      <h3>{h3}</h3>\n'
            f'      <p>{txt}</p>\n'
            f'      <dl class="tsrc">{rows}</dl>\n'
            f'      <div class="ta"><a class="btn primary play" href="research/{slug}.html#live-{demo}" data-slug="{slug}">Play</a></div>\n'
            f'    </article>')


def demo_data(slugs):
    d = {}
    for slug in slugs:
        demo, title, w, h, how, alt, disc = bp.DEMOS[slug]
        d[slug] = {'demo': demo, 'title': title, 'w': w, 'h': h, 'how': how, 'alt': alt, 'disc': disc,
                   'project': bp._plain(bp._title(slug))}
    return json.dumps(d, ensure_ascii=False)


def tryit(page):
    old = old_cards(page)
    titles = paper_titles()
    dirs = build_map.directions()
    total = sum(1 for d in dirs for p in d['projs'] if p['slug'] in bp.DEMOS)
    jump, secs, order = [], [], []
    for d in dirs:
        slugs = [p['slug'] for p in d['projs'] if p['slug'] in bp.DEMOS]
        missing = [s for s in slugs if s not in old]
        if missing:
            raise SystemExit('build_demos: add a card to tryit.html for ' + ', '.join(missing))
        order += slugs
        a, n, num = ANCHOR[d['id']], len(slugs), d['id'].split('-')[1]
        short = build_map.SHORT_DIR[d['cls']]
        jump.append(f'<a class="{d["cls"]}" href="#{a}">{e(short)} <span>{n}</span></a>')
        npub = sum(1 for s in slugs if not s.startswith('planned-'))
        secs.append(
            f'<section class="dsec {d["cls"]}" id="{a}" aria-labelledby="{a}-h">\n'
            f'  <div class="dsec-head">\n'
            f'    <span class="num">0{num}</span>\n'
            f'    <div><h2 id="{a}-h">{e(d["name"])}</h2>\n'
            f'    <p>{what(d["cls"])}</p>\n'
            f'    <p class="dsec-meta">{n} demos · {npub} from published work, {n - npub} from open projects · '
            f'<a href="research.html#{d["id"]}">About this research area →</a></p></div>\n'
            f'  </div>\n'
            f'  <div class="tgrid">\n    ' + ''.join(card(s, d['cls'], old, titles) for s in slugs) + '\n  </div>\n'
            f'</section>')
    extra = set(old) - set(order)
    if extra:
        raise SystemExit('build_demos: demos on tryit.html in no research direction: ' + ', '.join(sorted(extra)))
    # keep the closing notes under the cards (the call to join an open project and the disclaimer)
    old_block = re.search(r'<(section|div) id="demos">.*?</\1>\s*</div>\s*<dialog', page, re.S).group(0)
    foot = re.search(r'<p class="demo-join">.*?</p>\s*<p class="muted small">.*?</p>', old_block, re.S)
    body = ('<div id="demos">\n'
            f'<nav class="cjump" aria-label="Demos by research area">' + ''.join(jump) + '</nav>\n'
            + '\n'.join(secs) + ('\n<div class="dfoot">\n  ' + foot.group(0) + '\n</div>' if foot else '') + '\n</div>')
    page = re.sub(r'<(section|div) id="demos">.*?</\1>\s*</div>\s*<dialog',
                  lambda m: body + '\n</div>\n<dialog', page, count=1, flags=re.S)
    page = re.sub(r'(<script type="application/json" id="demo-data">).*?(</script>)',
                  lambda m: m.group(1) + demo_data(order) + m.group(2), page, count=1, flags=re.S)
    return page, total


def research(page, dirs=None):
    for d in dirs or build_map.directions():
        num = d['id'].split('-')[1]
        n = sum(1 for p in d['projs'] if p['slug'] in bp.DEMOS)
        block = (f'<!-- demos-{num}:start --><p class="dir-demos"><a class="btn play" href="tryit.html#{ANCHOR[d["id"]]}">'
                 f'Try the {n} demos in this area</a></p><!-- demos-{num}:end -->')
        if f'<!-- demos-{num}:start -->' in page:
            page = re.sub(r'<!-- demos-' + num + r':start -->.*?<!-- demos-' + num + r':end -->',
                          lambda m: block, page, flags=re.S)
        else:   # first run: put it after the direction's last block of project cards
            m = re.search(r'<article class="dir2 ' + d['cls'] + r'" id="' + d['id'] + r'">.*?</article>', page, re.S)
            art = m.group(0)
            i = art.rfind('</div>')
            art2 = art[:i + 6] + '\n      ' + block + art[i + 6:]
            page = page.replace(art, art2, 1)
    return page


def main(check=False):
    stale = []
    t_old = _read('tryit.html')
    t_new, total = tryit(t_old)
    r_old = _read('research.html')
    r_new = research(r_old)
    for name, old, new in (('tryit.html', t_old, t_new), ('research.html', r_old, r_new)):
        if new != old:
            stale.append(name)
            if not check:
                with open(os.path.join(SITE, name), 'w', encoding='utf-8') as f:
                    f.write(new)
    if not check:
        print(f'demos: {total} in 4 research areas' + (f'; updated {", ".join(stale)}' if stale else ''))
    return stale


if __name__ == '__main__':
    s = main(check='--check' in sys.argv)
    if '--check' in sys.argv:
        print('demos: ' + ('out of date: ' + ', '.join(s) if s else 'up to date'))
        sys.exit(1 if s else 0)
