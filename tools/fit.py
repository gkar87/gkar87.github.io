"""Is this project for you? A short fit card on every open project page (Dec 2026).

build_projects.py puts section(slug) at the top of each open project's body and
uses chips(slug) in the page hero; tools/joinfit.py writes line(slug) into each
card on join.html. Edit the facts here.

Every fact below restates what the project page already says: its starter code,
its "Real data" line, its skills, milestones, approach and safety notes. Nothing
here is a new claim about results, funding or people.

slug: (before you start, kit you need, data, people and safety or None,
       good fit if you enjoy..., hero chip for kit, hero chip for data)
"""
import html

LAPTOP = 'A laptop is enough'

FIT = {
 # ---- connected vehicles
 'planned-gnss': (
    'Python and NumPy. The Kalman filter and the alarm test are learned in the project.',
    'A laptop. A phone and an embedded board come in later, to time the detector in real time.',
    'Public driving logs (comma2k19). Every spoofing attack is simulated in recorded data.',
    'Transmitting on GPS frequencies is illegal and is never part of the project.',
    'cars, GPS and sensor data, and checking one signal against another',
    LAPTOP + ' to start', 'Public data'),
 'planned-can': (
    'Python and pandas, and a Linux terminal for the virtual-bus step.',
    'A laptop running Linux (or a Linux virtual machine). A Raspberry Pi-class board later, to time the detector.',
    'Public in-vehicle captures (HCRL Car-Hacking, then ROAD).',
    None,
    'cars, embedded systems and time-series data',
    LAPTOP + ' to start', 'Public data'),
 'planned-v2x': (
    'Python and pandas, and the basic physics of position, speed and heading.',
    'A laptop for the traffic simulation. An embedded board later, to profile each detector.',
    'Public misbehavior logs (VeReMi and VeReMi Extension), plus simulated traffic.',
    None,
    'vehicles that talk to each other, simulation and plausibility checks',
    LAPTOP + ' to start', 'Public data'),
 'planned-vprivacy': (
    'Python and pandas. Map data and differential privacy are learned in the project.',
    'A laptop. A small board later, to run the protection on a stream of points.',
    'Public GPS trajectories (GeoLife).',
    None,
    'privacy, maps and data you can see on a screen',
    LAPTOP + ' to start', 'Public data'),
 'planned-ev': (
    'Python and pandas, and some time-series basics.',
    'A laptop. Charging stations and the grid are simulated.',
    'Public charging sessions (ACN-Data) on standard distribution test feeders.',
    'All attacks run in simulation or an isolated lab test bed, never on real chargers or grids.',
    'energy systems, simulation and anomaly detection',
    LAPTOP, 'Public data and simulation'),
 'planned-xai-signs': (
    'Python, and a first deep-learning course or some PyTorch.',
    'A laptop runs the starter. A GPU speeds up training the image classifier.',
    'Public traffic-sign images (GTSRB).',
    None,
    'images, heat maps and seeing what a model really looks at',
    LAPTOP + ' to start', 'Public data'),
 'planned-xai-driver': (
    'Python, pandas and scikit-learn.',
    'A laptop.',
    'Public in-car data (HCRL driving dataset: ten drivers, 51 signals).',
    'Public data only. No one\'s driving is recorded without their written consent.',
    'cars, privacy and explaining a model\'s decisions',
    LAPTOP, 'Public data'),
 'planned-dashcam': (
    'Python and PyTorch. An introduction to computer vision helps.',
    'A computer with a GPU (or lab GPU time) to run detectors on video, and a Jetson-class board for the real-time milestone.',
    'Public driving videos (BDD100K).',
    None,
    'video, object detection and tracking',
    'Needs a GPU', 'Public data'),
 'planned-fewshot': (
    'Python and PyTorch, and having trained at least one neural network.',
    'A GPU for fine-tuning detectors. The starter\'s simulation runs on a laptop.',
    'Public detection sets (Roboflow100-VL, BDD100K), plus your own photos of rare objects.',
    None,
    'computer vision and vision-language models',
    'Needs a GPU', 'Public data'),
 'planned-patch': (
    'Python and PyTorch, and the basics of gradient-based optimization.',
    'A GPU to train patches, and a printer for the lab tests.',
    'Public images (COCO) to start; lab photos of volunteers later.',
    'Volunteers are photographed only in the lab, with their written consent.',
    'adversarial attacks, defenses and computer vision',
    'Needs a GPU', 'Public data, then lab photos'),
 # ---- intrusion detection
 'planned-quantum': (
    'Python and linear algebra (vectors and matrices). PennyLane or Qiskit is learned in the project.',
    'A laptop. Circuits run in a simulator first; quantum hardware runs come later.',
    'Public network flows (CIC-IDS2017 or CICIoT2023), reduced to a few features.',
    None,
    'quantum computing, fair experiments and statistics',
    LAPTOP + ' to start', 'Public data'),
 'planned-xai': (
    'Python and scikit-learn.',
    'A laptop.',
    'Public intrusion and malware features (CIC-IDS2017 or CIC-AndMal2020).',
    'The analyst study is small and runs only with IRB approval.',
    'explainable AI, security data and how people use model output',
    LAPTOP, 'Public data'),
 'planned-federated': (
    'Python and some PyTorch.',
    'A laptop simulates many sites. Gateway-class boards come in later for profiling.',
    'Public IoT flows (CICIoT2023 or TON_IoT), then the same experiment in Flower.',
    None,
    'distributed learning, IoT and robustness',
    LAPTOP + ' to start', 'Public data'),
 'planned-adversarial': (
    'Python and scikit-learn. Knowing how network flows are built helps.',
    'A laptop.',
    'Public network flows (CIC-IDS2017).',
    None,
    'attacking models, network traffic and careful measurement',
    LAPTOP, 'Public data'),
 'planned-tinyml': (
    'Python, and some C or the willingness to learn it for the microcontroller.',
    'A laptop and a microcontroller board.',
    'Public IoT network data (TON_IoT).',
    None,
    'embedded systems, small models and measuring energy',
    'Needs a microcontroller board', 'Public data'),
 'planned-xai-malware': (
    'Python and some PyTorch.',
    'A laptop. A GPU helps for the larger MalNet check.',
    'Public malware images (Malimg, then MalNet).',
    'The project works from public malware images, and safe handling of malware data is one of the skills you learn.',
    'malware, images and explaining what a classifier uses',
    LAPTOP + ' to start', 'Public data'),
 'planned-xai-quantum': (
    'Python and NumPy, and linear algebra.',
    'A laptop. Circuits run in simulation, then under a hardware noise model or on IBM Quantum.',
    'The iris data that ships with scikit-learn, then a small security dataset.',
    None,
    'quantum circuits and Shapley values',
    LAPTOP, 'Public data'),
 # ---- IoT device identity
 'planned-benchmark': (
    'Python, pandas and scikit-learn.',
    'A laptop. Router-class hardware comes in at the end, to time the final model.',
    'Public IoT flows (CICIoT2023 or TON_IoT).',
    None,
    'finding flaws in data and making results others can trust',
    LAPTOP + ' to start', 'Public data'),
 'planned-encrypted': (
    'Python and scikit-learn. Wireshark basics help.',
    'A laptop.',
    'Public encrypted traffic (ISCX VPN-nonVPN).',
    None,
    'network traffic, privacy and feature selection',
    LAPTOP, 'Public data'),
 'planned-rf': (
    'Python, and signal basics such as sampling and frequency.',
    'A laptop for the public recordings. Software-defined radios to record your own.',
    'Public radio recordings (ORACLE), or bursts you record with GNU Radio.',
    'Collecting labeled signals needs radio hardware and a careful setup.',
    'radios, signals and deep learning',
    LAPTOP + ' to start', 'Public data'),
 'planned-pqc': (
    'Some C, or the willingness to learn it, and Python for analysis.',
    'A Raspberry Pi first, then a microcontroller, and an energy meter.',
    'Your own measurements on boards in the lab.',
    None,
    'cryptography, embedded boards and careful measurement',
    'Needs lab boards', 'Your own measurements'),
 'planned-blockchain': (
    'Python, and JavaScript or Go for smart contracts (or the willingness to learn one).',
    'A laptop runs a test ledger. Fog-class hardware and an IoT test bed come in for load tests.',
    'Public IoT traffic (CICIoT2023) or traffic you capture yourself.',
    None,
    'distributed systems, IoT devices and threat modeling',
    LAPTOP + ' to start', 'Public data'),
 'planned-xai-iot': (
    'Python and scikit-learn.',
    'A laptop.',
    'Public smart-home traffic (UNSW IoT traces).',
    None,
    'networks, smart-home devices and explaining a model',
    LAPTOP, 'Public data'),
 # ---- side channels and applied AI
 'planned-acoustic': (
    'Python and NumPy, and signal basics.',
    'A laptop, a phone and earbuds for recording.',
    'Your own recordings of a typing session, captured at once by a phone, earbuds and a video call.',
    'Volunteers are recorded only with their consent, under an IRB-approved protocol, and findings are disclosed responsibly.',
    'audio, privacy and attacks you can hear',
    'A laptop, phone and earbuds', 'Your own recordings'),
 'planned-rag': (
    'Python. Having called a language-model API, or used LangChain or LlamaIndex, helps.',
    'A laptop, with access to a language-model API or a small open model.',
    'A local copy of public university pages, in a sandbox.',
    'All testing happens on the sandbox copy, never on the live chatbot.',
    'language models, search and red-teaming',
    LAPTOP, 'Public pages, sandboxed'),
 'planned-llmsoc': (
    'Python and pandas.',
    'A laptop, with access to a language-model API or an open model.',
    'Public security data (Boss of the SOC v3), plus alerts you label by hand.',
    None,
    'security operations, language models and evaluation',
    LAPTOP, 'Public data'),
 'planned-xai-phishing': (
    'Python and scikit-learn.',
    'A laptop.',
    'Public phishing URLs (PhiUSIIL, 235,795 URLs).',
    None,
    'web security, data auditing and explaining a model',
    LAPTOP, 'Public data'),
 'planned-xai-spam': (
    'Python and scikit-learn. Hugging Face Transformers is learned in the project.',
    'A laptop. A GPU helps for the transformer filter.',
    'Public SMS messages (SMS Spam Collection, 5,574 messages).',
    None,
    'text, language models and explaining a model',
    LAPTOP, 'Public data'),
 'planned-fairness': (
    'Python and NumPy, and some statistics. The fairness measures are learned in the project.',
    'A laptop.',
    'Public US census survey data (folktables), by state and year.',
    'The data describe real people, so results are written with care for how they could be read.',
    'statistics, careful evaluation and questions about what counts as fair',
    LAPTOP, 'Public data'),
}


def chips(slug):
    """Hero facts for an open project: kit and data, or [] if unknown."""
    if slug not in FIT:
        return []
    return [FIT[slug][5], FIT[slug][6]]


def section(slug):
    """The fit card, as an h2 section, or '' for pages without an entry."""
    if slug not in FIT:
        return ''
    need, kit, data, people, like, _, _ = FIT[slug]
    rows = [('Before you start', need), ('What you need', kit), ('Data', data)]
    if people:
        rows.append(('Safety and ethics', people))
    dl = ''.join(f'<div><dt>{t}</dt><dd>{html.escape(v)}</dd></div>' for t, v in rows)
    return (f'<section class="fit">\n<h2>Is this project for you?</h2>\n'
            f'<p class="fit-like">A good fit if you enjoy {html.escape(like)}. '
            f'No research experience is needed: the first month below is a step-by-step plan.</p>\n'
            f'<dl class="fitgrid">{dl}</dl>\n</section>\n')


def line(slug):
    """One short line for the project's card on join.html."""
    if slug not in FIT:
        return ''
    return f'{FIT[slug][5]} · {FIT[slug][6]}'
