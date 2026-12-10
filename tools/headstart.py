# "Head start" for every open project (Nov 28, 2026): milestones for one semester, starter
# code that runs, the first open questions, and recent papers.
#
# Every paper below was checked on the web on Nov 28, 2026. Starter scripts live in
# research/code/ and were run on their built-in synthetic samples only (the quantum
# explainability starter runs on the iris data that ships with scikit-learn). No results
# are claimed anywhere: the starters check a setup, they do not answer a research question.

import html
import re

E = html.escape
PHASES = ('Weeks 1–2', 'Weeks 3–6', 'Weeks 7–10', 'Weeks 11–15')
WK = (2, 6, 10, 15)

# ---------------------------------------------------------------- recent papers (verified)
REF = {
 'zelinka': ('Deep sequence-to-sequence models for GNSS spoofing detection', 'Zelinka, Kost, Hrúz', 'arXiv preprint, 2025', 'https://arxiv.org/abs/2510.19890', 'A learned detector to compare against a physics-based one.'),
 'lanvin': ('Errors in the CICIDS2017 dataset and the significant differences in detection performances it makes', 'M. Lanvin, P.-F. Gimenez, Y. Han, F. Majorczyk, L. Mé, É. Totel', 'CRiSIS 2022 (LNCS, 2023)', 'https://doi.org/10.1007/978-3-031-31108-6_2', 'Shows how dataset errors alone change reported accuracy.'),
 'sugar': ('The sweet danger of sugar: debunking representation learning for encrypted traffic classification', 'Zhao, Dettori, Boffa, Vassio, Mellia', 'ACM SIGCOMM, 2025', 'https://doi.org/10.1145/3718958.3750498', 'Strong reported results that fall apart under honest splits.'),
 'gillani': ('How quantum is the advantage? A fair, calibration- and noise-aware benchmark and attribution audit of quantum machine learning for network intrusion detection', 'Gillani, Baig, Shah, Ali, Siddiqui', 'arXiv preprint, 2026', 'https://arxiv.org/abs/2608.18155', 'The same question this project asks, posed this year.'),
 'noppel': ('SoK: Explainable machine learning in adversarial environments', 'Noppel, Wressnegger', 'IEEE Symposium on Security and Privacy, 2024', 'https://oaklandsok.github.io/papers/noppel2024.pdf', 'How explanations themselves can be attacked or fooled.'),
 'adebayo': ('Sanity checks for saliency maps', 'J. Adebayo, J. Gilmer, M. Muelly, I. Goodfellow, M. Hardt, B. Kim', 'NeurIPS, 2018', 'https://arxiv.org/abs/1810.03292', 'A simple test every explanation should pass: it must change when the model does.'),
 'road': ('A comprehensive guide to CAN IDS data and introduction of the ROAD dataset', 'Verma et al.', 'PLOS ONE, 2024', 'https://doi.org/10.1371/journal.pone.0296879', 'Why older CAN datasets mislead, and a more realistic one.'),
 'vidconf': ('Deep learning enabled keystroke eavesdropping attack over videoconferencing platforms', 'Wang, Liu, Li', 'IEEE INFOCOM Workshops, 2023', 'https://doi.org/10.1109/INFOCOMWKSHPS57453.2023.10225861', 'Keystrokes recovered through a video call, the setting this project measures.'),
 'badrag': ('BadRAG: Identifying vulnerabilities in retrieval augmented generation of large language models', 'Xue, Zheng, Hu, Liu, Chen, Lou', 'arXiv preprint, 2024', 'https://arxiv.org/abs/2406.00083', 'Poisoned passages that trigger on chosen questions.'),
 'trustrag': ('TrustRAG: Enhancing robustness and trustworthiness in retrieval-augmented generation', 'Zhou, Lee, Zhan, Chen, Li, Wang, Haddadi, Yilmaz', 'arXiv preprint, 2025', 'https://arxiv.org/abs/2501.00879', 'A defense to test against the attacks you build.'),
 'tinyfl': ('Reliable federated TinyML deployment for IoT security', 'Park, Bae, Ramachandran Prabhu, Saha, Li', 'arXiv preprint, 2026', 'https://arxiv.org/abs/2609.27202', 'Recent work on keeping tiny on-device detectors up to date.'),
 'fitz': ('Constrained device performance benchmarking with the implementation of post-quantum cryptography', 'G. Fitzgibbon, C. Ottaviani', 'Cryptography, 2024', 'https://doi.org/10.3390/cryptography8020021', 'Measured post-quantum costs on small boards.'),
 'gillot': ('Testing TLS 1.3 post-quantum cryptography on constrained devices and microcontrollers', 'Gillot, Buchanan, Turino', 'arXiv preprint, 2026', 'https://arxiv.org/abs/2610.27766', 'Post-quantum handshakes inside a real protocol on microcontrollers.'),
 'mershad': ('Lightweight blockchain solutions: taxonomy, research progress, and comprehensive review', 'Mershad, Cheikhrouhou', 'Internet of Things, 2023', 'https://doi.org/10.1016/j.iot.2023.100984', 'Which ledger designs fit small devices.'),
 'fedrev': ('Intrusion detection based on federated learning: a systematic review', 'Hernández-Ramos et al.', 'arXiv preprint, 2023', 'https://arxiv.org/abs/2308.09522', 'A map of federated intrusion detection and its open problems.'),
 'debicha': ('Review on the feasibility of adversarial evasion attacks and defenses for network intrusion detection systems', 'Debicha, Cochez, Kenaza, Debatty, Dricot, Mees', 'arXiv preprint, 2023', 'https://arxiv.org/abs/2303.07003', 'Which published evasion attacks would work on real traffic.'),
 'reshape': ('I still see you: why existing IoT traffic reshaping fails', 'Wang, Yu, Li, Chen', 'EWSN, 2024', 'https://arxiv.org/abs/2406.10358', 'Why padding and shaping defenses leak more than expected.'),
 'misb': ('A survey on machine learning-based misbehavior detection systems for 5G and beyond vehicular networks', 'A. Boualouache, T. Engel', 'arXiv preprint, 2022', 'https://arxiv.org/abs/2201.10500', 'The detectors to compare against, in one survey.'),
 'tul': ('Investigating vulnerabilities of GPS trip data to trajectory-user linking attacks', 'Ströbl, Kapp', 'arXiv preprint, 2025', 'https://arxiv.org/abs/2502.08217', 'How trips are linked back to people today.'),
 'ocpp': ('OCPP in the spotlight: threats and countermeasures for electric vehicle charging infrastructures 4.0', 'C. Alcaraz, J. Cumplido, A. Triviño', 'International Journal of Information Security, 2023', 'https://doi.org/10.1007/s10207-023-00698-8', 'Threats to the charger protocol, one by one.'),
 'lora': ('Towards scalable and channel-robust radio frequency fingerprint identification for LoRa', 'Shen, Zhang, Marshall, Cavallaro', 'IEEE Transactions on Information Forensics and Security, 2022', 'https://arxiv.org/abs/2107.02867', 'How to keep the channel out of a radio fingerprint.'),
 'cortex': ('CORTEX: Collaborative LLM agents for high-stakes alert triage', 'Wei, Tay, Liu, Pan, Luo, Zhu, Jordan', 'arXiv preprint, 2025', 'https://arxiv.org/abs/2510.00311', 'A recent language-model triage design to measure against.'),
 # explainability projects
 'lime': ('"Why should I trust you?" Explaining the predictions of any classifier', 'M. T. Ribeiro, S. Singh, C. Guestrin', 'ACM SIGKDD (KDD), 2016', 'https://doi.org/10.1145/2939672.2939778', 'LIME: explain one prediction by fitting a simple model around it.'),
 'shap': ('A unified approach to interpreting model predictions', 'S. M. Lundberg, S.-I. Lee', 'NeurIPS (NIPS), 2017', 'https://arxiv.org/abs/1705.07874', 'SHAP: feature contributions grounded in Shapley values.'),
 'gradcam': ('Grad-CAM: visual explanations from deep networks via gradient-based localization', 'R. R. Selvaraju et al.', 'IEEE ICCV, 2017', 'https://arxiv.org/abs/1610.02391', 'The heat-map method most image papers use.'),
 'gtsrb': ('Man vs. computer: benchmarking machine learning algorithms for traffic sign recognition', 'J. Stallkamp, M. Schlipsing, J. Salmen, C. Igel', 'Neural Networks, 2012', 'https://doi.org/10.1016/j.neunet.2012.02.016', 'The German traffic sign benchmark (GTSRB) this project uses.'),
 'eykholt': ('Robust physical-world attacks on deep learning visual classification', 'K. Eykholt et al.', 'IEEE CVPR, 2018', 'https://arxiv.org/abs/1707.08945', 'Stickers on a stop sign that fool a classifier.'),
 'kwak': ('Know your master: driver profiling-based anti-theft method', 'B. I. Kwak, J. Woo, H. K. Kim', 'PST, 2016', 'https://doi.org/10.1109/PST.2016.7906929', 'The driving dataset this project uses, and its first driver classifier.'),
 'enev': ('Automobile driver fingerprinting', 'M. Enev, A. Takakuwa, K. Koscher, T. Kohno', 'Proceedings on Privacy Enhancing Technologies, 2016', 'https://doi.org/10.1515/popets-2015-0029', 'How few signals it takes to tell drivers apart, and why that is a privacy risk.'),
 'phiusiil': ('PhiUSIIL: A diverse security profile empowered phishing URL detection framework based on similarity index and incremental learning', 'Prasad, Chandra', 'Computers &amp; Security, 2024', 'https://doi.org/10.1016/j.cose.2023.103545', 'The phishing URL dataset this project uses.'),
 'malimg': ('Malware images: visualization and automatic classification', 'L. Nataraj, S. Karthikeyan, G. Jacob, B. S. Manjunath', 'VizSec, 2011', 'https://sigport.org/documents/malware-images-visualization-and-automatic-classification', 'The idea of drawing a program as an image, and the Malimg families.'),
 'malnet': ('MalNet: A large-scale image database of malicious software', 'S. Freitas, R. Duggal, D. H. Chau', 'ACM CIKM, 2022', 'https://arxiv.org/abs/2102.01072', 'A much larger image dataset, for checking that findings carry over.'),
 'sms': ('Contributions to the study of SMS spam filtering: new collection and results', 'T. A. Almeida, J. M. Gómez Hidalgo, A. Yamakami', 'ACM DocEng, 2011', 'https://doi.org/10.1145/2034691.2034742', 'The SMS spam collection this project uses.'),
 'ig': ('Axiomatic attribution for deep networks', 'M. Sundararajan, A. Taly, Q. Yan', 'ICML, 2017', 'https://arxiv.org/abs/1703.01365', 'Integrated gradients, the method to try once you move to a neural model.'),
 'attn': ('Attention is not explanation', 'S. Jain, B. C. Wallace', 'NAACL, 2019', 'https://aclanthology.org/N19-1357/', 'Why attention weights are not a safe shortcut to an explanation.'),
 'sentinel': ('IoT Sentinel: automated device-type identification for security enforcement in IoT', 'M. Miettinen, S. Marchal, I. Hafeez, N. Asokan, A.-R. Sadeghi, S. Tarkoma', 'IEEE ICDCS, 2017', 'https://doi.org/10.1109/ICDCS.2017.283', 'Device identification from the first packets a device sends.'),
 'unsw': ('Classifying IoT devices in smart environments using network traffic characteristics', 'A. Sivanathan et al.', 'IEEE Transactions on Mobile Computing, 2019', 'https://www2.ee.unsw.edu.au/~hhabibi/pubs/jrnl/19TMC.pdf', 'The UNSW traces this project uses, and the features they found useful.'),
 'qshap': ('Explaining quantum circuits with Shapley values: towards explainable quantum machine learning', 'R. Heese, T. Gerlach, S. Mücke, S. Müller, M. Jakobs, N. Piatkowski', 'Quantum Machine Intelligence, 2025', 'https://doi.org/10.1007/s42484-025-00254-8', 'Gate-level Shapley values, the method the starter re-implements.'),
 'qxai': ('Opportunities and limitations of explaining quantum machine learning', 'Gil-Fuster, Naujoks, Montavon, Wiegand, Samek, Eisert', 'arXiv preprint, 2024', 'https://arxiv.org/abs/2412.14753', 'What explanation methods can and cannot say about quantum models.'),
 # recent explainability work, added Dec 10, 2026: each paper's own page was opened on the web that day
 'alquliti25': ('Evaluating explanation quality in X-IDS using feature alignment metrics', 'M. Alquliti, E. Karafili, B. Kang', 'arXiv preprint, 2025', 'https://arxiv.org/abs/2505.08006', 'Scores intrusion-detector explanations by whether they point at the features experts link to each attack, not only by fidelity.'),
 'kalakoti25': ('Evaluating explainable AI for deep learning-based network intrusion detection system alert classification', 'R. Kalakoti, R. Vaarandi, H. Bahşi, S. Nõmm', 'arXiv preprint, 2025', 'https://arxiv.org/abs/2506.07882', 'LIME, SHAP, integrated gradients and DeepLIFT compared on real campus alerts, with faithfulness and robustness scores you can reuse.'),
 'khan24': ('Exploring explainable artificial intelligence techniques for interpretable neural networks in traffic sign recognition systems', 'M. A. Khan, H. Park', 'Electronics, 2024', 'https://doi.org/10.3390/electronics13020306', 'LIME and Grad-CAM on a GTSRB sign classifier: a baseline for the heat maps you will draw.'),
 'taimeskhanov24': ('CAM-based methods can see through walls', 'M. Taimeskhanov, R. Sicre, D. Garreau', 'ECML PKDD, 2024', 'https://arxiv.org/abs/2404.01964', 'Grad-CAM can light up parts of an image the model never saw, which is why the sanity checks matter.'),
 'kidmose25': ('A critical roadmap to driver authentication via CAN bus: dataset review, introduction of the Kidmose CANid Dataset (KCID), and proof of concept', 'B. E. Kidmose, A. B. Kidmose, C. C. Zou', 'arXiv preprint, 2025', 'https://arxiv.org/abs/2510.25856', 'Reviews the public driver datasets, this one included: one fixed route, decoded OBD-II signals at 1 Hz. Know these limits before you trust an explanation.'),
 'fanan25': ('Continual learning for behavior-based driver identification', 'M. Fanan, D. Dalle Pezze, E. Efatinasab, R. Carli, M. Rampazzo, G. A. Susto', 'Engineering Applications of Artificial Intelligence, 2025', 'https://doi.org/10.1016/j.engappai.2025.110459', 'Driving habits drift over time on the same dataset, a reason to split by time and to check whether explanations drift too.'),
 'mia24': ('Can features for phishing URL detection be trusted across diverse datasets? A case study with explainable AI', 'M. Mia, D. Derakhshan, M. M. A. Pritom', 'arXiv preprint, 2024', 'https://arxiv.org/abs/2411.09813', 'Accuracy falls to near chance across datasets, and SHAP shows the same feature pushing in opposite directions.'),
 'butt26': ('Does phishing detection transfer? A cross-dataset audit of lexical URL classifiers, dataset artifacts and calibrated abstention', 'A. U. R. Butt, M. Asif, M. Waris, A. M. Talib, S. Alshuhri, A. Alomran', 'International Journal of Advanced Computer Science and Applications, 2026', 'https://thesai.org/Downloads/Volume17No11/Paper_97-Does_Phishing_Detection_Transfer_A_Cross_Dataset_Audit.pdf', 'Finds a template in PhiUSIIL\'s legitimate URLs that models learn as a shortcut: the kind of flaw your shortcut check should catch.'),
 'brosolo25': ('Through the static: demystifying malware visualization via explainability', 'M. Brosolo, V. Puthuvath, M. Conti', 'arXiv preprint, 2025', 'https://arxiv.org/abs/2503.02441', 'Class activation maps trace malware-image classifiers to headers, resources and high-entropy regions, the question this project asks.'),
 'nazim25': ('Advancing malware imagery classification with explainable deep learning: a state-of-the-art approach using SHAP, LIME and Grad-CAM', 'S. Nazim, M. M. Alam, S. S. Rizvi, J. C. Mustapha, S. S. Hussain, M. M. Suud', 'PLOS ONE, 2025', 'https://doi.org/10.1371/journal.pone.0318542', 'Three explanation methods on Malimg images, a recent baseline to compare your maps with.'),
 'rassam26': ('Analysis of robustness and interpretability of multinomial naïve Bayes and tiny text CNN models for SMS spam detection under adversarial attacks', 'M. A. Rassam, R. Shaddad', 'Information, 2026', 'https://doi.org/10.3390/info17050408', 'Filler-word attacks on the same SMS collection, and how LIME and saliency shift when they work.'),
 'smishx25': ('Can you walk me through it? Explainable SMS phishing detection using LLM-based agents', 'Y. Wang, H. Zhai, C. Wang, Q. Hao, N. A. Cohen, R. Foulger, J. A. Handler, G. Wang', 'USENIX SOUPS, 2025', 'https://www.usenix.org/system/files/soups2025-wang.pdf', 'A user study of whether explanations help people judge suspicious texts, the reader\'s side of this project.'),
 'maali25': ('Evaluating machine learning-based IoT device identification models for security applications', 'E. Maali, O. Alrawi, J. McCann', 'NDSS Symposium, 2025', 'https://www.ndss-symposium.org/wp-content/uploads/2025-118-paper.pdf', 'Ten device classifiers re-run under shifts in time, place and traffic, with SHAP showing which features stop working.'),
 'white25': ('Component based quantum machine learning explainability', 'B. White, K. Guha', 'arXiv preprint, 2025', 'https://arxiv.org/abs/2506.12378', 'Explains a variational quantum classifier part by part (feature map, ansatz, optimizer) with SHAP and ALE.'),
 'quxai25': ('QuXAI: explainers for hybrid quantum machine learning models', 'S. Barua, M. Rahman, S. Khaled, M. J. Sadek, R. Islam, S. Siddique', 'arXiv preprint, 2025', 'https://arxiv.org/abs/2505.10167', 'Feature importance for hybrid quantum models, a different angle from gate-level values.'),
}

