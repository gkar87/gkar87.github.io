# Seven open projects in explainable AI, added Nov 28, 2026 at GK's request ("Add all seven").
# Each one is a good first project: public data, a laptop is enough, and the starter script in
# research/code/ runs on day one. Plans only: no results are claimed. Every paper cited was
# checked on the web on Nov 28, 2026 (see headstart.REF).

import seo
import discuss
import directions
from headstart import REF

D, T, S, F = discuss.D, discuss.T, discuss.S, discuss.F

XAI = [
    ('planned-xai-signs', 'What does a traffic-sign classifier look at?'),
    ('planned-xai-driver', 'Who is driving, and what gives them away?'),
    ('planned-xai-phishing', 'Why is this link phishing? Explaining phishing detectors'),
    ('planned-xai-malware', 'Seeing malware: what an image-based malware classifier looks at'),
    ('planned-xai-spam', 'Which words make a message spam? Explaining a text filter'),
    ('planned-xai-iot', 'What gives an IoT device away? Explaining device fingerprints'),
    ('planned-xai-quantum', 'Which gates matter? Explaining quantum classifiers'),
]

# where each sits in the research map and the "more in" links
DIR = {'planned-xai-signs': 1, 'planned-xai-driver': 1, 'planned-xai-malware': 2, 'planned-xai-quantum': 2,
       'planned-xai-iot': 3, 'planned-xai-phishing': 4, 'planned-xai-spam': 4}

RES_NEW = {
 'gtsrb': ('GTSRB, German traffic sign benchmark', 'https://benchmark.ini.rub.de/', 'More than 50,000 images of 43 sign classes.'),
 'hcrldrive': ('HCRL driving dataset', 'https://sites.google.com/hksecurity.net/hcrl/Datasets/driving-dataset', 'Ten drivers, 51 in-car signals logged once a second; cite the paper when you use it.'),
 'phiusiil': ('PhiUSIIL phishing URL dataset', 'https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset', '235,795 legitimate and phishing URLs with 54 features.'),
 'malnet': ('MalNet', 'https://arxiv.org/abs/2102.01072', 'Over a million malware images in 696 families; the paper links the download.'),
 'smsspam': ('SMS Spam Collection', 'https://archive.ics.uci.edu/dataset/228/sms+spam+collection', '5,574 text messages labeled spam or ham.'),
 'unswiot': ('UNSW IoT traffic traces', 'https://iotanalytics.unsw.edu.au/iottraces.html', 'Packet captures from a smart home with a list of each device\'s address.'),
}

STARTS_NEW = {
 'planned-xai-signs': ([], ['gtsrb', 'pytorch', 'captum']),
 'planned-xai-driver': ([], ['hcrldrive', 'sklearn', 'shap']),
 'planned-xai-phishing': ([], ['phiusiil', 'sklearn', 'shap']),
 'planned-xai-malware': ([], ['malnet', 'pytorch', 'captum']),
 'planned-xai-spam': ([], ['smsspam', 'sklearn', 'hf']),
 'planned-xai-iot': ([], ['unswiot', 'scapy', 'shap']),
 'planned-xai-quantum': ([], ['pennylane', 'qiskit', 'sklearn']),
}

SHORT_NEW = {
 'planned-xai-signs': ('When a car\'s camera reads a sign, what part of the image is it really looking at?', 'Heat maps are the usual answer, but some of them look the same even for a model that learned nothing.', 'Draw heat maps for a sign classifier, put each method through sanity checks, and test whether the maps find a sticker that fools the model.', 'How we will test it'),
 'planned-xai-driver': ('Which of a car\'s signals give away who is driving?', 'Telling drivers apart protects against theft, but the same signals can identify people who never agreed to it.', 'Train a driver classifier on a public dataset, explain it, and check how much a dongle or phone app could learn.', 'How we will test it'),
 'planned-xai-phishing': ('Do phishing detectors catch real warning signs, or quirks of their training data?', 'Reported accuracy is often near perfect, which can hide a shortcut that fails on new links.', 'Explain a detector on a large public URL dataset, flag features that are too good to be true, and compare the model\'s reasons with a reader\'s.', 'How we will test it'),
 'planned-xai-malware': ('When malware is drawn as an image, what does a classifier recognize?', 'Image classifiers sort malware families well, but they may learn the packer or the padding instead of the malware.', 'Explain a family classifier, map its hot spots back to parts of the file, and check that the findings hold on a much larger dataset.', 'How we will test it'),
 'planned-xai-spam': ('Which words make a message spam, and can a spammer fool the explanation too?', 'Text is the easiest place to compare explanation methods, because everyone can read the input.', 'Compare four ways of explaining a spam filter, then pad spam with harmless words and see whether the explanations notice.', 'How we will test it'),
 'planned-xai-iot': ('What does a network use to tell a camera from a smart plug?', 'If a device classifier learned addresses instead of behavior, it will fail in the next home it is used in.', 'Explain a device classifier on public smart-home traffic, remove identifier fields, and see what the model relies on then.', 'How we will test it'),
 'planned-xai-quantum': ('Which gates in a quantum classifier actually matter?', 'Quantum models are hard to inspect, and claims about what entanglement adds are rarely tested.', 'Measure each gate\'s contribution with Shapley values, check the ranking is stable, and prune low-value gates.', 'How we will test it'),
}

