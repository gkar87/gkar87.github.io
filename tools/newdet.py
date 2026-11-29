# Three open projects in object detection, added Nov 28, 2026 at GK's request ("let's generate some
# projects about the object detection"). They extend the camera side of the connected-vehicles
# direction: our dash-cam traffic work (ACM/IEEE SEC 2017), augmented vehicular reality
# (HotMobile 2017) and the submitted review of transformer-based and few-shot detection.
# Some ideas come from Piotr Skalski's public tutorials at Roboflow (speed estimation with a
# detector, a tracker and a perspective transform, Jan 19, 2024) and from Roboflow's RF100-VL
# benchmark; they are credited on the pages. No code was copied. Plans only: no results are
# claimed. Every paper and link was checked on the web on Nov 28, 2026.

import seo
import discuss
import directions
import headstart
from headstart import REF

D, T, S, F, P = discuss.D, discuss.T, discuss.S, discuss.F, discuss.P

DET = [
    ('planned-dashcam', 'Counting and timing traffic from a moving dash cam'),
    ('planned-fewshot', 'Teaching a car\'s detector a new object from a few examples'),
    ('planned-patch', 'Can a printed patch hide a pedestrian from the detector?'),
]
DIR = {'planned-dashcam': 1, 'planned-fewshot': 1, 'planned-patch': 1}

REF_NEW = {
 'sec17': ('Real-time traffic estimation at vehicular edge nodes', '<b>G. Kar</b>, S. Jain, M. Gruteser, F. Bai, R. Govindan', 'ACM/IEEE Symposium on Edge Computing (SEC), 2017', 'https://doi.org/10.1145/3132211.3134461', 'Our dash-cam work: count vehicles and estimate their lane and speed on the car itself.'),
 'avr': ('Augmented vehicular reality: Enabling extended vision for future vehicles', 'H. Qiu, F. Ahmad, R. Govindan, M. Gruteser, F. Bai, <b>G. Kar</b>', 'HotMobile, 2017', 'https://doi.org/10.1145/3032970.3032976', 'Cars sharing what their sensors see, so a detector can see past the truck ahead.'),
 'odreview': ('The evolution of object detection: a systematic review of transformer-based and few-shot learning approaches', 'M. S. I. Khan, <b>G. Kar</b>', 'Manuscript, submitted', '../publications.html#submitted', 'Our review of the two families this project compares; ask me for the draft.'),
 'yolo': ('You only look once: unified, real-time object detection', 'J. Redmon, S. Divvala, R. Girshick, A. Farhadi', 'IEEE CVPR, 2016', 'https://arxiv.org/abs/1506.02640', 'The one-pass detector design that made real-time detection practical.'),
 'detr': ('End-to-end object detection with transformers', 'N. Carion, F. Massa, G. Synnaeve, N. Usunier, A. Kirillov, S. Zagoruyko', 'ECCV, 2020', 'https://arxiv.org/abs/2005.12872', 'DETR: detection as predicting a set of boxes, the start of transformer detectors.'),
 'rfdetr': ('RF-DETR: Neural architecture search for real-time detection transformers', 'I. Robinson, P. Robicheaux, M. Popov, D. Ramanan, N. Peri', 'arXiv preprint, 2025', 'https://arxiv.org/abs/2511.09554', 'A real-time transformer detector built to be fine-tuned; small sizes are open source.'),
 'bytetrack': ('ByteTrack: Multi-object tracking by associating every detection box', 'Y. Zhang et al.', 'ECCV, 2022', 'https://arxiv.org/abs/2110.06864', 'Keeps low-confidence boxes for a second round of matching, the idea the starter copies.'),
 'bdd': ('BDD100K: A diverse driving dataset for heterogeneous multitask learning', 'F. Yu et al.', 'IEEE/CVF CVPR, 2020', 'https://arxiv.org/abs/1805.04687', 'Dash-cam video with boxes and tracks, the data this project starts from.'),
 'brno': ('Comprehensive data set for automatic single camera visual speed measurement', 'J. Sochor et al.', 'IEEE Transactions on Intelligent Transportation Systems, 2018', 'https://arxiv.org/abs/1702.06441', 'Video with speeds measured by laser gates: how to check a speed estimate honestly.'),
 'skalski': ('How to estimate speed with computer vision', 'P. Skalski', 'Roboflow blog, Jan 19, 2024', 'https://roboflow.com/blog/estimate-speed-computer-vision', 'Detector, tracker and perspective transform for a fixed camera; this project moves the camera.'),
 'tfa': ('Frustratingly simple few-shot object detection', 'X. Wang, T. E. Huang, T. Darrell, J. E. Gonzalez, F. Yu', 'ICML, 2020', 'https://arxiv.org/abs/2003.06957', 'Fine-tuning only the last layer works well, and results swing with which examples you pick.'),
 'gdino': ('Grounding DINO: Marrying DINO with grounded pre-training for open-set object detection', 'S. Liu et al.', 'ECCV, 2024', 'https://arxiv.org/abs/2303.05499', 'Find objects from a text prompt, with no examples at all.'),
 'owlv2': ('Scaling open-vocabulary object detection', 'M. Minderer, A. Gritsenko, N. Houlsby', 'NeurIPS, 2023', 'https://arxiv.org/abs/2306.09683', 'OWLv2: a second open-vocabulary detector, which also accepts an example image as the prompt.'),
 'rf100vl': ('Roboflow100-VL: A multi-domain object detection benchmark for vision-language models', 'P. Robicheaux, M. Popov, A. Madan, I. Robinson, J. Nelson, D. Ramanan, N. Peri', 'NeurIPS, 2025', 'https://arxiv.org/abs/2505.20612', 'One hundred datasets of rare classes, and a few-shot protocol to copy.'),
 'thys': ('Fooling automated surveillance cameras: adversarial patches to attack person detection', 'S. Thys, W. Van Ranst, T. Goedemé', 'IEEE/CVF CVPR Workshops, 2019', 'https://arxiv.org/abs/1904.08653', 'A printed patch held in front of the body that hides the person from a detector.'),
 'brown': ('Adversarial patch', 'T. B. Brown, D. Mané, A. Roy, M. Abadi, J. Gilmer', 'arXiv preprint, 2017', 'https://arxiv.org/abs/1712.09665', 'The first universal, printable patch.'),
 'objseeker': ('ObjectSeeker: Certifiably robust object detection against patch hiding attacks via patch-agnostic masking', 'C. Xiang, A. Valtchanov, S. Mahloujifar, P. Mittal', 'IEEE Symposium on Security and Privacy, 2023', 'https://arxiv.org/abs/2202.01811', 'Masking a patch without knowing where it is, with a guarantee.'),
 'pad': ('PAD: Patch-agnostic defense against adversarial patch attacks', 'L. Jing, R. Wang, W. Ren, X. Dong, C. Zou', 'IEEE/CVF CVPR, 2024', 'https://arxiv.org/abs/2404.16452', 'Find the patch by how it differs from the image around it, then remove it.'),
}

