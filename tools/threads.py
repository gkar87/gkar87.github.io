"""Six questions that run across the four research areas, shown on research.html and on each project page.

    python3 tools/threads.py      # (site_upkeep.py runs it) writes the "How the four areas connect"
                                  # section and each area's "Next area" link on research.html

THREADS lists, for each question, the projects in every area that take it up. Edit it here; project
pages pick it up through build_projects.py ("Where this fits"). Added Nov 29, 2026.
"""
import html
import os
import re

import build_map

SITE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

# (id on research.html, name, one sentence, project slugs in reading order: published work first)
THREADS = [
    ('t-signals', 'What signals give away',
     'Data a system already produces, such as a start-up routine, the sound of a key press, a packet header or the '
     'flaws in a radio, can reveal who or what is behind it.',
     ['vehicles', 'side-channels', 'iot-identity', 'perception', 'planned-rf', 'planned-encrypted',
      'planned-acoustic', 'planned-xai-driver']),
    ('t-false', 'Catching false data and fake devices',
     'A GPS jammer, a lying satellite signal, a vehicle that is not there, a message that does not belong on the '
     "car's bus or a cloned device each has to be caught before the system acts on it.",
     ['vehicles', 'planned-gnss', 'planned-v2x', 'planned-can', 'planned-blockchain', 'planned-ev', 'planned-patch']),
    ('t-small', 'Small enough for the device',
     'A model that has to run in a car, on a gateway or on a microcontroller must stay fast and small, and these '
     'projects measure what that costs.',
     ['driver-behavior', 'planned-tinyml', 'planned-dashcam', 'planned-pqc', 'planned-federated']),
    ('t-quantum', 'Quantum, tested honestly',
     'Small quantum circuits inside learning pipelines, checked against classical models and on real quantum '
     'hardware, and what post-quantum cryptography costs small devices.',
     ['quantum-ids', 'quantum-spectra', 'planned-quantum', 'planned-xai-quantum', 'planned-pqc']),
    ('t-explain', 'Explain it, then try to break it',
     'A model earns trust when its reasons hold up, its benchmark has no shortcuts and it survives someone '
     'trying to fool it.',
     ['applied-ai', 'planned-xai', 'planned-benchmark', 'planned-adversarial', 'planned-xai-signs',
      'planned-xai-malware', 'planned-xai-iot', 'planned-xai-phishing', 'planned-xai-spam', 'planned-fairness']),
    ('t-language', 'Language models as tools and targets',
     'From a fine-tuned BERT model that sorts scientific papers to a campus chatbot that a planted page can '
     'mislead, language models are both something we use and something we test.',
     ['applied-ai', 'planned-encrypted', 'planned-rag', 'planned-llmsoc']),
]


def projects():
    """slug -> (direction class like d1, short label, published?, direction id, short direction name)"""
    out = {}
    for d in build_map.directions():
        for p in d['projs']:
            out[p['slug']] = (d['cls'], p['short'], p['pub'], d['id'], build_map.SHORT_DIR[d['cls']])
    return out


def of(slug):
    """The threads a project belongs to, as (id, name)."""
    return [(t, n) for t, n, _, s in THREADS if slug in s]


def section():
    ps = projects()
    for _, _, _, slugs in THREADS:
        missing = [s for s in slugs if s not in ps]
        assert not missing, f'threads.py names projects that are not on research.html: {missing}'
    cards = ''
    for tid, name, text, slugs in THREADS:
        areas = sorted({ps[s][0] for s in slugs})
        chips = ''.join(
            f'<li><a class="tch{" pub" if ps[s][2] else ""}" href="research/{s}.html">'
            f'<span class="dot {ps[s][0]}" aria-hidden="true"></span>{html.escape(ps[s][1])}'
            f'{"<small>published</small>" if ps[s][2] else ""}</a></li>' for s in slugs)
        cards += (f'<article class="thread" id="{tid}"><h3>{html.escape(name)}</h3>'
                  f'<p>{html.escape(text)}</p>'
                  f'<p class="tareas">{len(slugs)} projects in {len(areas)} areas</p>'
                  f'<ul class="tchips">{chips}</ul></article>')
    legend = ''.join(f'<span><span class="dot {c}" aria-hidden="true"></span>{html.escape(n)}</span>'
                     for c, n in build_map.SHORT_DIR.items())
    return (f'<div class="tlegend" aria-label="Areas">{legend}</div>'
            f'<div class="threads">{cards}</div>')


def next_links():
    dirs = build_map.directions()
    out = {}
    for i, d in enumerate(dirs):
        if i + 1 < len(dirs):
            n = dirs[i + 1]
            out[i + 1] = (f'<p class="dir-next"><a href="#{n["id"]}">Next area: '
                          f'{html.escape(build_map.SHORT_DIR[n["cls"]])} →</a></p>')
        else:
            out[i + 1] = '<p class="dir-next"><a href="#connect">Next: how the four areas connect →</a></p>'
    return out


def main(check=False):
    path = os.path.join(SITE, 'research.html')
    text = open(path, encoding='utf-8').read()
    new = re.sub(r'(<!-- connect:start -->).*?(<!-- connect:end -->)',
                 lambda m: m.group(1) + section() + m.group(2), text, flags=re.S)
    for n, block in next_links().items():
        new = re.sub(rf'(<!-- next-{n}:start -->).*?(<!-- next-{n}:end -->)',
                     lambda m: m.group(1) + block + m.group(2), new, flags=re.S)
    if check:
        return new != text
    if new != text:
        open(path, 'w', encoding='utf-8').write(new)
    return False


if __name__ == '__main__':
    main()