# ---------------------------------------------------------------- per project
# code: what the starter does (one or two sentences); data: what to run it on.
# ms: four (short name, deliverable, done when) for weeks 1-2, 3-6, 7-10, 11-15.
HS = {
 'planned-gnss': dict(
  recent=['zelinka'],
  code='Rebuilds the car\'s path from wheel speed and yaw rate, compares it with each GPS fix window by window, and raises an alarm with a CUSUM test. Includes a slow-drift spoofing attack to test against.',
  data='comma2k19 drives, exported to a CSV of time, position, speed and yaw rate.',
  ms=[('Baseline', 'The starter running on three real comma2k19 drives, with plots of GPS against dead reckoning.', 'the two paths overlay closely on every clean drive.'),
      ('Attack set', 'Jump, slow-drift and road-following attacks injected into the drives, with the true start time of each.', 'one script regenerates every attacked drive from a seed.'),
      ('Detector', 'Detection delay and false alarms per attack, for the CUSUM detector and one learned model.', 'a table and one ROC-style chart per attack type, with the slow drift included.'),
      ('Paper draft', 'A workshop-length paper and the released code and attacked drives.', 'every figure regenerates with one command and the draft is ready for my review.')]),
 'planned-benchmark': dict(
  recent=['lanvin', 'sugar'],
  code='Trains a classifier with a random split and with a split by capture, and flags features that predict the capture better than the attack: the usual shortcut suspects.',
  data='CICIoT2023 or TON_IoT flows, with a column that says which capture each flow came from.',
  ms=[('Reproduce', 'One published-style pipeline reproduced on CICIoT2023 with a random split.', 'your accuracy is within a few points of what the paper reports.'),
      ('Audit', 'The shortcut audit run on two datasets, with every flagged field explained.', 'each flagged field has a one-line reason it leaks (an address, a time, a tool artifact).'),
      ('Honest splits', 'Accuracy under time, network and device splits for three pipelines.', 'one table shows the drop from random to honest splits for each pipeline.'),
      ('Paper draft', 'A paper draft, the audit tool and a short checklist for dataset builders.', 'someone else can run the audit on a new dataset from the README alone.')]),
 'planned-quantum': dict(
  recent=['gillani'],
  code='Trains a small variational quantum classifier in PennyLane and a classical network with the same number of parameters, over several seeds, and reports both with confidence intervals.',
  data='CIC-IDS2017 or CICIoT2023 flows, reduced to a few features.',
  ms=[('Reproduce', 'One result from our EPJ Quantum Technology paper reproduced in simulation.', 'your number falls inside the spread the paper reports.'),
      ('Twins', 'Quantum and classical twins with matched parameters and tuning budget, ten seeds each.', 'a chart shows both with confidence intervals on two datasets.'),
      ('Sweep and noise', 'Encoding, depth and qubit sweeps, then the best setting under a hardware noise model.', 'you can say which settings matter and how much noise costs.'),
      ('Paper draft', 'A paper draft with the comparison protocol, whatever the answer turns out to be.', 'the draft states plainly where, if anywhere, the quantum layer helped.')]),
 'planned-xai': dict(
  recent=['noppel', 'alquliti25', 'kalakoti25'],
  code='Trains a detector, explains alerts with occlusion and SHAP, and runs a deletion test: if an explanation is faithful, removing its top features should hurt the model more than removing random ones.',
  data='CIC-AndMal2020 or CIC-IDS2017 features.',
  ms=[('Explain', 'A malware or intrusion detector with two explanation methods on twenty alerts.', 'each alert has two saved feature rankings.'),
      ('Faithfulness', 'Deletion tests and sanity checks for every method on two detectors.', 'one chart per method shows ranked against random deletion.'),
      ('Shortcut hunt', 'A planted artifact in the training data, and which methods find it.', 'you can say which method caught the planted shortcut and how often.'),
      ('Paper draft', 'A paper draft and the test suite as a small library.', 'the suite runs on a new model and dataset with one command.')]),
 'planned-can': dict(
  recent=['road'],
  code='Learns the normal period of every CAN identifier and flags frames that arrive much too early, then reports detection and false alarms per attack type.',
  data='HCRL Car-Hacking or ROAD captures, converted to time, identifier and label.',
  ms=[('Timing baseline', 'The timing detector run on HCRL Car-Hacking, with results per attack type.', 'one table covers flooding, fuzzing and spoofing.'),
      ('Harder data', 'The same detector and one learned model on ROAD, where attacks are stealthier.', 'you can explain each attack the timing detector misses.'),
      ('Cross-car', 'Train on one vehicle or capture, test on another, and a gateway-sized model.', 'a table shows how much accuracy survives the move, with memory and time per frame.'),
      ('Paper draft', 'A paper draft and a replay demo on a virtual CAN bus.', 'the demo replays an attack live and the detector flags it.')]),
 'planned-acoustic': dict(
  recent=['vidconf'],
  code='Finds keystrokes in a recording, cuts a window around each one, and trains a classifier on the sound of each key. Includes a call-pipeline imitation (band limit, noise gate) to see what survives.',
  data='Your own recordings: one typing session captured at once by a phone, earbuds and a video call.',
  ms=[('Recordings', 'A small labeled set: the same typing captured by phone, earbuds and one call app.', 'every key press is labeled and the three recordings line up in time.'),
      ('Attack', 'Keystroke classification accuracy on each device and call app.', 'one table compares the phone with each pipeline.'),
      ('Why it leaks', 'Which pipeline stages (compression, noise suppression, echo cancelling) remove the clues.', 'you can switch one stage on and off and show the change.'),
      ('Defenses and draft', 'Two cheap defenses with their cost to call quality, and a paper draft.', 'the draft reports leakage and quality side by side for each defense.')]),
 'planned-rag': dict(
  recent=['badrag', 'trustrag'],
  code='Builds a tiny retrieval chatbot over sample pages, plants a poisoned page, and shows when it gets retrieved, with a simple guard that drops instruction-like passages.',
  data='A copy of public university pages in a local sandbox. Never the live chatbot.',
  ms=[('Sandbox', 'A local copy of the chatbot pipeline over a snapshot of public pages.', 'it answers twenty test questions with citations.'),
      ('Attack suite', 'Planted pages and crafted questions for wrong answers, leaked instructions and hidden commands.', 'each attack has a success rate over repeated runs.'),
      ('Defenses', 'Filtering, citation checks and a second-model checker, each measured against the suite.', 'a table shows attack success and answer quality for each defense.'),
      ('Paper draft', 'A paper draft and the red-team test set.', 'the test set runs against another chatbot with a config change only.')]),
 'planned-tinyml': dict(
  recent=['tinyfl'],
  code='Trains a small network on packet-header features, quantizes it to 8-bit integers, and compares accuracy and size before and after.',
  data='TON_IoT network data.',
  ms=[('Baseline', 'A full-size detector and the 8-bit version, with accuracy and size for both.', 'you know how much accuracy quantization alone costs.'),
      ('Compress', 'Feature selection, pruning and three model families, accuracy per kilobyte.', 'one chart plots accuracy against model size for every family.'),
      ('On the board', 'The best two models running on a microcontroller, with latency and energy measured.', 'the board classifies replayed traffic and you have per-packet timings.'),
      ('Paper draft', 'A paper draft and the deployable models.', 'someone else can flash the board from the README.')]),
 'planned-pqc': dict(
  recent=['fitz', 'gillot'],
  code='Times a classical X25519 key exchange and, when liboqs-python is installed, ML-KEM key exchange, and reports bytes on the wire for each.',
  data='Your own measurements on boards in the lab (Raspberry Pi first, then a microcontroller).',
  ms=[('Desk numbers', 'Classical and post-quantum key exchange timed on a laptop and a Raspberry Pi.', 'a table gives time and bytes for each, with repeated runs.'),
      ('In a protocol', 'ML-KEM inside TLS or MQTT over TLS on the Pi, alone and in hybrid mode.', 'a handshake completes and you have its time, memory and bytes.'),
      ('Small boards', 'The same measurements on one microcontroller, plus energy, and a check of traffic-based tools.', 'you can say which boards can move now and which cannot.'),
      ('Paper draft', 'A paper draft and the measurement scripts.', 'every number in the draft regenerates from the scripts.')]),
 'planned-blockchain': dict(
  recent=['mershad'],
  code='A toy append-only ledger that stores each device\'s credential and traffic fingerprint, and checks both when the device reconnects, so a clone with the right key but the wrong behavior is caught.',
  data='CICIoT2023 or your own captured traffic for the fingerprints.',
  ms=[('Design', 'The identity scheme on paper and as the toy ledger, with clone and spoof cases.', 'the toy catches a cloned credential with a wrong fingerprint.'),
      ('Build', 'The scheme on Hyperledger Fabric with one fog node and simulated devices.', 'devices register and are checked end to end.'),
      ('Measure and attack', 'Checks per second as devices grow, and attacks on contracts and gateways.', 'a chart shows where the ledger becomes the bottleneck.'),
      ('Paper draft', 'A paper draft with design rules from the attacks.', 'each design rule points to the attack that motivated it.')]),
 'planned-encrypted': dict(
  recent=['sugar', 'reshape'],
  code='Turns each encrypted flow into size, timing and direction features, names the app, and tests a padding defense to see how much it hides and what it costs in bytes.',
  data='ISCX VPN-nonVPN, one row per packet with a flow id and label.',
  ms=[('Baseline', 'An app classifier on ISCX VPN-nonVPN with an honest split by capture.', 'you report accuracy for random and capture splits.'),
      ('Fewest features', 'The smallest feature set that keeps accuracy, with explanations of what it uses.', 'you can name the five features doing most of the work.'),
      ('Defenses', 'Padding and timing defenses, with accuracy left against bytes and delay added.', 'one chart plots privacy against overhead for each defense.'),
      ('Paper draft', 'A paper draft and the feature pipeline.', 'the pipeline runs on a new capture with one command.')]),
 'planned-v2x': dict(
  recent=['misb'],
  code='Runs plausibility checks on each V2X message (impossible speed, jumps between messages, position off the road) and scores them against labeled attacks.',
  data='VeReMi or VeReMi Extension logs, flattened to CSV.',
  ms=[('Checks', 'Plausibility checks on VeReMi, with detection per attack type.', 'one table gives detection and false alarms per attack.'),
      ('Simulate', 'A SUMO and Veins scenario with roadside sensors and ghost vehicles.', 'the scenario runs and logs messages and sensor views.'),
      ('Fuse', 'Checks combined with roadside and other cars\' views, and the gaps that remain.', 'a map shows where a ghost can still hide.'),
      ('Paper draft', 'A paper draft with run-time figures on embedded hardware.', 'the draft reports detection and per-message time on the target board.')]),
 'planned-vprivacy': dict(
  recent=['tul'],
  code='Guesses each person\'s home from their night-time points, then tests how much noise or grid cloaking it takes to stop the guess, and how much that blurs traffic counts.',
  data='GeoLife GPS trajectories.',
  ms=[('Attack', 'Home-location guesses for GeoLife users, and how many points they need.', 'you report the share of users found within a few hundred meters.'),
      ('Protect', 'Noise, cloaking and trip-end hiding, each at several strengths.', 'one chart shows attack success against protection strength.'),
      ('Utility', 'Traffic counts from protected data compared with the truth.', 'you can name the setting that keeps counts useful and stops the attack.'),
      ('Paper draft', 'A paper draft and an edge-side version of the best protection.', 'the protection runs on a small board on a stream of points.')]),
 'planned-ev': dict(
  recent=['ocpp'],
  code='Builds a charging load profile from sessions, switches many chargers on at once, and checks the voltage along a simple feeder.',
  data='ACN-Data charging sessions.',
  ms=[('Load model', 'Daily load from ACN-Data sessions on a simple feeder model.', 'the normal day stays within voltage limits.'),
      ('Attack', 'Coordinated switching attacks of different sizes and timing on a pandapower test feeder.', 'you can say how many chargers it takes to break a limit.'),
      ('Detect', 'An anomaly detector on session and load data, with time to detect and false alarms.', 'the detector flags each attack before the limit breaks, or you show why it cannot.'),
      ('Paper draft', 'A paper draft with protocol hardening steps.', 'each hardening step is tied to an attack you ran.')]),
 'planned-federated': dict(
  recent=['fedrev'],
  code='Splits data across simulated gateways, trains with federated averaging, adds a poisoned client, and compares mean, median and trimmed-mean aggregation.',
  data='CICIoT2023 or TON_IoT flows, then the same experiment in Flower.',
  ms=[('Baseline', 'Federated and pooled training on CICIoT2023 with even and uneven splits.', 'one chart compares both as sites differ more.'),
      ('Poison', 'Backdoor and label-flip attacks with one to five bad clients.', 'you report how few clients it takes to plant a backdoor.'),
      ('Defend', 'Robust aggregation rules, and what they cost honest but unusual sites.', 'a table shows attack success and honest-site accuracy per rule.'),
      ('Paper draft', 'A paper draft and the experiment in Flower.', 'the Flower run reproduces the main table.')]),
 'planned-adversarial': dict(
  recent=['debicha'],
  code='Trains a detector, then nudges only the features an attacker controls, within limits that keep the traffic valid, and reports how many attacks slip through.',
  data='CIC-IDS2017 flows.',
  ms=[('Detectors', 'Two detectors on CIC-IDS2017, and the list of features an attacker can really change.', 'each feature is marked controllable or not, with a reason.'),
      ('Constrained attack', 'Evasion under those limits, compared with unconstrained attacks.', 'one table shows how much of the reported weakness survives.'),
      ('Defenses', 'Two defenses, against attackers who know about them.', 'a table shows evasion and false alarms before and after.'),
      ('Paper draft', 'A paper draft and the attacked traffic, replayed through a real detector.', 'the replay confirms or contradicts the offline numbers.')]),
 'planned-rf': dict(
  recent=['lora'],
  code='Pulls frequency offset and IQ imbalance features from each burst and names the radio, testing on a different recording session than it trained on.',
  data='ORACLE recordings, or bursts you record with GNU Radio.',
  ms=[('Features', 'Radio identification on ORACLE within one session and across sessions.', 'you report both accuracies side by side.'),
      ('Record', 'Your own recordings of a few low-cost radios over several days and positions.', 'the recordings are labeled by radio, day and position.'),
      ('Channel-robust', 'A model that holds across days and positions, and what it gives up.', 'accuracy across positions is close to accuracy within one.'),
      ('Paper draft', 'A paper draft and a check of RF against traffic fingerprints.', 'the draft shows a clone that passes one check and fails the other.')]),
 'planned-llmsoc': dict(
  recent=['cortex'],
  code='Ranks alerts by rule severity and by a context score (bursts of alerts on the same host), and has a stub where your language-model ranker plugs in.',
  data='Boss of the SOC v3, with twenty or more alerts labeled by hand.',
  ms=[('Labeled alerts', 'Twenty to fifty alerts from Boss of the SOC v3, labeled with ATT&amp;CK techniques.', 'two people agree on every label.'),
      ('Rank', 'Severity, context score and a language model with retrieved context, compared.', 'one chart shows how many incidents each puts in the top five.'),
      ('Check and attack', 'Every claim in the model\'s notes checked against the records, then planted instructions in log fields.', 'you report how often the model is wrong and how often it is steered.'),
      ('Paper draft', 'A paper draft and the labeled alert set.', 'the evaluation runs on a new alert file with one command.')]),
 'planned-xai-signs': dict(
  recent=['gradcam', 'adebayo', 'eykholt'],
  code='Trains a small sign classifier, draws occlusion heat maps of what it looks at, and runs the sanity check: a model trained on shuffled labels should produce different maps.',
  data='GTSRB, the German traffic sign benchmark.',
  ms=[('Heat maps', 'A sign classifier on GTSRB and heat maps for one image of each class.', 'the maps for ten classes are saved and you have looked at every one.'),
      ('Sanity checks', 'Occlusion and Grad-CAM maps on a CNN, with the shuffled-label and random-weights checks.', 'you can say which method passes both checks.'),
      ('Stickers', 'Signs with sticker-like patches, and whether the maps point at the patch.', 'a figure shows the map moving to the patch when the prediction flips, or not.'),
      ('Paper draft', 'A short paper or poster and the notebook.', 'every figure regenerates with one command.')]),
 'planned-xai-driver': dict(
  recent=['kwak', 'enev'],
  code='Cuts drives into one-minute windows, names the driver from each, and shows which signals give each driver away. A privacy check asks how well it works with only what an insurance dongle sees.',
  data='HCRL driving dataset: ten drivers, 51 in-car signals at one sample per second.',
  ms=[('Identify', 'Driver identification on the HCRL data with a split in time.', 'you report accuracy for neighboring and separated windows.'),
      ('Explain', 'Which signals identify each driver, from two explanation methods.', 'a chart per driver shows the top signals, and the methods are compared.'),
      ('Privacy', 'How well drivers are identified from the few signals a dongle or app sees.', 'you can say whether a dongle alone gives drivers away.'),
      ('Paper draft', 'A short paper or poster and the notebook.', 'every figure regenerates with one command.')]),
 'planned-xai-phishing': dict(
  recent=['phiusiil'],
  code='Builds features from the URL text alone, explains single decisions with SHAP, and runs a shortcut check that flags any one feature that alone scores almost perfectly.',
  data='PhiUSIIL phishing URL dataset (235,795 URLs).',
  ms=[('Baseline', 'A phishing detector on PhiUSIIL from the URL text, and one on the ready-made features.', 'you report both accuracies.'),
      ('Shortcuts', 'The shortcut check on all ready-made features, with a reason for each flagged one.', 'every flagged feature has a one-line explanation.'),
      ('Explain', 'SHAP explanations for fifty URLs, compared with what a person would point to.', 'you have a table of agreement between the model\'s reasons and a reader\'s.'),
      ('Paper draft', 'A short paper or poster and the notebook.', 'every figure regenerates with one command.')]),
 'planned-xai-malware': dict(
  recent=['malimg', 'malnet', 'gradcam'],
  code='Draws programs as grayscale images, trains a family classifier, and finds which rows of the image (which parts of the file) the classifier relies on.',
  data='Malimg (25 families) to start, then MalNet for a larger check.',
  ms=[('Classify', 'A family classifier on Malimg, first on pixels, then a small CNN.', 'you report accuracy per family.'),
      ('Explain', 'Heat maps per family, and the file regions the hot rows come from.', 'you can say whether the hot rows are code, data or padding.'),
      ('Check', 'The same analysis on a MalNet subset.', 'you can say which findings carry over to the larger set.'),
      ('Paper draft', 'A short paper or poster and the notebook.', 'every figure regenerates with one command.')]),
 'planned-xai-spam': dict(
  recent=['sms', 'ig', 'attn'],
  code='Trains a word-based spam filter, explains single messages by deleting one word at a time, and tests how many harmless words it takes to flip a spam message to ham.',
  data='The SMS Spam Collection (5,574 messages).',
  ms=[('Baseline', 'A spam filter on the SMS collection and its most spammy words.', 'you report accuracy and the top twenty words.'),
      ('Explain', 'Word deletion, LIME and the model\'s own weights, compared on fifty messages.', 'a table shows how often the methods agree on the top word.'),
      ('Fool it', 'Messages padded with harmless words, and whether the explanations warn of it.', 'you report how many words a flip takes, on average.'),
      ('Paper draft', 'A short paper or poster and the notebook.', 'every figure regenerates with one command.')]),
 'planned-xai-iot': dict(
  recent=['unsw', 'sentinel'],
  code='Names the device type from each flow, explains which features identify each device with SHAP, and checks how much accuracy is left once addresses and ports are removed.',
  data='UNSW IoT traffic traces, turned into one row per flow.',
  ms=[('Flows', 'Flow features from the UNSW traces, with device labels from the MAC list.', 'you have a flow table for at least ten devices.'),
      ('Explain', 'A device classifier and the top features per device.', 'a chart per device shows its top features.'),
      ('Shortcuts', 'Accuracy without addresses, ports and server names, and the new top features.', 'you can say what a device is recognized by once identifiers are gone.'),
      ('Paper draft', 'A short paper or poster and the notebook.', 'every figure regenerates with one command.')]),
 'planned-xai-quantum': dict(
  recent=['qshap', 'qxai'],
  code='Simulates a four-qubit classifier in plain numpy, trains it on two iris classes, and estimates how much each gate contributes with Monte Carlo Shapley values. No quantum library needed.',
  data='The iris data that ships with scikit-learn, then a small security dataset.',
  ms=[('Re-run', 'The starter run, then the same circuit in PennyLane, with gate values that match.', 'both give the same ranking of gates.'),
      ('Compare', 'Gate values for accuracy and for loss, over several random starts.', 'you can say whether the ranking is stable.'),
      ('Prune', 'Remove the least valuable gates and retrain.', 'a chart shows accuracy against the number of gates kept.'),
      ('Paper draft', 'A short paper or poster and the notebook.', 'every figure regenerates with one command.')]),
}


