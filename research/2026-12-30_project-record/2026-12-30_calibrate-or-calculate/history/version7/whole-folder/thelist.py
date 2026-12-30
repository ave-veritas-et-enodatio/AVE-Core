"""The numbers that every vacuum is asked about: four units, the 26, the exact ones, and what already follows.

Measured values: Particle Data Group 2026 (https://pdg.lbl.gov/2026/) unless a row says otherwise, opened 2026-12-30.
Weights are kept in GeV here; per unit means over Planck's energy.
"""
from math import pi, asin, sqrt
from engine import software as S
PDG = 'PDG 2026'
SIZE, STRENGTH, ANGLE, LEVEL, SHAPE = 'size', 'strength', 'angle', 'level', 'shape'

UNITS = [  # id, name, value, unit, why nothing in a drawing gives it
    ('c', "light's speed", S.C, 'm/s', "A drawing has no meter and no second."),
    ('h', "Planck's constant", S.H, 'J s', "A drawing has no kilogram. That things come in whole counts is form, the size of one count is a unit."),
    ('e', "the electron's charge", S.E, 'C', "A drawing has no coulomb. That charge comes in whole steps is form, the size of one step is a unit."),
    ('G', "gravity's strength", S.G, 'm3/(kg s2)', "The fourth unit. Together with the other three it gives a natural weight, length and time."),
]
s2 = lambda x: asin(sqrt(x))
_grip = ("Its two halves have to be tied through the bias, and the drawing allows the tie. It allows any strength of it, too. "
         "Double the tie, and this weight doubles while every neighbor, direction and count stays as it was.")
_mixq = ("Two patterns lie across each other: which partners the weak force pairs, and which copies have a weight of their own. "
         "Nothing in the drawing lines them up.")
N = []
AT = {'weak': 'read at the Z, 91.19 GeV', 'color': 'read at the Z, 91.19 GeV', 'up': 'quoted at 2 GeV', 'down': 'quoted at 2 GeV', 'strange': 'quoted at 2 GeV', 'charm': 'quoted at its own weight', 'bottom': 'quoted at its own weight', 'top': 'as read off what it turns into',
      'nu1': 'an assumption, 0.001 eV, so that the sums can run', 'nu2': 'leans on the assumed lightest one', 'nu3': 'leans on the assumed lightest one'}
def add(id, name, value, err, unit, group, why, setting, reason, form, counts, lock, source=PDG, state='measured'):
    N.append(dict(id=id, name=name, value=value, err=err, unit=unit, group=group, why=why, setting=setting,
                  reason=reason, form=form, counts=counts, lock=lock, source=source, state=state, at=AT.get(id, '')))
add('alpha', '1/137', 1/137.035999177, 1.1e-12, '', 'space and one electron', STRENGTH,
    "how strong one loop of light's line is, its coil against its capacitor",
    "Make every coil 1 percent bigger and every capacitor 1 percent smaller. No neighbor, loop, direction or count changes, light keeps its pace, and 1/137 moves by 1 percent.",
    "The push falls as one over distance squared, because the field spreads over a ball in three directions. Charge comes in whole steps, because a full turn of the phase is no turn.",
    {'power of the distance': 2, 'kinds of light wave': 2}, "a whole count that ties a loop's coil to its capacitor, the way a Hall bar ties its ohms to h/e²")
add('dark', "dark energy's level", 5.25e-10, 0.16e-10, 'J/m3', 'space and one electron', LEVEL,
    "where gravity's zero lies",
    "Only differences in energy move anything, so nothing in the drawing marks the zero. Shift it, and no neighbor, direction or count changes. Gravity alone reads it.",
    "Empty space that looks the same at any speed has to pull exactly as hard as it weighs: pressure is minus the density.",
    {'pressure over density': -1}, "a reason that marks one level of energy as nought", source='PDG 2026 (5.83(16)e-30 g/cm3), and 5.25e-10 on the datasheet')
add('me', "the electron's weight", 0.51099895069e-3, 1.6e-13, 'GeV', 'space and one electron', STRENGTH,
    "how firmly the bias ties the electron's two halves", _grip,
    "What a thing weighs at rest and how hard it is to push are one number, and energy, push and weight go together like the sides of a right triangle.",
    {}, "a whole count that sets the tie")
