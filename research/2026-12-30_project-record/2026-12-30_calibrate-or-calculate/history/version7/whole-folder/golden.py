"""Ten real materials whose answers are known. The tester has to get them right before it grades any vacuum.
misses: numbers that the drawing gets wrong, and by how many percent. Written down on 2026-12-30 (version 7). T4 wants each of these misses, at this size to within one point, and everything else has to hit.
Each one has the same form as a kind of vacuum: a drawing, settings, a law, own numbers, measurements, energy."""
import numpy as np
from math import pi, sqrt, erfc, exp, acos, degrees
from engine.sweep import Setting as Set, Number as Num
from engine import software as S, nets
KB = 1.380649e-23
G0 = 9.80665
def mat(**k): return k

# ---------------------------------------------------------------- water
def water(d):
    return dict(density=d['density'], stiffness=d['stiffness'], skin=d['skin'], sound=sqrt(d['stiffness']/d['density']),
                ripple=(4*d['pull']*d['skin']/d['density'])**0.25)
_kT, _al, _cp, _rho = 4.5248e-10, 2.5724e-4, 4181.6, 997.05
_K = 1/(_kT - 298.15*_al**2/(_rho*_cp))
WATER = mat(id='water', name='Water at 25 °C', group='real', picture='Parts that touch and slide past each other.', ee='A line whose coil is its density and whose capacitor is its softness.',
    drawing=dict(touch='Each part touches its neighbors, and they change.', alike='Every place and every direction.', counts='None.', same='Only density and speed count, not which part is where.'),
    settings=[Set('density', 'density', _rho, 'kg/m3', 'strength', 'Heavier parts fill the same drawing.', (-3,0,1,0), si='density'),
              Set('stiffness', 'stiffness against squeezing', _K, 'Pa', 'strength', 'Stiffer parts fill the same drawing.', (-1,-2,1,0)),
              Set('skin', 'pull of its skin', 0.07198, 'N/m', 'strength', 'A skin that pulls harder has the same shape.', (0,-2,1,0)),
              Set('pull', "the Earth's pull", G0, 'm/s2', 'strength', 'Not of the water at all: where it stands.', (1,-2,0,0))],
    law=water, numbers=[Num('density', 'density', 997.05, 0.01, 'kg/m3', (-3,0,1,0), source='CRC Handbook'),
        Num('stiffness', 'stiffness against squeezing', _K, 0.002*_K, 'Pa', (-1,-2,1,0), source='from slow squeezing, 4.525e-10 per Pa, less the part that heat takes'),
        Num('skin', 'pull of its skin', 0.07198, 4e-5, 'N/m', (0,-2,1,0), source='IAPWS, https://water.lsbu.ac.uk/water/water_data.html'),
        Num('sound', 'pace of sound', 1496.7, 0.1, 'm/s', (1,-1,0,0), good=0.002, source='https://water.lsbu.ac.uk/water/water_data.html'),
        Num('ripple', 'pace of the slowest ripple', 0.23, 0.005, 'm/s', (1,-1,0,0), good=0.02, source='arXiv cond-mat/9909148')],
    expect=dict(density='calibrate', stiffness='calibrate', skin='calibrate', sound=('density','stiffness'), ripple=('density','skin')),
    given=['pull'], lesson='Two numbers in, one out. The pace of sound never has to be measured once density and stiffness are.',
    energy=dict(put_in='the push that starts a sound', stored='half as motion, half as squeeze', out='a little heat, because water is sticky', payer='whoever pushes'))

# ---------------------------------------------------------------- rock salt: ions in neat rows, pushes along the line between them
def _ewald(cell, q, pos, eta=None, nr=4, nk=5):
    """energy of charges q in a cell with even neutral background, in units of 1/(4 pi eps) = 1"""
    V = abs(np.linalg.det(cell)); eta = eta or sqrt(pi)/V**(1/3); g = np.arange(-nr, nr+1); R = np.array(np.meshgrid(g, g, g)).reshape(3, -1).T @ cell
    from scipy.special import erfc as E
    U = -eta/sqrt(pi) * np.sum(q**2)
    for i in range(len(q)):
        for j in range(len(q)):
            r = np.linalg.norm(pos[i] - pos[j] + R, axis=1); r = r[r > 1e-9]; U += 0.5*q[i]*q[j]*np.sum(E(eta*r)/r)
    B = 2*pi*np.linalg.inv(cell).T; g = np.arange(-nk, nk+1); K = np.array(np.meshgrid(g, g, g)).reshape(3, -1).T @ B; K = K[np.any(np.abs(K) > 1e-9, 1)]
    k2 = np.sum(K**2, 1); s = np.exp(1j*K @ pos.T) @ q
    return U + 2*pi/V * np.sum(np.exp(-k2/(4*eta**2))/k2 * np.abs(s)**2)
