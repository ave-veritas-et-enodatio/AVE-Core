# Test 5, the (2,3) at a corner: the simple points of the independent check of December 27, 04:05 Pacific, worked again. Own script, no shared code.
# Ports: the four directions from the middle of a tetrahedron to its corners. A click is a third of a turn of the corner's half unit about a port.
import itertools, math
import numpy as np
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]); I = np.eye(2)
P = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / math.sqrt(3)
def turn(axis, angle): return math.cos(angle / 2) * I - 1j * math.sin(angle / 2) * np.einsum("c,cst->st", axis, S)
third = 2 * math.pi / 3
R = [turn(p, third) for p in P]; pairs = list(itertools.permutations(range(4), 2))
same = lambda x, y: abs(x - y).max() < 1e-12
print("three turns all forward, A B A = B A B:", sum(same(R[a] @ R[b] @ R[a], R[b] @ R[a] @ R[b]) for a, b in pairs), "of", len(pairs))
back = [r.conj().T for r in R]
print("as an electron can go, forward, back, forward: A B A = minus one click through B:", sum(same(R[a] @ back[b] @ R[a], -R[b]) for a, b in pairs), "of", len(pairs),
      "| the same as B A B:", sum(same(R[a] @ back[b] @ R[a], R[b] @ back[a] @ R[b]) for a, b in pairs))
print("two halves (in by A, out by B, twice):", {round(float((np.linalg.matrix_power(back[b] @ R[a], 2)[0, 0]).real), 9) for a, b in pairs}, "| three thirds, all forward:", {round(float((np.linalg.matrix_power(r, 3)[0, 0]).real), 9) for r in R})
rng = np.random.default_rng(5)
x = [np.linalg.matrix_power(turn(v / np.linalg.norm(v), math.pi), 2) - np.linalg.matrix_power(turn(w / np.linalg.norm(w), third), 3) for v, w in rng.normal(size=(50, 2, 3))]
print(f"two halves are three thirds for any axes at all: off by {abs(np.array(x)).max():.0e} in 50 pairs drawn by lot")
# the two dials: the half unit read against the four seams to and fro (8 ways) and halfway between the three axes at right angles (12 ways)
def state(d):
    d = np.asarray(d, float) / np.linalg.norm(d); v = np.array([1 + d[2], d[0] + 1j * d[1]]) if d[2] > -.999999 else np.array([0, 1]); return v / np.linalg.norm(v)
D8 = np.array([state(s * p) for p in P for s in (1, -1)]).conj()
D12 = np.array([state(np.roll((a, b, 0), k)) for k in range(3) for a in (1, -1) for b in (1, -1)]).conj()
def rounds(path):                                                                    # path: states in a row; how often each dial goes round
    out = []
    for D in (D8, D12):
        z = np.prod(path @ D.T, axis=1); st = np.angle(z[1:] / z[:-1]); assert abs(st).max() < 2.5; out.append(-st.sum() / (2 * math.pi))
    return out
def run(axis, angle, v, n=1500): 
    t = np.linspace(0, angle, n); c, s = np.cos(t / 2), np.sin(t / 2); return c[:, None] * v - 1j * s[:, None] * (np.einsum("c,cst->st", axis, S) @ v)
def one_go_and_stop(a, b, v):
    whole = back[b] @ R[a]; m = np.array([(1j * np.trace(whole @ s) / 2).real for s in S]); assert abs(np.linalg.norm(m) - 1) < 1e-9     # half a turn about m
    go = rounds(run(m, math.pi, v)); one = run(P[a], third, v); two = run(P[b], -third, one[-1]); return m, go, [x + y for x, y in zip(rounds(one), rounds(two))]
