"""Links laid on a space that is there: smooth space, with a reason for gravity."""
from math import log, pi
from materials.common import *
def links_per_m2(c=S.C, h=S.H, G=S.G): return c**3 / (4 * h/(2*pi) * G * log(2))                    # each link is one yes or no: area over 4 l_P^2 = links x ln 2
def law(d):
    q = dict(d); c = 1 / (d['cap'] * d['coil'])**0.5; q['G'] = c**3 / (4 * d['h']/(2*pi) * d['links'] * log(2)); return V.smooth_law(q)
def settings():
    s = [x for x in V.smooth_settings() if x.id != 'G']
    s.insert(2, Set('links', 'links through each square meter', links_per_m2(), '1/m2', 'strength', 'More links through the same square leave the drawing as it is.', (-2, 0, 0, 0), si='G', where='everywhere')); return s
MATERIAL = vacuum(id='links_on', name="Links laid on a space that's there", group='kept',
    picture="Known physics itself, with gravity's strength counted in links: smooth space with threads through it. How many threads cross a square meter says how much area there is.",
    ee='A smooth line that carries a count: so many shared bits through each square meter.',
    drawing=dict(touch='Every point is next to its neighbors, as in smooth space.', alike='Every place, every direction and every speed.', counts='Each link holds one yes or no.', same='Only how many links cross a square counts, not which ones.'),
    settings=settings(), law=law, marks={**marks('smooth'), 'dark_level': ('in', "Put in as a value at the start. The law that comes from a balance of links answers to changes only, so the noise that smooth space has to trim away drops out (arXiv 1505.04753; test 17 here)"), 9: ('in', "Gravity's law follows from how many links cross a square, once space and a balance are put in (local-bulk, 104 rows)"),
        15: ('open', "Starts open on every kind. The one proposal that gets such a pull out of links does well on galaxies. On clusters it does much worse than an unseen stuff, and it misses the planets' orbits by a wide margin (arXiv 1611.02269, 1901.05505)")}, kind='links_on', given=['h', 'e'],
    whose='known', asked={},
    places=places('itself', 'nothing has to', "As in smooth space. Links through a square meter are counted with the ruler of the place, so they turn along by themselves."),
    dark=dark('coil', 'comes', 'start', "Gravity's law comes from a balance of links, and that balance answers to changes only. The level drops out and comes back as a value at the start, with any size.",
        'Its own pull, on the spot. New links as space grows are an open bill.', "A stuff can be put in, as on smooth space. This is also the one kind that promises to do without: matter pushes links aside, and they push back.", 'arXiv 1505.04753', stuff='put in',
        promise="that links pushed aside by matter push back, so no stuff is needed. Clusters come out much worse than with a stuff, and the planets' orbits miss by a wide margin (arXiv 1611.02269, 1901.05505)"),
    picks=[pick('states of one link', '2', 'A yes or a no. With more, fewer links do the same job.', 'by hand', offer='any number from 2 on', chose='by hand'), pick('copies of each particle', '3', 'As in smooth space.', 'arXiv 1912.02067', offer='any number from 1 on', chose='the light neutrinos behind the Z', fitted=True)],
    own=[own('how strongly gravity minds sharp bends', 'not known', 'likely', "gravity at short distance", 'needed if gravity is to hold at every size, by the best-worked candidate. Below some 40 millionths of a meter nobody has looked', 'pages-for-each-kind/result.md; arXiv 2606.21522, 2002.11761')], exact_by=BY_FORM, exact_note={'x_strong': 'As in smooth space.'},
    energy=dict(put_in='nothing', stored='as in smooth space: 5.25e-10 J of dark energy in each cubic meter, and a noise without end. Plus whatever holds the links, which nobody has priced', out='nothing', payer='Dark energy pays itself, by its own pull. The noise and the new links as space grows: nobody.'),
    lesson="Gravity's strength stops being a number of its own: it's how many links cross each square meter, 1.38 × 10⁶⁹. So one number is matched to another, and none is saved, because the links have to be counted instead.",
    sources=['arXiv 1312.7856', 'links-up-close/result.md'])
