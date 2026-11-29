"""Picture-first publication lists for gkar87.github.io.

    python3 tools/pubviz.py          # write the pictures, takeaways and "In brief" panels
    python3 tools/pubviz.py --check  # only report pages that are out of date (exit 1 if any)

Adds to publications.html (full list): a small topic picture beside each entry, a one-line takeaway under
the venue, and an "In brief" button that opens two or three sentences on what the paper did and found.
Adds the same topic picture to the Selected papers cards on publications.html and index.html.

The pictures are topic icons in the paper's research-direction color, not figures from the papers.
Every takeaway and brief restates what the project pages already say about that paper (same numbers).
Running it again replaces what it added before, so edit the texts here, then run site_upkeep.py.
"""
import html
import os
import re
import sys

SITE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

# 24 x 24 line icons, drawn with the current text color.
ICONS = {
    'jammer': '<path d="M2 17v-3l2-4.5h9l2 4.5v3z"/><path d="M2 14h13"/><path d="M5 17v2M12 17v2"/><path d="M18 4.5a6 6 0 0 1 3 4.5"/><path d="M17 7.5a2.6 2.6 0 0 1 1.2 2"/>',
    'keys': '<rect x="2" y="13" width="20" height="8" rx="1.5"/><path d="M5.5 16h1M9.5 16h1M13.5 16h1M17.5 16h1M7.5 18.5h9"/><path d="M8.5 9.5a3.5 3.5 0 0 1 7 0"/><path d="M5.5 9.5a6.5 6.5 0 0 1 13 0"/>',
    'wheel': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.4"/><path d="M12 14.4V21M9.7 11.4 3.3 10M14.3 11.4l6.4-1.4"/>',
    'cam': '<rect x="2.5" y="7" width="12.5" height="10" rx="1.5"/><path d="M15 11l6-3.5v9L15 13"/><circle cx="8.7" cy="12" r="2.2"/>',
    'eye': '<path d="M2 12s3.8-6 10-6 10 6 10 6-3.8 6-10 6S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    'phone': '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M12 6v2.2M12 10.9v2.2M12 15.8V18"/>',
    'gauge': '<path d="M3.5 17a8.5 8.5 0 1 1 17 0"/><path d="M12 17l4.2-5.2"/><path d="M12 8.5v1.4M6.6 11.2l1 .9M17.4 11.2l-1 .9"/><path d="M3 20h18"/>',
    'trophy': '<path d="M8 3h8v6a4 4 0 0 1-8 0z"/><path d="M8 5H5a3 3 0 0 0 3 4.5M16 5h3a3 3 0 0 1-3 4.5"/><path d="M12 13v3.5M8 21h8M9.5 16.5h5V21h-5z"/>',
    'distract': '<circle cx="8" cy="7" r="3"/><path d="M2.5 21v-2.5a5.5 5.5 0 0 1 11 0V21"/><rect x="15.5" y="8" width="6" height="10" rx="1.2"/><path d="M18.5 15.5h.01"/>',
    'patent': '<path d="M6 2.5h9l4 4V21.5H6z"/><path d="M15 2.5v4h4"/><circle cx="12.5" cy="13" r="3"/><path d="M10.8 15.5 10 20l2.5-1.3L15 20l-.8-4.5"/>',
    'cap': '<path d="M2 9.5 12 4.5l10 5-10 5z"/><path d="M6 11.5v4.8c2.2 2.2 9.8 2.2 12 0v-4.8"/><path d="M22 9.5v5"/>',
    'tower': '<path d="M12 8v14M8 22l4-14 4 14M9.2 17h5.6"/><circle cx="12" cy="7" r="1.4"/><path d="M8.4 3.6a5 5 0 0 0 0 6.8M15.6 3.6a5 5 0 0 1 0 6.8"/>',
    'qubit': '<path d="M2 8h20M2 16h20"/><rect x="5" y="5" width="5" height="6" rx="1"/><rect x="14" y="13" width="5" height="6" rx="1"/><path d="M12 8v8"/><circle cx="12" cy="8" r="1.3"/><circle cx="12" cy="16" r="2"/>',
    'spectrum': '<path d="M3 20.5h18M3 3.5v17"/><path d="M4.5 18.5c1.6 0 1.6-3 2.8-3s1.2 3 2.2 3 1.4-12.5 2.8-12.5 1.4 12.5 2.8 12.5 1-5 2-5 1 5 2.4 5"/>',
    'chip': '<rect x="7" y="7" width="10" height="10" rx="1.5"/><path d="M10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4"/><path d="M10 13.5a2 2 0 0 1 4 0M12 13.5v1"/>',
    'dna': '<path d="M8 2.5c0 4 8 5.5 8 9.5s-8 5.5-8 9.5"/><path d="M16 2.5c0 4-8 5.5-8 9.5s8 5.5 8 9.5"/><path d="M9 6h6M9 18h6M10.5 9.2h3M10.5 14.8h3"/>',
    'chain': '<rect x="2" y="8.5" width="7" height="7" rx="1.5"/><rect x="15" y="8.5" width="7" height="7" rx="1.5"/><path d="M9 12h6"/><path d="M4.5 11h2M17.5 11h2M4.5 13h2M17.5 13h2"/>',
    'explain': '<path d="M4 21v-6M8.5 21v-10M13 21v-4"/><circle cx="16.5" cy="8" r="4"/><path d="M19.4 10.9 22 13.5"/><path d="M2.5 21h12"/>',
    'pin': '<path d="M12 21.5s7-6.4 7-11.8a7 7 0 0 0-14 0c0 5.4 7 11.8 7 11.8z"/><circle cx="12" cy="9.7" r="2.6"/>',
    'doc': '<path d="M6 2.5h9l4 4V21.5H6z"/><path d="M15 2.5v4h4"/><path d="M9 11h7M9 14h7M9 17h4.5"/>',
    'trend': '<path d="M3 20.5h18"/><path d="M4 16.5l5-5 4 3 7-7"/><path d="M15.5 7.5H20v4.5"/>',
    'people': '<circle cx="9" cy="7.5" r="3"/><path d="M3 20.5v-1.5a6 6 0 0 1 11.5-2.4"/><path d="M15.5 16h6.5M19 13l3 3-3 3"/>',
    'dial': '<circle cx="12" cy="12" r="8.5"/><path d="M12 12l4.5-4.5"/><path d="M12 3.5v2.2M3.5 12h2.2M18.3 12h2.2"/><circle cx="12" cy="12" r="1.2"/>',
    'chat': '<path d="M3.5 4.5h17v11.5H9.5L4.5 20v-4H3.5z"/><path d="M8.5 10.3h.01M12 10.3h.01M15.5 10.3h.01"/>',
    'box': '<path d="M3.5 8V3.5H8M16 3.5h4.5V8M20.5 16v4.5H16M8 20.5H3.5V16"/><circle cx="12" cy="10" r="2.5"/><path d="M8 17a4 4 0 0 1 8 0"/>',
}