CONTRIB_NEW = {
 'planned-xai-signs': ['Sanity-check results for common heat-map methods on traffic signs.', 'A patch test that shows whether explanations notice a physical attack.', 'A notebook that later students can start from.'],
 'planned-xai-driver': ['A ranked, explained list of the signals that identify drivers.', 'A measured answer to how much a dongle or app could learn about who drives.', 'A notebook that later students can start from.'],
 'planned-xai-phishing': ['A shortcut audit of a large phishing URL dataset.', 'A comparison of model explanations with what readers point to.', 'A notebook that later students can start from.'],
 'planned-xai-malware': ['Family-by-family maps of what an image-based classifier relies on, tied to parts of the file.', 'Evidence on whether findings from a small dataset hold on a large one.', 'A notebook that later students can start from.'],
 'planned-xai-spam': ['A side-by-side test of four explanation methods on the same text filter.', 'A measure of how easily padding fools both the filter and its explanations.', 'A notebook that later students can start from.'],
 'planned-xai-iot': ['An explained account of what identifies each device type, with and without identifier fields.', 'A check of whether those explanations hold over time.', 'A notebook that later students can start from.'],
 'planned-xai-quantum': ['Gate-level Shapley values for small quantum classifiers, with stability checks.', 'A test of whether entangling gates add value in these models.', 'Pruned circuits with their accuracy and depth.'],
}

