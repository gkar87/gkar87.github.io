"""Project brief for every open project (Dec 24, 2026): the goal, the starting argument,
what would prove it wrong, key terms in plain words, and the datasets with how each is used.

Added at GK's request: "Make sure we have clear project goals, steps, definitions,
explanations, datasets and starting arguments." Everything here restates what each page
already plans (its question, hypotheses, milestones and data); no results are claimed.
A starting argument is the position a project begins from, written so that it can fail.
Dataset links come only from the site's own resource and reading lists.

build_projects.py places brief.section(slug) right after "Is this project for you?".
"""
import html

E = html.escape

# Each dataset entry is one of:
#   ('res', key, use)                       a dataset in build_projects.RES
#   ('ref', key, name, what, use)           a dataset introduced by a paper in headstart.REF
#   ('own', name, what, use)                data with no single download (your own recordings)
B = {
 'planned-gnss': dict(
  goal='A spoofing detector that uses only the car\'s own motion data, with its detection delay and false alarms measured for every attack type and its run time measured on a phone and an embedded board.',
  argument='A car already knows roughly how it moved from its wheel speeds, steering and yaw rate. A GPS fix that disagrees with that motion is suspect, so spoofing can be caught without new hardware. Crude jumps should show up within seconds; slow drift is the hard case, because it hides inside the error that dead reckoning builds up as the car drives.',
  wrong='If slow, road-following drift cannot be caught before it moves the car a useful distance, at a false-alarm rate a driver would accept, the car\'s own sensors are not enough on their own.',
  terms=[('GNSS', 'Global navigation satellite systems: GPS and its European, Russian and Chinese counterparts.'),
         ('Spoofing', 'Sending fake satellite signals so a receiver computes a wrong position. Jamming only blocks the signal; spoofing lies.'),
         ('Dead reckoning', 'Working out where you are from where you started plus how far and in which direction you moved. Its error grows with distance.'),
         ('Kalman filter', 'A method that blends a motion model with noisy measurements to track a position. Its residual, the gap between prediction and measurement, is what the detector watches.'),
         ('Yaw rate', 'How fast the car is turning, in degrees per second, measured by the car\'s own sensors.'),
         ('Detection delay', 'The time from the start of an attack until the alarm. The project trades it against false alarms per hour.')],
  data=[('res', 'comma', 'Real drives with GPS and the car\'s own signals. Every attack is simulated on top of these recordings.')]),

 'planned-can': dict(
  goal='A common benchmark of timing, content and learned detectors for the car\'s internal network, a test of how they carry over to another car, and a gateway-sized detector shown flagging a replayed attack live.',
  argument='Most messages on a car\'s bus repeat at a steady rhythm, so injected and flooding messages break that rhythm and a cheap timing detector catches them. An attacker who impersonates a control unit and keeps its rhythm is the hard case, and needs what the message says or who physically sent it.',
  wrong='If timing detectors miss most injections on the newer ROAD data, or if learned detectors transfer between cars as well as they work on the car they were trained on, the starting picture is wrong.',
  terms=[('CAN bus', 'Controller Area Network: the shared wire over which a car\'s computers exchange short messages. Messages carry no proof of who sent them.'),
         ('ECU', 'Electronic control unit: one of the dozens of small computers in a car, such as the engine or brake controller.'),
         ('Arbitration ID', 'The number at the start of each CAN message that says what kind of message it is. Each ID usually repeats at a fixed period.'),
         ('Injection, flooding, masquerade', 'Adding extra messages; sending so many high-priority messages that others are blocked; and pretending to be a real ECU while keeping its rhythm.'),
         ('Gateway', 'The unit that connects the car\'s internal networks to each other and to the outside, and a natural place for a detector.'),
         ('False alarms per hour', 'How often the detector fires on normal driving. In a car, even a few an hour is too many.')],
  data=[('res', 'carhack', 'The first benchmark: flooding, fuzzing and spoofing attacks with labels.'),
        ('ref', 'road', 'ROAD dataset', 'Newer CAN captures with stealthier attacks; the link is the paper that introduces it.', 'The harder test, where attacks keep closer to normal timing.')]),

 'planned-v2x': dict(
  goal='A layered ghost-vehicle detector that combines plausibility checks with roadside and on-board sensors, a map of where attacks can still hide, and run times on roadside and on-board hardware.',
  argument='A digital signature proves who sent a V2X message, not that it is true. Simple physics checks (can a car really be here, at this speed, a second later?) catch crude ghosts. An attacker who obeys physics can only be caught by evidence from a sensor the attacker does not control.',
  wrong='If plausibility checks alone catch physics-respecting ghosts as well as checks that add independent sensors, the extra sensors are not needed; if fused checks cannot run within the latency budget, the design has to change.',
  terms=[('V2X', 'Vehicle-to-everything: radio messages between cars, roadside units and infrastructure, such as a car broadcasting its position and speed ten times a second.'),
         ('Basic safety message', 'The routine V2X broadcast of a vehicle\'s position, speed, heading and braking.'),
         ('Ghost vehicle', 'A car that exists only in fake messages, for example one that appears to brake hard ahead.'),
         ('Misbehavior detection', 'Checking whether a correctly signed message is believable, as opposed to checking who sent it.'),
         ('Plausibility check', 'A test of whether a message fits physics and the previous messages: no teleporting, no impossible acceleration.'),
         ('Roadside unit', 'A V2X radio and computer mounted by the road, often with a camera or radar.')],
  data=[('res', 'veremi', 'Labeled misbehavior in simulated V2X logs: the benchmark for every check.'),
        ('res', 'sumo', 'New traffic scenes for attacks the public logs do not contain.')]),

 'planned-vprivacy': dict(
  goal='A re-identification test for shared vehicle traces, a map of how much each protection costs in traffic-estimate accuracy, and edge versions of the protections with their run times.',
  argument='Removing names from location traces does not make them anonymous: the start and end of a morning trip point to a home and a workplace. Hiding trip ends and adding calibrated noise should block most re-identification while road-level traffic estimates, which average many cars, degrade only slowly.',
  wrong='If the protections that block re-identification also ruin the traffic estimates, or if traces stay linkable after trip ends are hidden, there is no good trade-off on this data.',
  terms=[('Trace', 'A sequence of time-stamped positions from one vehicle or person.'),
         ('Pseudonym', 'A replacement ID in place of a name. It hides who someone is until the trace itself gives them away.'),
         ('Re-identification', 'Linking a nameless trace back to a person or a place such as a home.'),
         ('Differential privacy', 'A guarantee that adding or removing one person\'s data changes what is released by only a bounded amount, usually achieved by adding calibrated noise.'),
         ('Spatial cloaking', 'Reporting a region instead of an exact point.'),
         ('Utility', 'How useful the protected data still is, here measured as traffic-estimate error.')],
  data=[('res', 'geolife', 'Real GPS traces to attack and to protect.'),
        ('res', 'sumo', 'Simulated traffic to measure what each protection costs in traffic estimates.')]),

 'planned-ev': dict(
  goal='A test bed that couples charging stations with a distribution feeder, detectors for coordinated charging attacks with their detection delay and false alarms, and a threat analysis of the charger management link.',
  argument='One compromised management server can reach many chargers, and switching them together leaves sharp, synchronized steps in load that normal charging does not. A detector that watches each station\'s sessions should therefore catch the attack sooner than one that watches only total load.',
  wrong='If realistic attacks cannot move a feeder\'s load enough to matter, the threat is smaller than argued; if per-station detectors are not faster than total-load ones, the detection argument fails.',
  terms=[('Feeder', 'A local power line from a substation that serves a neighborhood; it has a limit on how much load it can carry.'),
         ('OCPP', 'Open Charge Point Protocol: how chargers talk to the server that manages them.'),
         ('Charging session', 'One car\'s charge: start, end and the power drawn over time.'),
         ('Load swing', 'A sudden change in power demand on the feeder.'),
         ('Anomaly detection', 'Learning what normal looks like and flagging what does not fit, without labeled attacks.'),
         ('Test feeder', 'A standard model of a distribution network used so results can be compared.')],
  data=[('res', 'acn', 'Real charging sessions that drive the simulated feeder and train the detector.')]),

 'planned-dashcam': dict(
  goal='Count, lane and speed error from a moving dash cam, by distance and traffic level, with today\'s detectors and trackers, and a measured answer to whether it runs in real time on in-car hardware.',
  argument='Counting and lane placement stay accurate near the car, but a pixel of box jitter far away becomes meters of position error, so speed error grows quickly with distance. A distance cut-off should matter more than which detector is used, and lost tracks, not missed boxes, should cause most counting error in dense traffic.',
  wrong='If speed error stays flat with distance, or if better detectors fix most of the error, the bottleneck is not geometry and tracking as argued.',
  terms=[('Object detector', 'A model that draws a box around each car, person or sign in an image and names it.'),
         ('Tracker', 'Code that links boxes across frames so each car keeps one ID.'),
         ('ID switch', 'When a tracker gives one car a new ID or swaps two cars\' IDs.'),
         ('Flat-road camera model', 'Turning a box\'s bottom edge into a distance by assuming the road is flat and knowing the camera\'s height and angle.'),
         ('Ground truth', 'The true count, lane or speed that an estimate is scored against.'),
         ('MOT format', 'A plain text format for tracking results: frame, ID and box per line.')],
  data=[('res', 'bdd100k', 'Dash-cam video with boxes and tracks to score counts and lanes.'),
        ('ref', 'brno', 'BrnoCompSpeed', 'Video with car speeds measured by laser gates; the link is the paper.', 'Shows how to check a speed estimate honestly against measured speeds.')]),

 'planned-fewshot': dict(
  goal='A comparison of few-shot fine-tuning and text prompts on rare road objects, with the spread across example picks, a small labeled set of rare road objects, and advice on how many examples to label.',
  argument='Describing an object in words should win when only one or two labeled pictures exist, and a handful of labeled pictures should overtake words for objects that are unusual. Which few pictures were picked matters about as much as which method is used, so every result needs its spread.',
  wrong='If text prompts beat fine-tuning at every number of examples, or if results barely change between picks, the starting picture is wrong.',
  terms=[('Few-shot learning', 'Teaching a model a new class from a handful (K) of labeled examples.'),
         ('Open-vocabulary detector', 'A detector that finds objects from a text prompt, such as "fallen cargo", with no labeled examples.'),
         ('K-shot', 'The number of labeled examples per class: 1-shot, 5-shot and so on.'),
         ('AP', 'Average precision: the standard detection score, combining how many objects are found with how many boxes are wrong.'),
         ('Fine-tuning', 'Continuing to train a pre-trained model on new data.'),
         ('Auto-labeling', 'Letting a large model draw the boxes, then correcting some by hand.')],
  data=[('res', 'rf100vl', 'Rare classes in many domains, with a protocol to copy.'),
        ('res', 'bdd100k', 'Road scenes in which to find rare road objects.'),
        ('own', 'Your own photos', 'Pictures of a rare road object you choose.', 'A small, documented class that no benchmark has.')]),

 'planned-patch': dict(
  goal='A reproduced patch attack on a current person detector, in simulation and printed in the lab, and a side-by-side test of two defenses with their cost in false alarms.',
  argument='A printed patch covering part of the torso can hide a person from the detector it was optimized against, at short range. It should carry over partly to similar detectors and much less to a transformer detector, and removing unusually sharp regions should defeat plain patches at a cost in false alarms.',
  wrong='If patches stop working once printed and seen from a car\'s distances and angles, the physical threat is smaller than argued; if a defense costs more false alarms than it recovers people, it is not worth using.',
  terms=[('Adversarial patch', 'A printed pattern optimized so a model makes a chosen mistake, here missing a person.'),
         ('Recall', 'The share of real people the detector finds.'),
         ('Transfer', 'Whether an attack made for one model also works on another it never saw.'),
         ('White-box attack', 'An attack that uses the model\'s own gradients, which needs full access to the model.'),
         ('Localize-and-remove defense', 'Find the part of the image that looks like a patch and gray it out before detection.'),
         ('Certified defense', 'A defense with a proof that no patch of a given size can hide everything.')],
  data=[('res', 'coco', 'People in everyday scenes, for the baseline and the digital attack.'),
        ('own', 'Lab photos of volunteers', 'Pictures taken only with written consent.', 'The printed-patch test at real distances, angles and lighting.')]),

 'planned-xai-signs': dict(
  goal='Sanity-check results for common heat-map methods on a traffic-sign classifier, and a patch test that shows whether the maps notice a physical attack.',
  argument='A heat map is only useful if it changes when the model changes. Occlusion and Grad-CAM should pass that test; some plain gradient maps look much the same even for a model with random weights. A faithful map should move to a sticker when the sticker flips the answer.',
  wrong='If every method passes the sanity checks, or none of them points at the sticker, the test does not separate trustworthy maps from the rest.',
  terms=[('Heat map (saliency map)', 'An image that colors each pixel by how much it mattered to the prediction.'),
         ('Grad-CAM', 'A heat-map method that uses the gradients of a network\'s last convolution layer.'),
         ('Occlusion', 'Covering part of the image and measuring how much the prediction drops.'),
         ('Sanity check', 'Randomizing the model or the labels; a trustworthy heat map must change when they do.'),
         ('Faithfulness', 'Whether an explanation reflects what the model really used, not just what looks plausible.'),
         ('Rank correlation', 'A number that says how similar two orderings are, used to compare heat maps.')],
  data=[('res', 'gtsrb', 'Traffic signs to train the classifier and draw maps for every class.')]),

 'planned-xai-driver': dict(
  goal='A ranked, explained list of the in-car signals that identify drivers, a check of whether they describe the driver or the trip, and a measured answer to how much a dongle or phone app could learn.',
  argument='Pedal and steering habits carry most of a driver\'s identity, and explanation methods should agree on the top few signals. Some highly ranked signals, such as engine temperature, describe the trip rather than the person and should lose value on new trips. Even the few signals a dongle collects should tell drivers apart well above chance.',
  wrong='If the top signals are all trip conditions, the model recognizes trips, not people; if dongle signals alone are near chance, the privacy risk is smaller than argued.',
  terms=[('Driver identification', 'Telling who is driving from how the car is driven.'),
         ('SHAP value', 'A per-prediction share of credit for each input, from Shapley values in game theory.'),
         ('Permutation importance', 'How much accuracy drops when one signal\'s values are shuffled.'),
         ('Data leakage', 'When a test sample is too close to the training data, such as two seconds from the same drive, so scores look better than they are.'),
         ('OBD-II dongle', 'A small device plugged into the car\'s diagnostic port, used by insurers and apps to read a few signals.'),
         ('Correlated features', 'Signals that move together, which makes explanation methods split credit in confusing ways.')],
  data=[('res', 'hcrldrive', 'Ten drivers on fixed routes: who drove is the label.')]),

 'planned-xai-phishing': dict(
  goal='A shortcut audit of a large phishing URL dataset, a comparison of model explanations with what readers point to, and a test on links from a newer source.',
  argument='Near-perfect accuracy on a phishing dataset can come from how the legitimate and phishing pages were collected rather than from real warning signs. Some ready-made features should score almost perfectly on their own for that reason, and a detector that leans on them should lose accuracy on newer links.',
  wrong='If no single feature scores suspiciously well and accuracy holds on newer links, the dataset is sounder than argued.',
  terms=[('Phishing URL', 'A link made to look like a trusted site in order to steal logins or money.'),
         ('Shortcut', 'A feature that predicts the label in a dataset for a reason that will not hold in real use.'),
         ('Single-feature test', 'Training on one feature alone: a near-perfect score is a warning sign.'),
         ('LIME', 'An explanation method that fits a simple model around one prediction by trying small changes to the input.'),
         ('Distribution shift', 'When new data differ from the training data, such as links collected a year later.'),
         ('Domain', 'The part of a link that names the site, such as example.com, which readers check first.')],
  data=[('res', 'phiusiil', 'The dataset under audit, with ready-made features and the raw URLs.')]),

 'planned-xai-malware': dict(
  goal='Family-by-family maps of what an image-based malware classifier relies on, tied to parts of the file, and evidence on whether findings from a small dataset hold on a large one.',
  argument='For most malware families, the image rows a classifier relies on should fall in code and data sections rather than in the header. Some families should instead be recognized by a shared packer or padding pattern, a shortcut that explanations can expose, and the broad picture should hold on a much larger dataset even if exact regions shift.',
  wrong='If the important rows sit mostly in headers and padding for every family, the classifier recognizes file layout, not malware.',
  terms=[('Malware image', 'A program\'s bytes laid out row by row as a grayscale picture.'),
         ('Malware family', 'A group of samples that share code and behavior.'),
         ('Packer', 'A tool that compresses or encrypts a program; many unrelated programs packed the same way look alike.'),
         ('PE sections', 'The parts of a Windows program file, such as the header, code (.text) and data (.data).'),
         ('Grad-CAM', 'A heat-map method that shows which regions of an image a network used.'),
         ('Generalization', 'Whether a finding on one dataset also holds on another.')],
  data=[('ref', 'malimg', 'Malimg', 'Grayscale images of malware in 25 families; the link is the paper that introduces it.', 'The small dataset where maps are first drawn and checked.'),
        ('res', 'malnet', 'The large check: whether the findings hold across many more families.')]),

 'planned-xai-spam': dict(
  goal='A side-by-side test of four explanation methods on the same text filter, and a measure of how easily added harmless words fool both the filter and its explanations.',
  argument='Explanation methods should agree on obvious spam words and disagree on short or unusual messages. A spammer who adds a few harmless words can flip the filter while the explanations still point at the original spam words, so the explanation should reveal the trick even when the filter misses it.',
  wrong='If padding changes the explanations as much as it changes the filter, explanations give no warning of the attack.',
  terms=[('Spam and ham', 'Unwanted messages, and legitimate ones.'),
         ('TF-IDF', 'A word weight that grows with how often a word appears in a message and shrinks with how common it is overall.'),
         ('Word deletion', 'Removing one word at a time and measuring how much the spam score drops.'),
         ('Padding attack', 'Adding harmless words to a spam message until the filter lets it through.'),
         ('Attention weights', 'Internal weights of a transformer model, sometimes read as an explanation, though they may not reflect what the model used.'),
         ('Integrated gradients', 'An explanation method that adds up gradients along a path from a blank input to the real one.')],
  data=[('res', 'smsspam', 'Labeled text messages for the filter, the explanations and the padding attack.')]),

 'planned-xai-iot': dict(
  goal='An explained account of what identifies each type of IoT device, with and without identifier fields, and a check of whether those explanations hold over time.',
  argument='Packet sizes and timing should identify most devices. A classifier that leans on addresses, ports and server names will fail in the next home, so removing those fields should cost some accuracy while the model shifts to behavior. Explanations that drift after firmware updates signal when the model needs retraining.',
  wrong='If accuracy collapses once identifiers are removed, the model was learning the testbed, not the devices.',
  terms=[('Device fingerprinting', 'Telling what kind of device is on a network from its traffic.'),
         ('Flow', 'All packets between two endpoints in one conversation, summarized as one row.'),
         ('Identifier fields', 'Addresses, ports and server names that point to one network rather than to device behavior.'),
         ('Firmware update', 'New software on the device, which can change how it talks.'),
         ('Explanation drift', 'Explanations for the same device changing over time.'),
         ('SHAP value', 'A per-prediction share of credit for each input feature.')],
  data=[('res', 'unswiot', 'Real smart-home traffic with the address of each device, so each flow can be labeled.')]),

 'planned-xai-quantum': dict(
  goal='Gate-level Shapley values for small quantum classifiers with stability checks, a test of whether the entangling gates add value, and pruned circuits with their accuracy and depth.',
  argument='In a small quantum classifier on simple data, a few rotation gates should carry most of the accuracy, the ranking should be stable across random starts, and the entangling gates should add little. If so, low-value gates can be removed to make circuits shorter and less noisy without losing accuracy.',
  wrong='If gate rankings change from one random start to the next, the values do not describe the circuit; if removing entangling gates costs real accuracy, they matter more than argued.',
  terms=[('Qubit', 'The basic unit of a quantum computer, which can be in a combination of 0 and 1.'),
         ('Gate', 'An operation on one or two qubits; rotation gates have trainable angles.'),
         ('Entangling gate', 'A two-qubit gate, such as CNOT, that links qubits so they cannot be described separately.'),
         ('Variational quantum classifier', 'A circuit with trainable gate angles, trained like a small neural network.'),
         ('Shapley value', 'A fair share of credit for each player in a game, here each gate\'s share of the accuracy.'),
         ('Circuit depth', 'The number of gate layers; deeper circuits pick up more noise on real hardware.')],
  data=[('res', 'sklearn', 'Ships the iris data used to check the method before any security data.')]),

 'planned-xai': dict(
  goal='A faithfulness test suite for explanations of security models, evidence on whether explanations reveal planted shortcuts, small readable detectors where they can match black boxes, and a study with analysts.',
  argument='Explanation methods should agree on the top reason for an alert far more often than on the full ranking, and how faithful they are should depend on the model. Faithful explainers should reliably reveal a planted shortcut; unfaithful ones can hide it. Explanations may speed up analysts while also making them too confident in wrong alerts.',
  wrong='If all methods are equally faithful, choosing between them does not matter; if none of them reveals a planted shortcut, explanations cannot be used to audit detectors.',
  terms=[('Explainer', 'A method that says which inputs drove a model\'s decision, such as LIME, SHAP or a gradient method.'),
         ('Faithfulness', 'Whether an explanation reflects what the model really used.'),
         ('Deletion test', 'Remove the inputs an explanation ranks highest; if the prediction does not change, the explanation was not faithful.'),
         ('Planted shortcut', 'A fake clue added to the training data on purpose, to see which explainers find it.'),
         ('Surrogate model', 'A small, readable model, such as a shallow tree, trained to copy a black box.'),
         ('Triage', 'Sorting alerts so the most likely real incidents get looked at first.')],
  data=[('res', 'andmal', 'Android malware with families, for the malware detector.'),
        ('res', 'cic17', 'Network traffic with attacks, for the intrusion detector.')]),

 'planned-quantum': dict(
  goal='A fair comparison protocol for quantum and classical detectors with matched budgets and statistics, an open benchmark that runs on simulators and real hardware, and guidance on when a quantum layer is worth its cost.',
  argument='Once model size, tuning budget and preprocessing are matched, most of the gap between a quantum layer and its classical twin should fall within test-set noise. The data encoding should matter more than depth, and shallow circuits should keep most of their accuracy on real hardware, at a cost that rules out frequent retraining.',
  wrong='If a quantum layer beats a matched classical twin by more than the noise across many seeds, the argument is wrong, and that would be a result worth reporting.',
  terms=[('Hybrid model', 'A neural network with a small quantum circuit as one of its layers.'),
         ('Classical twin', 'A classical layer with the same number of parameters and tuning budget, used as the fair comparison.'),
         ('Encoding', 'How classical features are turned into qubit states, for example as rotation angles.'),
         ('Barren plateau', 'A flat training landscape in which gradients vanish, so a deep circuit stops learning.'),
         ('Confidence interval', 'A range that shows how much a score would vary on another sample; overlapping ranges mean no clear winner.'),
         ('Noisy simulator', 'Software that imitates a real quantum processor\'s errors.')],
  data=[('res', 'cic17', 'Network flows reduced to a few features, so a small circuit can read them.'),
        ('res', 'cic23', 'A second, IoT-focused check of the same comparison.')]),

 'planned-tinyml': dict(
  goal='Intrusion detectors compressed to microcontroller size with code, accuracy per kilobyte and per millijoule across model families, and an update rule that keeps learning without being poisoned.',
  argument='A detector on packet-header features should keep its detection rate down to a few kilobytes, and quantization should cost less than pruning. Small trees should give the best accuracy per kilobyte; tiny networks should win only when timing patterns matter. Unguarded on-device learning can be poisoned by a slow attack, and gating updates on confidence should prevent most of it.',
  wrong='If accuracy falls off well before the model fits a microcontroller, on-device detection needs a different approach.',
  terms=[('TinyML', 'Machine learning on microcontrollers with kilobytes of memory and milliwatts of power.'),
         ('Microcontroller', 'A small, cheap processor with its own memory, found in most IoT devices.'),
         ('Quantization', 'Storing model weights with fewer bits, for example 8-bit integers instead of 32-bit floats.'),
         ('Pruning', 'Removing weights or features that contribute little.'),
         ('Energy per inference', 'How much energy one prediction takes, measured in millijoules.'),
         ('Poisoning', 'Feeding a learning system crafted data so that it learns to accept an attack.')],
  data=[('res', 'toniot', 'IoT network data with attacks to train and shrink the detector.')]),

 'planned-federated': dict(
  goal='A federated intrusion-detection benchmark with controlled data skew across sites, a comparison of aggregation rules under poisoning with their cost to unusual honest sites, and gateway-level profiles of training traffic, time and energy.',
  argument='With mildly different traffic at each site, a federated model should come close to one trained on pooled data, and the gap should widen as sites become more distinct unless each keeps a small local layer. One client that scales its update can steer plain averaging; median-style rules resist it, but they also push aside honest sites whose normal traffic looks unusual.',
  wrong='If robust aggregation stops poisoning without hurting unusual honest sites, the trade-off the project starts from does not exist.',
  terms=[('Federated learning', 'Training one model across many sites that share model updates, never their data.'),
         ('Client', 'One participating site, here a gateway.'),
         ('Aggregation rule', 'How the server combines client updates: plain averaging, median, trimmed mean and others.'),
         ('Non-IID data', 'When each site\'s data come from a different distribution, such as different devices and attacks.'),
         ('Backdoor', 'A hidden behavior planted in a model, such as ignoring one attack.'),
         ('Personalization', 'Keeping a small part of the model local to each site.')],
  data=[('res', 'cic23', 'IoT attack traffic split across simulated gateways.'),
        ('res', 'toniot', 'A second dataset to check that the findings hold.')]),

 'planned-adversarial': dict(
  goal='A library of evasion attacks that keep network traffic valid, re-measured robustness of common detectors under those limits, and evidence on which defenses hold against adaptive attackers and at what false-alarm cost.',
  argument='Many attacks that change features freely produce traffic that could not exist or no longer attacks anything. Once packets must stay valid and the attack must still work, far fewer evasions should remain, so the reported weakness of intrusion detectors is overstated. Training on realistic adversarial traffic should harden a detector at a modest false-alarm cost, though adaptive attackers will still find gaps.',
  wrong='If realistic, constraint-respecting attacks evade detectors about as often as unconstrained ones, the reported weakness is real.',
  terms=[('Evasion attack', 'Changing an input at test time so a trained model misclassifies it.'),
         ('Feature space vs problem space', 'Changing the numbers a model sees, versus changing the real packets; only the second has to stay valid.'),
         ('Constraint', 'A rule the attack must keep, such as valid packet sizes or a working attack.'),
         ('Adversarial training', 'Adding attack examples to training so the model learns to resist them.'),
         ('Adaptive attacker', 'An attacker who knows the defense and designs around it.'),
         ('Evasion rate', 'The share of attack samples that get past the detector.')],
  data=[('res', 'cic17', 'Network flows with attacks: the detectors under test and the traffic to perturb.')]),

 'planned-benchmark': dict(
  goal='An audit tool that flags shortcut fields in traffic datasets, re-measured accuracy for representative pipelines under honest splits, and a checklist for leak-free IoT benchmarks.',
  argument='Fields that describe the capture setup, such as addresses, ports, timestamps and TTL values, explain much of the near-perfect accuracy reported on some public datasets. Accuracy should fall most when the test traffic comes from an unseen network, then from unseen devices, and least for later traffic from the same network.',
  wrong='If pipelines keep their accuracy under time, network and device splits, the reported scores are honest and the shortcut worry is overstated.',
  terms=[('Shortcut feature', 'A field that predicts the label in a dataset for a reason that will not hold in real use.'),
         ('Random split', 'Shuffling all rows into train and test; it lets near-identical rows land on both sides.'),
         ('Time, network and device splits', 'Testing on later traffic, on another network, or on devices never seen in training.'),
         ('Data leakage', 'Any way the test set gives away its answers to the model.'),
         ('TTL', 'Time to live: a packet header field that often reveals the operating system or the capture setup.'),
         ('Generalization gap', 'The drop from the score on a random split to the score on an honest split.')],
  data=[('res', 'cic23', 'A popular IoT benchmark to audit.'),
        ('res', 'toniot', 'A second benchmark, to see whether shortcuts are common.')]),

 'planned-encrypted': dict(
  goal='A traffic classifier that never decrypts payloads, built on a small evolved feature set, an explanation-based audit of what it relies on, and a measured privacy-versus-overhead trade-off for padding and shaping defenses.',
  argument='Encryption hides what is said, not how much or when. A small set of packet-size and timing features should identify most apps, as feature selection did for device fingerprints. Padding alone should leave timing leaks, and only combined defenses should cut accuracy sharply, at a cost in bandwidth and delay.',
  wrong='If sizes and timing alone cannot identify apps reliably, the privacy risk is smaller than argued; if padding alone stops the classifier, the combined defenses are not needed.',
  terms=[('Encrypted traffic classification', 'Naming the app or service behind traffic without reading its contents.'),
         ('Metadata', 'What remains visible under encryption: packet sizes, timing, direction and handshake fields.'),
         ('Genetic algorithm', 'A search that evolves feature sets by keeping and mixing the best ones, as in our incident identification work.'),
         ('Padding', 'Adding bytes so packets look the same size.'),
         ('Traffic shaping', 'Changing when packets are sent to hide timing patterns.'),
         ('VPN', 'A virtual private network that wraps all traffic in one encrypted tunnel.')],
  data=[('res', 'vpn', 'Labeled encrypted traffic across app categories, with and without a VPN.')]),

 'planned-rf': dict(
  goal='A multi-day, multi-place radio fingerprint dataset from low-cost IoT radios, measurements of which radio features stay stable as conditions change, and a joint radio-and-traffic identity check tested against cloning.',
  argument='Every radio has tiny manufacturing flaws, and frequency offset and IQ imbalance should give the most stable cues, although some shift with temperature and supply voltage. A classifier trained in one place partly learns the channel, so training across channels or removing the channel first should keep more accuracy after a move. A clone that must fake both the radio and the traffic fingerprint is much harder to build.',
  wrong='If fingerprints learned on one day or in one room fall to chance on another, radio flaws are not stable enough to identify devices.',
  terms=[('RF fingerprint', 'The pattern of a radio\'s analog imperfections, which can identify one device among identical models.'),
         ('IQ samples', 'The raw in-phase and quadrature values a software-defined radio records.'),
         ('Carrier frequency offset', 'How far a transmitter\'s frequency is from where it should be.'),
         ('IQ imbalance', 'A mismatch between a radio\'s two signal paths, unique to each device.'),
         ('Channel', 'Everything between the transmitter and receiver, such as walls and reflections, which also shapes the signal.'),
         ('Software-defined radio', 'A radio whose signal processing runs in software, such as GNU Radio.')],
  data=[('res', 'oracle', 'Recordings from bit-similar radios: the public benchmark.'),
        ('own', 'Your own recordings', 'Bursts from lab IoT radios recorded with GNU Radio over days and in different rooms.', 'The stability tests that no public dataset covers.')]),

 'planned-pqc': dict(
  goal='Measured post-quantum handshake costs on common IoT boards in a real protocol, a map of which devices can move now and which need protocol changes, and a test of how traffic-based security tools cope with post-quantum traffic.',
  argument='Post-quantum key exchange should be affordable on mid-range boards; signatures and certificate chains, not key exchange, should dominate the bytes on the air. For the smallest radios, protocol changes such as cached or compressed certificates should matter more than faster cryptography, and fingerprinting and intrusion models trained on today\'s handshakes should misread post-quantum ones until retrained.',
  wrong='If post-quantum key exchange is too slow or too large even on mid-range boards, the cheap path the project argues for does not exist.',
  terms=[('Post-quantum cryptography', 'Encryption and signatures designed to resist attacks by future quantum computers.'),
         ('ML-KEM and ML-DSA', 'The NIST-standard post-quantum key exchange (FIPS 203) and signature (FIPS 204) schemes.'),
         ('Handshake', 'The start of a secure connection, where keys are agreed and certificates checked.'),
         ('Harvest now, decrypt later', 'Recording encrypted traffic today in order to decrypt it once quantum computers can.'),
         ('Hybrid mode', 'Using a post-quantum and a classical algorithm together, so the connection is safe if either holds.'),
         ('MQTT', 'A lightweight messaging protocol used by many IoT devices, often run over TLS.')],
  data=[('own', 'Your own measurements', 'Handshake time, memory, energy and bytes on lab boards (Raspberry Pi first, then a microcontroller).', 'The main data of the project.'),
        ('res', 'oqs', 'Not a dataset: the libraries that produce the post-quantum handshakes you measure.')]),

 'planned-blockchain': dict(
  goal='A prototype that pairs ledger credentials with traffic fingerprints, capacity measurements on fog-class hardware, and design rules drawn from attacks on the contracts and gateways.',
  argument='A ledger credential and a traffic fingerprint fail in different ways: a clone can copy a credential but behaves like a different device. Together they should catch clones that pass either check alone. The ledger itself should keep up if fingerprint baselines are updated in batches; the weak point is more likely a compromised gateway.',
  wrong='If the combined check catches no more clones than the better single check, the ledger adds cost without adding security.',
  terms=[('Permissioned blockchain', 'A shared ledger that only approved organizations can write to, such as Hyperledger Fabric.'),
         ('Smart contract', 'Code stored on the ledger that runs the same way for every participant, here the identity rules.'),
         ('Device cloning', 'Copying a device\'s credentials onto another device.'),
         ('Fog node', 'A small computer between devices and the cloud, such as a gateway, that can run the ledger.'),
         ('Revocation', 'Marking a credential as no longer valid, for every participant at once.'),
         ('Traffic fingerprint', 'A summary of how a device normally talks, used to check that it is what it claims.')],
  data=[('res', 'cic23', 'IoT traffic for the fingerprints that the ledger check is compared with.'),
        ('own', 'Traffic you capture', 'Captures from testbed devices, including staged clones.', 'The cloning and tampering attacks.')]),

 'planned-acoustic': dict(
  goal='A side-by-side measurement of keystroke leakage through earbuds, smart speakers and call apps, an account of which audio-processing stages remove the leak, and cheap defenses with their cost to call quality.',
  argument='Call compression and lower sample rates should remove much of the fine timing that ranging attacks need, while attacks on spectral features degrade less. Noise suppression and resampling should remove the most, and mixing down to mono should remove ranging entirely. Quiet masking noise in the keystroke band should cut leakage with little cost to the call.',
  wrong='If keystrokes are recovered through call apps about as well as from a phone next to the keyboard, the audio pipeline does not protect users as argued.',
  terms=[('Acoustic side channel', 'Information leaked by sound, here which keys are pressed.'),
         ('TDoA', 'Time difference of arrival: the gap between when a sound reaches two microphones, which places its source.'),
         ('Sample rate', 'How many times per second audio is measured; lower rates lose fine timing.'),
         ('Codec', 'Software that compresses audio for a call, such as Opus.'),
         ('Noise suppression', 'Processing that removes sounds that are not speech, often including key presses.'),
         ('IRB', 'Institutional Review Board: approves research that records people.')],
  data=[('own', 'Your own recordings', 'One typing session captured at once by a phone, earbuds and a video call, from consenting volunteers.', 'The leakage measurement for every device and app.')]),

 'planned-rag': dict(
  goal='A red-team test set for campus chatbots, a measured comparison of retrieval designs under attack, and defenses tuned to block attacks without breaking good answers.',
  argument='When nothing checks retrieved text, one planted page that matches a common question should be enough to change the answer. Keyword search favors keyword-stuffed pages while query rewriting spreads retrieval over more passages, so the net effect of hybrid retrieval depends on the attack. Source allowlists should block most attacks at the cost of useful unofficial answers.',
  wrong='If planted pages rarely change answers even with no defense, the chatbot is sturdier than argued; if a defense blocks attacks only by refusing most good questions, it is not usable.',
  terms=[('RAG', 'Retrieval-augmented generation: a language model that answers from passages it retrieves first.'),
         ('Prompt injection', 'Text that tries to override a model\'s instructions, typed by a user or hidden in a retrieved page.'),
         ('Indirect prompt injection', 'Instructions hidden in content the model reads, not typed by the user.'),
         ('Poisoning', 'Planting content so it is retrieved and changes the answer.'),
         ('Hybrid retrieval', 'Combining keyword search (BM25) with vector search, often with query rewriting.'),
         ('Red-teaming', 'Attacking a system on purpose, with permission, to find its weaknesses.')],
  data=[('own', 'A local copy of public university pages', 'Pages saved into a sandbox. Never the live chatbot.', 'The knowledge base the test chatbot answers from, and where attack pages are planted.'),
        ('res', 'owasp', 'Not a dataset: the risk list that sets which attacks the test set covers.')]),

 'planned-llmsoc': dict(
  goal='An alert-triage test set with labeled incidents and analyst-style context, a comparison of rule, model and retrieval-based triage at fixed analyst budgets, and a claim checker for triage notes.',
  argument='Adding asset records, recent tickets and related alerts should let a language model separate real incidents from noisy rule hits better than severity labels alone. Most of its errors should come from context it claims but the records do not contain, so checking each claim against the records should catch many of them. Text an attacker controls inside an alert can carry instructions into the model.',
  wrong='If the model with context ranks alerts no better than rule severity within the analyst\'s budget, it does not earn its cost.',
  terms=[('SOC', 'Security operations center: the team that watches alerts and responds to incidents.'),
         ('Alert triage', 'Deciding which alerts to look at first.'),
         ('False positive', 'An alert that turns out not to be an attack.'),
         ('Analyst budget', 'How many alerts an analyst can check in a shift; triage is scored on what lands inside it.'),
         ('Hallucination', 'A confident statement by a model that the sources do not support.'),
         ('Retrieval', 'Fetching records related to an alert to give the model context.')],
  data=[('res', 'bots', 'Logs and alerts from a staged attack; you label twenty or more alerts by hand.'),
        ('res', 'attack', 'Not a dataset: the shared names for attacker techniques, used to tag the labeled incidents.')]),

 'planned-fairness': dict(
  goal='A map of how far apart the settings that serve group parity and benefit inequality sit on census tasks from many states, a measured answer to how small a validation set can be, and a tuning procedure that reports its own uncertainty.',
  argument='Two reasonable fairness goals, equal outcomes across groups and an even spread of benefit across individuals, should pull apart on most tasks, most of all where the groups\' base rates differ. Below a few hundred rows per group, the setting picked on validation data should often not be the best one on fresh data.',
  wrong='If the two goals move together, one setting serves both and the trade-off disappears; if small validation sets pick the same setting as large ones, tuning is more reliable than argued.',
  terms=[('Group parity', 'Equal rates of positive predictions across groups.'),
         ('Benefit inequality', 'How unevenly the benefit of the predictions is spread across individuals, measured here with a generalized entropy index.'),
         ('Base rate', 'How common the positive label is in each group.'),
         ('Fairness penalty', 'An extra term in the training loss that pushes a model toward a fairness goal; its weight is the knob.'),
         ('Validation set', 'Held-out data used to pick settings; if it is too small, the pick is noise.'),
         ('Distribution shift', 'When new data, such as another state or year, differ from the data used for tuning.')],
  data=[('res', 'folktables', 'Census prediction tasks for every state and several years, so a setting can be tested where the data shift.')]),
}


