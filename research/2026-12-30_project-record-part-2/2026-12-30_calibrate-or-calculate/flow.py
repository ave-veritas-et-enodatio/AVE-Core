"""Strain or flow? (version 8). For each still field of known physics and each kind of vacuum: what stands, what runs, in which layer, who pays, and would a meter see who's at rest.
Asked because of Grant's message of 2026-12-30, 19:33 UTC (water and dirt in a sink). The rule stands in criterion.md, "Version 8".

  FIELDS    nine still fields and what's measured about each: five questions that can strike a picture
  PICTURES  twenty pictures of a medium, from a drawing or from the lab, with the same five answers
  struck()  the comparison. Nothing is typed in here: a picture fits a field if none of its answers differs from the measured one
  FITS      what I wrote down before the program ran (criterion.md, F2)
  WAVES     the waves themselves: how many ways each has to swing, what kind of medium that takes, in which layer it swings, and the count worked out (criterion.md, W1 to W3)
  OF        for each kind: which pictures its drawing has for which field, who says so, where parts travel, who pays
  REAL      the same question to the ten real materials: how many waves start from nought, and how long does a flow last
  LEVELS    the same field in three layers: the parts, what they hand on, the phase. (Layers, because "level" also means the 174 GeV and dark energy)
  check()   test 21
The independent check of 2026-12-30, 21:45 UTC, is taken in: the pair rule holds with conditions, and what was said too widely is mended. Its readers settled the text at 22:12 UTC (criterion.md, "The independent check of the new part" and "The text settled").
"""
import itertools, json, os
from functools import lru_cache
from math import pi, sqrt
import numpy as np
from engine import software as S, nets, still as St
from materials.common import MET

TESTS = {'back': 'run backward', 'whom': 'whom it moves', 'like': 'like sources', 'ends': 'where its lines end', 'spread': 'how it spreads', 'ripple': 'can it ripple'}
# back: 'stays' or 'turns' when every motion is run backward. None on a charge's and a magnet's field: there only the pair is known, one of each
FIELDS = {
    'charge': dict(name="a charge's field", back=None, whom='label', like='apart', ends='sources', spread='wide', ripple=None, readings=('push_by_square', 'atoms_neutral'),
                   seen="Plus and minus are moved opposite ways, two of a sort push apart, the push falls by the square to 3 parts in 10^16 of the power."),
    'magnet': dict(name="a magnet's field", back=None, whom='label', like='apart', ends='nowhere', spread='wide', ripple=None, readings=('ohms',),
                   seen='It bends plus and minus opposite ways, equally to 16 parts in 10^12 (proton against its mirror twin). Its lines end nowhere: nobody has found a magnet with one pole. Like poles push apart.'),
    'spin': dict(name="an electron's own magnet", back=None, whom='label', like='apart', ends='nowhere', spread='wide', ripple=None, readings=('two_turns', 'magnet'),
                 seen="As a magnet's field, but in whole half-steps, and nobody has to keep it up. Its turning goes the other way round in a film run backward, in any medium. Nobody can stop it to see whether it would be gone."),
    'pull': dict(name="a mass's pull", back='stays', whom='all', like='together', ends='sources', spread='wide', ripple=None, readings=('fall_alike', 'clocks_up', 'light_late'),
                 seen='Every mass pulls, however it turns. Titanium and platinum fall alike to 1.5 parts in 10^15.'),
    'drag': dict(name='the drag round a turning mass', back='turns', whom='all', like=None, ends='nowhere', spread='wide', ripple=None, readings=('dragged_gyro',),
                 seen="Read for one way of turning only, the Earth's: 37 thousandths of an arc second a year, give or take 7. That it turns round with the mass is known physics' law."),
    'string': dict(name="color's string", back=None, whom='label', like=None, ends='sources', spread='tube', ripple=None, readings=('proton_weight', 'loose_thirds'),
                   seen='Nobody has seen a loose quark. The tube itself is seen on computers.'),
    'bias': dict(name='the 174 GeV', back='stays', whom=None, like=None, ends='no lines', spread='even', ripple='yes', readings=('w_weight', 'z_weight', 'ripple_rate', 'ripple_weight'),
                 seen="A number without a direction. Its ripple is the Higgs particle. If it ran, a clock would show who's at rest."),
    'growth': dict(name='the growth of space', back='turns', whom='all', like=None, ends='no lines', spread='even', ripple=None, readings=('old_light_curve', 'no_drift'),
                   seen='Everything far away moves off. Filmed backward it comes closer.'),
    'dark': dict(name='dark energy', back='stays', whom='all', like=None, ends='no lines', spread='even', ripple=None, readings=('dark_level',),
                 seen='It pulls outward as a level does that stays the same while space grows. That it would look the same filmed backward is taken from that, and nobody has measured it. No ripple of it has been seen, and none is ruled out.')}
PAIRS = (('charge', 'magnet'), ('charge', 'spin'), ('pull', 'drag'))                             # partners: one belongs to a source at rest, the other to a source that runs
ONE_CHARGE = True                                                                                 # one and the same charge is pushed by the one field and bent by the other. Nobody knows a particle that breaks it. That the pair rule rests on this was found by the framings thread (2026-12-30, 21:32 UTC)
def films(one=None, mirror=False):
    """Run the film backward and ask of each thing whether it stays (1) or turns its sign (-1): the charge as it's pushed, the charge as it's bent, a charge's field, light's own electric field, a magnet's field.
    Kept are the films that obey the same law. A charge's field goes with the charge that is pushed. Light's two fields make each other by their changes, and a change filmed backward turns. The moving charge that makes light turns, too.
    How a particle speeds up looks the same backward, so each of the three pushes on it has to: by a charge's field, by light's electric field, and sideways by a magnet, which goes with the pace, and that turns.
    mirror: the film is shown in a mirror as well (one that turns all three directions round). Then changes from place to place turn, the pace doesn't, and speeding up does. That leaves both fields alike, so it gives no pair rule"""
    out = []; time, place = -1, -1 if mirror else 1; pace = time*place                              # how a change in time, a change from place to place and a pace look in the film
    for push, bend, held, light, magnet in itertools.product((1, -1), repeat=5):
        law = place*held == push and place*light == time*magnet and place*magnet == time*light and place*magnet == bend*pace and push*held == place and bend*light == place and bend*pace*magnet == place
        if law and (push == bend or not (ONE_CHARGE if one is None else one)): out.append(dict(push=push, bend=bend, held=held, light=light, magnet=magnet))
    return out
