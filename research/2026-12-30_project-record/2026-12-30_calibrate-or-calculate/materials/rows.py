"""Neat rows: parts on cubes, each tied to its six neighbors, a stack of stages behind each place."""
from materials.common import *
from engine import nets
STAGES = 61
def widest(steps=True):
    """how far apart rows may stand, by the Crab's electrons (test 11 for rows, from the bench's own lag across a face of the cubes, the electron's kindest circle). steps: the law is taken from a grid of four like directions"""
    lag = 1/8 if steps else 1/24
    return "at most %.1e m for any hop that lags at most twice as far as the textbook's. On wider rows the Crab's electrons would outrun their own hard light and shed it. Under %.1e m with the plainest hop, because its glow would be too soft, and 0.1 to 0.9 Planck lengths if the hardest cosmic ray was iron. The Crab's electron isn't read, it's worked out from its light of 1.12 ± 0.09e15 eV" % (nets.crab(lag), nets.crab(lag, 'plain'))
WORDS = dict(size='distance from one row to the next', cap='capacitor of one link', coil='coil round one square', limit=widest(),
    reading='the hardest cosmic ray, once its kind is known, or a fast electron that misses light\'s pace by a hair', limit_src='test 11, worked out for rows by engine/nets.py',
    pair='what making a pair costs, over a step', pair_limit='more than 0.32, or copies at the corners come out light, and none is seen. 1 is the usual choice on a computer\'s grid',
    pair_reading="light's own pace for short waves, once the distance between rows is known")
def settings(a=1e-31, stages=STAGES, own_clock=False):
    """own_clock: rows whose clock simply runs, with links to the neighbors only. Then an electron's hop is a rule of its own and has to be trimmed. The tricks and the parts that stretch were worked out on such rows"""
    return V.parts_settings(a, dict(WORDS, limit=widest(not own_clock)), stages) + ([trim('hop', "an electron's top speed over light's, as set by its hop", 'x_pace', '1 part in 10^19', 19,
        "An electron's hop and light's hop are two rules, and nothing in the rows makes their top speeds agree.", 'framings 65 and 71; test 11')] if own_clock else [])
def law(stages=STAGES): return V.parts_law(stages, exact={'x_pace': lambda d: d.get('hop', 1.0)})
OWN_CLOCK = {'x_pace': "This was worked out on rows whose clock simply runs, with links to the neighbors only. There an electron's hop and light's hop are two rules, set alike to 19 digits by hand. Neat rows as the map judges them don't need that, because their law is taken from a grid of four like directions."}
CLOCK_MARKS = {**{r: ('trim', "On rows with a clock of their own an electron's hop and light's hop are two rules. One setting makes their top speeds equal, 19 digits") for r in ('turn_electrons', 'electrons_ahead', 'light_ahead', 'fast_ions', 'fast_muons')},
               'turn_light_clock': ('in', 'long waves of light run alike all ways, by the rules of line 2')}
