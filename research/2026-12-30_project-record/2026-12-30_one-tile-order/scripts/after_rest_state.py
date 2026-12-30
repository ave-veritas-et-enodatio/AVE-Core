"""After the audit, point 1, second sentence: a rule with finitely many partners that reach every way always picks out ONE state of rest.
Reason: add up n n^T over the partners n. That is an egg in space and time (positive every way). An egg and light's cone have four common axes, and exactly one of
them runs in time. It belongs to the rule, so the rule has a state of rest. Test: random finite sets with random weights.
WIDER ARGUMENT (own, on paper, read by nobody yet), for any set of events that keeps such boosts B on average, whole-number, never repeating, or random:
let A(n) be the average over events of K(n) times its own adjoint, for the partner n. Keeping B means A(Bn) = (M x M*) A(n) with one fixed matrix. If the sum
over partners ends, A(B^m n) dies out for m to plus AND minus infinity; no nonzero vector does both under one fixed matrix; so A(n) = 0 for every partner n that
some boost moves without end, and every partner but the event itself is such a one. So the ties are nought for all but a vanishing share of events.
Rests on: a linear law, sums that end, a fixed number of fields at each event, and that B carries the set of events into itself (or into one just as likely)."""
import numpy as np
G = np.diag([1., -1, -1, -1]); rng = np.random.default_rng(0); done = 0
while done < 2000:
    n = rng.integers(4, 40); S = rng.integers(-6, 7, (n, 4)).astype(float); w = rng.uniform(.01, 1, n); Q = (S * w[:, None]).T @ S
    if np.linalg.matrix_rank(Q) < 4: continue
    ev, V = np.linalg.eig(Q @ G); assert abs(ev.imag).max() < 1e-6 * abs(ev).max(); kind = [np.sign(v @ G @ v) for v in V.real.T]; assert kind.count(1) == 1; done += 1
print('2,000 random finite sets of partners that span space and time: exactly one common axis runs in time, each time')
