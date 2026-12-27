"""Lines Q2605, Q2610, Q2611, the number of Q2606 and Q2609 in joules and against the sky. Arithmetic on the outputs of the other scripts; run it last.
Writes out/numbers.json."""
import glob, json, os
import numpy as np
from scipy.optimize import brentq
from un_net import HERE, VOXEL, save

hbar, c, G, kB, eV = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.380649e-23, 1.602176634e-19
d = 3.5e-29
HOP = hbar * c / d                                                                    # joules
GEV = HOP / eV / 1e9
STEP = .75                                                                            # hops, the four-port net's step at which both halves run at light's speed
read = lambda name: json.load(open(os.path.join(HERE, 'out', name + '.json')))
out = {'a hop': {'J': HOP, 'GeV': GEV}}

# Q2605: levels of left and right apart by 8/sqrt3 x^2 steps = 2 b0
out['Q2605: unevenness allowed by'] = {'atoms, b0 < 7e-15 GeV': np.sqrt(2 * 7e-15 / (8 / np.sqrt(3) * STEP * GEV)),
                                       'a spinning pendulum, 1.2e-19 eV': np.sqrt(2 * 1.2e-28 / (8 / np.sqrt(3) * STEP * GEV))}

# Q2606: (246.2 GeV)^2 = 4 E'' d^2 / voxel
out['Q2606'] = {}
for net, step, voxel in (('ports', STEP, VOXEL), ('cubic', 1., 1.)):
    r = sorted((read(os.path.basename(f)[:-5]) for f in glob.glob(os.path.join(HERE, 'out', 'label_%s_*.json' % net))), key=lambda r: r['eps'])[:4]
    p = 1 if net == 'ports' else 2                                                    # lines of light waves, or one point
    x, y = np.log([1 / q['eps'] for q in r]), np.array([q['E'] / q['eps'] ** p for q in r])
    slope, start = np.polyfit(x, y, 1)
    need = 246.2 ** 2 * voxel / (4 * step * GEV ** 2)
    eps = np.exp(brentq(lambda t: np.log(np.exp(p * t) * (start - slope * t)) - np.log(need), -80, -5))
    out['Q2606'][net] = {"E'' over eps^%d = start + slope ln(1/eps)" % p: [start, slope], 'largest miss of the fit': float(max(abs(np.polyval([slope, start], x) / y - 1))),
                         'unevenness at which the W has its weight': eps, 'its cube, the hand at third order': eps ** 3}
out['Q2606']['cubic']['what the light wave would weigh then, root 3 eps hop, in GeV'] = np.sqrt(3) * out['Q2606']['cubic']['unevenness at which the W has its weight'] * GEV

# Q2609: a contact per 2.309 d^2 on the four-port net's layers, per d^2 across a face of the cubic net, sqrt(2)/2 d^2 and d^2/sqrt(3) on the slants
sky = (.93e6 * eV) ** 3 / (hbar * c) ** 2                                              # J/m^2
area = {'ports': 4 / np.sqrt(3), '(1, 1, 0)': np.sqrt(2) / 2, '(1, 1, 1)': 1 / np.sqrt(3)}


def wall(cost, a, step):
    s = cost * step * HOP / (a * d * d)
    return {'steps': cost, 'J a contact': cost * step * HOP, 'J per m^2': s, 'times what the sky allows': s / sky, 'the sky allows, in hops a contact': sky * a * d * d / HOP}


w = read('walls_ports')['cost of a wall per contact cut, in steps, for growing slabs and grids']['opposite']
rows = {'four ports, %s' % k: wall(v[-1], area['ports'], STEP) for k, v in w.items()}
for k, v in list(read('walls_cubic-slant').values())[0].items():
    if k in area:
        rows['cubic, across %s' % k] = wall(v[-1], area[k], .5)                       # two steps, there and back, make light's speed on this net
inner = list(read('walls_inner').values())[0]
for k, v in inner.items():
    if 'alike' in k:
        rows['through the voxel, %s' % k] = wall(v[-1][0], area['ports'], STEP)
out['Q2609'] = {'the sky, J per m^2': sky, 'the same in kg per m^2': sky / c ** 2, 'walls': rows}
out['which winding the filled levels want, threads through the voxel: opposite less alike, J a voxel'] = {
    k.replace(', alike', ''): (inner[k.replace('alike', 'opposite')][-1][1] - v[-1][1]) * STEP * HOP for k, v in inner.items() if 'alike' in k}
b = read('walls_ports')['alike less opposite at 22.5 degrees a port, per voxel']
out['the same for contact screws at 22.5 degrees: alike less opposite, J a voxel'] = {'four ports': b * STEP * HOP, 'cubic': read('walls_cubic')['alike less opposite at 22.5 degrees a port, per voxel'] * .5 * HOP}
v = read('order')['least and most']
out['over the 80 settings of order.json: opposite less alike, J a voxel'] = [x * STEP * HOP for x in v]

# Q2610: Ising on the four-port net, k T = 1.352 times what a mismatch costs; patches no larger than light can cross by then
MPL, T0, g = 1.2209e19, 2.7255 * kB / eV / 1e9, 106.75
sight = 4.4e26
rows = {}
for cost in (1., .1, .01):
    T = 1.352 * cost * GEV
    t = .301 * MPL / np.sqrt(g) / T ** 2 * hbar / eV / 1e9
    size = 2 * c * t * T / T0 * (g / 3.91) ** (1 / 3)
    s = cost * HOP / (area['ports'] * d * d)
    lean = 32 * np.pi * G * s ** 2 / (3 * c ** 4) * VOXEL * d ** 3 / HOP
    rows['a mismatch costs %g hop' % cost] = {'freezes at, GeV': T, 'patch today, m': size, 'patches in sight': (2 * sight / size) ** 3 * np.pi / 6, 'lean that clears the walls away, hops a voxel': lean}
out['Q2610'] = rows

# Q2611
n = 4 / 3 * np.pi * (3.8616e-13) ** 3 / (VOXEL * d ** 3)
out['Q2611'] = {"voxels in an electron's own size": n, 'mean hand by lot': n ** -.5, 'a miss in 1e28 at 2.7255 K, meV': np.log(1e28) * 2.7255 * kB / eV * 1e3}
save('numbers', out)