a, b = 0, 1
m = one_go_and_stop(a, b, state((.1, .2, .97)))[0]; e1 = np.cross(m, (0.3, 0.5, 0.81)); e1 /= np.linalg.norm(e1); e2 = np.cross(m, e1)
off = lambda deg, az: state(math.cos(math.radians(deg)) * m + math.sin(math.radians(deg)) * (math.cos(az) * e1 + math.sin(az) * e2))
print("half unit along the axis, in by one port and out by another: in one go", np.round(one_go_and_stop(a, b, off(0, 0))[1], 6) + 0, ", with a stop", np.round(one_go_and_stop(a, b, off(0, 0))[2], 6) + 0)
for deg in (10, 15.7, 15.9, 20):
    go, stop = {}, {}
    for az in np.linspace(0, 2 * math.pi, 300, endpoint=False) + .001:
        _, g, s = one_go_and_stop(a, b, off(deg, az)); g, s = tuple(int(round(x)) for x in g), tuple(int(round(x)) for x in s); go[g] = go.get(g, 0) + 1; stop[s] = stop.get(s, 0) + 1
    print(f"  {deg} degrees off the axis, 300 directions: in one go {go}; with a stop {dict(sorted(stop.items(), key=lambda x: -x[1]))}")
sure = [tuple(int(round(x)) for x in rounds(run(m, math.pi, off(deg, az), 20000))) for deg in (30, 40, 44, 46) for az in np.linspace(0, 2 * math.pi, 60, endpoint=False) + .001]
print("in one go, 60 directions each: " + ", ".join(f"{d} degrees off {'2 and 3 in all' if set(sure[60*i:60*i+60]) == {(2, 3)} else 'not in all'}" for i, d in enumerate((30, 40, 44, 46))))
# one half unit too many: seams lit or dark, and a half unit at the corner. Is there something that no crossing changes?
Z = np.diag([1, -1]); X = np.array([[0, 1], [1, 0]])
def on(ops, half=I):                                                                 # half unit, four seams, and a mark for an even or odd number of ends
    m = half
    for k in range(5): m = np.kron(m, ops.get(k, I))
    return m
even, odd = (I + Z) / 2, (I - Z) / 2
up = np.array([[0, 0], [1, 0]]); down = up.T
cross = [on({k: X, 4: up}, R[k]) + on({k: X, 4: down}, back[k]) for k in range(4)]      # forward out of an even corner, back out of an odd one
partner = {}
for j in (1, 2, 3):                                                                  # in by port 1 and out by port j is half a turn about one of the three axes: that axis goes with those two seams
    whole = back[j] @ R[0]; partner[int(np.argmax([abs(np.trace(whole @ s)) for s in S]))] = (0, j)
print("axes and their pairs of seams:", {"xyz"[k]: tuple(x + 1 for x in v) for k, v in sorted(partner.items())})
kept = []
for i in range(3):
    e = on({partner[i][0]: Z, partner[i][1]: Z, 4: even}, S[i])
    # at an odd corner: the same thing carried over by one click through port 1
    o = cross[0] @ e @ cross[0].conj().T
    kept.append(e + o)
tie = on({0: Z, 1: Z, 2: Z, 3: Z, 4: Z}); true = (np.eye(len(tie)) + tie) / 2           # the net's own rule: the number of lit seams at a corner is odd only where an end sits (Z on the mark: even plus, odd minus)
print("a direction of the half unit times 'are these two seams lit alike': changed by a crossing of any port by at most", f"{max(abs(c @ k - k @ c).max() for c in cross for k in kept):.0e}",
      "| with lit seams ending only at an end, the three of them are a half unit of their own:", all(same(true @ (kept[i] @ kept[j] - kept[j] @ kept[i]), 2j * true @ kept[k] * sgn) for sgn in (1,) for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)))
      or ("yes, with the axes counted the other way round" if all(same(true @ (kept[i] @ kept[j] - kept[j] @ kept[i]), -2j * true @ kept[k]) for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1))) else False))
print("crossings keep that rule:", all(same(c @ tie, tie @ c) for c in cross), "| states at one corner that obey it:", int(round(np.trace(true))), "| of them no crossing can tell apart: always 2 at a time")
