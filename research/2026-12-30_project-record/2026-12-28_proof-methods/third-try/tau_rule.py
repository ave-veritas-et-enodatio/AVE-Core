"""Rough sums for one lead of the literature table: the tau's weight from Koide's rule (1981).
No try under the stop rule: nothing here is a result.

Use: python3 -I tau_rule.py
The rule: the sum of the three weights is 2/3 of the square of the sum of their roots.
In an engineer's words (Claude's, December 27, 2026): send the three roots as waves into an ideal joint of three equal
lines. The joint sends back 2/3 of the sum of the waves, less the wave itself, on each line. The rule holds exactly when
nothing of the pattern that went in comes back. It's the same rule and no reason for it.
"""
from math import sqrt

AT_REST = (0.51099895, 105.6583755, 1776.93)   # MeV, electron, muon, tau
TAU_ERROR = 0.09
AT_THE_Z = (0.4866, 102.72, 1746.2)            # MeV, as seen at the Z particle's scale, light's share taken off (rounded)


def share(weights):
    return sum(weights) / sum(map(sqrt, weights)) ** 2


def tau_from(e, mu):
    s = sqrt(e) + sqrt(mu)
    return (2 * s + sqrt(6 * s * s - 3 * (e + mu))) ** 2


for name, w in (("at rest", AT_REST), ("as seen at the Z", AT_THE_Z)):
    waves = [sqrt(x) for x in w]
    back = [2 / 3 * sum(waves) - x for x in waves]
    print(name)
    print(f"  weights over (sum of roots) squared: {share(w):.7f}, the rule says {2 / 3:.7f}, {100 * (1.5 * share(w) - 1):+.4f} per cent off")
    print(f"  part of the pattern that comes back from the joint: {sum(a * b for a, b in zip(waves, back)) / sum(w):+.6f}")
    print(f"  energy into the joint {sum(w):.3f}, out of it {sum(b * b for b in back):.3f}")
    print(f"  the tau by the rule: {tau_from(*w[:2]):.2f} MeV, looked up {w[2]}")
print(f"at rest that is {(tau_from(*AT_REST[:2]) - AT_REST[2]) / TAU_ERROR:.1f} sigma")