@lru_cache(None)
def hidden(tries=2000, seed=11):
    """light with up to seven hidden twins of the same beat, which the film backward may trade: how much of a charge's field and of a magnet's stands. What is strain in the one is motion in the other a quarter of a beat later"""
    g = np.random.default_rng(seed); s = []
    for _ in range(tries):
        n = int(g.integers(1, 9)); q, p = (x/np.sqrt(2) for x in g.normal(size=(2, n))); size = np.sqrt((q**2 + p**2).sum()); q, p = q/size, p/size            # the one field: strains q and motions p. The other: strains p and motions -q
        s.append((float((q**2).sum()), float((p**2).sum())))
    s = np.array(s); return dict(sums=(float(s.sum(1).min()), float(s.sum(1).max())), both=float(s.min(1).max()))
def film_slips():
    """does the pair rule come out, and only because one charge feels both fields?"""
    mine, two, h = films(), films(False), hidden(); stand = lambda f: (f['held'] == 1) + (f['magnet'] == 1); out = []
    if [stand(f) for f in mine] != [1, 1]: out.append("run backward, a charge's and a magnet's field stand in %s of the lawful films, and one of the two should" % ' and '.join(str(stand(f)) for f in mine))
    if sorted(stand(f) for f in two) != [0, 1, 1, 2]: out.append('with two charges there should be a film in which both fields stand, and one in which both run')
    if sorted(stand(f) for f in films(mirror=True)) != [0, 2]: out.append('with a mirror beside the film both fields should go alike')
    if max(abs(x - 1) for x in h['sums']) > 1e-9 or h['both'] > 0.5 + 1e-9: out.append('hidden twins of light do without motion')
    return out

def _p(name, more, level, back, whom, like, ends, spread, keeps, steps, seen, source, parts=False, ripple=None):
    return dict(name=name, more=more, level=level, back=back, whom=whom, like=like, ends=ends, spread=spread, ripple=ripple, keeps=keeps, steps=steps, seen=seen, source=source, parts=parts)
# like: which way two of a sort push, by what the lines are. 'shift': a shift that every wall resists, or a spin. 'speed': the pace of a stream. The bench works out the way from that (St.pushes), and who holds the lines up changes nothing.
# 'larmor': a stream along a magnet's lines that charges set going by running round. Only that one pushes right, a plain stream doesn't (St.rings). 'tug': a level that others sag in, too
WAY = {'shift': 'apart', 'speed': 'together', 'larmor': 'apart', 'tug': 'together', None: None}
PICTURES = {
    # ---------- stands
    'held': _p('a charge held aside in each wall', 'As in a charged capacitor.', 2, 'stays', ('label',), 'shift', 'sources', 'wide', 'free', 'by hand', 'a charged capacitor', "Maxwell 1861, elastic displacement"),
    'turned': _p('parts turned out of their rest', 'A charge is a knot of twist.', 1, 'stays', ('label',), 'shift', 'sources', 'wide', "free, if the stiffness is a real spring's. Fly-wheels let go after a while", 'by hand', "Kelvin's net of balls, bars and fly-wheels", 'MacCullagh 1839, Kelvin 1889, Larmor 1894'),
    'twist': _p('a wheel or a phase turned a little further from wall to wall', "It doesn't close round a loop. A wheel's place stays the same in a film run backward. A phase turns its sign there, though nothing seems to move.", 3, 'stays', ('label',), 'shift', 'nowhere', 'wide', 'free', 'counted in a ring of one shared phase', 'the flux in a superconducting ring', 'arXiv 1806.08797; textbook'),
    'sag': _p('a level that sags round a source', "What's near runs a little slower.", 2, 'stays', ('all',), 'tug', 'sources', 'wide', 'free', 'by hand', 'a loaded line, whose beat runs a little slower', 'project: gravity-as-a-sag'),
    'level': _p('an even level', 'It may ripple.', 2, 'stays', ('all', 'label'), None, 'no lines', 'even', 'free', 'by hand', 'the shared pairs in a superconductor', 'textbook', ripple='yes'),
    'tube': _p('charge held aside in one row of walls', "Lines squeezed into a tube. What squeezes them goes round it: on computers, currents of magnets with one pole.", 2, None, ('label',), None, 'sources', 'tube', 'free', 'counted', "color's tube on computers", 'arXiv 1212.6512'),
    # ---------- runs
    'rates': _p('a wheel in each wall that turns', "Or a phase that goes round, which is the same one layer up. Real wheels have to come in pairs that turn against each other, or a charged capacitor would have a spin that nobody could miss.", 3, 'turns', ('label',), 'shift', 'sources', 'wide', 'free, if nothing rubs', "counted, if a whole turn comes home (with the quantum rule put in)", 'a voltage across a superconducting contact: its phase goes round 484 million million times a second for each volt', 'Firestone 1932 (a capacitor is a fly-wheel); arXiv 1806.08797'),
    'spun': _p('one row of wheels that turns', "The same tube read the other way round.", 3, None, ('label',), None, 'sources', 'tube', 'free', 'counted', 'the flux tubes in a superconductor, with a current round each', 'arXiv 1806.08797; textbook'),
    'seams': _p('a current round each line', 'As in an electromagnet.', 2, 'turns', ('label',), 'shift', 'nowhere', 'wide', 'free without loss, and copper needs a battery', 'any amount', 'an electromagnet', "Maxwell 1861, whirls round the lines"),
    'crawl': _p('parts that crawl along the lines', "4e-39 m/s for a tesla would do, if the medium weighs as much as light's own noise. The push is right only if charges that go round set it going (Larmor). Two rings of plain stream, face to face, push apart, pumped or not, and two such coils pull together (Kelvin's paradox). Parts that keep their neighbors run out of room, so only parts that may change them can keep it up.", 1, 'turns', ('label',), 'larmor', 'nowhere', 'wide', 'free, if nothing rubs', 'any amount', 'nobody has built one', 'Larmor 1894', parts=True),
    'belt': _p('energy that goes round inside the wave itself', "As it does in an electron's wave as we know it. That keeps an electron's magnet going, and it doesn't hold the field: outside a piece of neutral iron no energy goes round, and the field is there.", 3, 'turns', ('label',), 'shift', 'nowhere', 'inside', 'free', 'counted in half steps', "iron, whose magnet is its electrons' own", 'Ohanian 1986, https://osti.gov/biblio/5872800'),
    'stream': _p('a plain fluid that pours from source to drain', "As in a sink. Two drains pull together, if nothing rubs and each keeps the push of what it swallows. By pressure alone they push apart, a third as hard. For a mass's pull every mass would be a drain. Somebody would owe where the swallowed stuff goes, why each mass drinks by its weight, and why a drain that moves isn't braked.", 1, ('turns', 'stays'), ('all', 'label'), 'speed', 'sources', 'wide', 'fed: something has to pump, and what a drain swallows has to go somewhere', 'any amount', 'water between a tap and a drain', 'Maxwell 1855 (the drawing); Riemann 1853 (masses as drains); Bjerknes 1906 (the force)', parts=True),
    'river': _p('a medium that runs into the mass', 'It takes everything along.', 1, ('turns', 'stays'), ('all',), 'speed', 'sources', 'wide', 'fed: what runs in has to come from somewhere and go somewhere', 'any amount', 'a boat above a waterfall', 'arXiv gr-qc/0411060', parts=True),
    'pulse': _p('balls that swell and shrink in step', 'As bubbles in a sound field.', 1, 'stays', ('all', 'label'), 'speed', 'sources', 'wide', 'fed: bubbles lose their beat as sound', 'any amount', 'bubbles in a sound field: in step they pull together, out of step they push apart', 'Bjerknes 1906; arXiv physics/0109005'),
    'swirl': _p('parts carried round the turning body', "At 2e-7 m/s at the Earth's equator, if that's all there is to it.", 1, 'turns', ('all',), None, 'nowhere', 'wide', 'free, if nothing rubs', 'any amount', 'water round a turning ball', 'project: one-rule-for-handing-voxels-along', parts=True),
    'lean': _p('steps of time that land a little to the side', 'The parts stay where they are.', 3, 'turns', ('all',), None, 'nowhere', 'wide', 'by a part that carries better one way than back, and that needs a bias', 'any amount', 'a line that runs faster one way than the other, like a ferrite isolator', 'project: leaning rows'),
    'whirls': _p('a whirl for each charge', 'Its field is the stream round it.', 1, 'turns', ('label',), 'shift', 'sources', 'flat', 'free in a superfluid', 'counted in a superfluid', 'whirls in a flat superfluid', 'arXiv 1012.2226', parts=True),
    'apart': _p('parts that move apart while new ones come in', 'As in a froth into which somebody blows.', 1, 'turns', ('all',), None, 'no lines', 'even', 'fed: new parts have to be paid for', 'any amount', 'a froth into which somebody blows', 'project: test 17', parts=True),
    'shrink': _p('parts that stay while everything made of them gets smaller', 'Rods and clocks along with it.', 3, 'turns', ('all',), None, 'no lines', 'even', 'a level that runs down', 'any amount', 'nobody has built one. By measuring rods alone nobody could tell', 'arXiv 1303.6878'),
    'locked': _p('a run round the whole world that has nowhere to go', "So its amount can't change, and only its square shows.", 3, 'stays', ('all',), None, 'no lines', 'even', 'free', 'counted, if a whole turn comes home', "the current in a closed superconducting ring, if the ring were the whole world. Only its square shows", 'arXiv hep-th/0004134', ripple='no')}
