"""Does it settle? If a material could change one of its settings by itself, where would its energy put it?
A setting that rests at a lowest place comes off the list, and whatever shapes that energy goes on it. Five questions, one for each reason that a setting is free:
  size()      every part of the energy on a net goes as one over its size, with Planck's constant and light's speed alone in it. A second length is needed for a lowest place
  strength()  the lowest energy of a quantum network along one component value: does it ever bend up?
  loaded()    the same way from a weak to a strong net, with charged matter on it: which end lies lower, and does it have to rest in between?
  angle()     color's angle, from known physics' own short formula (arXiv 1511.02867): where is it lowest, and what does a turn cost?
  trough()    the vacuum's bias with nothing but its own noise to shape it (Coleman and Weinberg): is there a floor, and how heavy is the Higgs then?
  metal()     a plain metal, electrons in an even plus: its spacing out of the electron's weight
Nothing here is fitted, and none of it is used by the sweep's own marks."""
from math import pi, sqrt, log, sin, cos
import numpy as np
from engine import software as S, nets

# ---------------------------------------------------------------- size
def _matter(r, m=10):
    """minus the sea of one kind of matter wave on cubes, for each cube, in units of h-bar c over the spacing. r: what making a pair costs, over a step"""
    k = 2*pi*(np.arange(m) + 0.5)/m; a, b, c = np.meshgrid(k, k, k, indexing='ij')
    s2 = np.sin(a)**2 + np.sin(b)**2 + np.sin(c)**2; w = r*(3 - np.cos(a) - np.cos(b) - np.cos(c)); return -2*float(np.mean(np.sqrt(s2 + w*w)))
LIGHTLIKE, LEVELS, KINDS = 12, 4, 24                                    # known physics' waves: 12 like light's, 4 of the bias, 24 kinds of matter (with color and with right-handed neutrinos)
def size(at=(1e-19, 1e-25, 1e-31, 1.616e-35), pair=(0.32, 1.0)):
    """energy of one cube at several sizes: light alone, and all of known physics' waves with the cheapest and the usual pair. Strengths aren't in it: they change it by a share of themselves"""
    light = nets.noise(nets.cubes()); one = S.HB*S.C; tot = {r: LIGHTLIKE*light + LEVELS*light/2 + KINDS*_matter(r) for r in pair}
    e = lambda q, a: q*one/a
    slope = {k: [log(abs(e(q, a*2)/e(q, a)))/log(2) for a in at] for k, q in [('light', light)] + [('pair %g' % r, x) for r, x in tot.items()]}
    return dict(light=light, matter={r: _matter(r) for r in pair}, all=tot, power=float(np.mean([x for v in slope.values() for x in v])), off=float(max(abs(x + 1) for v in slope.values() for x in v)), joule_light=e(light, 1e-31), joule_all=[e(tot[r], 1e-31) for r in pair], rests=False)

# ---------------------------------------------------------------- strength
def _square(x, y, n=40):
    """lowest energy of one square of links with whole steps of charge on it: x (count)^2 + y (1 - cos of the phase)"""
    q = np.arange(-n, n + 1); return float(np.linalg.eigvalsh(np.diag(x*q*q + y) - y/2*(np.eye(2*n + 1, k=1) + np.eye(2*n + 1, k=-1)))[0])
def _ring(x, y, n=6):
    """the same for two squares that share a link, so that they push on each other"""
    q = np.arange(-n, n + 1); d = len(q); Q = np.diag(q.astype(float)); I = np.eye(d); U = (np.eye(d, k=1) + np.eye(d, k=-1))/2
    H = x*(np.kron(Q@Q, I) + np.kron(I, Q@Q) - 0.5*np.kron(Q, Q)) + y*(2*np.eye(d*d) - np.kron(U, I) - np.kron(I, U)); return float(np.linalg.eigvalsh(H)[0])
