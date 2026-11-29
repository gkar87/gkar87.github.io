#!/usr/bin/env python3
"""Build the research map from the project cards on research.html.

Writes between <!-- map:start --> and <!-- map:end --> in research.html (full map,
labelled) and index.html (small map, dots only). Rerun after adding or renaming a
project card; site_upkeep.py calls it.
"""
import html
import os
import re

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE = ('Can the signals a system ignores, read by small models, tell us which '
        'devices, drivers and networks to trust?')
CORE_SHORT = 'Which devices, drivers and networks can we trust?'
SHORT_DIR = {'d1': 'Connected vehicles', 'd2': 'Intrusion detection',
             'd3': 'IoT device identity', 'd4': 'Side channels and applied AI'}
# short labels for the map; the full title is the tooltip
SHORT = {
    'vehicles': 'GPS jammers and driver identity', 'perception': 'Seeing past the truck ahead',
    'driver-behavior': 'Scoring and coaching drivers', 'planned-gnss': 'GNSS spoofing',
    'planned-can': 'Intruders on the car network', 'planned-v2x': 'Ghost vehicles in V2X',
    'planned-vprivacy': 'Location privacy for car data', 'planned-ev': 'EV charging security',
    'quantum-ids': 'Quantum-classical intrusion detection', 'quantum-spectra': 'Quantum ML for Raman spectra',
    'planned-quantum': 'Does a quantum layer help?', 'planned-xai': 'Explanations you can check',
    'planned-federated': 'Federated intrusion detection', 'planned-adversarial': 'Evading the detector',
    'planned-tinyml': 'Detection on the device',
    'iot-identity': 'Device identity and incidents', 'planned-benchmark': 'Leak-free benchmarks',
    'planned-encrypted': 'Apps in encrypted traffic', 'planned-rf': 'Radio fingerprints',
    'planned-pqc': 'Post-quantum IoT', 'planned-blockchain': 'Blockchain device identity',
    'side-channels': 'Keystrokes from phone mics', 'applied-ai': 'Explainable applied AI',
    'wireless-ffr': 'Fair spectrum sharing', 'planned-acoustic': 'Earbuds and calls leaking keys',
    'planned-rag': 'Attacking a campus chatbot', 'planned-llmsoc': 'Language models triaging alerts',
    'planned-xai-signs': 'What a sign classifier sees', 'planned-xai-driver': 'Signals that identify a driver',
    'planned-xai-phishing': 'Explaining phishing detectors', 'planned-xai-malware': 'Explaining malware images',
    'planned-xai-spam': 'Explaining a spam filter', 'planned-xai-iot': 'What gives a device away',
    'planned-xai-quantum': 'Which quantum gates matter',
    'planned-dashcam': 'Traffic from a dash cam', 'planned-fewshot': 'New road objects from few examples',
    'planned-patch': 'Patches that hide people',
}


def directions():
    s = open(os.path.join(SITE, 'research.html'), encoding='utf-8').read()
    out = []
    for d in re.finditer(r'<article class="dir2 (d\d)" id="(dir-\d)">.*?<h3>(.*?)</h3>(.*?)</article>', s, re.S):
        projs = []
        for p in re.finditer(r'<a class="pcard( planned)?" href="research/([^"]+)\.html".*?<h4>(.*?)</h4>', d.group(4), re.S):
            slug = p.group(2)
            projs.append(dict(slug=slug, pub=not p.group(1), title=html.unescape(p.group(3)),
                              short=SHORT.get(slug, html.unescape(p.group(3)))))
        out.append(dict(cls=d.group(1), id=d.group(2), name=html.unescape(d.group(3)), projs=projs))
    return out