STANDS = ('held', 'turned', 'twist', 'sag', 'level', 'tube')
# back, where there are two answers: the stream itself turns its sign, and its pull doesn't, because that goes with the square. So a river and two drains look the same backward to whoever feels only the pull. The balls that swell and shrink had both
# answers from the start, typed in by hand, and the stream hadn't: that was a slip, found by the independent check
# ---------------------------------------------------------------- the waves themselves. ways: how many ways to swing are measured. minds: what the medium has to push back against
WAVES = {
    'liquid': dict(name='sound in a liquid', ways=1, how='lengthwise', minds='being squeezed', gives='the liquid is squeezed', moves='the liquid itself', swings=(1, 'The parts themselves go to and fro. None of them gets anywhere'), bench='water, argon', fields='none that lasts'),
    'crystal': dict(name='sound in a crystal', ways=3, how='one lengthwise, two sideways', minds='being squeezed and being sheared', gives='the crystal is strained', moves='its atoms', swings=(1, 'The parts themselves, about their places'), bench='rock salt, magnesium oxide', fields='a strain that stands as long as something pushes'),
    'light': dict(name='light', ways=2, how='sideways', minds='being turned, and nothing else. A jelly that can\'t be squeezed at all has the same two', gives='one of the two: a charge held aside in each wall, or a wheel turned further than the next', moves='the other one: a current round each line, or the wheel that turns', swings=(2, "What the parts hand on. They stay where they are. In Kelvin's net it's layer 1: the parts turn on the spot"), bench='a net of coils and capacitors, and Kelvin\'s net of balls, bars and fly-wheels (1889)', fields="a charge's and a magnet's: one runs, for the other a strain is enough"),
    'heavy': dict(name='the W and the Z', ways=3, how='light\'s two and one lengthwise, all with one rest beat', minds="light's medium with a level in it whose phase minds being turned from place to place", gives='as light, and the phase of the level turned from part to part', moves='as light, and the phase that goes round', swings=(2, 'What the parts hand on, and with it, in layer 3, the phase of the level'), bench='light inside a superconductor', fields='nobody has read one at rest: it ends after 2.5e-18 m'),
    'ripple': dict(name="the Higgs' ripple", ways=1, how='no direction', minds='how deep the level sits', gives='the level sits higher or lower', moves='the level going up and down', swings=(2, 'How much of the level each part holds'), bench="a superconductor's shared pairs, all growing and shrinking together", fields='the 174 GeV itself: it stands'),
    'gravity': dict(name="gravity's waves", ways=2, how='longer one way and shorter across', minds='being bent, and nothing else. Its state is its distances, and what bending costs is Einstein\'s law, put in', gives='distances are bent', moves='distances that change', swings=(1, 'The parts themselves, if distance is made of parts. They come closer and move apart. For bosons on a grid it is layer 2'), bench='nobody has built one, and no net here carries it. On paper bosons on a grid have waves with just these two ways, and their beat goes as the square or the cube of one over the wavelength (arXiv 1003.0009, 0907.1203). The second paper argues for one pace in another model, and does not show it', fields="a mass's pull, which may stand, and the drag, which runs"),
    'electron': dict(name="an electron's wave", ways=2, how='turning one way or the other, and the same again for its mirror twin', minds='two halves that turn into each other', gives='the tie between the halves', moves='each half at light\'s pace, the two by turns', swings=(3, 'Only a pattern. Its phase goes round, and its two halves trade places. On two lines tied together it is layer 2'), bench='two lossless lines tied together, 124 billion billion beats a second', fields="its own magnet. Its turning goes the other way round in a film run backward"),
    'color': dict(name="color's waves", ways=2, how='sideways, eight times over', minds="light's medium eight times, whose loops push on each other", gives='as light', moves='as light', swings=(2, 'What the parts hand on, eight times over'), bench='nobody has built one, and nobody has seen such a wave by itself', fields="a string between two quarks, a row that's held aside or a row that turns")}