_FCC = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float)                    # two ions a cell, distance between unlike neighbors 1
def madelung(): return -_ewald(_FCC, np.array([1., -1.]), np.array([[0, 0, 0], [1., 0, 0]]))
_nn = np.array([v for v in np.vstack([np.eye(3), -np.eye(3)])]); _nnn = np.array([[i, j, k] for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1) if abs(i)+abs(j)+abs(k) == 2], float)
def _salt_energy(F, a, d):
    F = np.asarray(F, float)
    q2 = d['charge']**2/(4*pi*d['eps0'])
    U = q2/a * _ewald(_FCC @ F, np.array([1., -1.]), np.array([[0, 0, 0], [1., 0, 0]]) @ F)
    U += d['push1'] * np.sum(np.exp(-(a*np.linalg.norm(_nn @ F, axis=1) - d['at1'])/d['reach']))
    U += d['push2'] * np.sum(np.exp(-(a*np.linalg.norm(_nnn @ F, axis=1) - d['at2'])/d['reach']))
    return U
def salt(d):
    f = lambda a: _salt_energy(np.eye(3), a, d); lo, hi = 0.5*d['at1'], 1.8*d['at1']      # where it rests
    df = lambda a: 8*(f(a*1.002) - f(a*0.998)) - (f(a*1.004) - f(a*0.996))
    for _ in range(48):
        mid = (lo+hi)/2
        if df(mid) < 0: lo = mid
        else: hi = mid
    a = (lo+hi)/2; V = 2*a**3; h = 8e-3
    def U(e1, e2, e4): return _salt_energy(np.array([[1+e1, 0, 0], [0, 1+e2, e4/2], [0, e4/2, 1]]), a, d)
    u0 = U(0, 0, 0)
    def bend(*v):                                                                        # second change of the energy, read at seven places
        g = lambda t: U(*[t*x*h for x in v]) + U(*[-t*x*h for x in v]) - 2*u0
        return (1.5*g(1) - 0.15*g(2) + g(3)/90)/h**2/V
    # stretching by a share e and shearing by an angle e4 also carry a little of each other along when the lattice is written as 1 + e
    c11, both, c44 = bend(1, 0, 0), bend(1, 1, 0), bend(0, 0, 1)
    return dict(spacing=a, c11=c11, c12=(both - 2*c11)/2, c44=c44, shape=_M)
_M = madelung()
def _saltmat(id, name, d, m, misses, lesson):
    return mat(id=id, name=name, group='real', picture='Plus and minus ions in neat rows, each pushing its neighbors straight along the line between them.', ee='A net of plain two-pole parts, and every node sits at a center of symmetry.',
        drawing=dict(touch='Each ion has six unlike neighbors and twelve like ones.', alike='Every ion is a center of symmetry, and the three rows are alike.', counts='Two kinds of ion, one up, one down.', same='Only distances count, not directions: a push runs along the line between two ions.'),
        settings=[Set('charge', 'charge of an ion', d[0], 'C', 'strength', 'A whole count of charges. As a strength it is free.', (0,0,0,1)),
                  Set('push1', 'push between unlike neighbors', d[1], 'J', 'strength', 'Harder ions fill the same rows.', (2,-2,1,0)),
                  Set('push2', 'push between like neighbors', d[2], 'J', 'strength', 'Harder ions fill the same rows.', (2,-2,1,0)),
                  Set('reach', 'reach of the push', d[3], 'm', 'size', 'Softer edges fill the same rows.', (1,0,0,0)),
                  Set('eps0', "space's capacitance for each meter", 8.8541878188e-12, 'F/m', 'strength', "The vacuum's.", (-3,2,-1,2)), Set('at1', 'where the first push is quoted', 2.8e-10, 'm', 'size', 'A place to quote at.', (1,0,0,0)), Set('at2', 'where the second push is quoted', 3.95e-10, 'm', 'size', 'A place to quote at.', (1,0,0,0))],
        law=salt, numbers=[Num('spacing', 'distance between neighbors', m['spacing'], 0.01*m['spacing'], 'm', (1,0,0,0), source=m['src']),
            Num('c11', 'stiffness along a row', m['c11'], 0.02*m['c11'], 'Pa', (-1,-2,1,0), source=m['src']), Num('c12', 'stiffness across', m['c12'], 0.02*m['c12'], 'Pa', (-1,-2,1,0), source=m['src']),
            Num('c44', 'stiffness against shear', m['c44'], 0.02*m['c44'], 'Pa', (-1,-2,1,0), good=0.05, source=m['src']),
            Num('shape', 'the sum over all charges, seen from one ion', 1.747564594633, 1e-11, '', good=1e-8, source='textbook (Madelung)')],
        expect=dict(spacing='calibrate', c11='calibrate', c12='calibrate', c44=('c12',), shape='calculate'), misses=misses, lesson=lesson, given=['eps0', 'at1', 'at2'], tol=1e-4, eps=0.02,
        energy=dict(put_in='the squeeze', stored='in the pushes between the ions, all of it', out='all of it, when the squeeze lets go', payer='whoever squeezes'))