RQX_NEW = [
 ('Which heat-map methods for a traffic-sign classifier pass sanity checks',
  'Occlusion and Grad-CAM pass; some plain gradient maps look much the same for a randomized model.',
  'Compare maps from the trained model, a shuffled-label model and a randomized model with rank correlation on GTSRB.'),
 ('When a sticker-like patch flips the prediction, does the heat map point at the patch?',
  'Faithful methods move to the patch when it changes the answer; others stay on the sign\'s outline.',
  'Add patches of different sizes and places, and measure the share of the map inside the patch when the prediction flips.'),
 ('Do the maps show the model leaning on the background',
  'For a few classes, part of the evidence comes from around the sign, not from the sign itself.',
  'Measure how much of each map falls outside the sign, per class, and retrain with the background masked.'),
 ('Which in-car signals identify a driver, and do different explanation methods agree on them?',
  'Pedal and steering behavior carry most of the identity, and the methods agree on the top few signals.',
  'Compare permutation importance, SHAP and drop-and-retrain on the HCRL data with a split in time.'),
 ('Is the driver recognized by habits, or by the route and the car',
  'Some top signals describe the trip (engine temperature, fuel) rather than the person, and lose value on new trips.',
  'Explain models tested on nearby and on separate stretches of driving, and compare which signals stay on top.'),
 ('How much of a driver\'s identity leaks through the few signals an insurance dongle',
  'A handful of signals still tells drivers apart well above chance.',
  'Retrain with only the signals a dongle or phone app would see and report accuracy and the signals it uses.'),
 ('Which features of a phishing URL dataset predict the label almost perfectly on their own',
  'Some ready-made features score near perfectly alone because of how legitimate and phishing pages were collected.',
  'Train one-feature models on each feature, then read samples of the flagged ones to explain why they work.'),
 ('Do SHAP and LIME explanations of a URL detector point to the same parts of a link',
  'The methods agree with each other more than with readers, who look at the domain first.',
  'Have two readers mark the suspicious part of fifty links, and compare with each method\'s top features.'),
 ('How well does a detector built only from the URL text hold up on links from a newer source?',
  'Accuracy drops on newer links, and the explanations show which features stopped working.',
  'Train on the public dataset, test on a separately collected, newer list of links, and compare explanations.'),
 ('Which regions of a malware image does a family classifier rely on',
  'For most families the important rows fall in code and data sections rather than in the header.',
  'Map each image row back to a file offset and section, and total the explanation weight per section.'),
 ('Do explanations reveal that some families are recognized by a packer',
  'Some families share a packer or padding pattern that the model uses as a shortcut.',
  'Compare explanations within and across families, and test the model on the same families packed differently where available.'),
 ('Do the explanations found on a small dataset (Malimg) hold on a large one',
  'The broad pattern holds but the exact regions shift with the larger, more varied data.',
  'Repeat the analysis on a MalNet subset with the same families or types and compare the per-section totals.'),
 ('Do word-deletion, LIME, SHAP and a model\'s own weights agree',
  'They agree on obvious spam words and disagree on short or unusual messages.',
  'Compare the top words from each method on fifty messages with rank correlation.'),
 ('When a spammer adds harmless words to slip past the filter, do the explanations reveal the trick?',
  'The filter flips after a few added words, and the explanations still point at the original spam words.',
  'Pad spam with common ham words until it flips, and check what the explanations say before and after.'),
 ('Do explanations of a small transformer model agree with those of a simple word-count model',
  'The transformer\'s explanations are less stable, and its attention weights often disagree with gradient-based ones.',
  'Fine-tune a small transformer, explain it with integrated gradients and attention, and compare with the word-count model.'),
 ('Which traffic features identify each type of IoT device, and do explanation methods agree on them?',
  'Packet sizes and timing identify most devices, and the methods agree on the top features.',
  'Train a device classifier on flows from the UNSW traces and compare SHAP with permutation importance.'),
 ('How much accuracy is left once addresses, ports and server names are removed',
  'Accuracy drops for some devices, and the model shifts to sizes and timing.',
  'Retrain without identifier fields and compare accuracy and top features per device.'),
 ('Do a device\'s explanations stay the same across months',
  'Explanations drift after firmware updates, which signals when a classifier needs retraining.',
  'Train on one month of traces and explain predictions on a later month.'),
 ('Which gates in a small variational quantum classifier contribute most to its accuracy',
  'A few rotation gates carry most of the accuracy, and the ranking is stable across random starts.',
  'Estimate gate Shapley values over several random starts and value functions, and compare rankings.'),
 ('Do the entangling gates add value, or could a circuit without them do as well?',
  'In small classifiers on simple data, entangling gates add little.',
  'Compare the entangling gates\' values with the rotations\', and retrain a circuit without them.'),
 ('Can gates with low value be removed to make circuits shorter',
  'Pruning low-value gates keeps accuracy while cutting depth.',
  'Prune by value, retrain, and compare accuracy and depth in simulation and under a hardware noise model.'),
]

SEO_T = {
 'planned-xai-signs': 'What does a sign classifier look at?',
 'planned-xai-driver': 'Explaining driver identification from car data',
 'planned-xai-phishing': 'Explaining phishing URL detectors',
 'planned-xai-malware': 'Explaining image-based malware classifiers',
 'planned-xai-spam': 'Explaining a spam filter word by word',
 'planned-xai-iot': 'Explaining IoT device fingerprints',
 'planned-xai-quantum': 'Which gates matter in quantum classifiers?',
}
SEO_D = {
 'planned-xai-signs': 'An open student project: heat maps for a traffic-sign classifier, sanity checks, and whether the maps catch a sticker attack.',
 'planned-xai-driver': 'An open student project: which in-car signals identify the driver, explained, and how much a dongle or app could learn.',
 'planned-xai-phishing': 'An open student project: explain a phishing URL detector and check whether its accuracy comes from real warning signs.',
 'planned-xai-malware': 'An open student project: explain an image-based malware classifier and map what it uses back to parts of the file.',
 'planned-xai-spam': 'An open student project: compare ways of explaining a spam filter and test whether padding fools the explanations.',
 'planned-xai-iot': 'An open student project: explain what identifies IoT devices in network traffic, with and without addresses.',
 'planned-xai-quantum': 'An open student project: measure how much each gate in a quantum classifier contributes, with Shapley values.',
}