add('bias', "the vacuum's bias (174 GeV)", 246.21967/sqrt(2), 5e-5, 'GeV', 'space and one electron', SIZE,
    "how wide the trough is that the vacuum rests in",
    "It's the one size in known physics besides gravity's. A drawing has no size, so nothing in it says how far apart those two lie.",
    "A resting level other than nought leaves light without weight and gives the W and the Z weights in one fixed ratio.",
    {'W over Z, with the mixing taken out': 1}, "a reason that ties this size to gravity's or to a part's size",
    source='PDG 2026, from the Fermi constant 1.1663785(6)e-5 per GeV²')
add('weak', "the weak force's strength", 0.23122, 6e-5, '', 'the other forces and the Higgs', STRENGTH,
    "how strong a loop of the weak force's line is, next to light's",
    "Its loops and light's are two separate kinds of loop, and nothing in the drawing ties the strength of one to the other.",
    "Three waves that also push on each other, all with one strength.",
    {'waves': 3}, "one loop behind all the forces. Then geometry gives 3/8 at short distance, and the slopes do the rest")
add('higgs', "the Higgs' own weight", 125.13, 0.11, 'GeV', 'the other forces and the Higgs', STRENGTH,
    "how steep the trough is",
    "The drawing allows a flat trough and a steep one. Make it steeper with its bottom in place, and only the ripple gets heavier.",
    "One ripple of the resting level itself, without a direction.",
    {'ripples': 1}, "a reason that sets the steepness, for example nought at some short distance", source='PDG 2026, electroweak review')
add('color', "color's strength", 0.1180, 0.0009, '', 'the other forces and the Higgs', STRENGTH,
    "how strong one loop of color's line is",
    "Make every loop of color's line 1 percent stronger. No neighbor, direction or count changes, and the proton gets some 6 percent heavier.",
    "Eight waves, and a pull that grows with distance. How fast it grows is a count: 11 for the waves, less 2/3 for each of six quarks.",
    {'waves': 8, 'slope': 7}, "one loop behind all the forces, or a count of a wall's places")
def grips(rows, group):
    for id, name, v, e, src, st in rows:
        add(id, name, v, e, 'GeV', group, STRENGTH, 'how firmly the bias ties its two halves', _grip,
            "A copy of a lighter one, alike in everything but weight.", {}, "a reason for the copies that also sets how firmly each one is tied", src, st)
grips([('mu', "the muon's weight", 0.1056583755, 2.3e-9, PDG, 'measured'), ('tau', "the tau's weight", 1.77693, 9e-5, PDG, 'measured')], 'weights of the copies')
grips([('up', "the up quark's weight", 2.16e-3, 0.07e-3, PDG, 'measured'), ('down', "the down quark's weight", 4.70e-3, 0.07e-3, PDG, 'measured'),
       ('strange', "the strange quark's weight", 92.9e-3, 0.7e-3, PDG, 'measured'), ('charm', "the charm quark's weight", 1.2729, 0.0045, PDG, 'measured'),
       ('bottom', "the bottom quark's weight", 4.186, 0.006, PDG, 'measured'), ('top', "the top quark's weight", 172.60, 0.27, PDG, 'measured')], 'weights of the copies')
D21, D32 = 7.60e-5, 2.445e-3
m1 = 1e-3                                       # eV, blank in nature: only a limit is known, 0.45 eV. Quoted so that the sums can run
grips([('nu1', "the lightest neutrino's weight", m1*1e-9, 0.45e-9, 'PDG 2026: under 0.45 eV. We quote 0.001 eV', 'only a limit'),
       ('nu2', "the second neutrino's weight", sqrt(m1**2 + D21)*1e-9, 1e-13, 'PDG 2026, from the difference 7.60(17)e-5 eV²', 'only a difference'),
       ('nu3', "the third neutrino's weight", sqrt(m1**2 + D21 + D32)*1e-9, 2.4e-13, 'PDG 2026, from the difference 2.445(23)e-3 eV²', 'only a difference')], 'weights of the copies')