MATERIAL = vacuum(id='rows', name='Neat rows with depth', group='kept',
    picture='Parts in neat rows, like the atoms of a crystal, each with a stack of some sixty layers behind it.',
    ee='An LC ladder in three directions: a capacitor on each link, a coil round each square, and a filter of sixty stages behind each node.',
    drawing=dict(touch='Each part has six neighbors, four links round each square, and a stack of stages behind it.', alike='All parts, and the three directions of the rows. The law that runs them is taken from a grid of four like directions, so time counts like a fourth.',
                 counts='Six links a part, sixty-one stages, three copies, whole charges.', same='A full turn of the phase is no turn. Only differences of level count.'),
    settings=settings(), law=law(), marks=marks('rows'), kind='rows', net='cubes', make=settings, make_law=law,
    whose='borrowed',
    asked={'alpha': ('bench', "the ladder of coils and capacitors in three directions, worked out directly. Coil over capacitor is free, and 1/137 moves with it", 'engine/nets.py'),
           **{k: ('bench', "the stack of stages, worked out directly. What a wave keeps at each stage is free, and the weight moves with it", 'engine/stack.py') for k in WEIGHTS},
           'color': ('print', "color's rows are computed in print every day, on cubes like these. The strength of one square is put in, and a weight read off a particle fixes it", 'arXiv 2411.04268')},
    places=places('open', 'nobody knows', "Nothing in the rows makes a mass turn them. If gravity's law is put in, all settings have to turn in one pattern near a mass, and nothing in the rows turns them that way (line 9 is open)."),
    dark=dark('coil', 'open', 'start', "If something held the rows at rest (nothing on the drawing does, test 18), their pressure would be nought there, so a steady level wouldn't pull, and only disturbances would. That is how a liquid does it. Nobody has shown it for rows, and what is left then depends on how the rows were set at the start.",
        'Nobody has worked it out. New rows as space grows are an open bill.', "Nothing worked out, because gravity isn't there.", 'arXiv 0711.3170'),
    picks=[pick('stages behind each place', '61 at 6 dB each (74 at 5 dB, 92 at 4 dB)', 'So many that an electron comes out as light as it is.', 'metamaterials/result.md', offer='any number, each with its own loss at a stage', chose="the electron's weight", fitted=True),
           pick('which rows', 'cubes', 'Centered cubes would give exactly three copies, but then the electron has to be the one at the center.', 'metamaterials/result.md', offer='at least four: cubes, centered cubes, a diamond net, a net with three links a part', chose='by hand'),
           pick('whether the rows may move', 'they stand still', 'If they may move, a cube crystal has three stiffnesses more, all new.', 'the audit, 4', offer='two', chose='by hand'),
           pick('copies of each particle', '3', 'Put in, or by centered cubes.', 'CHECK.md Q2', offer='any number from 1 on', chose='the light neutrinos behind the Z', fitted=True)],
    own=[own('what leans the links, so that the Earth can turn a gyroscope', 'not known', 'sum', 'Gravity Probe B, 37.2 ± 7.2 of 39.2 due', 'open, with three bills', 'leaning-rows/result.md'),
         own("what turns the trough's steepness up again at one part", 'not known', 'later', 'next to nothing: what it does fades with size', 'needed if the weak force closes with a Higgs on each part. At 1e-31 m the steepness is below nought, -0.0127, by some two errors, and a trough that bends down has no floor', 'the audit, 4; arXiv 1308.5075, 1501.02812'),
         own("light's own noise for each cube", '632,000 J at the size we quote by the law from a grid of four like directions, 755,000 J if their clock simply runs', 'fixed', 'nothing reads it, as long as gravity ignores it', '2.000 or 2.388 × ħc over the spacing, from the bench', 'engine/nets.py')],
    exact_by={'x_pace': "A rule that is put in with the law: it's taken from a grid of four like directions, for light and for an electron alike, and four like directions forbid two top speeds. Nothing in the rows makes that rule. What's left fades as the square of the rows' width, and the Crab's electrons ask for rows finer than some %.1e m, for any hop that lags at most twice as far as the textbook's. Whether the links of that law stay short with light on nobody has checked." % nets.crab(1/8),
              'x_light': 'Only differences of phase count, at each part by itself. That forbids every part that would give light a weight.',
              'x_way': "The quarter turns and mirrors of a cube. What they leave fades as the square of the spacing over the wave: some 1e-48 for visible light.",
              'x_hands': 'A cube is its own mirror image, so the two hands have nothing to tell them apart.', 'x_charge': 'A full turn of the phase is no turn, so charge comes in whole steps.'},
    exact_note={'x_pace': 'The likeness is put into the law, it does not grow in the rows (arXiv 1106.6346, 2611.20084, 1005.3751). Rows with a clock of their own and links to the neighbors only have two rules and two top speeds, and need a trim of 19 digits instead. This sweep drew them that way until version 6.'},
    energy=dict(put_in='nothing while the rows stand', stored="light's noise at 1e-31 m, 632,000 J a cube by the law from a grid of four like directions and 755,000 J if their clock simply runs. With matter's waves it's minus 39 to plus 8 million J, by how matter is drawn. Measured is only dark energy, 5.25e-10 J in each cubic meter", out='nothing while they stand',
                payer='Nobody pays for new rows as space grows. That bill is open.', noise_J=755e3, steps_J=632e3),
    lesson='Each number moves with a setting of its own. The rows add two numbers: how far apart they are, and what a pair costs next to a step.', sources=['metamaterials/result.md', 'arXiv cond-mat/0305401', 'framings 65, 71'])