RECENT_XAI = {
 'planned-xai-signs': ['taimeskhanov24', 'khan24'],
 'planned-xai-driver': ['kidmose25', 'fanan25'],
 'planned-xai-phishing': ['butt26', 'mia24'],
 'planned-xai-malware': ['brosolo25', 'nazim25'],
 'planned-xai-spam': ['rassam26', 'smishx25'],
 'planned-xai-iot': ['maali25'],
 'planned-xai-quantum': ['white25', 'quxai25'],
}


def brief(slug):
    """One line for the project cards: the four checkpoints."""
    d = HS.get(slug)
    if not d:
        return ''
    return ' · '.join(f'Wk {w} {m[0].lower()}' for w, m in zip(WK, d['ms']))


def _reading(keys):
    out = '<ol class="pubs reading">'
    for k in keys:
        t, a, v, link, why = REF[k]
        out += (f'<li><div class="pt">{t}</div><div class="pa">{a}</div><div class="pv">{v}</div>'
                f'<div class="why">{why}</div><div class="pl"><a href="{link}">Read</a></div></li>')
    return out + '</ol>'


def _openq(code_text):
    m = re.search(r'First open questions[^\n]*\n(.*?)"""', code_text, re.S)
    if not m:
        return []
    qs, cur = [], None
    for line in m.group(1).splitlines():
        if line.startswith('  - '):
            cur = line[4:].strip(); qs.append(cur)
        elif line.startswith('    ') and qs:
            qs[-1] += ' ' + line.strip()
    return qs