def mix(rows, what):
    for id, name, v, e, twist in rows:
        add(id, name, v, e, 'rad', what, ANGLE, 'the angle between two patterns' if not twist else 'the twist between two patterns', _mixq,
            "Three copies allow exactly three angles and one twist, (3 - 1)² = 4. With two copies there would be one angle and no twist.",
            {'numbers for three copies': 4}, "a symmetry among the copies that lines the two patterns up")
mix([('q12', 'quark mixing, first with second', asin(0.22517), 0.0007, 0), ('q23', 'quark mixing, second with third', asin(0.04189), 0.0008, 0),
     ('q13', 'quark mixing, first with third', asin(0.003763), 9e-5, 0), ('qd', 'quark mixing, the twist', 1.154, 0.025, 1)], 'how the quarks mix')
mix([('n12', 'neutrino mixing, first with second', s2(0.307), 0.013, 0), ('n23', 'neutrino mixing, second with third', s2(0.533), 0.018, 0),
     ('n13', 'neutrino mixing, first with third', s2(0.0217), 0.0024, 0), ('nd', 'neutrino mixing, the twist', 1.21*pi, 0.6, 1)], 'how the neutrinos mix')
# the electron's grip gets its own words for the muon and the rest; the map's lines 11 and 13 both have to run before mixing means anything
assert [n['id'] for n in N] == S.IDS26 and len(N) == 26
BY = {n['id']: n for n in N}
# READ THROUGH: which law stands between the meter and the number. scale: next to nothing but a scale. nearly: a little of a law. law: the number isn't read at all, it's what a law makes of the readings. none: not read yet
_color = "Color's own law, worked out on nets of points. Nobody can put a quark on a scale by itself."
_weakq = "The weak force's law, and color's for the part that color plays in it."
_swap = "The law of swaps: only what's left of a beam is read."
THROUGH = {'alpha': ('scale', "Next to nothing: ohms against ohms, a Hall bar's step against space's 377."), 'me': ('scale', "Next to nothing: beats of an electron and of a carbon atom in the same magnet."), 'mu': ('scale', "Next to nothing: beats in light and in a magnet."),
    'tau': ('scale', "Next to nothing: how hard two beams have to meet to make a pair."), 'higgs': ('scale', "Next to nothing: energy and push of the light or the four particles it leaves."),
    'top': ('nearly', "Nearly nothing: it's weighed by what it leaves, but color's law says what counts as part of it."), 'nu2': ('nearly', _swap + " It gives a difference of two weights squared."), 'nu3': ('nearly', _swap + " It gives a difference of two weights squared."),
    'n12': ('nearly', _swap), 'n23': ('nearly', _swap), 'n13': ('nearly', _swap), 'nd': ('law', _swap + " And neutrinos have to be told from their mirror twins. Not settled yet."),
    'bias': ('law', "The weak force's law: how long a muon lives."), 'weak': ('law', "The weak force's law: which way things fly that a Z leaves."), 'color': ('law', "Color's own law: how often a third jet comes, and sums on nets of points."), 'dark': ('law', "Einstein's law of growth: how distances grew."),
    **{k: ('law', _color) for k in ('up', 'down', 'strange', 'charm', 'bottom')}, **{k: ('law', _weakq) for k in ('q12', 'q23', 'q13', 'qd')}, 'nu1': ('none', 'Nobody has read it. There is only a limit.')}
assert set(THROUGH) == set(BY) and [sum(v[0] == w for v in THROUGH.values()) for w in ('scale', 'nearly', 'law', 'none')] == [5, 6, 14, 1]
for n in N: n['through'] = THROUGH[n['id']]
# DOES IT SETTLE? If the material could change this setting by itself, where would its energy put it? One answer for each reason that a setting is free (sums in engine/settle.py)
SETTLES = {SIZE: ('nothing stops it', "Not by itself. With only Planck's constant and light's speed in the energy, every part of it goes as one over the size, so there's no lowest place. It would rest only if a push won when parts are small and a pull when they're large."),
    STRENGTH: ('by itself at an end', "One value alone never rests in between, because the lowest energy bends down along it. A strength turns two values against each other, and with charged matter on the net it can rest in between. Nobody has worked out where for a kind on this page."),
    ANGLE: ('rests', "Yes, always somewhere, because an angle comes back after a full turn. But as a rule it rests at special places such as nought or a half turn, and what's read here isn't one."),
    LEVEL: ('not without a trim', "Not without a trim. A field that settles changes the level by what it settles on, and nobody has found one that brings it to nought without setting something to the same number of digits by hand (Weinberg's argument, arXiv 1502.05296)."),
    SHAPE: ('rests', "Yes, where the pulls balance, as in soap films.")}