# key: (icon, takeaway, brief or None). Briefs restate the project pages (research/*.html).
PAPERS = {
    'nepal2026knob': ('dial', 'How strongly two fairness goals pull against each other, measured over thousands of models on six datasets.', None),
    'posini2026chatbot': ('chat', "A campus chatbot built from UCM's own pages, comparing vector search with a hybrid that adds keyword search and query rewrites.", None),
    'khan2025detection': ('box', 'How object detection moved from convolutional detectors to transformers and few-shot methods.', None),
    'kulkarni2026microplastics': ('spectrum',
        'A classical-quantum network classified weathered microplastics from their Raman spectra on a real IonQ quantum processor.',
        'Raman spectra are the light fingerprints of molecules: one-dimensional, noisy and costly to label. A classical-quantum '
        'neural network with dual-channel feature extraction classified weathered microplastics from them while running on IonQ '
        'hardware, not only a simulator, which makes the result a test of today\'s machines.'),
    'sridevi2025unified': ('qubit',
        'One hybrid quantum-classical network both detects DDoS traffic and classifies Android malware families.',
        'Signals become wavelet images, a CNN extracts features and a two-qubit circuit makes the final decision. In simulation '
        'it detected DDoS traffic with 99.86% accuracy and classified 12 Android malware families with 95.33%, against 86.80% '
        'and 78.94% for classical CNNs.'),
    'dutta2025quanvolutional': ('spectrum',
        'A quanvolutional neural network classified COVID-19 from Raman spectra of human serum.',
        'Raman spectra of serum were turned into wavelet scaleograms and classified with a quanvolutional network, compared with '
        'classical CNNs. It reached 98.92% test accuracy, with 100% precision and 97.73% recall, on 309 spectra, so the test set '
        'is small.'),
    'buyuktepe2025food': ('explain',
        "Three explanation tools compared on a deep-learning model that predicts food fraud: what each can tell an analyst.",
        'A deep learning model predicts food fraud risk from European rapid-alert notifications and an adulteration database. '
        "The paper compares what LIME, SHAP and Google's What-If Tool can and cannot tell a food-safety analyst. Led by my "
        'M.Sc. student Okan Buyuktepe.'),
    'catal2025strategic': ('trend', 'How strategic investment in technological innovation helps organizations stay resilient through digital transformation.', None),
    'aksoy2024automated': ('dna',
        'A genetic algorithm, not an expert, picks the traffic features that identify network attacks.',
        'Each candidate feature set is scored on accuracy and on how few features it needs. The result detects two '
        'denial-of-service floods every time, and DNS botnets and NMAP OS scans about 95% of the time. The code and data are public.'),
    'jenga2023crime': ('pin',
        'A systematic review of 68 studies, from 2010 to 2022, that use machine learning to predict crime.',
        'Most of the studies rely on supervised learning, which needs labeled data that real deployments often lack.'),
    'alkhateeb2022hybrid': ('chain',
        'A systematic review of how hybrid blockchain platforms secure IoT data.',
        'From 985 search results, 38 primary studies were reviewed. Ethereum was used in 77.8% of them, and most systems pair '
        'the ledger with cloud (44.4%) or fog (22.2%) computing. With my M.Sc. student Ahmed Alkhateeb.'),
    'ozkan2022multiclass': ('doc',
        'A fine-tuned Turkish BERT model sorts Turkish scientific texts into five fields with 96% accuracy.',
        'Trained on 1,560 Turkish theses and patents. What the model reads matters most: F1 was 0.762 from the title alone, '
        '0.940 from the abstract and 0.961 from both. Led by my M.Sc. student Mustafa Özkan.'),
    'omerustaoglu2020distracted': ('distract',
        "Nine distracted-driving behaviors detected by combining a driver-facing camera with the car's own sensor data.",
        'A two-stage model: convolutional networks read the camera, and LSTM networks combine those image features with '
        'in-vehicle sensor data. Adding the sensor data significantly improved detection over images alone. With my M.Sc. '
        'student Furkan Omerustaoglu.'),
    'qiu2018towards': ('phone',
        "Lane changes, potholes, road grade and stop signs detected from sensors already in the car and the driver's phone.",
        "The paper compares what phone sensors and the car's own sensors can each deliver. Lane-change determinations were over "
        '90% accurate, and combining many drives over the same road raised lane-change recall on curves from 47.58% to 83.70%.'),
    'aydogan2025attrition': ('people',
        'Explainable AI used to uncover which factors drive employees to leave.',
        'The aim is HR decisions that rest on reasons a manager can check, rather than a black-box score.'),
    'aksoy2024comparative': ('chip',
        "Identifying an IoT device's vendor and type from the header of a single TCP/IP packet.",
        'Feature selection methods from four families (filter, wrapper, embedded and search optimization) were compared to learn '
        'which header fields carry the fingerprint. Decision trees reached 95.3% weighted accuracy on the IoT Sentinel dataset '
        '(126,209 packets).'),
    'kar2019scotto': ('gauge',
        "Scoring driver behavior in real time from the car's own data, so feedback arrives while it still matters.",
        'Insurers and fleets often score drivers from coarse data after the trip, when feedback comes too late. Scotto reads '
        'in-vehicle data during the trip instead.'),
    'helvaci2018improving': ('trophy',
        'Wrapping a driving score in achievements and leaderboards to change how people drive.',
        'In-vehicle data is scored on several criteria for driving errors, with a feature that points out nearby places of '
        'interest. Results on two real-world trips agreed with simulated ones more than 95% of the time.'),
    'kar2017predriveid': ('wheel',
        'Recognizing the driver from how the car is started, before the trip begins.',
        "The time gaps between pre-trip events (door, engine, gear, seat belt, brake), read from the car's data bus, identify "
        'the driver: over 90% accuracy within 20 seconds, and 98% with 10 minutes of driving. Built with General Motors '
        'Research; this work led to our U.S. patent.'),
    'kar2017traffic': ('cam',
        'Estimating traffic in real time from ordinary dash-cam video, on the vehicle itself.',
        'Vehicles in view are detected and counted and their speed and lane estimated on the car, so the estimate arrives '
        'while it is still useful: under 10% speed error, over 91% lane accuracy and over 90% counting accuracy even at peak hours.'),
    'qiu2017augmented': ('eye',
        'Nearby cars share what their sensors see, so a car can look through the vehicle in front of it.',
        'A camera or lidar sees only its line of sight, so a pedestrian hidden behind a truck stays invisible until it is too '
        "late. Making view sharing work means sending enough sensor data quickly over a wireless link and placing another car's "
        'view correctly in your own.'),
    'liu2015snooping': ('keys',
        "A phone's two microphones time each keystroke closely enough to recover what was typed, with no training data.",
        'The time difference of arrival at the two microphones places each keystroke to within millimeters, and sound features '
        'separate nearby keys. The first guess was right for 85.5% of keystrokes at 48 kHz and 94.2% at 192 kHz, so it works '
        'on random passwords too.'),
    'kar2014detection': ('jammer',
        'Roadside monitoring points single out the car carrying a GPS jammer from ordinary traffic.',
        'Cars drive at different speeds, so the group near the jammer keeps changing; intersecting the suspects seen at two '
        'points a few miles apart leaves one car. In highway tests, two points together identified the jamming car in every '
        'pass, and 200 hours of monitoring recorded 2 suspicious incidents on real highways.'),
    'kar2017dissertation': ('cap',
        'The connected car as a networked sensor platform: making vehicle data available while protecting privacy.', None),
    'kar2011performance': ('tower',
        "How a cell should split its subcarriers between users near the tower and users at the edge, so it is fast and fair.",
        'Adapting the split to where users actually are gave about 5% higher throughput × fairness than the best fixed split.'),
    'bai2019patent': ('patent',
        'Telling drivers apart by how they drive, from our driver-identification work with General Motors.', None),
}