WAYS = {'liquid': 1, 'crystal': 3, 'light': 2, 'heavy': 3, 'ripple': 1, 'gravity': 2}                        # written down on 2026-12-30, 20:21 UTC, before the counts below ran (criterion.md, W1)
@lru_cache(None)
def jelly(stiff=(1e6, 1e8)):
    """a jelly that can hardly be squeezed, twice, the second time a hundred times stiffer: which of its three waves stay where they are, and how much faster the third is than its shear"""
    a, b = (np.sqrt(paces(s + 2, s, 1.0)) for s in stiff); stays = [i for i in range(3) if np.abs(a[:, i] - b[:, i]).max() < 1e-6]; return dict(waves=len(stays), third=[float(a[:, 2].max()), float(b[:, 2].max())])
@lru_cache(None)
def wave_counts():
    """how many ways each has to swing, worked out from what its medium minds"""
    b = St.bends(); h = St.heavy(nets.cubes()); return dict(liquid=waves(1.0, 1.0, 0.0), crystal=waves(3.0, 1.2, 0.9), light=waves(0.0, 0.0, 0.0, turn=1.0), heavy=h['waves'], ripple=1, gravity=b['waves'], bends=b, level=h, slow=St.heavy(nets.cubes(), level=0.9)['paces'], jelly=jelly())
def wave_slips():
    q = wave_counts(); out = ['%s should have %d ways to swing and has %d' % (WAVES[w]['name'], n, q[w]) for w, n in WAYS.items() if q[w] != n or WAVES[w]['ways'] != n]
    out += ['%s says no layer in which it swings' % w['name'] for w in WAVES.values() if w['swings'][0] not in (1, 2, 3) or not w['swings'][1]]
    if q['jelly']['waves'] != 2 or abs(q['jelly']['third'][1]/q['jelly']['third'][0] - 10) > 1e-3: out.append("a jelly that can't be squeezed should have two waves, and a third that runs off")
    return out + ([] if (q['bends']['free'], q['bends']['under']) == (3, 1) else ["gravity's six ways to stretch"]) + ([] if max(abs(x - 1) for x in q['level']['rest']) < 1e-6 and max(abs(x - 1) for x in q['level']['paces']) < 1e-4 else ["the W's and the Z's rest beat or pace"])
def must_run():
    """what has to run in any medium whose law runs backward alike: whatever turns its sign. Of a pair of which only the partnership is known, one of the two. turning: what turns its sign, and nobody can stop it to see whether it would be gone, so "runs" is only a name there"""
    free = [(a, b) for a, b in PAIRS if FIELDS[a]['back'] is None and FIELDS[b]['back'] is None and b != 'spin']; return dict(sure=[f for f in FIELDS if FIELDS[f]['back'] == 'turns'], one_of=free, turning=['spin'])
def without_travel(): return {f: [p for p in fits(f) if not PICTURES[p]['parts']] for f in FIELDS}               # W4: pictures in which no part has to travel
def as_set(x): return None if x is None else set(x) if isinstance(x, (tuple, list, set)) else {x}
def struck(field, picture):
    """the questions on which a picture gives another answer than what's measured. An answer that nobody has strikes nothing"""
    f, p = FIELDS[field], dict(PICTURES[picture]); p['like'] = WAY[p['like']]; out = []
    for t in TESTS:
        a, b = as_set(f[t]), as_set(p[t])
        if a is not None and b is not None and not a & b: out.append(t)
    return out
def fits(field): return tuple(p for p in PICTURES if not struck(field, p))
# Written down on 2026-12-30, 20:11 UTC, before the comparison ran (criterion.md, F2)
# Changed on 2026-12-30, 21:51 UTC, after the independent check and again before it ran (F12): 'stream' for the pull, 'spun' for color's string, and 'belt' gone from both magnets
FITS = {'charge': ('held', 'turned', 'rates'), 'magnet': ('seams', 'crawl', 'twist'), 'spin': ('seams', 'crawl', 'twist'), 'pull': ('sag', 'river', 'pulse', 'stream'), 'drag': ('swirl', 'lean'), 'string': ('tube', 'spun'),
        'bias': ('level',), 'growth': ('apart', 'shrink'), 'dark': ('level', 'locked')}
def slips():
    """where the comparison and the list written down beforehand differ"""
    return ['%s: %s' % (FIELDS[f]['name'], ', '.join(sorted(set(fits(f)) ^ set(FITS[f])))) for f in FIELDS if set(fits(f)) != set(FITS[f])]
def runs(p): return p not in STANDS
# The same field in three layers. Each cell: does it stand ('s'), run ('r'), do both at once ('b'), or is nothing said ('')? The numbers come from numbers()
LEVELS = (
    ('A charge held still', ('s', 'Stay where they are'), ('s', 'A charge sits aside in each wall'), ('r', 'Goes round {turn_one} million million times a second for each volt')),
    ('A magnet held still', ('s', 'Stay where they are'), ('r', 'A charge goes round each seam, for as long as the magnet is there'), ('s', 'Twisted, by one turn for each {flux_one} volt seconds that the loop holds')),
    ('Light', ('s', 'Stay where they are'), ('b', 'Half sits aside and half goes round, at the same time'), ('b', 'The same')),
    ("A mass's pull", ('s', 'Stay, or run in like a river. At the ground that would be {river} kilometers a second'), ('s', 'A level sags round the mass'), ('r', 'Every beat runs slower the further down it is, by {clocks} for each meter')),
    ('The drag round the turning Earth', ('r', 'Are handed along, at {drag} meters a second at the equator. Or they stay'), ('', ''), ('r', 'Or each step of time lands a little to the side')),
    ('The growth of space', ('r', 'Move apart, and new ones come in. Or they stay'), ('', ''), ('r', 'Or everything that is made of them gets smaller')),
    ("An electron's own magnet", ('s', 'Stay where they are'), ('r', "Energy goes round inside the electron's wave. That keeps the magnet going"), ('', 'Its turning is half a step, never more and never less. In a film run backward it goes the other way round')))