# ---------------------------------------------------------------- the exact ones: nought or one in known physics, and why
EXACT = [
    dict(id='x_light', name="light's weight", value=0.0, limit='1e-18 eV', num=2e-24, why=None,
         form="Only differences of phase count, at every place by itself, so a push along the phase costs nothing.", broken_by=STRENGTH, source=PDG),
    dict(id='x_pace', name="an electron's top speed over light's", value=1.0, limit='1 part in 10^19', num=1e-19, why=None,
         form="Space and time are one drawing for all, so there is one top speed.", broken_by=STRENGTH, source='datasheet, an electron at its ports'),
    dict(id='x_way', name="light's pace there and back, one way over another", value=1.0, limit='2 parts in 10^18', num=2e-18, why=None,
         form="No direction in space or time is marked.", broken_by=SHAPE, source='arXiv 1412.6954'),
    dict(id='x_hands', name="light's two hands, one pace over the other", value=1.0, limit='some 10^-34 for each GeV', num=1e-33, why=None,
         form="No direction in space or time is marked, so the two hands have nothing to tell them apart.", broken_by=SHAPE, source='arXiv 1301.5367, light\'s two sideways waves'),
    dict(id='x_charge', name="a proton's charge over an electron's", value=1.0, limit='1 part in 10^21', num=1e-21, why=None,
         form="A full turn of the phase is no turn, so charge comes in whole steps. That a proton's add up to exactly one step comes from one family's charges having to balance, or the weak force would lose count of them.", broken_by=SHAPE, source=PDG),
    dict(id='x_gravity', name="the pace of gravity's waves over light's", value=1.0, limit='3 parts in 10^15 slower, 7 in 10^16 faster', num=3e-15, why=None,
         form="Space and time are one drawing for all, gravity's waves among them.", broken_by=STRENGTH, source='arXiv 1710.05834'),
    dict(id='x_fall', name="how fast two different metals fall, one over the other", value=1.0, limit='3 parts in 10^15', num=3e-15, why=None,
         form="Gravity bends the drawing itself, so everything on it falls alike.", broken_by=STRENGTH, source='arXiv 2209.15487'),
    dict(id='x_strong', name="color's angle", value=0.0, limit='1 in 10^10', num=1e-10, why=ANGLE,
         form="None. The drawing allows this angle, and it reads nought. Nobody knows why. So it's a 27th number, left off the list by choice.", broken_by=ANGLE, source='datasheet, parameter list'),
]
XBY = {x['id']: x for x in EXACT}