# the three settings of the pushes are fitted to the spacing and two stiffnesses. The third stiffness is what the drawing says
SALT = _saltmat('salt', 'Rock salt', (1.602176634e-19, 2.788212e-20, 6.988483e-23, 3.115265e-11), dict(spacing=2.820e-10, c11=49.34e9, c12=12.93e9, c44=12.78e9, src='NASA 19650013595, table II'),
    {}, "Geometry ties two stiffnesses to each other, whatever the ions are made of. Measure one, and the other is calculated.")
MGO = _saltmat('mgo', 'Magnesium oxide', (2*1.602176634e-19, 3.401447e-20, -9.238633e-22, 3.458723e-11), dict(spacing=2.106e-10, c11=297.0e9, c12=95.2e9, c44=155.7e9, src='PNAS 97, 13494 (PMC17603)'),
    dict(c44=-38.86), "The same drawing, and the tie misses: against shear it's 1.64 times as stiff as the tie says. So a setting was left out: its ions don't push straight along the line between them. That is how a miss looks.")

# ---------------------------------------------------------------- graphene
def _absorb(hop, x=0.12, n=1500, blur=0.012):
    """share of light that one sheet takes, over 1/137: electrons hop on a honeycomb, light lifts them. x: light's quantum over the hop."""
    u = (np.arange(n) + 0.5)/n; k1, k2 = np.meshgrid(u, u, indexing='ij'); a1, a2 = 2*pi*k1, 2*pi*k2
    f = 1 + np.exp(1j*a1) + np.exp(1j*a2); E = np.abs(f)
    d = np.array([[0, -1.0], [sqrt(3)/2, 0.5], [-sqrt(3)/2, 0.5]])                       # to the three neighbors, bond length 1
    ph = [1, np.exp(1j*a1), np.exp(1j*a2)]; vx = sum(1j*d[i][0]*ph[i] for i in range(3)); th = f/np.maximum(E, 1e-9)
    m = np.imag(vx*np.conj(th))                                                          # lifting part of the pace, in units of hop x bond / hbar
    area = 3*sqrt(3)/2; w = np.exp(-((2*E - x)/blur)**2)/(blur*sqrt(pi))                  # one line of light, a little blurred
    s = pi*np.mean(m**2*w)/x/area * 2                                                  # conductivity in e^2/hbar: 2 for the spins
    return 4*pi*s                                                                        # share taken = conductivity x 377 ohm = 4 pi x 1/137 x s
_AB = None
def graphene(d):
    global _AB
    if _AB is None: _AB = _absorb(1.0)
    return dict(taken=_AB*d['alpha'], pace=1.5*d['hop']*d['bond']*2*pi/d['h'], hop=d['hop'], bond=d['bond'], alpha=d['alpha'])
