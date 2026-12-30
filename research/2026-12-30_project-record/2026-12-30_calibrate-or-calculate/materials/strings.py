"""Strings: one kind of string, and six more directions rolled up into a shape. Every setting of the shape is held by whole counts."""
from materials.common import *
def law(d):
    r = {q.id: None for q in questions()}; r.update(V.SMOOTH_EXACT); r.update(c=d['c'], h=d['h'], e=d['e'], G=d['G']); return r
MATERIAL = vacuum(id='strings', name='Strings on a rolled-up shape', group='kept', no_free=True, given=['c', 'h', 'e', 'G'],
    picture='A violin string whose body is a six-sided shape. Every note is a particle, and the shape decides which notes there are.', ee='A resonator whose every dimension is locked by whole counts of flux, like a ring of superconductor.',
    drawing=dict(touch='How the six extra directions are rolled up, and which strings go round which hole.', alike='Every place in our three directions and every speed.', counts='Whole counts of flux through every hole of the shape. They hold every size of it still.', same='A string and its mirror version are one, where the shape allows it.'),
    settings=[Set('c', "light's speed", S.C, 'm/s', 'size', 'A unit.', (1, -1, 0, 0)), Set('h', 'the size of one count', S.H, 'J s', 'size', 'A unit.', (2, -1, 1, 0)), Set('e', 'the size of one charge', S.E, 'C', 'size', 'A unit.', (0, 0, 0, 1)), Set('G', "gravity's strength, set by a string's length and the shape", S.G, 'm3/(kg s2)', 'strength', 'A unit.', (3, -2, -1, 0))],
    law=law, marks=marks('strings'), kind='strings',
    whose='none', asked={},
    places=places('itself', 'whole counts of flux', "Every size of the shape is locked by a whole count, so it stays the same from place to place. Gravity's law comes out, too.", time='itself', time_why='Whole counts of flux lock every size, so nothing drifts, if the shape lasts.', three='hand', three_why='Nine directions come out by themselves. That six are rolled up and three are not is picked.'),
    dark=dark('battery', 'open', 'locked', "Each shape has a level of its own, held by whole counts. Nobody has shown a shape with ours, and most have the wrong sign or don't last.",
        'Its own pull, on the spot.', 'Many shapes bring light, slow fields that would do as a stuff. Nobody can say how much of it.', 'arXiv 2402.01615'),
    picks=[pick('which shape', 'one out of some 10^500, or 10^272,000 with the newer count', 'No reason picks it. Naming one out of 10^500 takes 1,661 yes-or-no answers. A shape that was found by fitting the 26 would calculate none of them, and many others would fit as well.', 'arXiv 1511.03209 (from memory); razor/result.md', offer='some 10^500, or 10^272,000 by the newer count', chose='nobody has')],
    own=[own("how long a string is", "between 1.6e-35 m and some 2e-19 m", 'sum', 'a heavy note of the string, or gravity\'s strength once the shape is picked', 'the drawing leaves no setting free, so it follows once a shape is picked. Longer is out: no such note up to some 1e13 eV', 'the audit, 4; textbook')],
    news_as=('not shown', 'Nobody has worked out one shape far enough to say what new numbers it brings.'),
    exact_by={'x_light': "Only differences of phase count.", 'x_pace': "A string's own law marks no speed.", 'x_way': "A string's own law marks no direction.", 'x_hands': "A string's own law marks no direction.", 'x_charge': 'Charge is a whole count of turns round a hole of the shape.',
              'x_gravity': 'Gravity and light are notes of the same string.', 'x_fall': 'Gravity is a note of the string, so everything on it falls alike.'},
    exact_note={'x_strong': 'Many shapes bring a field that turns this angle to nought. Whether ours does nobody knows.'},
    energy=dict(put_in='nothing', stored="light's noise cancels only if every particle has a partner of the same weight, and ours don't", out='nothing', payer='Nobody, for what is left of the noise.'),
    lesson='The only kind whose drawing leaves nothing free. If a reason picked the shape, or its label were short, all 26 would be calculated. Nobody has either, so today it calculates none.', sources=['arXiv 1511.03209', 'arXiv 2402.01615', 'arXiv 0708.1917'])