# ---------------------------------------------------------------- what already follows, with a measurement to hold it against
FOLLOWS = [  # id, name, unit, measured, error, how good our simple sum is (relative), source
    ('z0', "space's 377 ohm", 'ohm', 376.730313412, 6e-8, 1e-8, 'CODATA 2022'),
    ('eps0', "space's capacitance for each meter", 'F/m', 8.8541878188e-12, 1.4e-21, 1e-8, PDG),
    ('mu0', "space's inductance for each meter", 'H/m', 1.25663706127e-6, 2e-16, 1e-8, 'CODATA 2022'),
    ('rydberg', "hydrogen's 13.6 eV", 'eV', 13.605693122990, 1.5e-11, 1e-8, PDG),
    ('bohr', "hydrogen's size", 'm', 0.529177210544e-10, 8.2e-21, 1e-8, PDG),
    ('wave', "an electron's wave", 'm', 3.8615926744e-13, 1.2e-22, 1e-8, PDG),
    ('pairfield', 'the field where pairs form', 'V/m', 1.3232854e18, None, 1e-6, 'never read directly'),
    ('thomson', 'how much light an electron scatters', 'm2', 0.66524587051e-28, 6.2e-38, 1e-8, PDG),
    ('magnet', "the electron's magnet, over 2 less 1", '', 1159.65218062e-6, 1.2e-13, 1e-8, PDG),
    ('w', "the W's weight", 'GeV', 80.3625, 0.0077, 0.005, PDG),
    ('z', "the Z's weight", 'GeV', 91.1879, 0.0020, 0.005, PDG),
    ('muonlife', "a muon's life", 's', 2.1969811e-6, 2.2e-12, 0.002, 'PDG 2026. This reading sets the bias, so it is no second check'),
    ('proton', "the proton's weight", 'GeV', 0.93827208943, 2.9e-10, 0.03, "PDG 2026. The sum is others', on nets of points: 2.77 ± 0.07 times color's own size (arXiv 2211.03744 with 2501.06633), and the light quarks' shares are from 2007.03319"),
    ('pushpull', 'push of charge over pull of gravity, two electrons', '', 4.1656e42, 1e38, 1e-3, 'by hand from CODATA 2022'),
    ('growth', 'how fast empty space alone would grow', '1/s', 1.808e-18, 0.03e-18, 0.03, 'PDG 2026, from 67.4(5) km/s/Mpc and a share of 0.685(7)'),
    ('fluxquantum', 'one count of flux in a superconducting ring', 'Wb', 2.067833848461929e-15, 0, 1e-12, 'exact since 2019'),
    ('hall', "a Hall bar's one step", 'ohm', 25812.807459304513, 0, 1e-12, 'exact since 2019'),
]
FBY = {f[0]: f for f in FOLLOWS}
# ---------------------------------------------------------------- where each number is read (version 6)
# The readings of the spec (the map's 70) that have to be met on a kind before the number can be read there. In brackets: any one of them will do.
_quark, _mixes = ['proton_weight'], ['muon_life', 'proton_weight']
METER = {
    'alpha': ['ohms'], 'dark': ['dark_level'], 'me': ['electron_weight'], 'bias': ['muon_life'], 'weak': ['z_weight'], 'higgs': ['ripple_weight'], 'color': [('proton_weight', 'bursts_low', 'bursts_high')], 'mu': ['muon_electron'], 'tau': ['tau_electron'],
    'up': _quark, 'down': _quark, 'strange': _quark, 'charm': ['bursts_low', 'bursts_high'], 'bottom': ['bursts_high'], 'top': ['proton_weight', 'w_weight'],
    'nu1': [('swap_long', 'swap_short')], 'nu2': ['swap_long'], 'nu3': ['swap_short'], 'q12': _mixes, 'q23': _mixes, 'q13': _mixes, 'qd': _mixes, 'n12': ['swap_long'], 'n23': ['swap_short'], 'n13': ['swap_short'], 'nd': ['swap_long', 'swap_short'],
    'x_light': ['light_weight'], 'x_pace': ['electrons_ahead', 'light_ahead'], 'x_way': ['turn_light_clock'], 'x_hands': ['light_not_turned'], 'x_charge': ['atoms_neutral'], 'x_gravity': ['gravity_pace'], 'x_fall': ['fall_alike'], 'x_strong': ['neutron_lopsided'],
    'f_z0': ['ohms'], 'f_eps0': ['ohms'], 'f_mu0': ['ohms'], 'f_rydberg': ['hydrogen_line'], 'f_bohr': ['hydrogen_line'], 'f_wave': ['electron_weight'], 'f_pairfield': ['ohms', 'electron_weight'], 'f_thomson': ['ohms', 'electron_weight'], 'f_magnet': ['magnet'],
    'f_w': ['w_weight'], 'f_z': ['z_weight'], 'f_muonlife': ['muon_life'], 'f_proton': ['proton_weight'], 'f_pushpull': ['ohms', 'electron_weight'], 'f_growth': ['dark_level'], 'f_fluxquantum': ['electron_life'], 'f_hall': ['electron_life']}