DISC = {
 'planned-xai-signs': ({D, T}, 'A camera model decides; the stress test is whether its explanation can be trusted.',
  'Students and engineers can tell which heat maps to believe for a perception model, and see an attack in the map.',
  ['Small, clean images make the task easier than a real camera feed.', 'Heat maps can pass sanity checks and still mislead.'],
  'Sanity-check scores per method, and the share of heat on the patch when an attack flips the answer.'),
 'planned-xai-driver': ({S, F, D, T}, 'In-car signals are the input; the driver\'s habits are the fingerprint.',
  'A clear account of which signals identify drivers, useful for anti-theft design and for privacy rules.',
  ['Ten drivers on fixed routes is a small, tidy sample.', 'Explanations of correlated signals can split credit in confusing ways.'],
  'Accuracy on separated stretches of driving, agreement between methods, and accuracy from dongle signals alone.'),
 'planned-xai-phishing': ({D, T}, 'A detector decides; the stress test is whether its reasons are real.',
  'Detectors that rely on warning signs people also recognize, and a dataset audit others can reuse.',
  ['Reader annotations are subjective and few.', 'A newer list of links may differ in ways that are hard to control.'],
  'Flagged shortcut features with reasons, agreement with readers, and accuracy on newer links.'),
 'planned-xai-malware': ({F, D, T}, 'The program\'s bytes become an image; the stress test asks what the classifier really learned.',
  'Analysts can see whether a family classifier keys on code or on packing, and trust it accordingly.',
  ['Mapping image rows to file sections needs care with each file format.', 'Older datasets may not reflect today\'s malware.'],
  'Explanation weight per file section, and how well it carries from the small dataset to the large one.'),
 'planned-xai-spam': ({D, T}, 'A text filter decides; the stress test is fooling the filter and its explanation.',
  'A clear, readable comparison of explanation methods, and a warning sign for padding attacks.',
  ['Text messages are short, which makes some methods unstable.', 'Results on spam may not carry to longer documents.'],
  'Agreement between methods, the number of words a flip takes, and what the explanations show before and after.'),
 'planned-xai-iot': ({S, F, D, T}, 'Traffic is the signal; a device\'s behavior is its fingerprint.',
  'Device classifiers that rely on behavior and keep working in a new network.',
  ['One lab\'s smart home is a small, specific sample.', 'Flow features depend on the tool used to extract them.'],
  'Accuracy and top features with and without identifier fields, and over months.'),
 'planned-xai-quantum': ({D, T}, 'A quantum circuit decides; Shapley values ask which parts of it matter.',
  'Shorter circuits that keep their accuracy, and evidence on what entanglement adds.',
  ['Shapley values take many circuit runs, which limits circuit size.', 'Toy data may favor simple circuits.'],
  'Stable gate rankings across starts, and accuracy against depth after pruning.'),
}