def levels():
    q = numbers(); f = dict(turn_one='%.0f' % (q['turn_one']/1e12), flux_one='%.2fe-15' % (q['flux_one']/1e-15), river='%.1f' % (q['river']/1e3), clocks='%.2fe-16' % (q['clocks']/1e-16), drag='%.1fe-7' % (q['drag']/1e-7)); return [[n] + [[m, w.format(**f)] for m, w in c] for n, *c in LEVELS]
def page():
    """what a build keeps of this: the numbers by hand, the counts, the pushes, and what has to run"""
    return dict(numbers=numbers(), dark=dark_share(), counts=wave_counts(), pushes=pushes(), must=must_run(), no_travel=without_travel(), films=dict(one=films(), two=films(False), mirror=films(mirror=True), hidden=hidden()), counter=St.gyrators(), rings=St.rings(), drains=St.drains(), levels=levels(), struck={p: {f: struck(f, p) for f in FIELDS} for p in PICTURES}, plain={p: [f for f in FIELDS if p in fits(f)] for p in ('stream', 'whirls', 'belt')})

# ---------------------------------------------------------------- each kind
_LAW = "Known physics' law is put in with this field in it, and no medium is named that would carry it."
_NO = 'Nobody has worked it out here.'
_net = lambda foam: {'charge': (('held', 'bench', 'a charge stands aside in each %s, as in a charged capacitor' % ('wall' if foam else 'link')), ('rates', 'bench', 'the same net read the other way round: a wheel in each %s that turns' % ('wall' if foam else 'link'))),
                     'magnet': (('seams', 'bench', 'a current round each %s, for as long as the magnet is there' % ('seam' if foam else 'square')), ('twist', 'bench', 'the same net read the other way round: the wheels stand, each turned a little further than the next')),
                     'spin': (('seams', 'bench', "as a magnet's field. What keeps it going is the electron's wave, which is put in with its two halves, and in such a wave energy goes round (Ohanian 1986)"), ('twist', 'bench', "the same net read the other way round, as for a magnet's field"))}
_rows = dict(has={**_net(False), 'string': (('tube', 'print', 'on such rows color has been computed for fifty years: one row of links carries the whole field, and the rest carry none'), ('spun', 'print', 'the same row read the other way round: its wheels turn'))},
             open={'pull': 'Gravity is open on neat rows.', 'drag': 'Nothing travels on neat rows, so only links that lean could do it, and nobody has said what holds the lean.', 'bias': "Waits for a force that grips one half only.", 'growth': 'New rows would have to come in. Waits for gravity.', 'dark': 'Waits for gravity.'},
             law={}, travel=('no', 'Nothing travels: the parts are fixed in their rows.', '', "Yes, the rows are at rest. Long waves don't show it, because the law that's put in is taken from a grid of four like directions."))
_ours = dict(has={**_net(True), 'pull': (('sag', 'project', 'the beat of each voxel runs a little slower near a mass'),), 'drag': (('swirl', 'project', "voxels are handed on round a turning mass, at 3.5 to 4 times the sag as a share of its pace"),),
                  'bias': (('level', 'print', 'put in as an even level, as in known physics'),), 'growth': (('apart', 'project', 'voxels move apart, and new ones come in'),), 'dark': (('level', 'project', 'each new voxel brings the same amount, by hand'),)},
             open={'string': 'Whether color can hold a proton together on our voxels is open.'}, law={},
             travel=('yes', 'Round a turning mass, down a black hole, and as space grows.', "Round the Earth nobody has to pay for keeping it up. Outside the Earth it holds 3.3e19 J, which went in once and stay, if nothing rubs. With the inside it's some 1.4e20 J, for an Earth that's even all through. Down a hole the hole's own pull pays. For new voxels as space grows: nobody.",
                     "Yes, at every voxel. Gravity's readings don't show it, after a trim of 9 digits. Light and electrons would show it if voxels were wide enough."))
_un = dict(has={}, open={f: _NO for f in FIELDS}, law={}, travel=('no word', 'Nobody has said whether anything travels.', '', 'Disputed or not worked out.'))
OF = {
    'smooth': dict(has={}, open={}, law={f: _LAW for f in FIELDS}, travel=('no', 'There are no parts that could travel.', '', "No. The law is built alike for everybody who moves steadily.")),
    'links_on': dict(has={}, open={}, law={f: _LAW for f in FIELDS}, travel=('no word', 'Whether new threads come in as space grows is an open bill.', '', 'No. The law is built alike for everybody who moves steadily.')),
    'rows': _rows, 'ours': _ours,
    'readings': dict(_un, open={**_un['open'], 'dark': 'A level at the start. What holds it is not said.'}),
    'flashes': dict(_un, open={**_un['open'], 'dark': "The leftover of a count that's thrown anew all the time. It neither stands nor runs, it jitters."}),
    'links': dict(has={'pull': (('sag', 'print', 'near a mass two places share a little less, and distance is counted in what they share (arXiv 1405.2933)'),)}, law={'magnet': 'Put in at the edge as in known physics, and no medium is named there.', 'drag': "Einstein's law follows for small ripples. What runs at the edge while a mass turns inside isn't said here."},
                  open={f: _NO for f in ('charge', 'spin', 'string', 'bias', 'growth', 'dark')}, travel=('no', "There's no place in which a part could travel: where two parts are is only how much they share.", '', 'No, if somebody picks an edge that has none.')),
    'strings': dict(has={'charge': (('rates', 'print', 'the sheet on which a string ends moves in a hidden direction'),), 'magnet': (('twist', 'print', 'the same sheet leans'),), 'dark': (('locked', 'print', 'whole counts of flux hold the shape and its level'),)}, law={'growth': 'Space and its growth are put in as smooth.'},
                    open={'spin': 'Comes with the notes of the string. No picture of what goes round is given here.', 'pull': 'Waits for something that holds the shape stiff.', 'drag': 'Waits for the same.', 'string': _NO, 'bias': _NO}, travel=('no', 'Space itself is put in as smooth.', '', 'No, built in.')),
    'waterlike': dict(has={}, open={f: _NO for f in FIELDS}, law={}, travel=('yes', 'Its parts slide past each other all the time.', 'Nothing keeps a stream up. It rubs and ends as heat.', "Yes, and any meter would show it."), tried=(('charge', 'stream', ('like',)), ('charge', 'pulse', ('like',)), ('charge', 'whirls', ('spread',)), ('magnet', 'stream', ('like', 'ends')))),
    'swinging': dict(has={}, open={f: _NO for f in FIELDS}, law={}, travel=('no', 'Its beads only swing about their places.', '', 'Yes, the beads at rest.')),
    'uneven': dict(has={k: v for k, v in _ours['has'].items() if k not in ('drag', 'growth')}, open={'string': _ours['open']['string'], 'growth': "New rooms can't come in while the foam is frozen."}, law={'drag': "Einstein's law is told in full, and no voxel is handed on, so nothing on the drawing carries it."},
                   travel=('no', 'Nothing travels: the foam is frozen.', '', _ours['travel'][3])),
    'stretch': dict(_rows, open={**_rows['open'], 'growth': 'Parts get further apart and no new ones come in, so everything that hangs on their distance drifts. Out by that.'}, travel=('yes', 'As space grows the parts move apart, and nothing else moves.', 'The growth of space pulls them.', _rows['travel'][3]))}