# Which of the 26 have a reading of their own on that list. The other fifteen have none there, and what they lean on is our pick
OWN_METER = ('alpha', 'dark', 'me', 'bias', 'weak', 'higgs', 'color', 'mu', 'tau', 'nu2', 'nu3')
LEANS = {**{k: 'None of the 70 reads it. Nobody can put a quark on a scale by itself, color has to bind it first, so a proton has to run.' for k in ('up', 'down', 'strange')},
         'charm': "None of the 70 sets it. It's read from how often bursts of particles come where charm opens (arXiv 0709.2020), and that lies between these two.", 'bottom': "None of the 70 sets it. It's read from how often bursts of particles come where it opens (arXiv 0709.2020), a little above this one.",
         'top': "None of the 70 reads it. It's weighed by what it leaves, a W and things that color has to bind first, so these two have to run.", 'nu1': 'Nobody has read it yet. There have to be neutrinos with a weight at all, so their swaps have to run first.',
         **{k: 'None of the 70 reads it. How often bound quarks end, against how often muons do, would tell it. These two only have to run first.' for k in ('q12', 'q23', 'q13', 'qd')},
         'n12': "None of the 70 reads it. How much the long swap swaps would tell it, and the list has only how far it runs. That moves with the weights and not with this angle, and it only has to run first.",
         **{k: "None of the 70 reads it. How much the short swap swaps would tell it, and the list has only how far it runs. That moves with the weights and not with this angle, and it only has to run first." for k in ('n23', 'n13')},
         'nd': "None of the 70 reads it. Both swaps, for neutrinos against their mirror twins, would tell it. These two only have to run first."}
import hashlib as _h
def meter_mark():
    """which reading each number is asked at is part of the rule, so its mark stands in criterion.json, too (T12)"""
    return _h.sha256(repr(sorted((k, [list(g) if isinstance(g, tuple) else [g] for g in v]) for k, v in METER.items())).encode()).hexdigest()[:12]
assert set(METER) == set(BY) | set(XBY) | {'f_' + k for k in FBY} and set(LEANS) == set(BY) - set(OWN_METER)
# Which of the 26 were put to a kind's own drawing, and not to known physics' law carried down to its parts. Written down a second time on purpose (version 7): T16 holds each kind's file against this list
_rows = ('alpha', 'color', 'me', 'mu', 'tau', 'up', 'down', 'strange', 'charm', 'bottom', 'top', 'nu1', 'nu2', 'nu3')
ASKED = {'rows': _rows, 'stretch': _rows, 'ours': ('alpha', 'me'), 'uneven': ('alpha', 'me'), 'readings': ('dark',), 'flashes': ('dark',)}     # the tricks stand on neat rows and are held against theirs. No other kind was asked
_again = 'It says its inputs over again, in other units. So it checks nothing.'
FCLASS = {  # what a number that follows is worth: units (only the units), again (its inputs in other words), never (not read yet), check (it could have come out wrong), and what forbids anything else in it
    'fluxquantum': ('units', 'A full turn of the phase is no turn, so flux comes in whole counts.'), 'hall': ('units', 'A full turn of the phase is no turn, so the ohms come in whole counts.'),
    **{k: ('again', _again) for k in ('z0', 'eps0', 'mu0', 'rydberg', 'bohr', 'wave', 'thomson', 'pushpull', 'growth')}, 'muonlife': ('again', "This reading set the bias, so it checks nothing."),
    'pairfield': ('never', 'Nobody has reached that field yet.'),
    'magnet': ('check', 'On this drawing only. A magnet of its own could be added, and its part fades as the square of the electron\'s weight over that of whatever makes it.'),
    'w': ('check', 'On this drawing only. The bias is taken as one pair of the weak force, a count. A second one of another kind would move it.'),
    'z': ('again', "This reading set the weak share, so it checks nothing."),
    'proton': ('check', 'On this drawing only. Color alone holds it together, and what heavier things would add fades with their weight. And it checks something only where bursts of particles set color.')}
assert set(FCLASS) == set(FBY)
_big = None
def doubled():
    """Which of the 26 each number that follows needs: double each of them for real (or turn an angle by a radian), one at a time, and see what moves by more than 1 percent.
    Color's strength is halved, because twice as strong it runs off its end before the charm quark. Asked from number to number, so the answer is the same on every kind."""
    global _big
    if _big is None:
        import math
        n = {k: BY[k]['value'] for k in S.IDS26}; f0 = S.follows(dict(n)); _big = {k: [] for k in FBY}
        for k in S.IDS26:
            f = S.follows(dict(n, **{k: n[k] + 1.0 if BY[k]['unit'] == 'rad' else n[k]/2 if k == 'color' else 2*n[k]}))
            for q in FBY:
                if abs(math.log(abs(f[q]/f0[q]))) > 0.01: _big[q].append(k)
    return _big