MARK = re.compile(r'<svg class="sprite"[^>]*>.*?</svg>\n?|<span class="pthumb[^"]*"[^>]*>.*?</span>|'
                  r'\n?\s*<div class="pw">.*?</div>|<button type="button" class="brief-btn"[^>]*>In brief</button>|'
                  r'\n?\s*<div class="pbrief"[^>]*>.*?</div>|<span class="fthumb[^"]*"[^>]*>.*?</span>', re.S)


def thumb(icon, d, cls='pthumb'):
    return (f'<span class="{cls} d{d}" aria-hidden="true"><svg viewBox="0 0 24 24"><use href="#pi-{icon}"/></svg></span>')


def sprite(used):
    syms = ''.join(f'<symbol id="pi-{k}" viewBox="0 0 24 24">{ICONS[k]}</symbol>' for k in sorted(used))
    return (f'<svg class="sprite" aria-hidden="true" width="0" height="0" focusable="false">{syms}</svg>\n')


def li_dirs(text):
    return {m.group(1): m.group(2) for m in re.finditer(r'<li id="([^"]+)" data-dir="(\d)"', text)}


def doi_keys(pub_text):
    """Map each paper's link (first link in its .pl row) to its key, to tag the Selected papers cards."""
    out = {}
    for m in re.finditer(r'<li id="([^"]+)" data-dir="\d"[^>]*>(.*?)</li>', pub_text, re.S):
        a = re.search(r'<div class="pl"><a href="([^"]+)"', m.group(2))
        if a:
            out.setdefault(html.unescape(a.group(1)), m.group(1))
    return out


