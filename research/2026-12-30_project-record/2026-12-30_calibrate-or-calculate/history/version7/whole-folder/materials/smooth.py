"""Smooth space: no parts. The kind that known physics is written on."""
from materials.common import *
MATERIAL = vacuum(id='smooth', name='Smooth space', group='kept',
    picture='A springy sheet with no parts: it has strengths at every point, but nothing that you could count.',
    ee='An ideal lossless line: so many henries and farads for each meter, and no lumps.',
    drawing=dict(touch='Every point is next to its neighbors, and there is no smallest step.', alike='Every place, every direction and every speed.', counts='Three directions, three copies, whole charges.', same='A full turn of the phase is no turn. Only differences of level count.'),
    settings=V.smooth_settings(), law=V.smooth_law, marks=marks('smooth'), kind='smooth',
    whose='known', asked={},
    places=places('itself', "nothing has to", "A place near a mass is the same sheet, read with slower clocks and shorter rulers. Gravity's law is told, and after that every pure number stays by itself."),
    dark=dark('battery', 'put in', 'part', "A level that's put in, the same everywhere and always. If gravity answered to changes of the level only, it would be a coil: the same growth, but the number becomes a value at the start. Nothing measured tells the two apart as long as the level stays.",
        'Its own pull, on the spot: each new cubic meter comes with as much as the pull took in (arXiv 1008.1196 for the coil).', "A stuff that is put in. A field beside gravity can stand in for it, but then it needs motion of its own and an amount set at the start, and it moves like a stuff (arXiv 2007.00082).", 'arXiv 1008.1196, 1409.3573', stuff='put in'),
    picks=[pick('copies of each particle', '3', 'Counted from the light neutrinos behind the Z: 2.9963 ± 0.0074.', 'arXiv 1912.02067', offer='any number from 1 on', chose='the light neutrinos behind the Z', fitted=True)],
    own=[own('how strongly gravity minds sharp bends', 'not known', 'likely', "gravity at short distance", 'needed if gravity is to hold at every size, by the best-worked candidate. Below some 40 millionths of a meter nobody has looked', 'pages-for-each-kind/result.md; arXiv 2606.21522, 2002.11761'),
         own('how stiff space is against bending', 'c⁴/8πG, 4.82 × 10⁴² N', 'fixed', "gravity's strength", 'the same number as G in another dress', 'textbook')],
    exact_by=BY_FORM, exact_note={'x_strong': 'The only free one here. Nobody knows why it reads nought.'},
    energy=dict(put_in='nothing', stored="dark energy, 5.25e-10 J in each cubic meter, the only store here that has been measured. And light's noise at every length down to nought: without end, unless gravity ignores it", out='nothing', payer="Dark energy pays itself: its own pull does the work on the spot. The noise: nobody, and here that bill has no size."),
    lesson='Every number is a strength, an angle, a size or a level. Geometry gives the powers, the counts and the ties between them.', sources=['PDG 2026', 'framing 93'])