GRAPHENE = mat(id='graphene', name='Graphene', group='real', picture='One layer of carbon, a honeycomb, and electrons that hop from atom to atom.', ee='A net of two alike sublattices. They balance, so the electrons have no gap.',
    drawing=dict(touch='Each atom has three neighbors.', alike='The two halves of the net are alike, and so are the three directions.', counts='Two kinds of place, two spins, two corners where waves have no weight.', same="A full turn of the phase is no turn."),
    settings=[Set('hop', 'how strongly an electron hops', 2.8*S.E, 'J', 'strength', 'A stronger hop leaves the honeycomb as it is.', (2,-2,1,0)),
              Set('bond', 'distance between two atoms', 1.42e-10, 'm', 'size', 'A drawing has no size.', (1,0,0,0)),
              Set('alpha', "the vacuum's 1/137", 1/137.035999177, '', 'strength', "Not graphene's own. It comes from the vacuum around it."), Set('h', "Planck's constant", S.H, 'J s', 'size', 'A unit.', (2,-1,1,0))],
    law=graphene, numbers=[Num('alpha', '1/137', 1/137.035999177, 1e-12, source='PDG 2026'), Num('hop', 'the hop', 2.8*S.E, 0.2*S.E, 'J', (2,-2,1,0), source='arXiv 0709.1163'),
        Num('bond', 'the bond', 1.42e-10, 1e-13, 'm', (1,0,0,0), source='arXiv 0709.1163'), Num('taken', 'share of light one sheet takes', 0.023, 0.001, good=0.01, source='arXiv 0803.3718'),
        Num('pace', "its electrons' pace", 1.0e6, 0.1e6, 'm/s', (1,-1,0,0), good=0.05, source='arXiv 0709.1163')],
    expect=dict(alpha='calibrate', hop='calibrate', bond='calibrate', taken=('alpha',), pace=('hop','bond')), given=['h'],
    lesson="How strongly its electrons hop and how far apart its atoms lie drop out. What one sheet takes is 3.14 times 1/137, 2.29 percent. The 3.14 is geometry, the 1/137 is the vacuum's.",
    energy=dict(put_in='light', stored='electrons lifted from the lower half of their range to the upper one, with no gap between', out='97.7 percent of the light goes on, the rest ends as heat', payer='the light'))

# ---------------------------------------------------------------- soap froth
def _three_films(pull, seed=0):
    """Three films from three fixed corners meet at one seam. Let it slide to where the pulls balance, read the angle."""
    P = np.array([[1.0, 0.1], [-0.6, 0.9], [-0.3, -1.0]]); x = np.array([0.1, 0.05])
    for _ in range(4000):
        v = P - x; r = np.linalg.norm(v, axis=1); f = pull*(v/r[:, None]).sum(0); x = x + 0.02*f/pull
    v = (P - x)/np.linalg.norm(P - x, axis=1)[:, None]; return degrees(acos(v[0] @ v[1])), degrees(acos(v[1] @ v[2]))
def _four_seams(seed=0):
    """Four seams from one corner, a film between each two. At every seam three films have to stand 120 degrees apart. Solve for the directions."""
    from scipy.optimize import least_squares
    def miss(q):
        u = q.reshape(4, 3); u = u/np.linalg.norm(u, axis=1)[:, None]; out = []
        for i in range(4):
            f = [u[j] - (u[j] @ u[i])*u[i] for j in range(4) if j != i]; f = [x/np.linalg.norm(x) for x in f]; out += list(f[0] + f[1] + f[2])
        return np.array(out)
    q = least_squares(miss, np.random.default_rng(seed).normal(size=12), xtol=1e-15, ftol=1e-15, gtol=1e-15).x.reshape(4, 3); u = q/np.linalg.norm(q, axis=1)[:, None]
    return [degrees(acos(u[i] @ u[j])) for i in range(4) for j in range(i)]
_CORNER = None
def froth(d):
    global _CORNER
    if _CORNER is None: _CORNER = _four_seams()[0]
    a = _three_films(d['film']); w = d['walls']
    return dict(seam=a[0], corner=_CORNER, walls=w, sides=6 - 12/w, film=d['film'], pressure=2*d['film']/d['radius'], radius=d['radius'])