def apply_list(s):
    dirs = li_dirs(s)
    used = set()

    def one(m):
        key, body = m.group(1), m.group(3)
        if key not in PAPERS:
            return m.group(0)
        icon, w, b = PAPERS[key]
        used.add(icon)
        body = body.replace('<div class="pt">', thumb(icon, dirs[key]) + '<div class="pt">', 1)
        ind = re.search(r'\n(\s*)<div class="pv">', body)
        pad = ind.group(1) if ind else '      '
        body = re.sub(r'(<div class="pv">.*?</div>)', lambda x: x.group(1) + f'\n{pad}<div class="pw">{html.escape(w, quote=False)}</div>', body, count=1, flags=re.S)
        if b:
            btn = (f'<button type="button" class="brief-btn" aria-expanded="false" aria-controls="brief-{key}">In brief</button>')
            if '<button type="button" class="cite-btn"' in body:
                body = body.replace('<button type="button" class="cite-btn"', btn + '<button type="button" class="cite-btn"', 1)
            else:
                body = re.sub(r'(<div class="pl">.*?)(</div>)', lambda x: x.group(1) + btn + x.group(2), body, count=1, flags=re.S)
            body = re.sub(r'(<div class="pl">.*?</div>)', lambda x: x.group(1) + f'\n{pad}<div class="pbrief" id="brief-{key}" hidden><p>{html.escape(b, quote=False)}</p></div>', body, count=1, flags=re.S)
        return f'<li id="{key}" {m.group(2)}>{body}</li>'

    s = re.sub(r'<li id="([^"]+)" (data-dir="\d"[^>]*)>(.*?)</li>', one, s, flags=re.S)
    return s, used