RES_NEW = {
 'bdd100k': ('BDD100K', 'https://github.com/bdd100k/bdd100k', 'Dash-cam videos from many cities, with boxes and tracks at five frames a second.'),
 'supervision': ('supervision', 'https://supervision.roboflow.com/', 'Roboflow\'s open-source (MIT) tools for detections, tracking, zones and counting.'),
 'rfdetrlib': ('RF-DETR', 'https://rfdetr.roboflow.com', 'Real-time transformer detector; code and the Nano, Small, Medium and Large weights are Apache 2.0.'),
 'rf100vl': ('Roboflow100-VL', 'https://rf100-vl.org/', 'One hundred detection datasets of rare classes, for few-shot and zero-shot tests (Apache 2.0).'),
 'coco': ('COCO', 'https://cocodataset.org/', 'The standard detection dataset, with a person class and the AP scoring everyone uses.'),
}

STARTS_NEW = {
 'planned-dashcam': ([], ['bdd100k', 'supervision', 'rfdetrlib']),
 'planned-fewshot': ([], ['rf100vl', 'bdd100k', 'rfdetrlib']),
 'planned-patch': ([], ['coco', 'pytorch', 'rfdetrlib']),
}

SHORT_NEW = {
 'planned-dashcam': ('Can an ordinary dash cam count the cars around it and time how fast they go?',
                     'Traffic maps rely on phones and fixed cameras; every car with a dash cam could add counts and speeds where there are neither.',
                     'Run a modern detector and tracker on dash-cam video, turn boxes into road positions, and measure count, lane and speed error against ground truth.',
                     'How we will test it'),
 'planned-fewshot': ('How few labeled pictures does a detector need to learn a new kind of object on the road?',
                     'Debris, fallen cargo and new kinds of scooters are rare, so there are never enough labeled examples of them.',
                     'Compare fine-tuning on a few examples with asking an open-vocabulary model in words, on rare road classes and a public benchmark.',
                     'How we will test it'),
 'planned-patch': ('Can a printed patch on a shirt make a person invisible to a car\'s detector, and can we catch it?',
                   'Pedestrian detection is a safety function; a patch that hides people is a physical attack on it.',
                   'Reproduce a patch attack on a modern detector in simulation and in the lab, then test two kinds of defense and what they cost.',
                   'How we will test it'),
}