FROTH = mat(id='froth', name='Soap froth', group='real', picture='Films that pull equally hard everywhere, three to a seam and four seams to a corner.', ee='Three equal currents that sum to nought at a node stand 120 degrees apart.',
    drawing=dict(touch='Two bubbles share a wall, three a seam, four a corner.', alike='All films pull alike.', counts='Three walls at a seam, four seams at a corner.', same='A film has two alike sides.'),
    settings=[Set('film', 'pull of a film', 0.05, 'N/m', 'strength', 'Films that pull harder hang in the same shape.', (0,-2,1,0)), Set('radius', 'size of a bubble', 1e-3, 'm', 'size', 'A drawing has no size.', (1,0,0,0)),
              Set('walls', 'walls of a bubble, on the average', 13.70, '', 'shape', 'Bubbles can be packed in more than one way.')],
    law=froth, numbers=[Num('film', 'pull of a film', 0.05, 0.005, 'N/m', (0,-2,1,0), source='typical soap, both faces of the film together'), Num('radius', 'size of a bubble', 1e-3, 1e-5, 'm', (1,0,0,0), source='any'),
        Num('walls', 'walls of a bubble, on the average', 13.70, 0.05, source="Matzke 1946, as quoted in https://boulderschool.yale.edu (Kraynik's lectures)"),
        Num('seam', 'angle between two films at a seam', 120.0, 1.0, 'degrees', good=1e-6, source="Plateau's rules, https://tcd.ie/physics/research/groups/foams"),
        Num('corner', 'angle between two seams at a corner', 109.4712, 1.0, 'degrees', good=1e-6, source="Plateau's rules"),
        Num('sides', 'sides of a wall, on the average', 5.12, 0.02, good=0.005, source="same lectures"), Num('pressure', 'pressure in a bubble', 100.0, 10, 'Pa', (-1,-2,1,0), good=0.01, source='by hand, Laplace')],
    expect=dict(film='calibrate', radius='calibrate', walls='calibrate', seam='calculate', corner='calculate', sides=('walls',), pressure=('film','radius')),
    lesson='Angles come out of balance alone. How many sides a wall has follows from how many walls a bubble has, by counting. How hard the films pull has to be measured.',
    energy=dict(put_in='the work of making new film', stored='in the films, by area', out='back when bubbles merge', payer='whoever blows'))

# ---------------------------------------------------------------- superconducting ring
def _winding(stiff, n=40, turns=1, seed=0):
    """a ring of phases, relaxed from a random start with one full turn in it: how many turns are left, whatever the stiffness"""
    rng = np.random.default_rng(seed); th = 2*pi*turns*np.arange(n)/n + rng.normal(0, 0.25, n)
    for _ in range(2000): th = th + 0.1*(np.sin(np.roll(th, -1) - th) + np.sin(np.roll(th, 1) - th))*min(1.0, stiff)
    dv = np.angle(np.exp(1j*(np.roll(th, -1) - th))); return dv.sum()/(2*pi)
def ring(d): return dict(flux=round(_winding(d['stiff']), 9)*d['h']/(2*d['e']), size=d['size'], stiff=d['stiff'])
RING = mat(id='ring', name='A superconducting ring', group='real', picture='A ring in which all electron pairs share one phase, and the phase has to close on itself.', ee='A phase-locked loop: the phase around it can only slip by whole turns.',
    drawing=dict(touch='Each stretch of the ring touches the next, and the last touches the first.', alike='All stretches.', counts='Whole turns of the phase around the hole. Two electrons to a pair.', same='A full turn of the phase is no turn.'),
    settings=[Set('stiff', 'how stiff the phase is', 1.0, '', 'strength', 'Indium or niobium, the ring is the same drawing.'), Set('size', 'size of the ring', 1e-5, 'm', 'size', 'A drawing has no size.', (1,0,0,0)),
              Set('h', "Planck's constant", S.H, 'J s', 'size', 'A unit.', (2,-1,1,0)), Set('e', "the electron's charge", S.E, 'C', 'size', 'A unit.', (0,0,0,1))],
    law=ring, numbers=[Num('flux', 'one step of the flux through it', 2.067833848461929e-15, 4e-31, 'Wb', (2,-1,1,-1), good=1e-9, source='the same in indium and niobium to 2 parts in 10^16, Phys. Rev. Lett. 51, 316 (1983)'),
        Num('size', 'size of the ring', 1e-5, 1e-7, 'm', (1,0,0,0), source='any'), Num('stiff', 'how stiff the phase is', 1.0, 0.1, source='any')],
    expect=dict(flux='calculate', size='calibrate', stiff='calibrate'), given=['h', 'e'],
    lesson='A whole count locks the number. What the ring is made of, and how large it is, drop out. Only the units are left, h over 2e.',
    energy=dict(put_in='the work of the coil that sets the flux', stored='in the magnet through the hole', out='nothing, for years', payer='whoever runs the coil'))

# ---------------------------------------------------------------- Hall bar
def _chern(mass, hop, n=24):
    """whole count of a band of electrons on a grid in a magnet (a two-place model), counted from its twist over all waves"""
    k = 2*pi*np.arange(n)/n; U = np.zeros((n, n, 2), complex)
    for i, a in enumerate(k):
        for j, b in enumerate(k):
            hx, hy, hz = hop*np.sin(a), hop*np.sin(b), mass + hop*(np.cos(a) + np.cos(b))
            U[i, j] = np.linalg.eigh(np.array([[hz, hx - 1j*hy], [hx + 1j*hy, -hz]]))[1][:, 0]
    l = lambda A, B: np.sum(np.conj(A)*B, 2); u1 = l(U, np.roll(U, -1, 0)); u2 = l(U, np.roll(U, -1, 1))
    return float(np.sum(np.angle(u1*np.roll(u2, -1, 0)/(np.roll(u1, -1, 1)*u2)))/(2*pi))
