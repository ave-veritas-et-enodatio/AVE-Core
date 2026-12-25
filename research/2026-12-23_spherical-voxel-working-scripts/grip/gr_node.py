"""Line Q821 (section 9HB): one voxel in which one wave from each of four strands ends together, worked exactly on all 65,536 states. Writes out/node.json.
A wave: strand 1 to 4, label up or down, spin up or down. The node takes one wave from each strand at once, in the one way that treats the strands alike
and leaves label and spin at nought. Its strength is the size of its smallest single term. Run as: python3 gr_node.py"""
import itertools, json, os
from collections import Counter, defaultdict
import numpy as np
import scipy.sparse as sp
HERE = os.path.dirname(os.path.abspath(__file__))
W = lambda strand, label, spin: 4 * strand + 2 * label + spin
eps = {(0, 1): 1, (1, 0): -1}
g = {(a, b): eps[a[0], b[0]] * eps[a[1], b[1]] for a in itertools.product((0, 1), repeat=2) for b in itertools.product((0, 1), repeat=2) if (a[0], b[0]) in eps and (a[1], b[1]) in eps}


def take(state, w):
    """Take wave w out of a filling; returns the new filling and the sign of the order."""
    if not state >> w & 1:
        return None, 0
    return state ^ (1 << w), (-1) ** bin(state & ((1 << w) - 1)).count('1')


# the terms of the node: which four waves, and with what weight
terms = Counter()
for pairs in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
    for (a, b), x in g.items():
        for (c, d), y in g.items():
            who = {pairs[0][0]: a, pairs[0][1]: b, pairs[1][0]: c, pairs[1][1]: d}
            terms[tuple(who[s] for s in range(4))] += x * y
terms = {k: v for k, v in terms.items() if v}
least = min(abs(v) for v in terms.values())


def node(states, index):
    """O + O^+ on a list of fillings."""
    r, c, v = [], [], []
    for j, s in enumerate(states):
        for t, x in terms.items():
            st, sg = s, 1
            for strand in (3, 2, 1, 0):
                st, q = take(st, W(strand, *t[strand]))
                if not q:
                    break
                sg *= q
            else:
                i = index[st]
                r += [i, j]; c += [j, i]; v += [x * sg / least] * 2
    return sp.csr_matrix((v, (r, c)), (len(states), len(states)))


def signs(s):
    bits = [s >> w & 1 for w in range(16)]
    n = [sum(bits[4 * k:4 * k + 4]) for k in range(4)]
    lab = sum(bits[w] * (1 if w // 2 % 2 == 0 else -1) for w in range(16))
    spin = sum(bits[w] * (1 if w % 2 == 0 else -1) for w in range(16))
    return (n[1] - n[0], n[2] - n[0], n[3] - n[0], lab, spin)


blocks = defaultdict(list)
for s in range(1 << 16):
    blocks[signs(s)].append(s)
levels = []                                                    # (energy, number of waves between which it moves, block)
low = (0, None)
for key, states in blocks.items():
    ix = {s: i for i, s in enumerate(states)}
    H = -node(states, ix).toarray()
    E, V = np.linalg.eigh(H)
    levels += [(float(e), key) for e in E]
    if E[0] < low[0]:
        low = (float(E[0]), key, states, V[:, 0])
levels.sort(key=lambda x: x[0])
E0, key0, states0, v0 = low
E = np.array([x[0] for x in levels])
ground = {s: x for s, x in zip(states0, v0)}


def ladder(vec, moves):
    """Act with a sum of wave moves (take one, put one) on a state given as a dictionary."""
    out = defaultdict(float)
    for s, x in vec.items():
        for put, get, z in moves:
            t, a = take(s, get)
            if a and not t >> put & 1:
                b = (-1) ** bin(t & ((1 << put) - 1)).count('1')
                out[t | 1 << put] += x * z * a * b
    return float(np.sqrt(sum(abs(y) ** 2 for y in out.values())))


turn = dict(
    spin=ladder(ground, [(W(k, l, 0), W(k, l, 1), 1.) for k in range(4) for l in (0, 1)]),
    label=ladder(ground, [(W(k, 0, s), W(k, 1, s), 1.) for k in range(4) for s in (0, 1)]),
    strands=max(ladder(ground, [(W(a, l, s), W(b, l, s), 1.) for l in (0, 1) for s in (0, 1)]) for a in range(4) for b in range(4) if a != b))
number = {n: 0. for n in range(0, 17)}
for s, x in ground.items():
    number[bin(s).count('1')] += float(x * x)
# least cost of one wave more or less than the ground filling has (up to whole nodes)
one = [e for e, k in levels if (sum(k[:3]) % 4) in (1, 3) and sorted(map(abs, k[:3])) in ([0, 0, 1], [1, 1, 1])]
same = [e for e, k in levels if k[:3] == (0, 0, 0)]
res = dict(states=1 << 16, blocks=len(blocks), largest_block=max(map(len, blocks.values())), terms=len(terms), weights=sorted(Counter(abs(v) for v in terms.values()).items()), ground=E0, ground_block=key0, ground_count=int((abs(E - E0) < 1e-9).sum()), next_level=float(E[abs(E - E0) > 1e-9][0]), next_count=int((abs(E - E[abs(E - E0) > 1e-9][0]) < 1e-9).sum()), gap=float(E[abs(E - E0) > 1e-9][0] - E0), cost_of_one_wave=float(min(one) - E0), gap_same_shares=float(sorted(same)[1] - E0), left_by_a_turn=turn, ground_by_number={k: v for k, v in number.items() if v > 1e-12}, lowest_levels=[(e, k) for e, k in levels[:12]])
json.dump(res, open(os.path.join(HERE, 'out', 'node.json'), 'w'), indent=1)
print(json.dumps(res, indent=1)[:3500])