CONTRIB_NEW = {
 'planned-dashcam': ['Count, lane and speed error from a moving camera, by distance and traffic level, with today\'s detectors and trackers.',
                     'A measured answer to whether this runs on in-car hardware in real time.',
                     'An open pipeline later students can run on new video.'],
 'planned-fewshot': ['A comparison of few-shot fine-tuning and text prompts on rare road objects, with the spread across example picks.',
                     'A small, documented set of rare road objects with labels.',
                     'Advice on how many examples to label, tied to our review of the field.'],
 'planned-patch': ['A reproduced patch attack on a current detector, in simulation and printed in the lab.',
                   'A side-by-side test of two defenses, with their cost in false alarms.',
                   'A test of whether the patch survives distance, angle and lighting.'],
}

RQX_NEW = [
 ('How accurately can a dash cam on a moving car count vehicles and estimate their lane and speed',
  'Counts and lanes stay accurate near the car; speed error grows quickly with distance, so a distance cut-off matters more than the detector.',
  'Run two detectors and a tracker on BDD100K video, estimate speeds from a flat-road camera model plus our own speed, and score them by distance and traffic level.'),
 ('Which errors dominate at peak hours: missed detections, hidden cars or lost tracks?',
  'Lost and restarted tracks, not missed boxes, cause most of the counting error in dense traffic.',
  'Count ID switches and fragmented tracks per minute, and compare one-stage and two-stage matching on the same detections.'),
 ('Can it all run on in-car hardware in real time',
  'A small detector at reduced resolution keeps up with the video on an embedded board while losing little accuracy.',
  'Measure frames per second, power and accuracy for small detector sizes and input resolutions on a Jetson-class board.'),
 ('For a rare road object, how many labeled examples does a detector need',
  'Prompts win at one or two examples; a handful of labeled examples overtakes them for unusual objects.',
  'Fine-tune small detectors on K = 1 to 30 examples and compare with Grounding DINO and OWLv2 prompts on the same test images.'),
 ('How much does the result depend on which few examples were labeled',
  'The spread across random picks is as large as the gap between methods at small K.',
  'Repeat every K with several random picks and report the mean and spread, as TFA recommends.'),
 ('Can an open-vocabulary model label the examples instead of a person',
  'Auto-labels plus a few corrected boxes come close to hand labels for common shapes and fail for unusual ones.',
  'Label images with Grounding DINO, correct a share of the boxes, train a small detector, and compare with hand labels.'),
 ('How large and where must a printed patch be to hide a person from a modern detector',
  'A patch covering a modest share of the torso hides most people from the detector it was made for, at short range.',
  'Optimize patches of several sizes in simulation and on COCO people, then print the best ones and test in the lab.'),
 ('Does a patch made for one detector also hide people from another',
  'Patches carry over partly between detectors of the same family and much less to a transformer detector.',
  'Test each patch on YOLO-style and RF-DETR detectors it was not trained on.'),
 ('Which defense finds the hidden people, and what does it cost',
  'Removing unusually sharp regions works against plain patches; masking with guarantees costs more but survives smoother patches.',
  'Run a localize-and-remove defense and a masking defense on clean and patched images, and report people found and false alarms.'),
]