def apply_feat(s, keys, dirs, used):
    def card(m):
        href = html.unescape(m.group(1))
        key = keys.get(href)
        if not key or key not in PAPERS:
            return m.group(0)
        icon = PAPERS[key][0]
        used.add(icon)
        return m.group(0).replace('<span class="venue">', thumb(icon, dirs[key], 'fthumb') + '<span class="venue">', 1)
    feat = re.search(r'<div class="feat">.*?</div>', s, re.S)
    if not feat:
        return s
    block = re.sub(r'<a href="([^"]+)"><span class="venue">', card, feat.group(0))
    return s[:feat.start()] + block + s[feat.end():]


def render(name, pub_clean):
    path = os.path.join(SITE, name)
    s = MARK.sub('', open(path, encoding='utf-8').read())
    used = set()
    if name == 'publications.html':
        s, used = apply_list(s)
    s = apply_feat(s, doi_keys(pub_clean), li_dirs(pub_clean), used)
    if used:
        s = s.replace('<main id="main">\n', '<main id="main">\n' + sprite(used), 1)
    return s


def main(check=False):
    pub_clean = MARK.sub('', open(os.path.join(SITE, 'publications.html'), encoding='utf-8').read())
    missing = set(li_dirs(pub_clean)) - set(PAPERS)
    if missing:
        print('pubviz: no picture or takeaway yet for: ' + ', '.join(sorted(missing)) + ' (add them to PAPERS)')
    stale = []
    for name in ('publications.html', 'index.html'):
        path = os.path.join(SITE, name)
        new = render(name, pub_clean)
        if open(path, encoding='utf-8').read() != new:
            stale.append(name)
            if not check:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new)
    print('pubviz: ' + (('out of date: ' if check else 'updated: ') + ', '.join(stale) if stale else 'up to date'))
    return 1 if (check and stale) else 0


if __name__ == '__main__':
    sys.exit(main(check='--check' in sys.argv))