_lean = dict(_rows, has={**_rows['has'], 'drag': (('lean', 'project', 'links that carry better one way than back, set by hand to the drag that is seen'),)}, open={k: v for k, v in _rows['open'].items() if k != 'drag'})
SELF = {  # tricks for which running backward isn't the whole story: the counter-case of the pair rule
    't1': "Its links run faster one way than back. Run backward, the lean has to be turned, too. So here both fields may stand on something that's built in.",
    't3': 'It adds energy at some places and burns it at others. Run backward the two trade places, so the pair rule needs that trade, too. And its flows are fed: the supply pays.'}
def of(m):
    """a kind's entry. The tricks stand on neat rows"""
    if m['id'] in OF: return OF[m['id']]
    return _lean if m['id'] == 't1' else _rows
def met(m, f): return all(m['meters'][r][0] in MET for r in FIELDS[f]['readings'])
@lru_cache(None)
def pushes(): return St.pushes()
@lru_cache(None)
def counter(): return St.rings(), St.gyrators(), St.drains()
def picture_slips():
    """does the bench give each picture the way in which two like sources push?"""
    q = pushes(); r, g, d = counter(); way = lambda x: 'apart' if x > 0 else 'together'; out = []
    if abs(q['strain'] - 1) > 0.02 or abs(q['plane_strain'] - 1) > 1e-3: out.append('two like sources whose lines are a strain push by %.3f and %.3f of the law, by energy and by what crosses the middle' % (q['strain'], q['plane_strain']))
    if way(q['strain']) != WAY['shift'] or way(q['stream']) != WAY['speed'] or way(q['plane_strain']) != WAY['shift'] or way(q['plane_stream']) != WAY['speed']: out.append('which way two like sources push')
    if not all(x < 0 for x in r['current']) or not all(x > 0 for x in r['stream']) or abs(r['current'][0] - r['current'][1]) > 1e-6 or abs(r['stream'][0] - r['stream'][1]) > 1e-6: out.append("two rings alike should pull together as currents and push apart in a plain stream, whatever is held")
    if abs(d['keeps'] + 1) > 1e-6 or abs(d['lets_go'] - 1/3) > 1e-3: out.append('two drains should pull together by the inverse square law if each keeps the push of what it swallows, and push apart a third as hard if not')
    if max(abs(x - 1) for x in g['beats']) > 1e-9 or g['left'] < 0.1 or g['turned'] > 1e-9: out.append("a net of gyrators should have light's two beats, and come home in the film only if its gyrators are turned round, too")
    return out
def bench_slips(x):
    """what a net did when things were held still on it (x: one entry of the bench), and what's wrong"""
    if x.get('fault'): return [x['fault']]
    s, c, r, o = x['still'], x['still']['charge'], x['still']['ring'], x['still']['other']; z = 1e-6
    off = [w for w, ok in (('a held charge sets something going', c['starts'] < 1e-9 and c['moved'] < z and c['seams'] < z), ("a held ring doesn't hold", r['keeps'] < 1e-9 and r['moved'] < z and r['walls'] < z), ('a wave shares its energy unevenly', all(abs(q - 0.5) < z for q in s['wave'])),
                           ("a stirred net doesn't come home when it's run backward", all(q < 1e-6 for q in s['home'])), ('the net read as wheels and springs gives something else', abs(o['charge']['runs'] - 1) < z and o['ring']['runs'] < z and abs(o['charge']['energy'] - 1) < z and abs(o['ring']['energy'] - 1) < z and o['charge']['off'] < z and o['ring']['off'] < z),
                           ("a ring's field doesn't fall as the cube", abs(x['ringfield']['power'] - 3) < 1e-2 and abs(x['ringfield']['strength'] - 1) < 1e-2), ("a still charge, a still ring and light don't belong to one medium", abs(x['weber'] - 1) < 3e-3),
                           ('with a level that costs something there are not three waves with one rest beat and one pace', x['heavy']['waves'] == 3 and all(abs(q - 1) < 1e-6 for q in x['heavy']['rest']) and all(abs(q - 1) < 1e-3 for q in x['heavy']['paces']))) if not ok]
    return off
def bench_say(bench):
    """one sentence for all of a kind's nets"""
    if not bench: return ''
    few = lambda v: ' and '.join(dict.fromkeys('%.3f' % q for q in v))
    return ("On the bench (%s): a held charge has all its energy in the capacitors and nothing runs, a held ring has all of it in the coils and runs for as long as its outside current is held, a wave has half and half. A net without loss can't do otherwise, so that tests the wiring and says nothing about media. With the names traded the wheels turn for the charge and stand for the ring, at the same energies. A ring's field falls as one over distance to the power %s. Still charge, still ring and light's pace together give %s, where one medium gives 1. With a level in it that costs something, light's two waves get a rest beat, and a third, lengthwise one has the same."
            % (', '.join(x['name'] for x in bench), few(x['ringfield']['power'] for x in bench), few(x['weber'] for x in bench)))
def on_net(n):
    """the still bench for one net. A net on which no ring of current can be held (some squares have no coil) can't be solved, and that is a fault of the net and no reason to stop"""
    try: r = St.ring(n); return dict(still=St.shares(n), ringfield=r, weber=St.weber(n, rg=r), heavy=St.heavy(n))
    except (np.linalg.LinAlgError, St.Fault) as e: return dict(still={}, ringfield={}, weber=float('nan'), heavy={}, fault=str(e) if isinstance(e, St.Fault) else "a ring of current can't be held on it")
