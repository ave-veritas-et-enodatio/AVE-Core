"""Only readings: space is a net of measured areas and nothing else, and waves run on it."""
from materials.common import *
MATERIAL = vacuum(id='readings', name='Only readings', group='kept',
    picture='A net of readings of area, like a survey with no land under it. Matter sits on its knots.', ee='A netlist without a board: only what the meters read, and nothing that carries the traces.',
    drawing=dict(touch='Which knots of the net are joined.', alike='Every knot and every link, whoever looks.', counts='Area comes in whole steps, and so does charge.', same='A net and its relabeled copy are one net.'),
    settings=V.smooth_settings(), law=V.smooth_law, marks=marks('readings'), kind='readings',
    whose='borrowed',
    asked={'dark': ('print', 'matter rubs on the grain of space and loses a little. How strongly it rubs is free, and the level moves with it', 'arXiv 1711.05183')},
    places=places('itself', "nothing has to, once gravity's law is put in", "The rule for gravity is laid down on readings from the start, and it knows no place that is special. Whether smooth gravity comes back at our size is open.", three='open', three_why='The net has knots and links and no directions. Whether three come out at our size is open.'),
    dark=dark('coil', 'open', 'start', "Gravity answers to changes only, and matter's rubbing on the grain feeds the level once, early on. How strongly it rubs is picked by hand.",
        "Matter, once, 1 part in 10^57 of what it held. After that the level's own pull.", 'Nothing worked out.', 'arXiv 1711.05183, 1604.04183'),
    picks=[pick('which version of the rule', 'not settled', 'Several rules for how the net changes, and more than one passes for weak fields.', 'arXiv 1607.05129', offer='several', chose='by hand')],
    own=[own('smallest step of area', '4√3 π times a setting times Planck\'s length squared', 'new', 'nothing today. Some versions let light\'s pace hang on its color', 'the setting is free. Black holes ask for 0.24 in one count, and that count is disputed', 'arXiv 2206.00458'),
         own('how strongly matter feels the grain of space', 'near 1/4, or near 1/150', 'new', "dark energy's level", 'picked by hand to fit: near 1/4 for a start at 100 GeV (1711.05183), near 1/150 for a hotter, earlier start at 159.5 GeV (our sum)', 'arXiv 1711.05183; our sum')],
    exact_by={'x_light': 'Only differences of phase count, at every knot by itself.', 'x_charge': 'A full turn of the phase is no turn, so charge comes in whole steps.',
              'x_gravity': "Put in with gravity's law, which is laid down for the whole net alike.", 'x_fall': "Put in with gravity's law: everything sits on the same net."},
    exact_note={},
    energy=dict(put_in='nothing', stored="light's noise, on a net with a smallest step, so with an end", out='nothing, unless the grain takes a little from matter', payer="Matter once, some 1 part in 10^57 of what it held (our sum), and the level's own pull after that."),
    lesson="Gravity's law and the linked chances sit on it, in print. Nobody has light or an electron on it yet, so none of the 26 finds its meter there.", sources=['pages-for-each-kind/result.md', 'arXiv 1012.4719'])
