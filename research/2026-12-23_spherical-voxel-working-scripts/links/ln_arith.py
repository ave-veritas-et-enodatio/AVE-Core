"""Lines Q841 and Q842 (section 9HD) and the by-head numbers of the note: tags against links, and what a store of links in step would do.  Writes out/arith.json."""
import json, os
from fractions import Fraction as F
from math import pi
HERE = os.path.dirname(os.path.abspath(__file__))
out = {}

# Q841: one link of two fluxoids h/e lifts one level of each left-handed wave of charge 1, and Q^2 of them for charge Q (the flux counts Q times, on both tubes).
strands = {'electron': [('neutrino', F(0), F(1, 2)), ('electron', F(-1), F(-1, 2))]}
for c in ('red', 'green', 'blue'):
    strands[c + ' quark'] = [('up', F(2, 3), F(1, 2)), ('down', F(-1, 3), F(-1, 2))]
shift = {s: sum(tag * q * q for _, q, tag in w) for s, w in strands.items()}
out['tag_per_link'] = {s: str(x) for s, x in shift.items()}
out['tag_per_link_family'] = str(sum(shift.values()))
out['charge_per_link'] = {s: str(sum(q * q * q for _, q, _ in w) - sum(q * q * q for _, q, _ in w)) for s, w in strands.items()}    # left up, right down by as many: nothing left
out['hand_per_link_electron_strand_and_family'] = [str(2 * sum(q * q for _, q, _ in strands['electron'])), str(2 * sum(q * q for w in strands.values() for _, q, _ in w))]

# Q842: natural units through hbar c
hbarc, me, alpha = 1.973269804e-16, 0.51099895e-3, 1 / 137.035999         # GeV m, GeV
limit = 1.3e-13                                                           # published limit on the grip on an electron, cooling stars
level = me / limit
out['least_level_GeV'], out['largest_voxel_m'] = level, hbarc / level
d = 5e-28
out['level_at_5e-28_m_GeV'], out['grip_at_5e-28_m'], out['below_the_limit_by'] = hbarc / d, me / (hbarc / d), limit / (me / (hbarc / d))
out['weight_from_the_strong_force_micro_eV'] = 5.7 * 1e12 / (hbarc / d)      # 5.7 micro-eV at 1e12 GeV, published

# by head: what a closed line of one whole fluxoid costs, width w and length L: B^2/2 mu0 over a cross-section of pi w^2: (h/e)^2 L / (2 mu0 pi w^2), in hbar c / alpha
# (h/e)^2 / (2 mu0) = 4 pi^2 hbar^2 / (2 mu0 e^2) = pi hbar c / (2 alpha)      since e^2 mu0 c = 4 pi alpha hbar
out['cost_of_a_ring_as_long_as_2_pi_r_and_as_wide_as_its_radius_in_hbar_c_over_r'] = pi / (2 * alpha) * 2 * pi / pi * 1
out['the_same_MeV_at_the_electrons_length'] = out['cost_of_a_ring_as_long_as_2_pi_r_and_as_wide_as_its_radius_in_hbar_c_over_r'] * 0.51099895
json.dump(out, open(os.path.join(HERE, 'out', 'arith.json'), 'w'), indent=1)
for k, v in out.items():
    print(k, v)