def hall(d): return dict(step=d['h']/d['e']**2/abs(round(_chern(d['tilt'], d['hop']), 9)), hop=d['hop'], tilt=d['tilt'])
HALL = mat(id='hall', name='A Hall bar', group='real', picture='A thin sheet of electrons in a strong magnet. Its edge carries whole counts of lanes.', ee='A resistor whose ohms are set by a count of lanes, not by its length, width or dirt.',
    drawing=dict(touch='Electrons hop to the next place.', alike='All places.', counts='How often the pattern of the waves wraps around. A whole number.', same='A full turn of the phase is no turn.'),
    settings=[Set('hop', 'how strongly an electron hops', 1.0, '', 'strength', 'Gallium arsenide or graphene, the count is the same.'), Set('tilt', 'how uneven the two places are', 1.0, '', 'strength', 'Turn it a little, and the count stays.'),
              Set('h', "Planck's constant", S.H, 'J s', 'size', 'A unit.', (2,-1,1,0)), Set('e', "the electron's charge", S.E, 'C', 'size', 'A unit.', (0,0,0,1))],
    law=hall, numbers=[Num('step', 'one step of its resistance', 25812.807459304513, 2.2e-6, 'ohm', (2,-1,1,-2), good=1e-9, source='graphene and gallium arsenide agree to 8.6 parts in 10^11, arXiv 1105.4055'),
        Num('hop', 'the hop', 1.0, 0.1, source='any'), Num('tilt', 'the unevenness', 1.0, 0.1, source='any')],
    expect=dict(step='calculate', hop='calibrate', tilt='calibrate'), given=['h', 'e'],
    lesson="A whole count locks the ohms at 25,812.8. The vacuum's 377 ohm are 1/68.5 of that, and no count is known that would lock them.",
    energy=dict(put_in='the battery', stored='next to nothing', out='heat where the current enters and leaves', payer='the battery'))

# ---------------------------------------------------------------- copper wire
_x = np.linspace(-60, 60, 240001); _w = 1/(4*np.cosh(_x/2)**2); _L = float(np.sum(_x**2*_w)*(_x[1]-_x[0]))          # pi^2/3 out of how heat spreads electrons over energies
def copper(d):
    k = d['density']*d['e']**2*d['pause']/d['weight']; r = _L*(d['kb']/d['e'])**2; return dict(ohms=1/k, heat=r*273.15*k, ratio=r)
COPPER = mat(id='copper', name='A copper wire at 0 °C', group='real', picture='Free electrons that carry both charge and heat, and bump into things.', ee='One set of carriers for two jobs, so the two conductances keep one ratio.',
    drawing=dict(touch='Free electrons between bumps.', alike='All directions.', counts='One charge each.', same='Every electron carries its charge and its heat on the same way.'),
    settings=[Set('density', 'how many free electrons', 8.49e28, '1/m3', 'strength', 'More electrons, same drawing.', (-3,0,0,0)), Set('pause', 'time between two bumps', 2.7e-14, 's', 'strength', 'Cleaner copper, same drawing.', (0,1,0,0)),
              Set('weight', "an electron's weight in it", 9.109e-31, 'kg', 'strength', 'Its own number.', (0,0,1,0)), Set('kb', "Boltzmann's constant", KB, 'J/K', 'size', 'A unit.', (2,-2,1,0)), Set('e', "the electron's charge", S.E, 'C', 'size', 'A unit.', (0,0,0,1))],
    law=copper, numbers=[Num('ohms', 'resistivity', 1.54e-8, 0.02e-8, 'ohm m', (3,-1,1,-2), source='CRC Handbook'), Num('heat', 'how well it carries heat', 401., 8, 'W/(m K)', (1,-3,1,0), source='CRC Handbook'),
        Num('ratio', 'heat over charge, for each degree', 2.23e-8, 0.02e-8, 'V2/K2', (4,-4,2,-2), good=0.01, source='Kittel, quoted at https://en.wikipedia.org/wiki/Wiedemann–Franz_law')],
    expect=dict(ohms='calibrate', heat=('ohms',), ratio='calculate'), given=['e', 'kb'], misses=dict(heat=7.50, ratio=9.55),
    lesson="Geometry gives 2.44, copper reads 2.23, 9 percent less. The miss is real: at 0 °C an electron loses some of its heat at each bump, and that setting isn't on the list. A list with a hole makes a \"calculate\" wrong.",
    energy=dict(put_in='the battery and the hot end', stored='next to nothing', out='heat', payer='the battery and the hot end'))
