"""Is a voxel's click of a third of a turn the quark's third? All ways of up to eight crossings on the four-port net, with the turns of section 9CG and the pointer's click of section 9CJ.
A charge that comes in by port a turns the voxel by a third to the right about a; one that goes out by port b turns it by a third to the left about b.
Counting only: tables of whole numbers, no energies.  Prints and writes click.json"""
import itertools, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "halfunit"))
from hu_run import CORNERS, click, round_about  # noqa: E402

ONE = np.eye(4, dtype=int)


def turned(a):
    """The third of a turn to the right about port a, as a table that moves the ports."""
    t = np.zeros((4, 4), int)
    for b, to in enumerate(round_about(a)):
        t[to, b] = 1
    return t


MOVES = {"turns of 9CG": [turned(a) for a in range(4)], "pointer's click of 9CJ": [click(a) for a in range(4)]}


def order(t):
    """How often it has to be done until everything is as it was, and until it is as it was up to a sign."""
    here, whole, sign = t, None, None
    for k in range(1, 25):
        if sign is None and (np.array_equal(here, ONE) or np.array_equal(here, -ONE)):
            sign = k
        if np.array_equal(here, ONE):
            whole = k
            break
        here = here @ t
    return whole, sign


out = {}
for name, move in MOVES.items():
    pairs = {}
    for a, b in itertools.product(range(4), repeat=2):
        pairs.setdefault(order(move[b].T @ move[a]), []).append((a, b))
    singles = sorted({order(m) for m in move})
    # every table a voxel can be left with, however many charges have passed
    left, fresh = {ONE.tobytes(): ONE}, [ONE]
    steps = [move[b].T @ move[a] for a, b in itertools.product(range(4), repeat=2)]
    while fresh:
        nxt = []
        for t, s in itertools.product(fresh, steps):
            u = s @ t
            if u.tobytes() not in left:
                left[u.tobytes()] = u
                nxt.append(u)
        fresh = nxt
    left_orders = sorted({order(t) for t in left.values()})
    print(name)
    print("  one crossing: back after (whole, up to a sign)", singles)
    print("  in by a, out by b: back after (whole, up to a sign) -> number of pairs", {k: len(v) for k, v in pairs.items()})
    print("  all %d ways a voxel can be left, whatever has passed: back after %s" % (len(left), left_orders))
    # all ways through the net
    seen_left, seen_here, ways = set(), set(), 0
    for path in itertools.product(range(4), repeat=8):       # path[0]: the port by which the charge comes in on the first voxel; then the ports it crosses by
        ways += 1
        place, state = (0, 0, 0), {}
        state[place] = move[path[0]]
        for step, port in enumerate(path[1:]):
            state[place] = move[port].T @ state[place]
            sign = 1 if step % 2 == 0 else -1                 # voxels of the other kind have their ports the other way
            place = tuple(int(x) for x in np.array(place) + sign * CORNERS[port])
            state[place] = move[port] @ state.get(place, ONE)
        for where, t in state.items():
            (seen_here if where == place else seen_left).add(order(t))
    print("  %d ways of eight crossings: voxels left behind are back after %s; the voxel the charge is on after %s" % (ways, sorted(seen_left), sorted(seen_here)))
    # does a second or a third charge on the same way undo what the first left?
    again = {k: sum(np.array_equal(np.linalg.matrix_power(s, k), ONE) for s in steps) for k in (1, 2, 3, 4)}
    upto = {k: sum(np.array_equal(np.abs(np.linalg.matrix_power(s, k)), ONE) for s in steps) for k in (1, 2, 3, 4)}
    print("  added after: of the 16 ways through a voxel, undone by k charges that take the same way:", again, " up to a sign:", upto)
    out[name] = dict(one_crossing=[list(x) for x in singles], pairs={str(k): len(v) for k, v in pairs.items()}, left=[list(x) for x in left_orders], ways=ways,
                     behind=sorted(list(x) for x in seen_left), here=sorted(list(x) for x in seen_here), undone={str(k): v for k, v in again.items()}, undone_to_a_sign={str(k): v for k, v in upto.items()})
    out[name]["a third left behind"] = any(x[1] % 3 == 0 for x in list(seen_left) + left_orders)
json.dump(out, open(os.path.join(HERE, "click.json"), "w"), indent=1)