def milestones(slug):
    d = HS.get(slug)
    if not d:
        return ''
    out = ('<section class="milestones">\n<h2>Milestones</h2>\n'
           '<p class="muted">One semester in four checkpoints. Each has something to show and a plain test for when it is done.</p>\n'
           '<ol class="steps steps-detailed">')
    for p, (short, deliv, done) in zip(PHASES, d['ms']):
        out += (f'<li><span class="sn">{p}</span><strong class="st">{short}</strong>'
                f'<ul class="do"><li>{deliv}</li></ul><p class="done"><span>Done when</span> {done}</p></li>')
    return out + '</ol>\n</section>\n'


def headstart(slug, code_text):
    d = HS.get(slug)
    if not d:
        return ''
    qs = _openq(code_text)
    sample = ('It runs on the iris data built into scikit-learn; that is a toy, so treat its numbers as a check of the method, not a finding.'
              if slug == 'planned-xai-quantum' else
              'Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.')
    out = ('<section class="headstart">\n<h2>Head start</h2>\n'
           '<p class="muted">Work done before the first student joins, so you start from running code and a short reading list.</p>\n'
           '<h3>Starter code</h3>\n'
           f'<p>{d["code"]}</p>\n'
           f'<p><strong>Real data:</strong> {d["data"]}</p>\n'
           f'<p><a class="btn" href="code/{slug}.py" download>Download {slug}.py</a></p>\n'
           f'<p class="note">One Python file; the instructions are at the top. {sample}</p>\n')
    if qs:
        out += '<h3>First open questions</h3>\n<ul>' + ''.join(f'<li>{E(q)}</li>' for q in qs) + '</ul>\n'
    # the explainability pages list their 'recent' papers under "Papers to read first", so they
    # show newer work from RECENT_XAI here instead (added Dec 10, 2026)
    keys = RECENT_XAI.get(slug) if slug.startswith('planned-xai-') else d['recent']
    if keys:
        out += '<h3>Recent work</h3>\n' + _reading(keys) + '\n'
    out += '</section>\n'
    return out
