"""Plain-text copies of the site for AI assistants (the llms.txt convention, llmstxt.org).

    python3 tools/llms.py           # write llms.txt and a Markdown copy of every page
    python3 tools/llms.py --check   # only report files that are out of date (exit 1 if any)

What it writes:
- /llms.txt: who I am in two lines, then a link list of the main pages and every project page,
  each pointing to its Markdown copy, with a one-line description from the page's own meta description.
- /<page>.html.md next to every page (for example /research/side-channels.html.md): the page's main
  content as Markdown, without menus, demos, buttons or pictures (a picture keeps its text description).

site_upkeep.py runs this after rebuilding the pages, so the copies never drift from the HTML.
Nothing here is shown to visitors; the pages themselves are unchanged.
"""
import glob
import html
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urljoin

SITE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
BASE = 'https://gkar87.github.io/'

# Elements whose whole content is left out of the Markdown copy.
SKIP_TAGS = {'script', 'style', 'svg', 'canvas', 'button', 'noscript', 'form', 'input', 'select', 'textarea',
             'dialog', 'template', 'nav', 'kbd'}
SKIP_CLASSES = {'live', 'pubtl', 'pubtools', 'pubcount', 'cite', 'vh', 'totop', 'demo-join', 'ctrl', 'pthumb'}
BLOCK = {'p', 'div', 'section', 'article', 'header', 'footer', 'figure', 'figcaption', 'ul', 'ol', 'li', 'dl', 'dt',
         'dd', 'blockquote', 'table', 'tr', 'details', 'summary', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'aside', 'main', 'address'}
VOID = {'br', 'img', 'hr', 'meta', 'link', 'input', 'source', 'wbr', 'area', 'col', 'embed', 'param', 'track'}


class MD(HTMLParser):
    def __init__(self, url):
        super().__init__(convert_charrefs=True)
        self.url = url
        self.out = []          # finished lines and blank-line markers
        self.buf = ''          # current inline text
        self.in_addr = 0       # inside <address>: a line break becomes a comma
        self.stack = []        # open tags: (tag, skip, extra)
        self.skip = 0          # depth inside a skipped element
        self.lists = []        # 'ul' / 'ol' counters
        self.prefix = ''       # prefix for the next flushed line (heading marks, list bullets)
        self.links = []        # open <a> hrefs
        self.in_main = 0
        self.title = ''
        self.desc = ''
        self._t = False

    # -- helpers
    def flush(self, blank=True):
        text = re.sub(r'[ \t\r\n]+', ' ', self.buf).strip()
        if text:
            self.out.append(self.prefix + text)
            self.prefix = ''
        if blank and self.out and self.out[-1] != '':
            self.out.append('')
        self.buf = ''

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title':
            self._t = True
        if tag == 'meta' and a.get('name') == 'description':
            self.desc = a.get('content', '')
        if tag == 'main':
            self.in_main += 1
        if tag == 'address':
            self.in_addr += 1
        if tag in VOID:
            if self.in_main and not self.skip and tag == 'br':
                self.buf += ', ' if self.in_addr else '\n'
            return
        cls = set((a.get('class') or '').split())
        skip = (tag in SKIP_TAGS or bool(cls & SKIP_CLASSES) or a.get('aria-hidden') == 'true'
                or 'hidden' in a or (tag == 'figure' and 'live' in cls))
        # a picture drawn in SVG keeps its text description
        if tag == 'svg' and self.in_main and not self.skip and a.get('role') == 'img' and a.get('aria-label'):
            self.flush()
            self.out += ['*Figure: ' + a['aria-label'].strip() + '*', '']
        self.stack.append((tag, skip))
        if skip:
            self.skip += 1
            return
        if not self.in_main or self.skip:
            return
        if tag in BLOCK:
            self.flush(blank=tag not in ('li', 'dd', 'dt'))
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.prefix = '#' * int(tag[1]) + ' '
        elif tag in ('ul', 'ol'):
            self.lists.append([tag, 0])
        elif tag == 'li':
            if self.lists:
                self.lists[-1][1] += 1
                kind, n = self.lists[-1]
                self.prefix = '  ' * (len(self.lists) - 1) + (f'{n}. ' if kind == 'ol' else '- ')
            else:
                self.prefix = '- '
        elif tag == 'dt':
            self.prefix = '- **'
        elif tag == 'dd':
            self.prefix = '  '
        elif tag == 'blockquote':
            self.prefix = '> '
        elif tag == 'summary':
            self.prefix = '**'
        elif tag in ('strong', 'b'):
            self.buf += '**'
        elif tag in ('em', 'i'):
            self.buf += '*'
        elif tag == 'code':
            self.buf += '`'
        elif tag in ('td', 'th'):
            self.buf += ' | '
        elif tag == 'a':
            href = a.get('href')
            self.links.append(href)
            if href:
                self.buf += '['

    def handle_endtag(self, tag):
        if tag == 'title':
            self._t = False
        if tag == 'address' and self.in_addr:
            self.in_addr -= 1
        if tag in VOID:
            return
        # pop to the matching tag
        while self.stack:
            t, skip = self.stack.pop()
            if skip:
                self.skip -= 1
            if t == tag:
                break
        if tag == 'main':
            self.flush()
            self.in_main -= 1
            return
        if not self.in_main or self.skip:
            return
        if tag in ('strong', 'b'):
            self.buf = self.buf.rstrip() + '** '
        elif tag in ('em', 'i'):
            self.buf = self.buf.rstrip() + '* '
        elif tag == 'code':
            self.buf += '`'
        elif tag in ('span', 'td', 'th') and not self.buf.endswith((' ', '\n')):
            self.buf += ' '
        elif tag == 'a':
            href = self.links.pop() if self.links else None
            if href:
                if href.startswith('mailto:'):
                    url = href
                else:
                    url = urljoin(self.url, href)
                self.buf = self.buf.rstrip() + f']({url}) '
        elif tag == 'dt':
            self.buf = self.buf.rstrip() + '**'
            self.flush(blank=False)
        elif tag == 'summary':
            self.buf = self.buf.rstrip() + '**'
            self.flush()
        elif tag in ('ul', 'ol'):
            if self.lists:
                self.lists.pop()
            self.flush()
        elif tag in ('li', 'dd'):
            self.flush(blank=False)
        elif tag in BLOCK:
            self.flush()

    def handle_data(self, data):
        if self._t:
            self.title += data
        if self.in_main and not self.skip:
            self.buf += data

    def markdown(self):
        self.flush()
        text = '\n'.join(self.out)
        text = re.sub(r'\*\*\s*\*\*', '', text)        # empty bold
        text = re.sub(r'\[\s*\]\([^)]*\)', '', text)    # links with no text
        text = re.sub(r' +([.,;:)])', r'\1', text)
        text = re.sub(r'\n{3,}', '\n\n', text)
        return text.strip() + '\n'


