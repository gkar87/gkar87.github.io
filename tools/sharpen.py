"""Sharpened research questions for the open projects (Dec 24, 2026).

GK asked to "sharpen the questions". A sharp question names what is compared, on which
data, with which measure, so that a new student can answer it with yes, no or a number.
Each entry replaces one question on a project page, keyed by the first 40 characters of
the question as written in build_projects.py, newxai.py, newdet.py or newfair.py (the same
key RQX uses). h or t set to None keeps the existing hypothesis or test.

Hypotheses stay expected outcomes, not findings. Where a question needs a cut-off
(a false-alarm rate, a size budget), the cut-off is fixed in advance by the student and
GK, and the question says so instead of naming a number.

build_projects.rqs() applies these when it writes the page.
"""

SHARP = {
 # ---------------------------------------------------------------- GNSS spoofing
 'How quickly can wheel-speed, steering an': (
  'On recorded comma2k19 drives with injected spoofing, how many seconds after an attack starts does a test on the car\'s own wheel-speed, steering and yaw-rate data raise the alarm, at a false-alarm rate fixed in advance on clean drives?',
  None,
  'Inject position jumps and drifts of graded speed into recorded drives, fix the alarm threshold on clean drives, and report the detection delay for each attack type.'),
 'Can the detector run on a phone or an in': (
  'Does the detector finish each GPS fix before the next one arrives on a phone and on an embedded board, and how much memory and energy does it use per fix?',
  None,
  'Replay drives at real speed on a phone and an embedded board, and record latency, memory and energy per fix; the test passes if no fix is still being processed when the next one arrives.'),
 'How does a careful attacker who drifts t': (
  'How far off its true route can an attacker who knows the detector move the car, by drifting slowly or by following real roads, before the alarm fires?',
  None, None),

 # ---------------------------------------------------------------- leak-free benchmarks
 'Which packet and flow features act as sh': (
  'Which single fields in CICIoT2023 and TON_IoT predict the label far above chance on their own, while describing the capture setup rather than how the device or attack behaves?',
  None,
  'Train a one-field model for every field, flag the fields that score far above chance, and check each flagged field by hand to decide whether it describes the setup or the behavior.'),
 'How much accuracy do published-style pip': (
  'By how many points does the accuracy of representative published pipelines fall when a random split is replaced by a time split, an unseen-network split and an unseen-device split?',
  None, None),
 'Which features stay useful after the aud': (
  'Using only the features that pass the audit, how close does a model come to the original accuracy on the honest splits, and does it fit the memory and latency of a home or campus gateway?',
  None, None),

 # ---------------------------------------------------------------- quantum layer
 'Against classical twins with matched par': (
  'On CIC-IDS2017 flows reduced to a few features, does a hybrid quantum layer beat a classical twin with the same parameter count and tuning budget by more than the variation across random seeds?',
  None, None),
 'How do the data encoding, the circuit de': (
  'At a fixed number of qubits, does changing the data encoding move test accuracy more than changing the circuit depth, and at what depth do gradients become too small to train?',
  None,
  'Sweep encodings and depths at two or three qubit counts, and report test accuracy and the variance of gradients during training for every setting.'),

 # ---------------------------------------------------------------- explanations you can check
 'For the same intrusion or malware detect': (
  'Which of LIME, SHAP and a gradient method is most faithful to an intrusion or malware detector, measured by how much deleting each method\'s top-ranked features changes the prediction?',
  'How faithful a method is depends on the model family, and the methods agree on the top reason far more often than on the full ranking.',
  'Run deletion and insertion tests for each method on several detectors and datasets, and report rank agreement between the methods alongside.'),
 'Can explanations reliably expose shortcu': (
  'When a known shortcut is planted in the training data, how often does each explainer rank it among the top three reasons for an alert?',
  None, None),
 'Where does a small interpretable model (': (
  'For which traffic types does a shallow tree or rule list, distilled from the black-box detector, agree with it on almost every prediction, and how large does it have to be?',
  None, None),
 'Do explanations help analysts triage ale': (
  'When some of the alerts are wrong, do explanations make people triage more accurately, or only faster and more confident?',
  None,
  'A controlled study with students and practitioners triaging the same alert set, which includes wrong alerts, with and without explanations; measure accuracy, time and confidence on the wrong alerts.'),

 # ---------------------------------------------------------------- CAN bus
 'How well do timing-based, content-based ': (
  'On HCRL Car-Hacking and ROAD, what detection rate do timing-based, content-based and learned detectors reach for each attack type (injection, flooding, impersonation) at the same false-alarm rate?',
  None,
  'Benchmark the three families with one common split, fix the false-alarm rate on normal driving, and report the detection rate per attack type.'),
 'Do detectors trained on one car still wo': (
  'How much detection rate does each detector lose when it is trained on one vehicle or software version and tested on another, and how many minutes of clean driving does it need to recover?',
  None, None),
 'Can a detector small enough for an in-ve': (
  'Can a detector that fits a gateway\'s memory name the control unit that sent an injected message, and how often is it right?',
  None, None),

 # ---------------------------------------------------------------- acoustic leakage
 'How accurately can keystrokes be recover': (
  'For the same typing sessions, what share of keystrokes do a ranging attack and a learning attack recover from earbuds, a smart speaker and each common call app, compared with a phone beside the keyboard?',
  None, None),
 'Which parts of each pipeline (compressio': (
  'When each audio stage (compression, noise suppression, echo cancellation, mixing down to mono) is switched on by itself, how much does each attack\'s keystroke accuracy fall?',
  None, None),
 'Which cheap defenses, such as masking so': (
  'Which cheap defense lowers keystroke recovery the most while keeping a standard speech-quality score close to that of the undefended call?',
  None, None),

 # ---------------------------------------------------------------- campus chatbot
 'How easily can a planted page, or a craf': (
  'In a sandboxed copy of the campus chatbot with no defenses, for what share of common questions does one planted page change the answer, and what share of crafted questions make it leak its instructions or follow hidden commands?',
  None, None),
 'Does hybrid retrieval (keyword plus vect': (
  'For the same attacks, does hybrid retrieval (keyword plus vector search, with query rewriting) retrieve the planted page more or less often than vector search alone, and does the answer change more or less often?',
  None, None),
 'Which defenses (filtering retrieved text': (
  'Which defense, or pair of defenses (filtering retrieved text, requiring citations, a second model as a checker), cuts attack success the most while keeping answer quality on clean questions and response time close to the undefended chatbot?',
  None, None),

 # ---------------------------------------------------------------- TinyML
 'How small can a packet-header detector g': (
  'On TON_IoT, what is the smallest size to which feature selection, pruning and quantization can shrink a packet-header detector while its detection rate and false-alarm rate stay within a margin of the full model fixed in advance?',
  None, None),
 'Which model families (small trees, tiny ': (
  'At the same memory budget on a microcontroller, which family (small trees, tiny neural networks or autoencoders) gives the highest detection rate per kilobyte and per millijoule?',
  None, None),
 'Can an on-device detector keep learning ': (
  'Under a slow poisoning attack during on-device learning, how long does an unguarded update rule take to start missing the attack, and does gating updates on confidence prevent it?',
  None, None),

 # ---------------------------------------------------------------- post-quantum IoT
 'Which devices and protocols cannot make ': (
  'Which of the tested boards cannot finish a post-quantum TLS handshake within their memory, time or energy limits, and does a protocol change such as cached or compressed certificates bring them within those limits?',
  None, None),
 'Do larger post-quantum handshakes confus': (
  'How much accuracy do device-fingerprinting and intrusion models trained on today\'s handshakes lose on post-quantum handshakes, and how much new traffic does retraining need?',
  None, None),

 # ---------------------------------------------------------------- blockchain identity
 'Does combining a ledger credential with ': (
  'In a testbed with staged cloning, spoofing and tampering, does the combined ledger-and-fingerprint check catch more attacks than the better of the two checks alone, at the same false-alarm rate?',
  None, None),
 'How many devices and identity checks per': (
  'As the number of devices grows, how many identity checks per second can a permissioned ledger on fog-class hardware handle before check latency passes a budget fixed in advance?',
  None, None),
 'Which attacks on the smart contracts and': (
  'Which known attacks on the smart contracts and on the gateways succeed against the prototype, and which design rule stops each one?',
  None, None),

 # ---------------------------------------------------------------- encrypted traffic
 'Which flow metadata (packet sizes, timin': (
  'On ISCX VPN-nonVPN, how few packet-size, timing and direction features does evolutionary selection need to match the accuracy of a model that uses every feature?',
  None, None),
 'Can explanations and language models fin': (
  'On apps held out of training, does a language model fine-tuned on packet sequences classify traffic more accurately than classical and sequence models, and at what cost in training and inference time?',
  'Fine-tuned language models help most on apps not seen in training, at a much higher compute cost; explanations show which flow traits each model relies on.',
  'Compare the three kinds of model on the same split with some apps held out, and audit each model\'s top features with explanations.'),
 'Which defenses (padding, timing changes,': (
  'After the classifier is retrained on defended traffic, how much do padding, timing changes and their combination lower its accuracy, and what does each add in bandwidth and delay?',
  None, None),

 # ---------------------------------------------------------------- V2X ghosts
 'Which plausibility checks on position, s': (
  'On VeReMi and VeReMi Extension, which plausibility checks on position, speed and heading detect each attack type, and what detection rate does each reach at a false-alarm rate fixed in advance?',
  None, None),
 'How much do roadside cameras, radar and ': (
  'In simulation, how much does adding roadside cameras, radar and other cars\' reports raise the detection of ghosts that obey physics, and which ghosts placed outside sensor coverage go undetected?',
  None, None),
 'Can misbehavior detection run within the': (
  'Does each detector process a message before the next broadcast arrives on an embedded board, at the message rates of dense traffic?',
  None, None),

 # ---------------------------------------------------------------- federated learning
 'Does a federated intrusion detector trai': (
  'How much detection rate does a federated detector lose against one trained on pooled data, as each simulated gateway\'s traffic becomes more different from the others\'?',
  None, None),
 'How few poisoned clients does it take to': (
  'How many poisoned clients does it take to plant a backdoor under plain averaging and under median-style rules, and how much accuracy does each rule cost honest sites whose traffic is unusual?',
  None, None),
 'Can federated training fit the bandwidth': (
  'Can each training round fit within a gateway\'s uplink and compute budget, and how much detection is lost when updates are compressed to fit?',
  None, None),

 # ---------------------------------------------------------------- realistic evasion
 'How much of the reported weakness of net': (
  'On CIC-IDS2017, how much lower is the evasion rate of attacks that must keep packets valid and the attack working than that of attacks that change features freely?',
  None, None),
 'Which defenses survive realistic attacke': (
  'After adversarial training on realistic attacks, what evasion rate do adaptive attacks the detector never saw reach, and how many extra false alarms does the training cost?',
  None, None),
 'Do compact and hybrid quantum-classical ': (
  'Under the same realistic attacks, is a hybrid quantum-classical detector harder to evade than a classical model with the same parameter count and input encoding?',
  None, None),

 # ---------------------------------------------------------------- RF fingerprints
 'Which radio imperfections give a stable ': (
  'For low-cost IoT radios recorded over several days, temperatures and battery levels, which features (such as frequency offset and IQ imbalance) drift less than the gap between devices?',
  None, None),
 'Does a fingerprint learned in one place ': (
  'How much accuracy does a fingerprint classifier lose when it is trained in one room or on one day and tested in another, and how much of that loss does channel equalization or augmentation recover?',
  None, None),
 'Can RF fingerprints and traffic fingerpr': (
  'When a clone fakes either the radio fingerprint or the traffic fingerprint, how often does requiring both to match catch it, compared with either check alone?',
  None, None),

 # ---------------------------------------------------------------- location privacy
 'How identifying are the traces that conn': (
  'On GeoLife traces with names removed, what share can a simple home-and-work attack link to a home, as the number of points the attacker sees grows?',
  None, None),
 'Which protections keep traffic estimates': (
  'At the same re-identification rate, which protection (noise, cloaking, hiding trip ends or changing pseudonyms) keeps road-level traffic estimates the most accurate?',
  None, None),
 'Can the protection run on the car or at ': (
  'Can the privacy filter run on an embedded board in the car or at the roadside, at the message rates of a busy road, within delay and memory budgets fixed in advance?',
  None, None),

 # ---------------------------------------------------------------- EV charging
 'How much can a coordinated attack on man': (
  'On standard distribution test feeders driven by ACN-Data charging sessions, what share of chargers must switch together to cause voltage or load violations, and does the timing of the switching matter more than how many chargers switch?',
  None, None),
 'Can anomaly detection on charging sessio': (
  'Does a detector on per-station session data catch coordinated switching sooner than one on total feeder load, at the same number of false alarms per day?',
  None, None),
 'Where are the weak points in the protoco': (
  'In a lab model of the protocol between chargers and their management server, which attack paths reach many chargers at once, and which hardening step blocks each one?',
  None, None),

 # ---------------------------------------------------------------- alert triage
 'Does retrieving context for each alert m': (
  'On alerts labeled from Boss of the SOC v3, does a language model with retrieved context put more real incidents within a fixed analyst budget than rule severity and than the same model without context?',
  None, None),
 'How often does the model invent or misre': (
  'What share of the factual claims in the model\'s triage notes are not supported by the source records, and what share of those does a second-pass checker flag?',
  None, None),
 'Can an attacker steer the triage model t': (
  'How often do instruction-like strings planted in alert fields make the model close a real incident, with and without isolating the untrusted fields?',
  None, None),

 # ---------------------------------------------------------------- sign heat maps
 'Which heat-map methods for a traffic-sig': (
  'On GTSRB, which heat-map methods change clearly when the model\'s weights are randomized or its labels shuffled, measured by rank correlation with the trained model\'s maps?',
  None, None),
 'When a sticker-like patch flips the pred': (
  'When a sticker-like patch flips the prediction, what share of each method\'s heat map falls inside the patch?',
  None, None),
 'Do the maps show the model leaning on th': (
  'For which sign classes does a large share of the heat map fall outside the sign, and does masking the background change accuracy on those classes?',
  None, None),

 # ---------------------------------------------------------------- driver identity
 'Which in-car signals identify a driver, ': (
  'On the HCRL driving data split in time, do permutation importance, SHAP and drop-and-retrain put the same signals in their top five?',
  None, None),
 'Is the driver recognized by habits, or b': (
  'Do the top signals stay on top when the model is tested on separate stretches of driving rather than nearby seconds, or are they trip conditions such as engine temperature?',
  None, None),
 'How much of a driver\'s identity leaks th': (
  'Using only the signals an insurance dongle or phone app collects, how far above chance can a model tell the ten drivers apart?',
  None, None),

 # ---------------------------------------------------------------- phishing
 'Which features of a phishing URL dataset': (
  'Which PhiUSIIL features score near perfectly in a one-feature model, and is each one a real warning sign or an artifact of how the data were collected?',
  None, None),
 'Do SHAP and LIME explanations of a URL d': (
  'For fifty links, how often do the top features from SHAP and LIME fall on the part of the link that two security-aware readers mark as suspicious?',
  None, None),
 'How well does a detector built only from': (
  'How much accuracy does a URL-only detector trained on PhiUSIIL lose on a newer, separately collected list of links, and which features lose their weight?',
  None, None),

 # ---------------------------------------------------------------- malware images
 'Which regions of a malware image does a ': (
  'On Malimg, what share of a family classifier\'s explanation weight falls in each part of the file: header, code, data and padding?',
  None, None),
 'Do explanations reveal that some familie': (
  'For which families does most explanation weight fall on packer or padding patterns shared with other families, and does accuracy drop when those families are packed differently?',
  None, None),
 'Do the explanations found on a small dat': (
  'Do the per-section shares of explanation weight found on Malimg stay in a similar range on a MalNet subset with the same families or types?',
  None, None),

 # ---------------------------------------------------------------- spam filter
 'Do word-deletion, LIME, SHAP and a model': (
  'On fifty SMS messages, how closely do word deletion, LIME, SHAP and the model\'s own weights agree on the top three spam words, measured by rank correlation?',
  None, None),
 'When a spammer adds harmless words to sl': (
  'How many harmless words must be added before the filter lets a spam message through, and do the explanations still rank the original spam words first?',
  None, None),
 'Do explanations of a small transformer m': (
  'Do integrated gradients and attention weights from a small fine-tuned transformer rank the same words as the explanations of the word-count model?',
  None, None),

 # ---------------------------------------------------------------- IoT device fingerprints
 'Which traffic features identify each typ': (
  'On the UNSW traces, do SHAP and permutation importance agree on the top five features for each device type?',
  None, None),
 'How much accuracy is left once addresses': (
  'How much accuracy does each device type lose when addresses, ports and server names are removed, and which features take their place?',
  None, None),
 'Do a device\'s explanations stay the same': (
  'When a model trained on one month of traces explains a later month, how much do each device\'s top features change, and is the change larger after a firmware update?',
  None, None),

 # ---------------------------------------------------------------- quantum gates
 'Which gates in a small variational quant': (
  'Across several random starts, do the same gates of a small variational quantum classifier rank in the top five by Shapley value?',
  None, None),
 'Do the entangling gates add value, or co': (
  'Does a circuit retrained without its entangling gates lose more accuracy than the variation across random starts?',
  None, None),
 'Can gates with low value be removed to m': (
  'How many of the lowest-value gates can be pruned before accuracy falls by more than the variation across random starts, in simulation and under a hardware noise model?',
  None, None),

 # ---------------------------------------------------------------- dash cam
 'How accurately can a dash cam on a movin': (
  'On BDD100K video from a moving car, how do count, lane and speed error grow with the distance between the dash cam and the vehicle it sees?',
  None, None),
 'Which errors dominate at peak hours: mis': (
  'In dense traffic, what share of counting error comes from missed detections, from hidden cars and from lost or restarted tracks?',
  None, None),
 'Can it all run on in-car hardware in rea': (
  'What is the smallest detector size and input resolution that keeps up with the video frame rate on a Jetson-class board, and how much accuracy does it lose against the full model?',
  None, None),

 # ---------------------------------------------------------------- few-shot detection
 'For a rare road object, how many labeled': (
  'On rare road classes and RF100-VL, at what number of labeled examples does a fine-tuned small detector first beat Grounding DINO and OWLv2 text prompts on average precision?',
  None, None),
 'How much does the result depend on which': (
  'With only a few labeled examples, is the spread in average precision across random picks of those examples as large as the gap between methods?',
  None, None),
 'Can an open-vocabulary model label the e': (
  'How close does a detector trained on Grounding DINO\'s labels, with a share of them corrected by hand, come to one trained on hand labels, measured by average precision?',
  None, None),

 # ---------------------------------------------------------------- adversarial patch
 'How large and where must a printed patch': (
  'What share of the torso must a printed patch cover to hide most people from a modern detector (person recall below one half), at the distances and angles a car sees?',
  None, None),
 'Does a patch made for one detector also ': (
  'How much does a patch optimized for one detector lower person recall on YOLO-style and RF-DETR detectors it was not trained on?',
  None, None),
 'Which defense finds the hidden people, a': (
  'Which defense, localize-and-remove or certified masking, recovers more hidden people, and how many false alarms and how much time does each add?',
  None, None),

 # ---------------------------------------------------------------- fairness tuning
 'Do the settings that serve group parity ': (
  'Across folktables tasks for several states, as the penalty slides from group parity toward benefit inequality, does improving one measure make the other worse?',
  None, None),
 'How small can the validation set be befo': (
  'Below what validation-set size does the setting picked on validation differ from the best setting on a large held-out set in more than half of repeated draws?',
  None, None),
 'Does a setting tuned on one state or yea': (
  'When a setting is tuned on one state and year, how much does the parity gap it buys change on other states and later years, and does the order of settings stay the same?',
  None, None),
}


def apply(q, h, t):
    """Return the sharpened (question, hypothesis, test) for a question, or the originals."""
    s = SHARP.get(q[:40])
    if not s:
        return q, h, t
    nq, nh, nt = s
    return nq, nh or h, nt or t