def strength(points=400, seed=1):
    """along every single component value the lowest energy may bend down only. It's a theorem: the lowest energy is the least of many straight lines. The bench checks that it was read right.
    Then the way from a weak to a strong square at light's own pace: does it have a lowest place in between?"""
    rng = np.random.default_rng(seed); worst = -np.inf; lone = 0
    for f in (_square, _ring):
        for _ in range(points//2):
            x, y = np.exp(rng.uniform(-3, 3, 2)); j = rng.integers(2); h = rng.uniform(0.05, 0.6); a, b = [x, y], [x, y]; a[j] *= 1 - h; b[j] *= 1 + h
            e0, ea, eb = f(x, y), f(*a), f(*b); worst = max(worst, (ea + eb)/2 - e0); lone += (e0 < ea - 1e-12 and e0 < eb - 1e-12)
    g = np.geomspace(0.05, 20, 60); way = [_square(u/2, 1/u) for u in g]                    # x y held still: light keeps its pace, only its ohms move
    inner = [i for i in range(1, len(g) - 1) if way[i] < way[i-1] - 1e-12 and way[i] < way[i+1] - 1e-12]
    return dict(points=points, bends_up=float(worst), rests=int(lone), along_ohms=dict(first=way[0], last=way[-1], lowest_inside=len(inner), falls=all(b <= a + 1e-12 for a, b in zip(way, way[1:]))))

def _hop(kinds, g, n=6):
    """two parts, one link between them, and so many kinds of matter that can hop across. Whole charge on the link pays for every hop. Lowest energy, in units of h-bar c over the spacing,
    from the state without a field. Worked out directly: each kind sits on the one side or on the other, and the field counts how many have crossed"""
    from math import comb
    # only how many have crossed counts, m of the kinds: energy g^2/2 m^2, and a hop of one half takes m to m + 1 with the weight of so many ways
    h = np.diag([g*g/2*m*m for m in range(kinds + 1)]).astype(float)
    for m in range(kinds): h[m, m+1] = h[m+1, m] = -0.5*sqrt((m + 1)*(kinds - m))
    return float(np.linalg.eigvalsh(h)[0])
def loaded(kinds=(0, 1, 2, 3), m=48):
    """Endless cubes at light's own pace, charged matter in its plainest form (one number at each part, a hop of one half), leading order at both ends. In units of h-bar c over the spacing, for each cube:
      weak end    light's noise less the sea of each kind of matter, the same however weak it is
      strong end  three squares that can't agree on a phase cost 3/g^2, and every link lets each kind hop out and back, which gains 1/(2 g^2). So (3 - 1.5 kinds)/g^2, and nought at the very end
    If the way comes in to nought from below at the strong end and lies above nought at the weak one, there has to be a lowest place in between. WHERE isn't asked: that would be held against 1/137, and it would be a try.
    What an empty square weighs is taken as nought at every strength. That is an assumption, and another choice moves everything."""
    k = 2*pi*(np.arange(m) + 0.5)/m; a, b, c = np.meshgrid(k, k, k, indexing='ij'); sea = 0.5*float(np.mean(np.sqrt(np.sin(a)**2 + np.sin(b)**2 + np.sin(c)**2))); light = nets.noise(nets.cubes()); out = []
    for q in kinds:
        g = 30.0; gain = -_hop(q, g)*g*g if q else 0.0; weak, strong = light - q*sea, 3 - 3*gain                                  # three links a part
        out.append(dict(kinds=q, weak=weak, strong=strong, says='to the strong end' if strong > 0.05 and weak > 0 else 'in between' if strong < -0.05 and weak > 0 else 'undecided'))
    return dict(light=light, sea=sea, rows=out)

# ---------------------------------------------------------------- angle
def angle(up=2.16e-3, down=4.70e-3, mpi=0.1349768, fpi=0.0922):
    """color's angle: energy of a cubic meter against the angle, from the shortest formula of known physics (arXiv 1511.02867, eq. 10)"""
    E = lambda t: -(mpi*fpi)**2*sqrt(1 - 4*up*down/(up + down)**2*sin(t/2)**2); t = np.linspace(-pi, pi, 721); e = np.array([E(x) for x in t]); at = float(t[int(np.argmin(e))])
    chi = up*down/(up + down)**2*(mpi*fpi)**2; gev4 = S.GEV/(S.HB*S.C/S.GEV)**3                # one GeV^4 in J/m3
    return dict(rests_at=abs(at) if abs(at) < 1e-9 else at, stiffness_MeV=1e3*chi**0.25, read_MeV=75.5, joule_full=(E(pi) - E(0))*gev4, joule_small=chi*gev4)

# ---------------------------------------------------------------- the trough with nothing but noise in it
def trough(mw=80.3625, mz=91.1879, mt=172.60, v=246.21967):
    """weight of the Higgs squared if only the noise of the heavy waves shapes the trough: each wave counts with its number of ways and its weight to the fourth"""
    f = lambda top: (6*mw**4 + 3*mz**4 - (12*mt**4 if top else 0))/(8*pi**2*v**2); a, b = f(True), f(False)
    return dict(with_top=a, floor=a > 0, without_top=sqrt(b), read=125.13)

# ---------------------------------------------------------------- a plain metal
def metal_energy(r):
    """energy of one electron in an even plus, in rydbergs, r in Bohr radii: motion, exchange, and the rest (Perdew and Zunger 1981)"""
    corr = -0.2846/(1 + 1.0529*sqrt(r) + 0.3334*r) if r >= 1 else 0.0622*log(r) - 0.096 + 0.004*r*log(r) - 0.0232*r; return 0.6*(9*pi/4)**(2/3)/r**2 - 1.5/pi*(9*pi/4)**(1/3)/r + corr
def metal_rest():
    lo, hi = 1.5, 12.0; g = (sqrt(5) - 1)/2
    for _ in range(90):
        a, b = hi - g*(hi - lo), lo + g*(hi - lo)
        if metal_energy(a) < metal_energy(b): hi = b
        else: lo = a
    return (lo + hi)/2
def metal_bend(r, h=1e-3):
    """how hard it is to squeeze there: how sharply the energy bends, in rydbergs over a cubed Bohr radius"""
    return (metal_energy(r + h) - 2*metal_energy(r) + metal_energy(r - h))/h**2/(12*pi*r)
_memo = {}
def run():
    """all five, once for a build"""
    if not _memo: _memo.update(size=size(), strength=strength(), loaded=loaded(), angle=angle(), trough=trough(), metal=dict(rest=metal_rest(), read=3.99))
    return _memo
if __name__ == '__main__':
    import json; print(json.dumps(run(), indent=1, default=float))
