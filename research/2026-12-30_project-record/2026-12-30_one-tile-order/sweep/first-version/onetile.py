"""Two orders that never repeat, in the sweep's own form: the same settings and the same law as neat rows, so that only the
order differs. 'shaped': one shape forces it (Chair44). 'ico': icosahedral order grown from one kind of part.
Offered to the sweep's keeper. Built and tested on a private copy; nothing in the sweep's folder was changed."""
from materials.common import *
from materials import rows as R
STAGES = R.STAGES
def words(size, limit, reading): return dict(R.WORDS, size=size, limit=limit, reading=reading, limit_src='one-tile-order/scripts/limits.py; test 11; arXiv 1303.4186', cap='capacitor of one wall', coil='coil round one edge')
W1 = words("width of one of the shape's seven cubes", "at most 3.0 to 3.7e-31 m (the Crab's electrons), the more lopsided the less", 'as for rows')
W2 = words('width of one part', "at most 5.3e-31 m (the Crab's electrons)", 'as for rows, but the lag is the same along every direction to a few parts in a thousand')
HOP = lambda: trim('hop', "an electron's top speed over light's, as set by its hop", 'x_pace', '1 part in 10^19', 19, "An electron's hop and light's hop are two rules, and nothing in the order makes their top speeds agree.", 'framings 65 and 71; arXiv 1210.1847')
def s1(a=1e-31, stages=STAGES):
    return V.parts_settings(a, W1, stages) + [HOP(), trim('hand', 'pace of right-turning light over left-turning, as set by how much of the shape\'s hand the links feel', 'x_hands', '4 parts in 10^19 at 1e-31 m', 18,
        "Every filling of space by this shape is wholly left- or wholly right-handed. Links that feel the keys carry that hand into the bulk, and the turns of the order don't take it out. If the links feel only the outline, this setting is nought by itself and no trim is needed.", 'arXiv 2609.19214; 1301.5367; chair_hand.py, counter.py, keys_weak.py')]
def l1(stages=STAGES): return V.parts_law(stages, exact={'x_pace': lambda d: d['hop'], 'x_hands': lambda d: d['hand']})
def s2(a=1e-31, stages=STAGES):
    return V.parts_settings(a, W2, stages) + [HOP(), trim('way', 'pace along one direction over another, as set by how far the order has slid', 'x_way', '1 part in 10^18, so an even slide of at most some 2 parts in 10^18', 18,
        'The order can slide a little at a time without changing which part it is made of. An even slide skews the pace by about half to four fifths of the slide, and nothing in one kind of part is known to forbid it.', 'arXiv 1412.6954; sliding.py')]
def l2(stages=STAGES): return V.parts_law(stages, exact={'x_pace': lambda d: d['hop'], 'x_way': lambda d: d['way']})
COMMON = [pick('stages behind each place', '61 at 6 dB each', 'So many that an electron comes out as light as it is. Nobody has tried a stack on such an order.', 'metamaterials/result.md'), pick('copies of each particle', '3', 'Put in.', 'as for rows')]
MATERIALS = [
 vacuum(id='shaped', name='An order that one shape forces', group='kept', kind='shaped', net='oneshape', make=s1, make_law=l1, marks=marks('shaped'), settings=s1(), law=l1(),
    picture='Parts all alike, seven cubes each with keys on their sides, that can fill space only in one kind of never-repeating way.',
    ee='An LC net on a cube grid whose links come in seventeen kinds, laid out in blocks of blocks of blocks, each turned like the ones inside it.',
    drawing=dict(touch='Each part shares a side with seven or eight others (7.37 on average). Seventeen kinds of contact.', alike='All parts. No two directions of a part are alike, but the part turns up in all 24 turns equally often.',
                 counts='Seven cubes a part, eight parts to a block, 24 turns, one hand, three copies, whole charges.', same='A full turn of the phase is no turn. Only differences of level count.'),
    picks=[pick('which shape', 'Chair44', 'The only shape in print that does it in space without an axis. Two proofs, one in Lean 4, neither refereed.', 'arXiv 2609.19214, 2609.24779')] + COMMON,
    own=[own('how strongly each of the seventeen kinds of contact couples', 'not known', 'likely', 'nothing reads it: for long waves only two averages are left, and they are the capacitor and the coil', 'open', 'scripts/chair.py, chair_even.py'),
         own('what holds the keys together', 'not known', 'likely', 'heat from an order that makes mistakes', 'open', 'one-tile-order/result.md'),
         own("light's own noise for each of its cubes", '755,000 J at 1e-31 m, 5.3 million J a part', 'fixed', 'nothing reads it, as long as gravity ignores it', '2.388 x hbar c over the width', 'scripts/noise.py')],
    exact_note={'x_pace': 'Two rules, two top speeds.', 'x_hands': 'The order has one hand by proof. Light must not feel it, and it does not if the links feel only the outline.', 'x_way': 'Comes out by itself: the 24 turns are equally common.'},
    energy=dict(put_in='nothing while the order stands', stored="light's noise, 755,000 J for each cube 1e-31 m wide, and what holds the keys together, which nobody knows", out='nothing while it stands',
                payer='Nobody pays for new parts as space grows, and in this order they have no place to go. That bill is open.'),
    lesson='The shape calculates counts and shares, and it turns a lopsided part every way by itself, so that the bulk looks even. It sets no strength.', sources=['arXiv 2609.19214', 'arXiv 2609.24779', 'one-tile-order/result.md']),
 vacuum(id='ico', name='Icosahedral order from one kind of part', group='kept', kind='ico', net='icosahedral', make=s2, make_law=l2, marks=marks('ico'), settings=s2(), law=l2(),
    picture='Parts all alike that settle into an order with the symmetry of a football, like the metal grains found in a meteorite. It never repeats.',
    ee='An LC net with walls and edges like a foam, but ordered: six directions of layers at once, spaced by the golden number.',
    drawing=dict(touch='About twelve to fourteen walls a part, several kinds of surroundings.', alike='All parts. Sixty turns of the order are alike.', counts='Six layer directions, three extra slidings, three copies, whole charges.', same='A full turn of the phase is no turn. Only differences of level count.'),
    picks=[pick('which surroundings', 'the corners of the two-brick order', 'The simplest set of points with this symmetry. Others give the same skew, nought, at the next step.', 'scripts/ico.py')] + COMMON,
    own=[own('how stiff the extra sliding is', 'frozen', 'nought', 'sound in two directions, in a lab crystal', 'not worked out for a vacuum', 'arXiv cond-mat/9802201'),
         own("light's own noise for each part", '3.38 million J at 1e-31 m', 'fixed', 'nothing reads it, as long as gravity ignores it', '10.70 x hbar c over the width', 'scripts/noise.py')],
    exact_note={'x_pace': 'Two rules, two top speeds.', 'x_way': 'Exact while the order has not slid. Then it is a trim.'},
    energy=dict(put_in='nothing while the order stands', stored="light's noise, 3.38 million J a part 1e-31 m wide", out='nothing while the sliding is frozen; once it moves it turns motion into heat', payer='Nobody pays for new parts as space grows. That bill is open.'),
    lesson="It hides directions one step longer than cubes with nothing set by hand, and nothing measured today can tell.", sources=['arXiv 2407.17212', 'arXiv cond-mat/9802201', 'one-tile-order/result.md'])]