DIRS = {
 'planned-xai-signs': {
  'goal': 'A sign classifier with heat maps for every class, and a sanity check showing which maps you can trust.',
  'steps': [
   ('Run the starter', 'Week 1',
    ['Download GTSRB and run `planned-xai-signs.py --data` on the training folder.',
     'Open `signs_heatmaps.png` and write one line on what each map shows.'],
    'the script runs on the real images and you have looked at every map.'),
   ('Move to a CNN', 'Weeks 2 and 3',
    ['Train a small CNN in PyTorch and get Grad-CAM and occlusion maps with Captum.',
     'Repeat the shuffled-label sanity check for both methods.'],
    'you have a table of map correlation for each method and each check.'),
   ('Plan the patch test', 'Week 4',
    ['Read the stop-sign sticker paper below.',
     'Write a one-page plan: patch sizes and places, and how you will measure whether the map finds the patch.'],
    'the plan fits on one page and names the measure.'),
  ]},
 'planned-xai-driver': {
  'goal': 'A driver classifier with explanations, and a first answer to how much a dongle could learn.',
  'steps': [
   ('Run the starter', 'Week 1',
    ['Download the HCRL driving dataset and run `planned-xai-driver.py --data` on it.',
     'Rename the dongle signal list in the script to the real column names.'],
    'the script reports accuracy, top signals and the dongle-only accuracy.'),
   ('Make the split honest', 'Weeks 2 and 3',
    ['Leave a gap of several minutes between training and test windows for each driver.',
     'Compare accuracy and top signals with and without the gap.'],
    'you can say which signals survive the stricter split.'),
   ('Compare explanations', 'Week 4',
    ['Add SHAP and drop-and-retrain importance.',
     'Make one chart per driver with the top signals from each method.'],
    'the charts are saved and you have written what they agree on.'),
  ]},
 'planned-xai-phishing': {
  'goal': 'A phishing detector with explanations, and a list of dataset features that are too good to be true.',
  'steps': [
   ('Run the starter', 'Week 1',
    ['Download PhiUSIIL and run `planned-xai-phishing.py --data` with `--given`.',
     'Write down every feature the shortcut check flags.'],
    'you have the flagged list and the URL-only accuracy.'),
   ('Explain the flags', 'Weeks 2 and 3',
    ['Read twenty URLs on each side of the threshold for every flagged feature.',
     'Write one line per feature on why it separates the classes.'],
    'each flagged feature has a written reason.'),
   ('Plan the reader test', 'Week 4',
    ['Pick fifty URLs, and agree with a second person on how to mark the suspicious part.',
     'Mark them, and compare with the SHAP top features.'],
    'you have a first agreement number between readers and the model.'),
  ]},
 'planned-xai-malware': {
  'goal': 'A malware family classifier with heat maps, and a first map from hot rows to parts of the file.',
  'steps': [
   ('Run the starter', 'Week 1',
    ['Get a copy of the Malimg images whose counts match the paper, and run `planned-xai-malware.py --data` on it.',
     'Open `malware_heatmaps.png` and note which rows light up per family.'],
    'the script runs on real images and you have notes per family.'),
   ('Move to a CNN', 'Weeks 2 and 3',
    ['Train a small CNN and get Grad-CAM maps with Captum.',
     'Run the shuffled-label sanity check on both the CNN and the starter model.'],
    'you know which maps pass the check.'),
   ('Map rows to the file', 'Week 4',
    ['Work out how the image width turns a row into a byte offset.',
     'For one family, read the file layout and label which rows are header, code and data.'],
    'one figure shows the heat map beside the file\'s sections.'),
  ]},
 'planned-xai-spam': {
  'goal': 'A spam filter with three kinds of explanation, and a first padding attack.',
  'steps': [
   ('Run the starter', 'Week 1',
    ['Download the SMS Spam Collection and run `planned-xai-spam.py --data` on it.',
     'Note the top spam words and how many padding words a flip takes.'],
    'the script runs on the real messages.'),
   ('Add LIME and SHAP', 'Weeks 2 and 3',
    ['Explain fifty messages with LIME, SHAP and word deletion.',
     'Measure how often the methods agree on the top word.'],
    'you have an agreement table.'),
   ('Plan the bigger model', 'Week 4',
    ['Fine-tune a small transformer from Hugging Face on the same split.',
     'Read the attention paper below and plan how you will compare attention with integrated gradients.'],
    'the transformer is trained and the plan fits on one page.'),
  ]},
 'planned-xai-iot': {
  'goal': 'A device classifier on real smart-home traffic, explained with and without address fields.',
  'steps': [
   ('Make the flow table', 'Week 1',
    ['Download a day of the UNSW traces and the device list.',
     'Turn the captures into one row per flow with a device label, and drop the MAC address column.'],
    'you have a flow table for at least ten devices.'),
   ('Run the starter', 'Weeks 2 and 3',
    ['Run `planned-xai-iot.py --data` on the flow table.',
     'Check that every identifier-like column is caught by the shortcut check; add names to the list if not.'],
    'you have accuracy and top features with and without identifiers.'),
   ('Look across time', 'Week 4',
    ['Train on the first week, test on a later week.',
     'Compare the top features per device between the two.'],
    'you can name the devices whose explanations changed.'),
  ]},
 'planned-xai-quantum': {
  'goal': 'Gate values for a small quantum classifier, checked in two simulators.',
  'steps': [
   ('Run the starter', 'Week 1',
    ['Run `planned-xai-quantum.py` and open `quantum_gate_shapley.png`.',
     'Read the Shapley-values paper below and match the starter\'s steps to theirs.'],
    'you can explain each step of the starter in your own words.'),
   ('Rebuild in PennyLane', 'Weeks 2 and 3',
    ['Build the same circuit in PennyLane and train it on the same split.',
     'Check that both versions give the same accuracy and the same top gates.'],
    'the two rankings match.'),
   ('Test stability', 'Week 4',
    ['Repeat with five random starts and with loss instead of accuracy as the value.',
     'Plot the gate rankings side by side.'],
    'you can say whether the ranking is stable.'),
  ]},
}