def check(m, bench=None):
    """test 21 for a vacuum. bench: the nets' entries, if the kind has a net"""
    k = of(m); bad = slips() + picture_slips() + wave_slips() + film_slips(); word = [f for f in FIELDS if (f in k['has']) + (f in k['open']) + (f in k['law']) != 1]
    bad += ['no word, or two, on ' + FIELDS[f]['name'] for f in word]
    for f, ps in k['has'].items():
        for p, who, note in ps:
            s = struck(f, p); bad += ['%s by %s: struck by %s' % (FIELDS[f]['name'], PICTURES[p]['name'], ' and '.join(TESTS[t] for t in s))] if s else []
            if not who or not note: bad.append('nobody says who found ' + PICTURES[p]['name'])
    for a, b in PAIRS:
        A, B = ([p for p, _, _ in k['has'].get(f, ())] for f in (a, b)); partner = lambda p, qs: any(PICTURES[p]['back'] != PICTURES[q]['back'] for q in qs)
        if A and B and not all(partner(q, A) for q in B): bad.append('%s and %s both stand or both run' % (FIELDS[a]['name'], FIELDS[b]['name']))
        if A and B and b == 'magnet' and not all(partner(p, B) for p in A): bad.append('%s has a picture without a partner' % FIELDS[a]['name'])
    held = [f for f in FIELDS if f not in word and met(m, f) and f in k['open']]; bad += ['the map says that %s is met here, and nothing here says how it is held' % FIELDS[f]['name'] for f in held]
    go, where, pays, rest = k['travel']; moving = [p for ps in k['has'].values() for p, _, _ in ps if PICTURES[p]['parts']]
    if moving and go != 'yes': bad.append('parts travel in a picture, and the kind says that nothing travels')
    if go == 'yes' and not (where and pays and rest): bad.append('parts travel, and it is not said who pays or whether a meter shows it')
    if not where or not rest: bad.append('no word on travel or on the state of rest')
    tried = k.get('tried', ()); bad += ['%s by %s was to be struck by %s, and is by %s' % (FIELDS[f]['name'], PICTURES[p]['name'], ' and '.join(want), ' and '.join(struck(f, p)) or 'nothing') for f, p, want in tried if tuple(struck(f, p)) != want]
    for x in bench or (): bad += ['%s: %s' % (x['name'], w) for w in bench_slips(x)]
    n = {w: [f for f in FIELDS if f in k[w]] for w in ('has', 'law', 'open')}; run = [f for f in n['has'] if any(runs(p) for p, _, _ in k['has'][f])]
    if bad: return False, 'look at: ' + '; '.join(bad)
    if not n['has'] and not tried: return None, 'no picture to hold against a field: %s' % ("known physics' law is put in with its fields, and no medium is named" if n['law'] else 'nobody has said here what holds a field')
    say = '%d of 9 still fields have a picture here, and each passes: %s' % (len(n['has']), '; '.join('%s by %s' % (FIELDS[f]['name'], ' or '.join(PICTURES[p]['name'] for p, _, _ in k['has'][f])) for f in n['has'])) if n['has'] else ''
    say += ('Tried and struck: ' if not say else '. Tried and struck: ') + '; '.join('%s by %s' % (FIELDS[f]['name'], PICTURES[p]['name']) for f, p, _ in tried) if tried else ''
    say += '. Of each pair one stands and one runs' if any(a in k['has'] and b in k['has'] for a, b in PAIRS) else ''
    say += '. Parts travel: %s Pays: %s' % (where, pays) if go == 'yes' else ''
    return True, (say + ('. ' if say[-1:] != '.' else ' ') + (SELF[m['id']] + ' ' if m['id'] in SELF else '') + bench_say(bench)).strip()

# ---------------------------------------------------------------- the ten real materials
CUP, WIRE, J11, J01 = 0.03, 1e-3, 3.8317059702, 2.4048255577                                     # m: a cup, a wire (radius). Where the first two round patterns come to rest at the wall
def paces(c11, c12, c44, turn=0.0, directions=40, seed=2):
    """the squares of the three paces in a medium with these stiffnesses (squeeze and shear of a cube crystal, and one against turning alone), in many directions, the slowest first"""
    rng = np.random.default_rng(seed); out = []
    for _ in range(directions):
        u = rng.normal(size=3); u /= np.linalg.norm(u); G = (c12 + c44)*np.outer(u, u) + c44*np.eye(3) + np.diag((c11 - c12 - 2*c44)*u**2) + turn*(np.eye(3) - np.outer(u, u)); out.append(np.linalg.eigvalsh(G))
    return np.array(out)
def waves(c11, c12, c44, turn=0.0):
    """how many waves start from nought in it: the paces that aren't nought"""
    n = [int(np.sum(w > 1e-9*max(abs(w)))) for w in paces(c11, c12, c44, turn)]; return min(n) if min(n) == max(n) else -1