SEO_T = {
 'planned-dashcam': 'Counting and timing traffic from a dash cam',
 'planned-fewshot': 'Few-shot detection of rare road objects',
 'planned-patch': 'Can a printed patch hide a pedestrian?',
}
SEO_D = {
 'planned-dashcam': 'An open student project: count vehicles and estimate their lane and speed from a moving dash cam with a modern detector and tracker.',
 'planned-fewshot': 'An open student project: teach a detector a rare road object from a few examples, and compare with text-prompted detectors.',
 'planned-patch': 'An open student project: reproduce a printed patch that hides people from a detector, and test defenses against it.',
}

DISC = {
 'planned-dashcam': ({S, D, P}, 'A camera already in many cars is the sensor; a detector, a tracker and the car\'s own speed turn it into traffic data at the edge.',
  'Every car with a dash cam becomes a traffic sensor that reports counts and speeds for every lane it sees, not only its own.',
  ['A flat-road camera model breaks on hills and when the car brakes and pitches.',
   'Ground-truth speeds of other cars are scarce for moving cameras, so part of the test has to be staged.'],
  'Count, lane and speed error against ground truth by distance and traffic level, and frames per second on in-car hardware.'),
 'planned-fewshot': ({D, T}, 'The detector decides; the test is how little data it needs for something new.',
  'A practical rule for how many examples to label for a new road object, and when a text prompt is enough.',
  ['Rare-class test sets are small, so results have wide error bars.',
   'Benchmarks may contain images the large models already saw in training.'],
  'AP for each method at each K, with the spread across example picks, on road classes and on RF100-VL.'),
 'planned-patch': ({D, T}, 'The detector decides; a printed patch is the stress test.',
  'A measured picture of how real the patch threat is for pedestrian detection, and which defense is worth its cost.',
  ['Lab tests with a few volunteers are far from a street at night.',
   'A defense tested only against known patches can be beaten by an attacker who knows it.'],
  'People found and false alarms per image, for each patch and defense, in simulation and printed.'),
}

DIRS = {
 'planned-dashcam': {
  'goal': 'The starter running on real dash-cam detections, with lanes and speeds for every track.',
  'steps': [
   ('Run the starter', 'Week 1',
    ['Read our SEC 2017 paper and Skalski\'s speed-estimation tutorial below, and run `planned-dashcam.py` on its built-in drive.',
     'Write down which distance band has the largest speed error, and why a pixel matters more far away.'],
    'you can explain every column the starter prints.'),
   ('Real detections', 'Weeks 2 and 3',
    ['Download a few BDD100K tracking videos and run RF-DETR (Small) on them with supervision.',
     'Save the boxes in the MOT format the starter reads, and run it with `--detections`.'],
    'the starter writes a track file for one real video.'),
   ('Calibrate', 'Week 4',
    ['Estimate the camera\'s focal length, horizon row and height for one video from lane markings.',
     'Compare the starter\'s lanes with BDD100K\'s labels for twenty tracks.'],
    'you have a lane agreement number and a plan for checking speeds.'),
  ]},
 'planned-fewshot': {
  'goal': 'A first few-shot result on one rare class, scored the same way as the benchmark.',
  'steps': [
   ('Run the starter', 'Week 1',
    ['Run `planned-fewshot.py` and read the TFA paper below; match the starter\'s table to their argument about variance.',
     'Read our review\'s draft (ask me) for the map of methods.'],
    'you can say why the starter repeats each K several times.'),
   ('Pick a class', 'Weeks 2 and 3',
    ['Download one RF100-VL dataset and find one rare class in BDD100K or in your own photos.',
     'Run Grounding DINO with a text prompt and score it with `planned-fewshot.py --gt --pred`.'],
    'you have a zero-shot AP for both classes.'),
   ('Few shots', 'Week 4',
    ['Fine-tune RF-DETR (Nano) on 5 and 10 examples, three random picks each.',
     'Add the results to the same table.'],
    'one table compares prompts and few-shot fine-tuning with their spread.'),
  ]},
 'planned-patch': {
  'goal': 'A patch that hides people from a small detector in simulation, and a defense that brings them back.',
  'steps': [
   ('Run the starter', 'Week 1',
    ['Run `planned-patch.py` with patch sizes 6, 8 and 12, and open `patch.png`.',
     'Read Thys et al. below and list what their attack does that the starter does not (printing, angles, a real detector).'],
    'you have a table of people found for each size.'),
   ('A real detector', 'Weeks 2 and 3',
    ['Run a pretrained detector in PyTorch on COCO images with people, and record its recall.',
     'Optimize a patch on the person class with the detector\'s own gradients, in simulation only.'],
    'recall drops on images the patch never saw, or you know why it does not.'),
   ('Plan the lab test', 'Week 4',
    ['Write a one-page plan for a printed test: distances, angles, lighting and how many volunteers.',
     'Get the consent form approved before anyone is filmed.'],
    'the plan and the consent form are ready for my review.'),
  ]},
}

