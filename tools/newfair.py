# One open project on fairness tuning, added Dec 10, 2026 at GK's request ("generate an open
# project for point 4"). It grows out of the student-led paper under submission, Nepal and
# Kar, "One knob, two objectives" (publications.html#sum-nepal2026knob), and links the fairness
# trade-off of the M.S. thesis on spectrum sharing. Plans only: no results are claimed.
# The reading list was written on Dec 10, 2026 and checked on the web the same day: every paper
# exists with the title, authors and link given (Retiring Adult's venue corrected to NeurIPS, 2021).

import seo
import discuss
import directions
import headstart
from headstart import REF

D, T = discuss.D, discuss.T

FAIR = [('planned-fairness', 'One knob for fairness: what does tuning it actually buy?')]
DIR = {'planned-fairness': 4}

REF_NEW = {
 'knob': ('One knob, two objectives: group parity, benefit inequality, and the reliability of fairness tuning', 'T. Nepal, <b>G. Kar</b>', 'Manuscript, submitted', '../publications.html#sum-nepal2026knob', 'Our student-led study this project grows from; ask me for the draft.'),
 'hardt16': ('Equality of opportunity in supervised learning', 'M. Hardt, E. Price, N. Srebro', 'NeurIPS, 2016', 'https://arxiv.org/abs/1610.02413', 'A group fairness goal defined on error rates, and how to reach it after training.'),
 'kleinberg17': ('Inherent trade-offs in the fair determination of risk scores', 'J. Kleinberg, S. Mullainathan, M. Raghavan', 'ITCS, 2017', 'https://arxiv.org/abs/1609.05807', 'Why common fairness goals cannot all hold at once.'),
 'speicher18': ('A unified approach to quantifying algorithmic unfairness: measuring individual and group unfairness via inequality indices', 'T. Speicher et al.', 'ACM KDD, 2018', 'https://arxiv.org/abs/1807.00787', 'The benefit-inequality measure the starter uses, and how it splits into within-group and between-group parts.'),
 'agarwal18': ('A reductions approach to fair classification', 'A. Agarwal, A. Beygelzimer, M. Dudík, J. Langford, H. Wallach', 'ICML, 2018', 'https://arxiv.org/abs/1803.02453', 'Fairness as a constraint instead of a penalty; the method behind Fairlearn\'s reductions.'),
 'ding21': ('Retiring Adult: New datasets for fair machine learning', 'F. Ding, M. Hardt, J. Miller, L. Schmidt', 'NeurIPS, 2021', 'https://arxiv.org/abs/2108.04884', 'Census tasks by state and year, so a fairness setting can be tested where the data shift.'),
}

RES_NEW = {
 'folktables': ('folktables', 'https://github.com/socialfoundations/folktables', 'American Community Survey prediction tasks for every state and several years.'),
 'fairlearn': ('Fairlearn', 'https://fairlearn.org/', 'Open-source fairness metrics and mitigation methods for scikit-learn models.'),
}

STARTS_NEW = {'planned-fairness': ([], ['folktables', 'fairlearn', 'sklearn'])}

SHORT_NEW = {
 'planned-fairness': ('When fairness is a single setting to tune, which kind of fairness does turning it buy, and can the choice be trusted on new data?',
                      'Models that decide about people are often tuned for fairness on a small validation set, and our submitted study shows that this can fail without warning.',
                      'Train thousands of models with one penalty that slides between two fairness goals, then test the chosen setting on new states, new years and smaller validation sets.',
                      'How we will test it'),
}

CONTRIB_NEW = {
 'planned-fairness': ['A map of how far apart the settings that serve group parity and benefit inequality sit, on census tasks from many states.',
                      'A measured answer to how small a validation set can be before fairness tuning stops carrying over to new data.',
                      'A tuning procedure that reports its own uncertainty, released as a notebook.'],
}

RQX_NEW = [
 ('Do the settings that serve group parity and benefit inequality move together',
  'The two goals pull apart on most tasks, and the gap is widest where the groups\' base rates differ most.',
  'Sweep the mix and the strength of the penalty on folktables tasks for several states, and plot both measures for every model.'),
 ('How small can the validation set be before the chosen setting stops',
  'Below a few hundred rows per group, the setting picked on validation is often not the best one on fresh data.',
  'Repeat the tuning on validation sets of many sizes and count how often the pick differs from the best setting on a large held-out set.'),
 ('Does a setting tuned on one state or year keep its meaning on another',
  'The parity gap a setting buys shifts between states, while the order of settings stays roughly the same.',
  'Tune on one state and year from folktables, then score the same setting on other states and later years.'),
]

SEO_T = {'planned-fairness': 'Fairness with one knob: what does tuning buy?'}
SEO_D = {'planned-fairness': 'An open student project: tune a fairness penalty that slides between two fairness goals, and test whether the setting holds on new data.'}

DISC = {
 'planned-fairness': ({D, T}, 'A model decides about people; the stress test is whether its fairness setting means what we think it means.',
  'A practical rule for tuning fairness that says which goal a setting serves and how sure we can be about it.',
  ['Census tasks are a stand-in for the systems that matter, such as hiring or lending.',
   'Group labels are simplified to two groups, which hides people who belong to several.'],
  'Accuracy, parity gap and benefit inequality for every setting, and how often a pick made on validation holds on new states and years.'),
}