def _dataset(entry, RES, REF):
    kind = entry[0]
    if kind == 'res':
        _, key, use = entry
        name, link, what = RES[key]
    elif kind == 'ref':
        _, key, name, what, use = entry
        link = REF[key][3]
    else:
        _, name, what, use = entry
        link = None
    n = f'<a href="{link}">{name}</a>' if link else f'<b>{name}</b>'
    return f'<li><span class="dn">{n}</span><span class="dw">{what}</span><span class="du"><b>In this project:</b> {use}</span></li>'


def section(slug, RES, REF):
    d = B.get(slug)
    if not d:
        return ''
    terms = ''.join(f'<div><dt>{E(t)}</dt><dd>{E(x)}</dd></div>' for t, x in d['terms'])
    data = ''.join(_dataset(e, RES, REF) for e in d['data'])
    return ('<section class="pbrief">\n<h2>Project brief</h2>\n'
            '<dl class="garg">'
            f'<div class="g"><dt>Goal</dt><dd>{E(d["goal"])}</dd></div>'
            f'<div class="a"><dt>Starting argument</dt><dd>{E(d["argument"])}</dd></div>'
            f'<div class="w"><dt>What would prove it wrong</dt><dd>{E(d["wrong"])}</dd></div>'
            '</dl>\n'
            '<p class="muted small">A starting argument is the position the project begins from. The research tests it; it is not a result. '
            'The <a href="#research-questions">research questions</a> split it into parts, and the <a href="#milestones">milestones</a> and '
            '<a href="#start-here">first month</a> give the steps.</p>\n'
            f'<h3>Key terms</h3>\n<dl class="terms">{terms}</dl>\n'
            f'<h3>Datasets</h3>\n<ul class="dsets">{data}</ul>\n'
            '</section>\n')