RQS = {
 'planned-xai-signs': ['Which heat-map methods for a traffic-sign classifier pass sanity checks, and which look the same for a trained and a randomized model?',
                       'When a sticker-like patch flips the prediction, does the heat map point at the patch?',
                       'Do the maps show the model leaning on the background around a sign rather than the sign itself?'],
 'planned-xai-driver': ['Which in-car signals identify a driver, and do different explanation methods agree on them?',
                        'Is the driver recognized by habits, or by the route and the car\'s state on that trip?',
                        'How much of a driver\'s identity leaks through the few signals an insurance dongle or phone app collects?'],
 'planned-xai-phishing': ['Which features of a phishing URL dataset predict the label almost perfectly on their own, and are they real warning signs or artifacts of how the data was collected?',
                          'Do SHAP and LIME explanations of a URL detector point to the same parts of a link that a security-aware reader would?',
                          'How well does a detector built only from the URL text hold up on links from a newer source?'],
 'planned-xai-malware': ['Which regions of a malware image does a family classifier rely on, and which parts of the file do they come from?',
                         'Do explanations reveal that some families are recognized by a packer or by padding rather than by their own code?',
                         'Do the explanations found on a small dataset (Malimg) hold on a large one (MalNet)?'],
 'planned-xai-spam': ['Do word-deletion, LIME, SHAP and a model\'s own weights agree on which words made a message spam?',
                      'When a spammer adds harmless words to slip past the filter, do the explanations reveal the trick?',
                      'Do explanations of a small transformer model agree with those of a simple word-count model, and are attention weights a fair shortcut?'],
 'planned-xai-iot': ['Which traffic features identify each type of IoT device, and do explanation methods agree on them?',
                     'How much accuracy is left once addresses, ports and server names are removed, and what does the model use then?',
                     'Do a device\'s explanations stay the same across months and firmware updates?'],
 'planned-xai-quantum': ['Which gates in a small variational quantum classifier contribute most to its accuracy, and is the ranking stable across random starts?',
                         'Do the entangling gates add value, or could a circuit without them do as well?',
                         'Can gates with low value be removed to make circuits shorter and less noisy on real hardware, without losing accuracy?'],
}

LEAD = {
 'planned-xai-signs': 'A car\'s camera has to read signs correctly, even with stickers on them. This project draws heat maps of what a sign classifier looks at and tests whether those maps can be trusted: a good first project in explainable AI.',
 'planned-xai-driver': 'Cars log dozens of signals every second, and those signals can identify the driver. This project trains a driver-identification model on a public dataset and explains which signals give each driver away, which matters for theft protection and for privacy.',
 'planned-xai-phishing': 'Phishing detectors trained on large lists of links often report near-perfect accuracy. This project explains what those detectors rely on and checks whether the accuracy comes from real warning signs or from quirks of how the dataset was built.',
 'planned-xai-malware': 'Drawing a program\'s bytes as a grayscale image lets image classifiers sort malware into families. This project explains those classifiers, maps what they use back to parts of the file, and asks whether they learned the malware or its packaging.',
 'planned-xai-spam': 'Spam filters are one of the oldest uses of machine learning, and their inputs are words anyone can read. This project compares ways of explaining a text classifier, then tests how easily a spammer can fool both the filter and its explanation.',
 'planned-xai-iot': 'A network can often tell a camera from a smart plug by its traffic alone. This project explains what device classifiers rely on and checks whether they learned the device\'s behavior or just its addresses, which decides whether they work in another home.',
 'planned-xai-quantum': 'Quantum machine learning models are hard to look inside, even for the people who design them. This project measures how much each gate in a small quantum classifier contributes, and uses that to test claims about entanglement and to shorten circuits.',
}

