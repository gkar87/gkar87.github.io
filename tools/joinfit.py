"""Write the "At a glance" line on each open-project card on join.html (Dec 2026).

The line says what a student needs and what data the project uses, taken from fit.py,
so the cards and the "Is this project for you?" card on each project page always agree.
Rerun after editing fit.py; site_upkeep.py calls it.
"""
import os
import re

import fit

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARD = re.compile(r'(<a class="pcard planned" href="research/(planned-[a-z0-9-]+)\.html"[^>]*>)(.*?)(</a>)', re.S)
OLD = re.compile(r'\s*<span class="ms fitline">.*?</span>', re.S)


def _card(m):
    head, slug, inner, tail = m.groups()
    inner = OLD.sub('', inner)
    line = fit.line(slug)
    if line:
        add = f'\n      <span class="ms fitline"><b>At a glance</b> {line}</span>'
        inner = re.sub(r'(\s*<span class="stat">)', lambda s: add + s.group(1), inner, count=1)
    return head + inner + tail


def main(check=False):
    path = os.path.join(SITE, 'join.html')
    text = open(path, encoding='utf-8').read()
    new = CARD.sub(_card, text)
    if check:
        return new != text
    if new != text:
        open(path, 'w', encoding='utf-8').write(new)
    return False


if __name__ == '__main__':
    main()