def pages():
    out = sorted(p for p in glob.glob(os.path.join(SITE, '*.html')) if os.path.basename(p) != '404.html')
    out += sorted(glob.glob(os.path.join(SITE, 'research', '*.html')))
    return out


def url_of(path):
    rel = os.path.relpath(path, SITE).replace(os.sep, '/')
    return BASE + ('' if rel == 'index.html' else rel)


def convert(path):
    with open(path, encoding='utf-8') as f:
        src = f.read()
    p = MD(url_of(path))
    p.feed(src)
    body = p.markdown()
    title = re.sub(r'\s*·\s*Gorkem Kar$', '', html.unescape(p.title).strip())
    head = (f'# {title}\n\n> {html.unescape(p.desc).strip()}\n\n'
            f'Source: {url_of(path)} (this is a plain-text copy of that page for AI assistants and readers).\n\n')
    # the page's own h1 repeats the title: drop it
    body = re.sub(r'^# [^\n]*\n+', '', body, count=1, flags=re.M)
    return title, html.unescape(p.desc).strip(), head + body


def llms_txt(info):
    top = {os.path.basename(p): (t, d) for p, t, d in info if os.sep + 'research' + os.sep not in p}
    order = ['index.html', 'research.html', 'projects.html', 'publications.html', 'join.html', 'study.html', 'work-with-me.html',
             'teaching.html', 'tryit.html']
    lines = ['# Gorkem Kar, Ph.D.', '',
             '> Assistant Professor of Computer Science and Cybersecurity at the University of Central Missouri. '
             'Research on trustworthy edge AI for connected vehicles, lightweight and quantum-enhanced intrusion '
             'detection, IoT device identity, and side channels and applied AI. Contact: kar@ucmo.edu. Office: MIC D159, Missouri Innovation Campus, University of Central Missouri, '
             '1101 NW Innovation Parkway, Lee’s Summit, MO 64086.', '',
             'Every page below has a plain Markdown copy at the same address with .md added.', '',
             '## Main pages', '']
    seen = set()
    for name in order + sorted(top):
        if name in top and name not in seen:
            seen.add(name)
            t, d = top[name]
            lines.append(f'- [{t}]({BASE}{name}.md): {d}')
    for label, test in (('Published work', lambda p: not os.path.basename(p).startswith(('planned-', 'latex'))),
                        ('Open projects for students', lambda p: os.path.basename(p).startswith('planned-'))):
        lines += ['', f'## {label}', '']
        for p, t, d in info:
            if os.sep + 'research' + os.sep in p and test(p):
                rel = os.path.relpath(p, SITE).replace(os.sep, '/')
                lines.append(f'- [{t}]({BASE}{rel}.md): {d}')
    lines += ['', '## Optional', '']
    for p, t, d in info:
        if os.path.basename(p).startswith('latex'):
            rel = os.path.relpath(p, SITE).replace(os.sep, '/')
            lines.append(f'- [{t}]({BASE}{rel}.md): {d}')
    lines.append(f'- [Google Scholar profile](https://scholar.google.com/citations?user=dz-6amUAAAAJ&hl=en): full list with citation counts')
    return '\n'.join(lines) + '\n'


def build():
    files, info = {}, []
    for p in pages():
        t, d, md = convert(p)
        files[p + '.md'] = md
        info.append((p, t, d))
    files[os.path.join(SITE, 'llms.txt')] = llms_txt(info)
    return files


def main(check=False):
    files = build()
    stale = []
    for path, text in files.items():
        try:
            cur = open(path, encoding='utf-8').read()
        except FileNotFoundError:
            cur = None
        if cur != text:
            stale.append(os.path.relpath(path, SITE))
            if not check:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(text)
    # remove copies of pages that no longer exist
    wanted = set(files)
    for old in glob.glob(os.path.join(SITE, '*.html.md')) + glob.glob(os.path.join(SITE, 'research', '*.html.md')):
        if old not in wanted:
            stale.append(os.path.relpath(old, SITE) + ' (removed)')
            if not check:
                os.remove(old)
    if check:
        print('llms: ' + (f'{len(stale)} file(s) out of date' if stale else 'up to date'))
        return 1 if stale else 0
    print(f'llms: wrote llms.txt and {len(files) - 1} Markdown copies ({len(stale)} changed)')
    return 0


if __name__ == '__main__':
    sys.exit(main(check='--check' in sys.argv))