# ---------------------------------------------------------------- a plain metal: the material picks its own spacing (since version 3)
from engine import settle as _St
_REST = _St.metal_rest(); _BEND = _St.metal_bend(_REST)                                   # where the electrons' energy is lowest, in Bohr radii, and how sharply it bends there
def metal(d):
    hb = d['h']/(2*pi); a0 = 4*pi*d['eps0']*hb**2/(d['weight']*d['e']**2); ry = d['e']**2/(8*pi*d['eps0']*a0); return dict(weight=d['weight'], spacing=_REST*a0, ratio=_REST, stiff=_BEND*ry/a0**3)
SODIUM = mat(id='sodium', name='Sodium, a plain metal', group='real', picture='Free electrons in an even plus. Nobody tells them how far apart to sit.', ee='An operating point that the circuit finds by itself: two slopes against each other, and it rests where they cancel.',
    drawing=dict(touch='Every electron pushes on every other, and the plus pulls them all.', alike='Every place and every direction.', counts='One free electron for each ion, two spins.', same='Which electron is which.'),
    settings=[Set('weight', "an electron's weight", 9.1093837139e-31, 'kg', 'strength', "Not the metal's own. It comes from the vacuum.", (0,0,1,0)), Set('h', "Planck's constant", S.H, 'J s', 'size', 'A unit.', (2,-1,1,0)), Set('e', "the electron's charge", S.E, 'C', 'size', 'A unit.', (0,0,0,1)),
              Set('eps0', "space's capacitance for each meter", 8.8541878188e-12, 'F/m', 'strength', "The vacuum's.", (-3,2,-1,2))],
    law=metal, numbers=[Num('weight', "an electron's weight", 9.1093837139e-31, 2.8e-40, 'kg', (0,0,1,0), source='PDG 2026'),
        Num('spacing', 'room for each free electron, as a radius', 3.99*0.529177210544e-10, 0.01*0.529e-10, 'm', (1,0,0,0), good=0.03, source='arXiv cond-mat/9909384, and by hand from 968 kg in a cubic meter'),
        Num('ratio', "the same, next to hydrogen's size", 3.99, 0.01, good=0.03, source='the same. Other plain metals: 1.88 for beryllium to 5.63 for cesium (Kittel, by way of https://www.knowledgedoor.com/2/elements_handbook/free_electron_fermi_surface_parameters.html)'),
        Num('stiff', 'stiffness against squeezing', 6.3e9, 0.3e9, 'Pa', (-1,-2,1,0), good=0.10, source='https://webelements.com/sodium/physics.html')],
    expect=dict(weight='calibrate', spacing=('weight',), ratio='calculate', stiff=('weight',)), given=['h', 'e', 'eps0'], misses=dict(spacing=4.66, ratio=4.66, stiff=-76.43),
    lesson="Its size isn't a setting: the electrons' own energy is lowest at one spacing, so it comes out of the electron's weight. But the drawing gives 4.18 times hydrogen's size for every plain metal, and they read from 1.9 (beryllium) to 5.6 (cesium). Sodium reads 3.99 and comes nearest, so its 5 percent is luck and counts as a miss. How hard it is to squeeze misses by a factor of four. The drawing leaves the ions out, and they make the difference.",
    energy=dict(put_in='the squeeze', stored='in motion against pull, both of them the electrons\'', out='all of it, when the squeeze lets go', payer='whoever squeezes'))

# ---------------------------------------------------------------- argon, thinned out: the law itself worked out from its parts (offered by the thread that reviewed the gas proof)
from engine.round_parts import solve as _solve
_B, _D = _solve()[-1]; NA = 6.02214076e23; STORE = 3                                      # stickiness and heat conduction of round hard parts in their own units; ways in which a round, smooth part holds motion
def argon(d):
    m, s, T, n = d['weight'], d['size'], d['warmth'], d['count']; v = sqrt(d['kb']*T/m); a = pi*s*s
    sticky = _B*m*v/a; heat = _D*d['kb']*v/a; cp = (STORE + 2)/2*d['kb']/m; ratio = (STORE + 2)/STORE
    return dict(weight=m, warmth=T, sticky=sticky, push=n*d['kb']*T, heat=heat, sound=sqrt(ratio)*v, prandtl=cp*sticky/heat, ratio=ratio, hot=sticky*sqrt(500/300)*sqrt(300/T))
