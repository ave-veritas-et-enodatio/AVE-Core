"""Links with nothing under them: only shared yes-or-nos between parts at an edge. Space is how linked they are."""
from materials.common import *
MATERIAL = vacuum(id='links', name='Links with nothing under them', group='kept',
    picture='A web of shared secrets. Where two parts share many, they\'re close. There\'s no board under it.', ee='A netlist whose wires make the board: distance is how many bits two nodes share.',
    drawing=dict(touch='Which parts share how many yes-or-nos.', alike='Every place on the edge, in the best-worked case.', counts='How many kinds of parts there are at the edge.', same='A full turn of the phase is no turn.'),
    settings=V.smooth_settings(), law=V.smooth_law, marks=marks('links'), kind='links',
    whose='borrowed', asked={},
    places=places('itself', "nothing has to", "Gravity comes out of the links, so clocks and rulers turn together near a mass by themselves, in the best-worked case.", three='itself', three_why='In the best-worked case the edge has two directions and the links make the third.'),
    dark=dark('wrong sign', 'fails', 'part', "In the best-worked case empty space pulls together. Ours pushes apart.",
        "Nobody has to, in that case.", 'Nothing worked out for a universe like ours.', 'textbook; Physics 15, 107'),
    picks=[pick('how many kinds of parts at the edge', 'large, and not ours', 'The best-worked case is a universe unlike ours, with an edge and an empty space that pulls together.', 'textbook; Physics 15, 107', offer='any number', chose='by hand')],
    own=[own('how strongly the parts at the edge pull on each other', 'not known', 'new', 'nothing in a universe like ours', 'none', 'arXiv 1810.05337'),
         own('how far apart the edge is, over the size of a link', 'follows from how many kinds of parts there are', 'fixed', 'nothing in a universe like ours', 'that count is a pick', 'the audit, 4 (from memory, fairly sure)')],
    news_as=('1 or 2', 'How many kinds of parts there are at the edge is a count, but so large that one step more or less moves nothing anybody could read. So it may be a second one.'),
    exact_by={'x_light': 'A count that is kept at the edge is light without weight in the middle.', 'x_charge': 'Counts at the edge are whole.', 'x_pace': 'Put in at the edge: its parts run alike at every speed.', 'x_way': 'Put in at the edge: its parts run alike at every speed.',
              'x_hands': 'Put in at the edge: its parts run alike at every speed.', 'x_gravity': 'Gravity and light live in one and the same space, which the links make.', 'x_fall': 'Gravity bends the space that the links make, so everything in it falls alike.'},
    exact_note={'x_gravity': 'Gravity comes out of the links, so its waves run at light\'s pace by themselves, in the best-worked case.'},
    energy=dict(put_in='nothing', stored='an ordinary system at its edge, books closed', out='nothing', payer='Nobody has to, in the best-worked case. That case isn\'t our universe, because its empty space pulls together.'),
    lesson='Gravity comes out by itself, and one of our numbers can be put in, 1/137. The best case has the wrong sign for empty space, and nobody has shown an electron like ours in it.', sources=['arXiv 1312.7856', 'arXiv 1810.05337', 'links-up-close/result.md'])