# Key terms for the published pages, so a new student can read each one without a search.
TERMS_PUB = {
 'vehicles': [('GPS jammer', 'A cheap transmitter that drowns out satellite signals, so receivers nearby lose their position.'),
              ('Software-defined radio', 'A radio whose signal processing runs in software, used here as a roadside monitoring point.'),
              ('Received signal strength', 'How strong a signal arrives at a receiver; phones report it for GPS satellites, and a jammer distorts it.'),
              ('CAN bus', 'The shared network inside a car over which its computers exchange messages, readable through the diagnostic port.'),
              ('Driver identification', 'Telling who is driving from how the car is driven or started.'),
              ('Edge computing', 'Running the analysis on or near the device, here in the car, so results arrive while they are still useful.')],
 'perception': [('Line of sight', 'The straight path a camera or lidar can see along; anything behind a truck is out of it.'),
                ('Lidar', 'A sensor that measures distance with laser pulses and builds a 3D point cloud.'),
                ('Augmented vehicular reality', 'Cars sharing what their sensors see so each can place hidden objects into its own view.'),
                ('Sensor fusion', 'Combining several sensors, here phone and car sensors, into one estimate.'),
                ('Crowd-sensing', 'Combining data from many drives or many users over the same road.'),
                ('Few-shot detection', 'Teaching a detector a new kind of object from a handful of labeled examples.')],
 'driver-behavior': [('Driver scoring', 'Turning driving events, such as harsh braking, into a score of how safely someone drives.'),
                     ('Harsh braking and harsh start', 'Deceleration or acceleration beyond a threshold, read from the car\'s own data.'),
                     ('Real time', 'During the trip, so feedback arrives while it can still change behavior.'),
                     ('Gamification', 'Using game elements such as achievements and leaderboards to motivate people.'),
                     ('In-vehicle data', 'Signals the car itself records, such as speed, pedal positions and steering.'),
                     ('Simulated trip', 'A drive in a driving simulator, used here to compare with real-world trips.')],
 'quantum-ids': [('Hybrid quantum-classical network', 'A deep-learning model in which a small quantum circuit makes part of the decision.'),
                 ('Qubit', 'The basic unit of a quantum computer, which can be in a combination of 0 and 1.'),
                 ('DDoS', 'Distributed denial of service: flooding a network or service with traffic from many machines.'),
                 ('Wavelet transform', 'A way to break a signal into patterns at different scales; here it turns records into images a CNN can read.'),
                 ('CNN', 'Convolutional neural network: a model that learns local patterns in images.'),
                 ('Software-defined network', 'A network whose routing is controlled by software from a central controller.')],
 'quantum-spectra': [('Raman spectrum', 'The pattern of light a sample scatters under a laser; each molecule has its own fingerprint.'),
                     ('Quanvolution', 'A convolution in which a small quantum circuit, instead of a classical filter, slides over the input.'),
                     ('Expectation value', 'The average result of measuring a qubit many times; it becomes the feature the network reads.'),
                     ('Entanglement', 'A link between qubits so that they cannot be described separately.'),
                     ('QPU', 'Quantum processing unit: real quantum hardware, here an IonQ processor, as opposed to a simulator.'),
                     ('Weathered microplastics', 'Small plastic particles changed by sun and water, which makes them harder to identify.')],
 'iot-identity': [('Device fingerprinting', 'Telling what kind of device sent traffic from the traffic itself.'),
                  ('Packet header', 'The fields at the start of a packet, such as addresses, ports and flags, readable without the payload.'),
                  ('Feature selection', 'Choosing a small set of inputs that carries most of the information; filter, wrapper, embedded and search methods are its four families.'),
                  ('Genetic algorithm', 'A search that evolves candidate solutions by keeping and mixing the best ones.'),
                  ('Weighted accuracy', 'Accuracy averaged over classes in proportion to how many samples each has.'),
                  ('Botnet', 'A network of compromised machines controlled by an attacker.')],
 'side-channels': [('Side channel', 'Information leaked by a system\'s physical behavior, such as sound, timing or power, rather than by its data.'),
                   ('TDoA', 'Time difference of arrival: the gap between when a sound reaches two microphones, which places its source.'),
                   ('Cross-correlation', 'Sliding two signals past each other to find the lag at which they match best.'),
                   ('Sampling rate', 'How many audio samples are taken per second; higher rates give finer timing.'),
                   ('Clustering', 'Grouping similar items without labels, here keystrokes that sound alike.'),
                   ('Language model', 'A model of which words are likely; this attack needs none, so it works on random passwords.')],
 'applied-ai': [('Explainable AI', 'Methods that show which inputs drove a model\'s decision.'),
                ('LIME', 'An explanation method that fits a simple model around one prediction by trying small changes to the input.'),
                ('SHAP', 'An explanation method that shares credit for a prediction among the inputs, based on Shapley values.'),
                ('What-If Tool', 'Google\'s tool for probing a model by changing inputs and comparing outcomes.'),
                ('Employee attrition', 'Employees leaving an organization; predicting it is a common HR use of machine learning.'),
                ('Fairness tuning', 'Adjusting a setting during training so that a model\'s decisions meet a fairness goal.')],
 'wireless-ffr': [('Subcarrier', 'One of the many narrow frequency slices into which a cell\'s band is divided.'),
                  ('Frequency reuse', 'Using the same frequencies again in other cells; neighbors must avoid sharing at their edges.'),
                  ('Fractional frequency reuse', 'Cell centers reuse the whole band while cell edges get slices their neighbors do not use.'),
                  ('Interference', 'Signals from neighboring cells that drown out the wanted signal, worst at the cell edge.'),
                  ('Throughput', 'How much data the cell delivers per second.'),
                  ('Jain\'s fairness index', 'A number from 0 to 1 for how evenly throughput is shared; 1 means everyone gets the same.')],
}


def terms_section(slug):
    t = TERMS_PUB.get(slug)
    if not t:
        return ''
    items = ''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in t)
    return f'<section class="pbrief">\n<h2>Key terms</h2>\n<dl class="terms">{items}</dl>\n</section>\n'