RQS = {
 'planned-dashcam': ['How accurately can a dash cam on a moving car count vehicles and estimate their lane and speed with today\'s detectors and trackers, and how does the error grow with distance?',
                     'Which errors dominate at peak hours: missed detections, hidden cars or lost tracks?',
                     'Can it all run on in-car hardware in real time, and what does a smaller model or a lower resolution cost in accuracy?'],
 'planned-fewshot': ['For a rare road object, how many labeled examples does a detector need before it beats a text prompt to an open-vocabulary model?',
                     'How much does the result depend on which few examples were labeled?',
                     'Can an open-vocabulary model label the examples instead of a person, and how much correcting do its labels need?'],
 'planned-patch': ['How large and where must a printed patch be to hide a person from a modern detector, at the distances and angles a car sees?',
                   'Does a patch made for one detector also hide people from another, including a transformer detector?',
                   'Which defense finds the hidden people, and what does it cost in false alarms and speed?'],
}

LEAD = {
 'planned-dashcam': 'In our SEC 2017 work, a car\'s dash cam counted the vehicles around it and estimated their lanes and speeds, so every car could act as a traffic sensor. Detectors and trackers have improved enormously since. This project rebuilds that pipeline with today\'s open-source tools and measures how far a moving camera can be trusted.',
 'planned-fewshot': 'A car\'s detector knows the objects it was trained on: cars, people, signs. The road also brings debris, fallen cargo and vehicles that did not exist when the model was trained. This project measures how few labeled examples a detector needs to learn such an object, and when describing it in words is enough.',
 'planned-patch': 'A pattern printed on a shirt or a board can make a person detector stop seeing the person carrying it. This project reproduces that attack against a current detector, safely in simulation and in the lab, and tests which defenses bring the person back and what they cost.',
}

WHY = {
 'planned-dashcam': '<p>Static traffic cameras cover only some roads, and navigation apps estimate traffic from the phones in moving cars, which says little about how many vehicles are on the road or in which lane. In our SEC 2017 work we used dash-cam video to fill that gap: detect the vehicles in view, count them and estimate their lane and speed on the car itself, so the estimate arrives while it is still useful.</p>'
                    '<p>Detectors such as YOLO and RF-DETR and trackers such as ByteTrack are now far better and freely available. Piotr Skalski\'s tutorial at Roboflow shows the modern recipe for a fixed camera: detect, track, and map pixels to the road with a perspective transform. A dash cam moves, so the road mapping has to come from the camera\'s height and angle and our own speed, and small errors far away become large errors in speed. That is the research question.</p>',
 'planned-fewshot': '<p>Our review of object detection, written with M. S. I. Khan and now under review, follows the field from convolutional detectors to transformers and to few-shot methods that learn new classes from a handful of examples, and names the move to foundation and vision-language models, which take a text prompt instead of examples, as an open challenge. This project tests that last step where it matters for cars: rare objects on the road.</p>'
                    '<p>Few-shot results are known to swing with which examples are picked, and large vision-language models still fail on classes that are rare in their training data, as Roboflow\'s RF100-VL benchmark shows. A careful comparison on road classes, with the spread reported, is a useful and very doable first paper. Roboflow\'s tutorials on labeling with Grounding DINO and then training a small detector suggest the third question: whether a big model can do the labeling.</p>',
 'planned-patch': '<p>Our perception work asks how a car can see more: past the truck ahead, through other cars\' sensors. This project asks the opposite question: how easily can someone make a car see less? Thys and colleagues showed that a printed board held in front of the body can hide a person from a detector. Detectors have changed since, and so have defenses: ObjectSeeker masks the image so that no patch can hide everything, and PAD finds the patch by how unlike its surroundings it is.</p>'
                  '<p>The project is a good fit for a student who likes both deep learning and security. Everything starts in simulation on public images; printed tests happen only in the lab, on volunteers who agreed in writing.</p>',
}