def _val(m, key): return m['law']({s.id: s.value for s in m['settings']})[key]
def _fluid(K, sticky, dense): return dict(waves=waves(K, K, 0.0), lasts=CUP**2/(sticky/dense*J11**2))
def _crystal(m): return dict(waves=waves(_val(m, 'c11'), _val(m, 'c12'), _val(m, 'c44')))
# want: written down on 2026-12-30, 20:11 UTC, before this ran. waves: how many. lasts: (from, to) in seconds, or 'for good'
REAL = {
    'water': dict(want=dict(waves=1, lasts=(10, 600)), do=lambda m: _fluid(_val(m, 'stiffness'), 0.8900e-3, _val(m, 'density')), flow='a whirl in a cup of 3 cm radius', note="It minds squeezing and nothing else. A stream in it needs a pump all the time. (How sticky it is, 0.890 mPa s, is from tables.)"),
    'argon': dict(want=dict(waves=1, lasts=(0.5, 60)), do=lambda m: _fluid(_val(m, 'ratio')*_val(m, 'push'), _val(m, 'sticky'), _val(m, 'weight')*next(s.value for s in m['settings'] if s.id == 'count')), flow='the same whirl in the gas', note='It minds squeezing and nothing else.'),
    'salt': dict(want=dict(waves=3), do=_crystal, flow='', note='It minds squeezing and shearing. A strain stands for good and costs nothing.'),
    'mgo': dict(want=dict(waves=3), do=_crystal, flow='', note='It minds squeezing and shearing.'),
    'sodium': dict(want=dict(waves=1), do=lambda m: dict(waves=waves(_val(m, 'stiff'), _val(m, 'stiff'), 0.0)), flow='', note='A MISS, as written down beforehand: the metal has three. The drawing leaves out the rows of ions, and they are what minds shearing.'),
    'ring': dict(want=dict(turns=1.0, lasts='for good'), do=lambda m: dict(turns=_val(m, 'flux')/(S.H/(2*S.E)), lasts='for good'), flow='the current round the ring', note="One layer up it isn't a flow at all: it's one whole turn of the phase, and a whole turn can't come undone a little at a time. A real magnet of this sort ran for two years and lost a millionth of its field (https://physicsworld.com/a/high-temperature-superconducting-joints-make-an-all-superconducting-nmr-magnet/)."),
    'copper': dict(want=dict(lasts=(1e-6, 1e-3)), do=lambda m: dict(lasts=4e-7*pi*WIRE**2/(_val(m, 'ohms')*J01**2)), flow='a current in a wire of 1 mm radius, once the battery is off', note="A flow that has to be paid for all the time. The battery pays, and it ends as heat."),
    'hall': dict(want=dict(count=(1, -1)), do=lambda m: _hall(m), flow='the current along its edge', note="It runs without loss, and run backward its count turns round. So its law isn't alike both ways: a magnet is built in, and the pair rule doesn't hold for it. It has no light of its own, so the full counter-case is a net of capacitors and gyrators (St.gyrators)."),
    'graphene': dict(want=None, do=None, flow='', note="On file are how it takes light and how its electrons run, and nothing on what it does when it's strained."),
    'froth': dict(want=None, do=None, flow='', note="On file are its angles and its pressure. It stands up to a small push and flows under a larger one, and no number for that is on file.")}
def _hall(m):
    import golden as Go
    d = {s.id: s.value for s in m['settings']}; a = round(Go._chern(d['tilt'], d['hop']), 6); eig = Go.np.linalg.eigh; Go.np.linalg.eigh = lambda H: eig(np.conj(H))
    try: b = round(Go._chern(d['tilt'], d['hop']), 6)                                            # every amplitude turned to its mirror image: the same bar, run backward with its magnet left as it is
    finally: Go.np.linalg.eigh = eig
    return dict(count=(abs(a), b/a*abs(a)))
def check_real(m):
    r = REAL[m['id']]
    if r['want'] is None: return None, r['note']
    q = r['do'](m); bad = []; say = []
    for k, w in r['want'].items():
        v = q[k]; ok = w[0] <= v <= w[1] if k == 'lasts' and isinstance(w, tuple) else v == w if isinstance(w, str) else all(abs(a - b) < 1e-6 for a, b in zip(np.atleast_1d(v), np.atleast_1d(w)))
        if not ok: bad.append('%s: %s, and %s was written down beforehand' % (k, v, w))
        say.append({'waves': lambda: '%d wave%s that start%s from nought (light has 2)' % (v, 's' if v != 1 else '', '' if v != 1 else 's'), 'lasts': lambda: '%s lasts %s' % (r['flow'], v if isinstance(v, str) else time_words(v)), 'turns': lambda: '%g whole turn is left after the ring was shaken and let go' % round(v, 6), 'count': lambda: 'its count is %+d, and run backward %+d' % (round(v[0]), round(v[1]))}[k]())
    return not bad, ('; '.join(bad) if bad else S_up('; '.join(say))) + '. ' + r['note']
def S_up(s): return s[:1].upper() + s[1:]
def time_words(t): return '%.0f seconds' % t if t >= 1 else '%.0f thousandths of a second' % (1e3*t) if t >= 1e-3 else '%.0f millionths of a second' % (1e6*t)

# ---------------------------------------------------------------- numbers by hand, worked out here
def numbers():
    me, re, w = 5.9722e24, 6.371e6, 7.292115e-5; jj = 0.3307*me*6.3781e6**2*w; v = sqrt(2*S.G*me/re); noise = 3.73e6/1e-31**3                               # Earth: weight, radius, turning, and the turning it stores
    one = S.E/(4*pi*8.8541878188e-12*1.0); cup = lambda nu: CUP**2/(nu*J11**2)
    return dict(turn_pair=2*S.E/S.H, turn_one=S.E/S.H, turn_at_1m=one*S.E/S.H, flux_one=S.H/S.E, flux_pair=S.H/(2*S.E), clocks=9.80665/S.C**2, river=v, river_share=1.5*v/re, drag=2*S.G*jj/(S.C**2*6.3781e6**2), spin=jj, drag_outside=S.G*jj**2/(3*S.C**2*6.3781e6**3), drag_all=S.G*jj**2/(3*S.C**2*6.3781e6**3)*30/7, tesla=1/(2*4e-7*pi), crawl=sqrt(2/(2*4e-7*pi)*S.C**2/noise),
                cup_water=cup(0.8900e-3/997.05))
def dark_share():
    """How much of dark energy is motion, if it's one number at each place that everybody shares: half of (1 + pressure over energy). From the sky's own fits, with one number for the pressure and with two"""
    q = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sky', 'fits.json')))['sets']; out = {}
    for s, r in q.items():
        w, two = r['forms']['w'], r['forms']['two']; w0, wa = two['dials']; z = np.linspace(0, 3, 3001); p = w0 + wa*z/(1 + z); under = z[p < -1]
        out[s] = dict(steady=(1 + w['dials'][0])/2, steady_err=w['err'][0]/2, today=(1 + w0)/2, today_err=two['err'][0]/2, below=float(under[0]) if len(under) else None)
    return out
if __name__ == '__main__':
    import sys
    from kinds import KINDS, OUTS, TRICKS, GOLDEN
    for f in FIELDS: print('%-32s %s' % (FIELDS[f]['name'], '  '.join('%s%s' % (p, '' if not struck(f, p) else ' (%s)' % ','.join(struck(f, p))) for p in PICTURES if not struck(f, p))))
    print('differs from what was written down:', slips() or 'nothing'); print(pushes(), picture_slips()); print(numbers()); print(json.dumps(dark_share(), indent=1))
    for m in GOLDEN: print(m['id'], check_real(m))
    for m in KINDS + OUTS + TRICKS: print(m['id'], check(m))