ARGON = mat(id='argon', name='Argon, thinned out, 300 K', group='real', picture='Round parts that fly freely and bounce when they meet.', ee='Carriers that take motion and heat along on the same way, so the two conductances keep one ratio, as in copper.',
    drawing=dict(touch='Two parts touch for a moment, and then they part. No neighbors that last.', alike='All directions, and all parts.', counts='Three directions to move in. No spin is taken up.', same='Which part is which.'),
    settings=[Set('weight', 'weight of a part', 39.948e-3/NA, 'kg', 'strength', 'Heavier parts bounce the same way.', (0,0,1,0)), Set('size', 'width of a part', 3.606e-10, 'm', 'size', 'A drawing has no size.', (1,0,0,0)),
              Set('warmth', 'how warm', 300.0, 'K', 'level', 'How fast the parts go is how the gas was started.', (0,0,0,0)), Set('count', 'parts in a cubic meter', 101325/(KB*300), '1/m3', 'strength', 'Thinner gas, same drawing.', (-3,0,0,0)), Set('kb', "Boltzmann's constant", KB, 'J/K', 'size', 'A unit.', (2,-2,1,0))],
    law=argon, numbers=[Num('weight', 'weight of a part', 39.948e-3/NA, 1e-29, 'kg', (0,0,1,0), source='weights of the elements'), Num('warmth', 'how warm', 300.0, 0.01, 'K', source='set by hand'), Num('push', 'its push on a wall', 101325., 100., 'Pa', (-1,-2,1,0), source='set by hand'),
        Num('sticky', 'stickiness', 22.83e-6, 0.07e-6, 'Pa s', (-1,-1,1,0), source='Kestin and others 1984, https://srd.nist.gov/jpcrdreprint/1.555703.pdf'), Num('heat', 'how well it carries heat', 17.61e-3, 0.088e-3, 'W/(m K)', (1,-3,1,0), source='read directly with a hot wire, Roder and others 2000, https://pmc.ncbi.nlm.nih.gov/articles/PMC4872688, 1 percent for the method at 95 percent. The 17.83 in older tables is worked out from the stickiness by theory'),
        Num('hot', 'stickiness at 500 K', 34.03e-6, 0.10e-6, 'Pa s', (-1,-1,1,0), source='best sum for soft atoms that pull on each other, arXiv 2006.08687, run on to pure argon by hand. Readings agree with such sums (2304.14719). Both by way of the gas-proof thread'),
        Num('sound', 'pace of sound', 322.616, 0.27, 'm/s', (1,-1,0,0), good=1e-3, source='argon at 300 K and 30.5 kPa, https://trc.nist.gov/ThermoML/10.1021/je900428g.html'), Num('prandtl', 'how well it carries motion against heat', 2.5*KB*NA/39.948e-3*22.83e-6/17.61e-3, 0.0039, source='from the two readings above and 5/2 k for each part'),
        Num('ratio', 'heat capacity at even push over even room', 5/3*8.314471/(1.3806497e-23*6.02214076e23), 5.3e-6, good=0, source="from sound in argon (NIST 1988, PMC5179197) and Boltzmann's constant from the noise of a resistor (2017, PMC5621608). The value fixed since 2019 leans on sound in gases with 5/3 already put in, so it can't be used here")],
    expect=dict(weight='calibrate', warmth='calibrate', push='calibrate', sticky='calibrate', heat=('sticky', 'weight'), hot=('warmth', 'sticky'), sound=('weight', 'warmth'), prandtl='calculate', ratio='calculate'), given=['kb'], misses=dict(heat=2.12, hot=-13.37, prandtl=-2.06),
    lesson="Its law is worked out from two hard round parts that bounce. Being round, having three directions and nothing inside gives two pure numbers. One, 5/3, holds. The other, 0.661, is 2 percent off, because argon's atoms are soft and pull on each other, and the drawing leaves that out. Set at 300 K, the stickiness misses by 13 percent at 500 K. How sticky it is has to be measured once, and that measures the size of a part.",
    energy=dict(put_in='the warmth it was filled with', stored='all of it as motion, a third for each direction', out='nothing, a bounce keeps it all. A flow fades into motion without order', payer='the flow pays for the heat'))
GOLDEN = [WATER, SALT, MGO, GRAPHENE, FROTH, RING, HALL, COPPER, SODIUM, ARGON]