FLOW = {
 'planned-dashcam': [('Detect', 'RF-DETR or YOLO on dash-cam frames.'), ('Track', 'ByteTrack-style matching across frames.'), ('Map to the road', 'A flat-road camera model plus our own speed.'), ('Score', 'Count, lane and speed error by distance and traffic.'), ('Run in the car', 'Speed and accuracy on an embedded board.')],
 'planned-fewshot': [('Pick classes', 'Rare road objects and RF100-VL datasets.'), ('Prompt', 'Grounding DINO and OWLv2 with words only.'), ('Few shots', 'Fine-tune a small detector on K examples, several picks.'), ('Auto-label', 'Let a large model label, correct some, retrain.'), ('Report', 'AP with its spread for every method and K.')],
 'planned-patch': [('Baseline', 'Detector recall on people in COCO and lab images.'), ('Attack', 'Optimize a patch on the detector, in simulation.'), ('Transfer', 'Test it on detectors it was not made for.'), ('Print', 'Test printed patches in the lab, with consent.'), ('Defend', 'Localize-and-remove and masking defenses, with their cost.')],
}

SKILLS = {
 'planned-dashcam': ['Python, PyTorch', 'Object detection and tracking', 'Camera geometry', 'Embedded deployment'],
 'planned-fewshot': ['Python, PyTorch', 'Fine-tuning detectors', 'Vision-language models', 'Careful evaluation'],
 'planned-patch': ['Python, PyTorch', 'Adversarial machine learning', 'Object detection', 'Experiment design with people'],
}

READ = {
 'planned-dashcam': ['sec17', 'skalski', 'bytetrack', 'bdd', 'brno'],
 'planned-fewshot': ['odreview', 'detr', 'tfa', 'gdino', 'owlv2'],
 'planned-patch': ['thys', 'brown', 'avr'],
}

HS_NEW = {
 'planned-dashcam': dict(
  recent=['rfdetr'],
  code='Reads detector boxes from dash-cam video (or makes a synthetic highway drive), tracks them with a two-stage ByteTrack-style matcher, and turns each track into a lane and a speed with a flat-road camera model and the car\'s own speed.',
  data='BDD100K tracking videos, with boxes from RF-DETR or YOLO saved in MOT format.',
  ms=[('Baseline', 'The starter running on detections from three BDD100K videos, with every track drawn on the video.', 'you can show a video with track IDs, lanes and speeds overlaid.'),
      ('Ground truth', 'Count and lane accuracy against BDD100K labels, and speeds checked on a staged drive with a GPS logger in a second car.', 'a table gives count, lane and speed error by distance band.'),
      ('Peak hours and the edge', 'Error broken down into misses, hidden cars and lost tracks in dense traffic, and frames per second on an embedded board.', 'one chart per question, and you can say what limits accuracy and speed.'),
      ('Paper draft', 'A workshop-length paper and the released pipeline.', 'every figure regenerates with one command and the draft is ready for my review.')]),
 'planned-fewshot': dict(
  recent=['rf100vl', 'rfdetr'],
  code='Scores detections with average precision from COCO-format files, and runs a small simulation of few-shot detection: prototype, small classifier and text-prompt scoring of proposals, repeated over random picks of the K examples.',
  data='Roboflow100-VL datasets, plus rare classes from BDD100K or your own photos.',
  ms=[('Zero-shot', 'Grounding DINO and OWLv2 scored on three rare classes with the starter\'s AP code.', 'a table gives AP per class and prompt.'),
      ('Few shots', 'Small detectors fine-tuned on K = 1, 5, 10 and 30 examples, with three random picks each.', 'one chart shows AP against K with error bars, next to the prompts.'),
      ('Auto-labels', 'A detector trained on Grounding DINO\'s labels, with and without a share of them corrected.', 'you can say how much correcting is worth it.'),
      ('Paper draft', 'A short paper and the labeled rare-object set.', 'every figure regenerates with one command.')]),
 'planned-patch': dict(
  recent=['pad', 'objseeker'],
  code='Trains a small sliding-window person detector on synthetic street scenes, learns a printable patch that lowers its score, and tests a localize-and-remove defense, with false alarms on clean scenes reported.',
  data='COCO images with people to start; lab photos of volunteers later, with written consent.',
  ms=[('Starter and baseline', 'The starter at three patch sizes, and a pretrained detector\'s person recall on COCO.', 'you have both tables and can explain the gap between them.'),
      ('Digital attack', 'A patch optimized on a real detector, tested on images and detectors it never saw.', 'a table gives recall with no patch, a random picture and the learned patch, per detector.'),
      ('Printed and defended', 'Printed patches tested in the lab, and two defenses run on the same images.', 'a chart shows people found and false alarms for each defense.'),
      ('Paper draft', 'A short paper or poster and the code, without the printed patches themselves.', 'every figure regenerates with one command.')]),
}

