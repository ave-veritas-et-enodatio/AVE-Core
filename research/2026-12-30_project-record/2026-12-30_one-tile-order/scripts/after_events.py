"""After the audit, point 1: is there light on whole-number events (one event at every whole number of steps in space and time) if the law keeps ALL
the boosts that carry the events onto themselves?
The argument, two lines, for a linear law  sum over partners n of K(n) psi(x + n) = 0  with a fixed, finite number of fields and sums that end:
  a boost B may shuffle the fields by a matrix R, so K(Bn) = R K(n) R^-1, a linear map of K(n): call it M K(n).
  Take a pure boost B. For a partner n that B moves, the partners B^m n are all different, for m = 1, 2, 3 ... and for m = -1, -2, -3 ... . Sums that end
  need M^m K(n) to go to nought BOTH ways. A matrix that dies out forward grows backward. So K(n) = 0. Every partner but the event itself is moved by
  some boost of the group, so nothing is linked: no wave of any kind, light or other. Small waves on a law that isn't linear obey a linear law, too, so the
  same holds for them if the state they ride on keeps the boosts.
Here: (a) the pure boosts used, (b) no partner is left alone by all of them, (c) the other side of the coin: one wave is carried nearly everywhere."""
import numpy as np, itertools, random
J = np.diag([-1, 1, 1, 1]); B0 = np.array([[3, 2, 2, 0], [2, 2, 1, 0], [2, 1, 2, 0], [0, 0, 0, 1]]); assert (B0.T @ J @ B0 == J).all()
P = [np.block([[np.eye(1, dtype=int), np.zeros((1, 3), int)], [np.zeros((3, 1), int), np.eye(3, dtype=int)[list(p)] * np.array(s)[:, None]]]) for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]
Bs = {tuple((Q @ B0 @ Q.T).ravel()) for Q in P}; Bs = [np.array(b).reshape(4, 4) for b in Bs]
print('(a) pure boosts of this kind:', len(Bs), ', pace', round(8**.5 / 3, 4), ', growth numbers', np.round(np.sort(np.linalg.eigvals(B0).real), 3))
R = range(-4, 5); left = [n for n in itertools.product(R, repeat=4) if any(n) and all((B @ np.array(n) == np.array(n)).all() for B in Bs)]
print('(b) of', 9**4 - 1, 'partners within four steps, left alone by all of them:', len(left))
# a partner that a pure boost moves never comes back: its two growing and shrinking shares can't both be nought unless it stays put
w, V = np.linalg.eig(B0.astype(float)); Vi = np.linalg.inv(V); big = [i for i in range(4) if abs(w[i]) > 1.5 or abs(w[i]) < .5]; bad = 0
for n in itertools.product(R, repeat=4):
    n = np.array(n); c = Vi[big] @ n; stays = (B0 @ n == n).all(); bad += (np.abs(c).max() < 1e-9) != stays
print('    partners that move but have no growing and no shrinking share:', bad)
random.seed(1); q = 2**61 - 1; k = [random.randrange(q) for _ in range(4)]; seen = set(); G = [Q for Q in P] + Bs
for i in range(1, 60001):
    g = random.choice(Bs) @ random.choice(P); k = [int(sum(int(g[a, b]) * k[b] for b in range(4)) % q) for a in range(4)]; seen.add(tuple(x * 8 // q for x in k))
    if i in (1000, 10000, 60000): print(f'(c) after {i} boosts one wave has been in {len(seen) / 8**4:.3f} of the {8**4} cells of all waves')