def render(dirs, mini=False):
    pre = 'research.html' if mini else ''
    e = html.escape
    total = sum(len(d['projs']) for d in dirs)
    npub = sum(p['pub'] for d in dirs for p in d['projs'])
    cols = []
    for i, d in enumerate(dirs, 1):
        pubs = sum(p['pub'] for p in d['projs'])
        items = ''.join(
            f'<li><a class="rm-p{" pub" if p["pub"] else ""}" href="research/{p["slug"]}.html" title="{e(p["title"])}">'
            f'<span>{e(p["short"])}</span><em class="vh"> ({"published" if p["pub"] else "open for students"})</em></a></li>'
            for p in d['projs'])
        cols.append(
            f'<div class="rm-dir {d["cls"]}"><a class="rm-h" href="{pre}#{d["id"]}"><span class="num">0{i}</span>'
            f'<b>{e(SHORT_DIR[d["cls"]])}</b><small>{pubs} published · {len(d["projs"]) - pubs} open</small></a>'
            f'<ul aria-label="{e(d["name"])}">{items}</ul></div>')
    core = (f'<a class="rm-core" href="{pre}#dirs">{e(CORE_SHORT)}</a>' if mini else
            f'<div class="rm-core"><span class="kicker">One question</span>{e(CORE)}</div>')
    return (f'<figure class="rmap{" mini" if mini else ""}" aria-label="Research map: one question, four directions, {total} projects">'
            f'{core}<div class="rm-trunk" aria-hidden="true"></div><div class="rm-dirs">{"".join(cols)}</div>'
            f'<figcaption><span class="rm-key pub"></span>published ({npub}) <span class="rm-key"></span>open for new students ({total - npub})'
            f'{" · each dot opens its project" if mini else " · every project links to its page"}</figcaption></figure>')


def inject(name, block, key='map'):
    path = os.path.join(SITE, name)
    s = open(path, encoding='utf-8').read()
    new = re.sub(rf'(<!-- {key}:start -->).*?(<!-- {key}:end -->)', lambda m: m.group(1) + block + m.group(2), s, flags=re.S)
    if new != s:
        open(path, 'w', encoding='utf-8').write(new)


PUB_DIRS = {'1': 'Connected vehicles', '2': 'Intrusion detection and quantum ML',
            '3': 'IoT devices', '4': 'Side channels and applied AI'}
KIND = {'journal': 'journal paper', 'conference': 'conference paper', 'submitted': 'submitted',
        'other': 'thesis or patent'}


def pub_items():
    s = open(os.path.join(SITE, 'publications.html'), encoding='utf-8').read()
    out = []
    for g in re.finditer(r'<div class="pubgroup" data-kind="(\w+)">(.*?)</ol>', s, re.S):
        for li in re.finditer(r'<li id="([^"]+)" data-dir="(\d)" data-year="(\d+)">\s*<div class="pt">(.*?)<', g.group(2), re.S):
            out.append(dict(kind=g.group(1), id=li.group(1), dir=li.group(2), year=int(li.group(3)),
                            title=html.unescape(li.group(4)).strip()))
    return out


def render_pubs(items):
    e = html.escape
    order = {'submitted': 0, 'journal': 1, 'conference': 2, 'other': 3}
    years = sorted({p['year'] for p in items})
    cols = []
    for y in years:
        ps = sorted((p for p in items if p['year'] == y), key=lambda p: (order[p['kind']], p['dir']), reverse=True)
        dots = ''.join(f'<a class="pd d{p["dir"]}{" sub" if p["kind"] == "submitted" else ""}" href="#{p["id"]}" '
                       f'title="{e(p["title"])} ({KIND[p["kind"]]})"><span class="vh">{e(p["title"])}, {y}, {KIND[p["kind"]]}</span></a>'
                       for p in ps)
        cols.append(f'<li><span class="pn">{len(ps)}</span><span class="ps">{dots}</span><span class="py">{y}</span></li>')
    legend = ''.join(f'<span><i class="pd d{k}"></i>{e(v)}</span>' for k, v in PUB_DIRS.items())
    nsub = sum(p['kind'] == 'submitted' for p in items)
    return (f'<figure class="pubtl" aria-label="Publications by year, colored by research direction">'
            f'<ol>{"".join(cols)}</ol><figcaption class="publeg">{legend}<span><i class="pd sub"></i>submitted ({nsub})</span></figcaption>'
            f'<p class="src">{len(items)} items by year, from the full list below. Years with no papers are left out. Each dot opens its entry.</p></figure>')


def main():
    inject('publications.html', render_pubs(pub_items()), 'pubtl')
    dirs = directions()
    inject('research.html', render(dirs))
    inject('index.html', render(dirs, mini=True))
    tile_counts(dirs)


def tile_counts(dirs):
    """Keep the "N published · M open" line on the home page's direction tiles in step with the cards."""
    path = os.path.join(SITE, 'index.html')
    s = open(path, encoding='utf-8').read()
    for d in dirs:
        npub = sum(p['pub'] for p in d['projs'])
        line = f'{npub} published · {len(d["projs"]) - npub} open'
        s = re.sub(r'(<a class="dtile ' + d['cls'] + r'"[^>]*>.*?<small>)[^<]*(</small>)',
                   lambda m: m.group(1) + line + m.group(2), s, count=1, flags=re.S)
    open(path, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    main()