NOTE = {
 'planned-patch': '<p class="note">Attacks stay in simulation and in the lab. Film only volunteers who agreed in writing, and never point a patch at a camera or car you do not own.</p>',
 'planned-dashcam': '<p class="note">Use public video or video you recorded yourself. Do not publish plates or faces; blur them before sharing any frame.</p>',
}


def demos(disc):
    return {
     'planned-dashcam': ('dashcam', 'Time the cars from a moving dash cam', 720, 320,
        "Cars ahead of us, as a dash cam sees them. The bottom edge of each car's box gives its distance; tracking it, plus our own speed, gives the car's speed. Far cars sit only a few pixels below the horizon, so a pixel of box jitter becomes meters of error, and the plot on the right collects every estimate. Add jitter or a bumpy road, and see cars hidden behind others lose their tracks.",
        'A dash cam view with cars in four lanes, detection boxes and estimated speeds, and a scatter of speed error against distance that rises steeply for far cars', disc + ' The cars, camera and detector are invented.'),
     'planned-fewshot': ('shots', 'Learn a new object from a few examples', 720, 300,
        'Each dot is something a detector proposed, placed by what it looks like. The red dots are a new kind of object. The detector looks inside the dashed circle, centered on a text prompt, on the labeled examples, or on a mix. Change how many examples are labeled and pick them again.',
        'A scatter of proposals with a red cluster for the new object, a star for the text prompt, circled labeled examples, and a bar and dot strip showing average precision for each pick', disc + ' The objects, prompt and scores are invented.'),
     'planned-patch': ('patch', 'Hide a person with a patch', 720, 300,
        'A person detector scores a pedestrian. Put a random picture or a learned patch on the shirt, change its size, and turn on a defense that grays out unusually sharp blocks.',
        'A pedestrian with a detection box, a patch on the torso, and a bar showing the detector\'s person score against its threshold', disc + ' The detector and its scores are invented.'),
    }


def add(g):
    """Register the three projects in build_projects' tables; returns the group list."""
    g['DEMOS'].update(demos(g['DISC_PLANNED']))
    REF.update(REF_NEW)
    headstart.HS.update(HS_NEW)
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
    names = {1: 'Connected vehicles'}
    cols = dict(g['COLS'])
    for slug, d in DIR.items():
        if slug not in cols[names[d]]:
            cols[names[d]].append(slug)
    for slug, title in DET:
        for q in RQS[slug]:
            assert q[:40] in g['RQX'], q
        body = ('\n<section>\n<h2>Why this matters</h2>\n' + WHY[slug] + '\n</section>\n'
                '<section>\n<h2>Research questions</h2>\n' + g['rqs'](RQS[slug]) + '\n</section>\n'
                '<section>\n<h2>Approach</h2>\n' + g['flow'](FLOW[slug], 'Project steps') + NOTE.get(slug, '') + '\n</section>\n'
                '<section>\n<h2>Skills you will use and learn</h2>\n' + g['skills'](SKILLS[slug]) + '\n</section>\n'
                '<section>\n<h2>Papers to read first</h2>\n' + g['reading']([REF[k] for k in READ[slug]]) + '</section>' + g['JOIN'])
        g['PL'][slug] = (title, LEAD[slug], body)
    return list(DET)
