"""How strongly a grip holds the rings, and how strongly a grip and a drift join the left-over halves of two neighbors, in the endless vacuum (Q489, Q490).

Usage: lo_strength.py <command> <cells> <closing> [more] <folder for the output>
  ring <cells> <closing> <nodes>          one ring of six, both sets of three contacts, all six orders in time (third order in the grip)
  join <cells> <closing> <nodes> <p> <q>  one contact, the parts p and q of the pointers on its two sides, all six orders in time (grip once, drift once on each side)
  sum <cells> <closing> <nodes>           puts the nine parts together: a along the contact, b across it (parts that were not worked follow by exchanging the two voxels, or by
                                          turning the net about the contact if the closing is alike in all three directions)
cells: 3 for 54 voxels, 4 for 128. closing: three signs, such as +--, for a charge that goes once round the closed piece. nodes: points in each of nine stretches of time.
The port of the contact can be given after a colon, such as join 3:1 for port 1. Other stores and swaps: AVE_STORE and AVE_SWAP. Energies are in plain hops, for g = h = 1."""
import functools, itertools, json, os, sys, time
import numpy as np
from lo_medium import CORNERS, STORE, crossing
from lo_rings import at_home, net, rings
from lo_sizes import HALF, ONE, Vacuum, events, nodes, sort_out

M, S = float(os.environ.get("AVE_STORE", 4.0)), float(os.environ.get("AVE_SWAP", 1.5))


def vacuum(L, closing, extra=0):
    V, contacts = net(L)
    u = np.ones(len(contacts))
    for j, c in enumerate(itertools.product(range(L), repeat=3)):
        for a in range(1, 4):
            if c[a - 1] == 0 and closing[a - 1] == "-":
                u[4 * j + a] = -1
    return Vacuum(V, contacts, [crossing(k, S) for k in range(4)], M * STORE, u, 2 * V + extra)


def odd(vac, things):
    """The contacts whose signs are turned over by a product of things c."""
    out = set()
    for x in things:
        out ^= {vac.at[x]}
    return tuple(sorted(out))


def once(voxels):
    return tuple(sorted(v for v in set(voxels) if list(voxels).count(v) % 2))


def third(vac, groups, each):
    """Third order for three groups of terms, one term from each group, in all orders of time. Returns {names of the parts: number} and how many chains there are."""
    t, w = nodes(each=each)
    out, n = [], 0
    for one, two, three in itertools.product(*groups):                                              # which terms can close is the same for every order
        if sort_out(one[2] + two[2] + three[2], vac) is None:
            continue
        for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 0, 2)):                                           # first, second, third in time; the other three orders are these run backwards
            e1, e2, e3 = [(one, two, three)[x] for x in (i, j, k)]
            number, whole = sort_out(e3[2] + e2[2] + e1[2], vac)
            f1, f2 = odd(vac, e1[2]), odd(vac, e1[2] + e2[2])
            v = vac.chain(once(whole + e3[3]), f2, once(e2[3]), f1, once(e1[3]), t, w)
            parts = {}
            for e in (e3, e2, e1):
                for x, m in e[1].items():
                    parts[x] = parts.get(x, ONE) @ m
            value = e1[0] * e2[0] * e3[0] * number * v
            out += [(value, parts), (np.conj(value), {x: m.conj().T for x, m in parts.items()})]
            n += 2
    return out, n


def strings(terms, voxels):
    """A sum of products of 2 x 2 matrices as products of 1, sigma_x, sigma_y, sigma_z on the voxels."""
    PAULI = [ONE] + [h / 1j for h in HALF[1:]]
    out = {}
    for number, parts in terms:
        c = [[np.trace(P @ parts.get(v, ONE)) / 2 for P in PAULI] for v in voxels]
        for s in itertools.product(range(4), repeat=len(voxels)):
            z = number * np.prod([c[i][x] for i, x in enumerate(s)])
            if abs(z) > 1e-14:
                out[s] = out.get(s, 0) + z
    return {"".join(".xyz"[x] for x in s): z for s, z in out.items() if abs(z) > 1e-12}