DIRS = {
 'planned-fairness': {
  'goal': 'The starter running on one real census task, with both fairness measures for every setting.',
  'steps': [
   ('Run the starter', 'Week 1',
    ['Run `planned-fairness.py` and read the summary of our submitted paper (ask me for the draft).',
     'Explain in two sentences why the parity gap and benefit inequality move in opposite directions in its table.'],
    'you can say what alpha and lam do without looking.'),
   ('Real data', 'Weeks 2 and 3',
    ['Install folktables, download the income task for one state, and save it as a CSV with a 0/1 group column.',
     'Run the starter with `--data` and compare its unpenalized model with scikit-learn\'s logistic regression.'],
    'both fairness measures are reported for the real task.'),
   ('Plan the sweep', 'Week 4',
    ['Pick three states and two years, and write down which settings and validation sizes you will test.',
     'Read Speicher et al. below and check the starter\'s benefit-inequality formula against theirs.'],
    'the plan fits on one page and the formula check is written down.'),
  ]},
}

RQS = {
 'planned-fairness': ['Do the settings that serve group parity and benefit inequality move together, or does each step toward one cost the other?',
                      'How small can the validation set be before the chosen setting stops being the best one on fresh data?',
                      'Does a setting tuned on one state or year keep its meaning on another?'],
}

LEAD = {
 'planned-fairness': 'Many machine learning pipelines treat fairness as one more setting to tune. Our student-led study under submission slides a single fairness penalty between two goals, equal outcomes across groups and an even spread of benefit across individuals, and finds that the two pull against each other and that tuning on a small validation set can fail without warning. This project takes that to new data and asks how to tune fairness so that the result can be trusted.',
}

WHY = {
 'planned-fairness': '<p>Models that predict things about people, from loan decisions to which students may need support, are usually checked for fairness with one number and tuned with one setting. There are several reasonable definitions of fairness, and they cannot all hold at once. Our submitted study, led by UCM graduate student Tanushree Nepal, measures how strongly two of them pull against each other when a single setting slides between them, over thousands of models on six datasets.</p>'
                     '<p>The same tension appears in my M.S. thesis on <a href="wireless-ffr.html">sharing spectrum in a cell</a>: giving more to users near the tower raises total speed but starves the edge, and the thesis scored each choice by throughput times fairness. This project asks the machine learning version of that question on public census data, where the data shift from state to state and year to year, and asks how much validation data a fairness setting really needs.</p>',
}

FLOW = {
 'planned-fairness': [('Data', 'folktables census tasks for several states and years.'), ('Penalty', 'One loss that slides between group parity and benefit inequality.'), ('Sweep', 'Thousands of models over the mix and the strength.'), ('Tune', 'Pick a setting on validation sets of many sizes.'), ('Shift', 'Score the pick on new states and later years.')],
}

SKILLS = {'planned-fairness': ['Python, NumPy, scikit-learn', 'Fairness measures and their trade-offs', 'Careful evaluation and uncertainty', 'Writing about results that affect people']}

READ = {'planned-fairness': ['knob', 'kleinberg17', 'hardt16', 'speicher18', 'ding21']}

HS_NEW = {
 'planned-fairness': dict(
  recent=['agarwal18', 'ding21'],
  code='Trains logistic regression with one penalty that slides between group parity and benefit inequality, sweeps the mix, and checks how often a setting picked on a small validation set differs from the best one on the rest of the data.',
  data='folktables census tasks (income, employment) for several states and years, saved as CSV with a 0/1 group column.',
  ms=[('Baseline', 'The starter on one folktables task, matched against scikit-learn and Fairlearn\'s metrics.', 'both fairness measures agree with Fairlearn\'s for the same predictions.'),
      ('The trade-off', 'A sweep over the mix and the strength of the penalty on three states.', 'one chart per state shows parity gap against benefit inequality for every model.'),
      ('Reliability', 'Tuning repeated on validation sets of many sizes, and the picks scored on other states and years.', 'a table says how often the pick holds, by validation size and by shift.'),
      ('Paper draft', 'A workshop-length paper and the notebook.', 'every figure regenerates with one command and the draft is ready for my review.')]),
}


def add(g):
    """Register the project in build_projects' tables; returns the group list."""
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
    cols = dict(g['COLS'])
    for slug, d in DIR.items():
        if slug not in cols['Side channels and applied AI']:
            cols['Side channels and applied AI'].append(slug)
    for slug, title in FAIR:
        for q in RQS[slug]:
            assert q[:40] in g['RQX'], q
        body = ('\n<section>\n<h2>Why this matters</h2>\n' + WHY[slug] + '\n</section>\n'
                '<section>\n<h2>Research questions</h2>\n' + g['rqs'](RQS[slug]) + '\n</section>\n'
                '<section>\n<h2>Approach</h2>\n' + g['flow'](FLOW[slug], 'Project steps') + '\n</section>\n'
                '<section>\n<h2>Skills you will use and learn</h2>\n' + g['skills'](SKILLS[slug]) + '\n</section>\n'
                '<section>\n<h2>Papers to read first</h2>\n' + g['reading']([REF[k] for k in READ[slug]]) + '</section>' + g['JOIN'])
        g['PL'][slug] = (title, LEAD[slug], body)
    return list(FAIR)