WHY = {
 'planned-xai-signs': '<p>My perception work asks how a car can see more of the road; this project asks whether we can see what the car\'s model sees. Heat maps are the usual explanation for image models, but Adebayo and colleagues showed that some popular maps barely change when the model is randomized, so a map can look convincing and say nothing about the model. Traffic signs are a clean place to test this: the classes are clear, the images are small enough for a laptop, and stickers on a stop sign are a known physical attack, so we can ask whether the map notices when the model is fooled.</p>',
 'planned-xai-driver': '<p>Our PredriveID work showed that the rhythm of starting a car is enough to tell drivers apart. A public dataset of ten drivers lets students take the next step: train a driver classifier on in-car signals, then explain which signals carry the identity. That answer matters twice. It helps anti-theft systems pick reliable signals, and it tells privacy rules which signals should not leave the car, because a dongle or app that sees them can identify people.</p>',
 'planned-xai-phishing': '<p>Links are text that anyone can read, so phishing detection is an easy place to start with explainability: the model\'s reasons can be checked against your own. It is also a place where shortcuts hide. Large URL datasets are built by collecting legitimate and phishing pages from different sources, and features that reflect the collection rather than the attack can make a detector look almost perfect. This connects to the leak-free benchmark project, which asks the same question for network traffic.</p>',
 'planned-xai-malware': '<p>Turning a program into a grayscale image, one byte per pixel, lets standard image classifiers sort malware into families, and accuracy on public datasets is high. What the classifier recognizes is less clear. Because each row of the image is a slice of the file, a heat map can be mapped back to the header, the code or the data, which makes this a rare case where an explanation can be checked against something concrete. The project works with images only; no malware is ever run.</p>',
 'planned-xai-spam': '<p>Spam filtering is where many people first meet machine learning, and the inputs are words, so every explanation can be read and judged. That makes it the best place to compare explanation methods side by side before using them on security data that is harder to read. Spammers also adapt: adding harmless words is an old trick to slip past filters, and a useful explanation should show it happening.</p>',
 'planned-xai-iot': '<p>My IoT identity work fingerprints devices from their traffic. A known risk with such classifiers is that they learn where a device talks (its addresses and servers) rather than how it behaves, and then fail in a different network. Explanations can show which it is. The public UNSW smart-home traces give students real devices to start from without building a lab first.</p>',
 'planned-xai-quantum': '<p>Our hybrid quantum-classical detectors reached good accuracy with very few parameters, and the honest-benchmark project asks whether the quantum part helps. This project asks a complementary question: inside the circuit, which gates do the work? Heese and colleagues showed how to measure each gate\'s contribution with Shapley values. A four-qubit circuit can be simulated on a laptop, so students can learn quantum machine learning and explainability at the same time, and test whether the entangling gates matter.</p>',
}

FLOW = {
 'planned-xai-signs': [('Train', 'A small CNN on the German traffic sign benchmark.'), ('Explain', 'Occlusion, Grad-CAM and gradient maps for every class.'), ('Sanity check', 'Compare maps from trained, shuffled-label and randomized models.'), ('Patch test', 'Add sticker-like patches and see whether the maps find them.'), ('Report', 'A short paper or poster and the notebook.')],
 'planned-xai-driver': [('Windows', 'Cut each drive into one-minute windows of summary statistics.'), ('Identify', 'Train a driver classifier with a split in time.'), ('Explain', 'Rank signals per driver with three methods.'), ('Habits or trips', 'Test which signals survive on separate stretches of driving.'), ('Privacy check', 'Retrain on dongle-visible signals only.')],
 'planned-xai-phishing': [('Baseline', 'Detectors from the URL text and from the ready-made features.'), ('Shortcut check', 'Flag features that are nearly perfect alone, and explain why.'), ('Explain', 'SHAP and LIME for single links.'), ('Readers', 'Compare the model\'s reasons with what people mark.'), ('Newer links', 'Test on a separately collected, newer list.')],
 'planned-xai-malware': [('Draw', 'Turn each file into a grayscale image.'), ('Classify', 'Train a family classifier, then a small CNN.'), ('Explain', 'Heat maps per family, with sanity checks.'), ('Map back', 'Tie hot rows to header, code and data.'), ('Scale up', 'Repeat on a MalNet subset.')],
 'planned-xai-spam': [('Filter', 'A word-based spam filter on the SMS collection.'), ('Explain', 'Word deletion, LIME, SHAP and the model\'s weights.'), ('Compare', 'How often the methods agree, message by message.'), ('Fool it', 'Pad spam with harmless words until it passes.'), ('Bigger model', 'Repeat with a small transformer.')],
 'planned-xai-iot': [('Flows', 'Turn smart-home captures into labeled flows.'), ('Identify', 'Train a device classifier.'), ('Explain', 'Top features per device with SHAP.'), ('Remove identifiers', 'Drop addresses, ports and server names, and retrain.'), ('Over time', 'Explain a later month with the earlier model.')],
 'planned-xai-quantum': [('Simulate', 'A four-qubit classifier in plain numpy, then PennyLane.'), ('Train', 'On iris, then on a small security dataset.'), ('Gate values', 'Monte Carlo Shapley values per gate.'), ('Prune', 'Drop low-value gates and retrain.'), ('Hardware', 'Run the pruned circuit under a noise model or on IBM Quantum.')],
}