def run_ring(args):
    L, closing, each = int(args[0]), args[1], int(args[2])
    vac = vacuum(L, closing)
    ring = next(r for r in rings(vac.V, vac.contacts, 6) if any(v == 0 for v, _ in r) and at_home(vac.V, vac.contacts, r))
    on = [v for v, _ in ring]
    # the contacts of the ring in order
    around = []
    for i in range(6):
        a, b = on[i], on[(i + 1) % 6]
        around.append(next(j for j, (x, y, k) in enumerate(vac.contacts) if {x, y} == {a, b} and k in ring[i][1] and k in ring[(i + 1) % 6][1]))
    out = {"voxels": vac.V, "gap": vac.gap, "energy of a voxel": vac.E / vac.V, "ring": [(int(v), sorted(p)) for v, p in ring], "contacts": around, "sets": []}
    for first in (0, 1):
        terms, n = third(vac, [events(vac, 1, 0, contacts=[around[first + 2 * j]]) for j in range(3)], each)
        s = strings(terms, on)
        out["sets"].append({"chains": n, "strings": {k: [z.real, z.imag] for k, z in s.items()}, "each chain": [float(abs(x[0])) for x in terms]})
        vac.kept, vac.seen = {}, {}
    total = [sum(d["strings"][k][0] for d in out["sets"]) for k in out["sets"][0]["strings"]]
    out["c"] = abs(total[0])
    return out


def run_join(args):
    (L, _, port), closing, each, p, q = args[0].partition(":"), args[1], int(args[2]), int(args[3]), int(args[4])
    vac = vacuum(int(L), closing)
    i = int(port or 0)                                                                              # contact i joins the first voxel through its port i
    a, b, k = vac.contacts[i]
    assert a == 0 and k == i
    grip = [events(vac, 1, 0, contacts=[i])[3 * p + q]]
    mine = [[e for e in events(vac, 0, 1, contacts=[], voxels=[v]) if e[2][1] == (v, x + 1)] for v, x in ((a, p), (b, q))]
    terms, n = third(vac, [grip] + mine, each)
    s = strings(terms, [a, b])
    return {"voxels": vac.V, "gap": vac.gap, "port": k, "parts": [p, q], "chains": n, "strings": {x: [z.real, z.imag] for x, z in s.items()}}


def run_sum(args):
    folder, port = sys.argv[-1], int(args[0].partition(":")[2] or 0)
    J, how = np.zeros((3, 3)), {}

    def part(p, q):
        f = os.path.join(folder, called(["join"] + args + [str(p), str(q)]) + ".json")
        if not os.path.exists(f):
            return None
        m = np.zeros((3, 3))
        for s, z in json.load(open(f))["strings"].items():
            m["xyz".index(s[0]), "xyz".index(s[1])] = z[0]
        return m
    for p, q in itertools.product(range(3), repeat=2):
        m, note = part(p, q), "worked"
        if m is None and part(q, p) is not None:
            m, note = part(q, p).T, "voxels exchanged"
        if m is None and port == 0 and args[1] in ("---", "+++"):
            for r in (1, 2):                                                                        # a third of a turn about the contact takes x to y to z to x
                for a, b, turned in (((p + r) % 3, (q + r) % 3, False), ((q + r) % 3, (p + r) % 3, True)):
                    if m is None and part(a, b) is not None:
                        m, note = np.roll(part(a, b), (-r, -r), (0, 1)), "net turned"
                        m = m.T if turned else m
        J, how[f"{p}{q}"] = J + m, note
    n = CORNERS[port] / np.sqrt(3)
    a = float(n @ J @ n)
    b = float(np.trace(J) - a) / 2
    rest = J - a * np.outer(n, n) - b * (np.eye(3) - np.outer(n, n))
    return {"join of the two halves": J.round(8).tolist(), "a": a, "b": b, "what a and b leave out": float(abs(rest).max()), "parts": how}


def called(words):
    return "_".join(words).replace(":", "p").replace("+", "e").replace("-", "o") + ("" if (M, S) == (4.0, 1.5) else "_store%g_swap%g" % (M, S))


if __name__ == "__main__":
    start, command, args, folder = time.time(), sys.argv[1], sys.argv[2:-1], sys.argv[-1]
    out = {"ring": run_ring, "join": run_join, "sum": run_sum}[command](args)
    os.makedirs(folder, exist_ok=True)
    out["seconds"] = round(time.time() - start, 1)
    name = called([command] + args)
    json.dump(out, open(os.path.join(folder, name + ".json"), "w"), indent=1)
    print(name, json.dumps(out))
