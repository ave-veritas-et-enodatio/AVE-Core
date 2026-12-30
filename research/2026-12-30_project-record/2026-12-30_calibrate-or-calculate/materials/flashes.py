"""Flashes: space and time as points thrown at random, nothing that lasts."""
from math import pi
from materials.common import *
FLASH, REACH = 1.616e-35, 1.37e26                          # m: distance between flashes (Planck's length, a guess), and how far light has come
def law(d):
    h, e, G, c = d['h'], d['e'], d['G'], d['c']; wobble = h/(2*pi)*c/(d['flash']**2 * d['reach']**2)
    level = d['middle'] + d['throw']*wobble; r = {q.id: None for q in questions()}
    r.update(c=c, h=h, e=e, G=G, dark=level/S.planck_density(c, h, G), x_pace=1.0, x_way=1.0, x_hands=1.0, f_growth=(8*pi*G*level/(3*c**2))**0.5); return r
_w = S.HB*S.C/(FLASH**2*REACH**2)
MATERIAL = vacuum(id='flashes', name='Flashes', group='kept', given=['c', 'h', 'e', 'G', 'reach'],
    picture='Points of light in the dark: each flash happens once, somewhere, and nothing lasts between them.', ee='A signal made of clicks thrown at random. Only how many click in a stretch counts.',
    drawing=dict(touch='Which flash could have sent light to which. Nothing else.', alike='Every speed: a random throw has no state of rest.', counts='How many flashes in a stretch of space and time.', same='Only the order of the flashes counts, not where they sit.'),
    settings=[Set('c', "light's speed", S.C, 'm/s', 'size', 'A unit.', (1, -1, 0, 0)), Set('h', 'the size of one count', S.H, 'J s', 'size', 'A unit.', (2, -1, 1, 0)), Set('e', 'the size of one charge', S.E, 'C', 'size', 'A unit.', (0, 0, 0, 1)),
              Set('G', 'how easily space bends', S.G, 'm3/(kg s2)', 'strength', 'A unit.', (3, -2, -1, 0)), Set('reach', 'how far light has come since the start', REACH, 'm', 'size', 'Read off the sky.', (1, 0, 0, 0)),
              Set('flash', 'distance between flashes', FLASH, 'm', 'size', 'A drawing has no size.', (1, 0, 0, 0), new=True, limit='about Planck\'s length, if the level is to come out about right', reading="dark energy's level, but only as a size and not as a number", source='arXiv 0710.1675'),
              Set('throw', 'how the dice fell', 5.25e-10/_w, '', 'level', "The leftover level is a throw of dice. Its middle is put at nought by hand.", add=True, new=True, limit='somewhere near one', reading="dark energy's level", source='arXiv 0710.1675, 2307.13743', si='dark'),
              Set('middle', "gravity's zero for empty space", 0.0, 'J/m3', 'level', L.BY['dark']['reason'], (-1, -2, 1, 0), add=True, scale=5.25e-10, limit='nought, by hand', reading="dark energy's level", source='arXiv 0710.1675', si='dark')],
    law=law, marks=marks('flashes'), kind='flashes',
    whose='own', asked={'dark': ('print', 'the leftover of a throw of dice. Its middle is put at nought by hand', 'arXiv 0710.1675')},
    places=places('open', 'nobody knows', "No law for gravity's pull has come out of flashes yet, so there is nothing to turn near a mass (line 9 is open).", time='open', time_why='The leftover level is thrown anew all the time, so at least one of the 26 changes.', three='hand', three_why='The rule that throws them has to be told how many directions there are.'),
    dark=dark('throw', 'comes', 'throw', "The number of flashes is always off by its square root, so a level is left over and is thrown anew all the time. Its size comes out about right, its sign changes, and it fits the oldest light far worse than a steady level.",
        'Nobody. A level that changes by itself takes or gives energy, and no payer is named.', 'Nothing worked out.', 'arXiv 0710.1675, 2304.03819, 2307.13743'),
    picks=[pick('which rule throws them', 'not settled', 'At random, or grown one by one. The rule with links between flashes isn\'t found.', 'arXiv 1903.11544', offer='at least two', chose='by hand')],
    own=[own('how far back a wave or a particle listens', 'not known', 'new', 'loose electrons deep underground, or a wave that loses its beat', 'for an electron more than 1.7e-12 m if flashes push each one by itself and lie 1e-31 m apart, else more than 3.5e-17 m', 'electron-on-flashes/result.md; arXiv gr-qc/0703099'),
         own('how hard a flash jolts what crosses it', 'follows from their distance and from how far back things listen, in the simplest model', 'fixed', 'one electron in a trap', 'at most 4.0e-9 eV a second, 6.4e-28 W', 'electron-on-flashes/result.md; arXiv gr-qc/0311055, 2208.06519')],
    exact_by={'x_pace': 'A random throw has no state of rest.', 'x_way': 'A random throw marks no direction.', 'x_hands': 'A random throw has no hand.'},
    exact_note={'dark': "Drawn by lot. Geometry gives how wide the throws spread, and not the value.", 'x_pace': 'By itself: a random throw has no state of rest.'},
    energy=dict(put_in='jolts from the flashes, at most 6.4e-28 J a second for one electron', stored='nothing that lasts', out='the same jolts, as motion of what they hit', payer='Nobody. Energy comes from nowhere, and that breaks line 1.', jolt=(4.0e-9, 6.4e-28)),
    lesson='The one number it gives a reason for is dark energy, and only its size: a leftover throw of dice. The level itself has to be put in.', sources=['arXiv 0710.1675', 'electron-on-flashes/result.md'])