SKILLS = {
 'planned-xai-signs': ['Python, PyTorch', 'Image classification', 'Grad-CAM and occlusion maps', 'Experiment design'],
 'planned-xai-driver': ['Python, pandas, scikit-learn', 'Time-series features', 'SHAP and permutation importance', 'Privacy thinking'],
 'planned-xai-phishing': ['Python, scikit-learn', 'URL and web basics', 'SHAP and LIME', 'Dataset auditing'],
 'planned-xai-malware': ['Python, PyTorch', 'Executable file formats', 'Grad-CAM and sanity checks', 'Safe handling of malware data'],
 'planned-xai-spam': ['Python, scikit-learn', 'Text classification', 'LIME, SHAP and integrated gradients', 'Hugging Face Transformers'],
 'planned-xai-iot': ['Python, scikit-learn', 'Packet captures and flows', 'SHAP', 'IoT networking'],
 'planned-xai-quantum': ['Python, numpy', 'Quantum circuits, PennyLane', 'Shapley values', 'Experiment design'],
}

READ = {
 'planned-xai-signs': ['gtsrb', 'gradcam', 'adebayo', 'eykholt', 'lime'],
 'planned-xai-driver': ['kwak', 'enev', 'shap', 'lime'],
 'planned-xai-phishing': ['phiusiil', 'shap', 'lime', 'lanvin'],
 'planned-xai-malware': ['malimg', 'malnet', 'gradcam', 'adebayo'],
 'planned-xai-spam': ['sms', 'lime', 'ig', 'attn'],
 'planned-xai-iot': ['unsw', 'sentinel', 'shap'],
 'planned-xai-quantum': ['qshap', 'qxai', 'shap'],
}

NOTE = {
 'planned-xai-malware': '<p class="note">The project uses images of malware only. Never download, open or run the original programs.</p>',
 'planned-xai-driver': '<p class="note">The project uses the public dataset only; record no one\'s driving without their written consent.</p>',
}


def add(g):
    """Register the seven projects in build_projects' tables; returns the group list."""
    g['RES'].update(RES_NEW)
    g['STARTS'].update(STARTS_NEW)
    g['SHORT'].update(SHORT_NEW)
    g['CONTRIB'].update(CONTRIB_NEW)
    for q, h, t in RQX_NEW:
        g['RQX'][q[:40]] = (h, t)
    seo.TITLE.update(SEO_T)
    seo.DESC.update(SEO_D)
    discuss.D_.update(DISC)
    directions.DIRECTIONS.update(DIRS)
    names = {1: 'Connected vehicles', 2: 'Lightweight and quantum detection', 3: 'Device identity and integrity', 4: 'Side channels and applied AI'}
    cols = dict(g['COLS'])
    for slug, d in DIR.items():
        cols[names[d]].append(slug)
    for slug, title in XAI:
        for q in RQS[slug]:
            assert q[:40] in g['RQX'], q
        body = ('\n<section>\n<h2>Why this matters</h2>\n' + WHY[slug] + '\n</section>\n'
                '<section>\n<h2>Research questions</h2>\n' + g['rqs'](RQS[slug]) + '\n</section>\n'
                '<section>\n<h2>Approach</h2>\n' + g['flow'](FLOW[slug], 'Project steps') + NOTE.get(slug, '') + '\n</section>\n'
                '<section>\n<h2>Skills you will use and learn</h2>\n' + g['skills'](SKILLS[slug]) + '\n</section>\n'
                '<section>\n<h2>Papers to read first</h2>\n' + g['reading']([REF[k] for k in READ[slug]]) + '</section>' + g['JOIN'])
        g['PL'][slug] = (title, LEAD[slug], body)
    return list(XAI)
