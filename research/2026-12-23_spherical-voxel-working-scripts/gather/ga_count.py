"""Which waves of light's kind stay free when plain ends fill the vacuum in step, and what voltages the ends then have (Q749, Q752).
Usage: ga_count.py
A filling is a vector of numbers, one for each kind of end. A turn of strands or labels that leaves it as it is stays a free wave; the others stop. Free turns that agree with all the other free turns are lights."""
import json, math
import numpy as np

PAULI = [np.array([[0, .5], [.5, 0]], complex), np.array([[0, -.5j], [.5j, 0]]), np.diag([.5, -.5]).astype(complex)]


def turns(n):
    """The n^2 - 1 turns among n strands, each with Tr T^2 = 1/2. One strand has the one turn of its own phase."""
    if n == 1:
        return [np.eye(1, dtype=complex)]
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            a = np.zeros((n, n), complex); a[i, j] = a[j, i] = .5
            b = np.zeros((n, n), complex); b[i, j], b[j, i] = -.5j, .5j
            out += [a, b]
    return out + [np.diag([1.] * q + [-q] + [0] * (n - 1 - q)).astype(complex) / math.sqrt(2 * q * (q + 1)) for q in range(1, n)]


def free(generators, fillings, tol=1e-9):
    """The turns that leave every filling as it is, as rows of shares of the generators."""
    rows = np.concatenate([np.array([g @ f for g in generators]).T for f in fillings])
    u, s, v = np.linalg.svd(np.concatenate([rows.real, rows.imag]))
    s = np.concatenate([s, np.zeros(len(generators) - len(s))]) if len(s) < len(generators) else s
    return v[s < tol]


def lights(generators, stay, tol=1e-9):
    """Free turns that agree with every free turn."""
    if not len(stay):
        return stay
    G = np.array(generators)
    F = np.einsum("ra,aij->rij", stay, G)
    C = np.array([[(F[r] @ F[s] - F[s] @ F[r]).ravel() for s in range(len(F))] for r in range(len(F))]).reshape(len(F), -1).T
    u, s, v = np.linalg.svd(np.concatenate([C.real, C.imag]), full_matrices=True)
    s = np.concatenate([s, np.zeros(len(F) - len(s))]) if len(s) < len(F) else s
    return v[s < tol] @ stay


def volts(generators, light, up, down):
    """The voltages of all ends in the light, scaled so that a step of the label is one unit, up less down."""
    q = np.einsum("a,aij->ij", light, np.array(generators))
    assert abs(q - np.diag(np.diag(q))).max() < 1e-9
    d = np.diag(q).real
    return d / (d[up] - d[down])


if __name__ == "__main__":
    out = {"no label": {}, "a label": {}}
    for n in range(1, 7):
        T = turns(n)
        f = np.zeros(n, complex); f[-1] = 1
        stay = free(T, [f])
        out["no label"][n] = {"waves": len(T), "free": len(stay), "lights": len(lights(T, stay))}
        G = [np.kron(t, np.eye(2)) for t in T] + [np.kron(np.eye(n), p) for p in PAULI]
        f = np.zeros(2 * n, complex); f[2 * n - 2] = 1                                                    # the last strand, label up
        stay = free(G, [f]); one = lights(G, stay)
        row = {"waves": len(G), "free": len(stay), "lights": len(one)}
        if len(one) == 1:
            q = volts(G, one[0], 2 * n - 2, 2 * n - 1)
            row.update({"the neutral, label up and down": q[-2:].round(12).tolist(), "a phase, label up and down": q[:2].round(12).tolist() if n > 1 else None, "all phases alike": bool(n == 1 or abs(q[:-2].reshape(-1, 2) - q[:2]).max() < 1e-9), "by hand": [1 / (2 * (n - 1)) + .5, 1 / (2 * (n - 1)) - .5] if n > 1 else None})
            if n > 1: assert np.allclose(q[:2], row["by hand"])
        out["a label"][n] = row
    # four strands, a label for each hand: sixteen kinds, strand x hand x label
    T = turns(4)
    G = [np.kron(t, np.eye(4)) for t in T] + [np.kron(np.eye(4), np.kron(np.diag(h), p)) for h in ([1., 0], [0, 1.]) for p in PAULI]
    kind = lambda strand, hand, label: np.eye(16, dtype=complex)[4 * strand + 2 * hand + label]
    right, left = kind(3, 1, 0), kind(3, 0, 0)
    stay = free(G, [right]); one = lights(G, stay)
    strong = [sum(abs(np.einsum("ra,a->r", stay, np.eye(21)[i])) ** 2) for i in range(21)]
    pairs = [np.kron(g, np.eye(16)) + np.kron(np.eye(16), g) for g in G]                                  # section 9GE's ground: two like ends of the same kind
    same = free(pairs, [np.kron(right, right)])
    out["four strands, a right-hand coat"] = {"waves": len(G), "free": len(stay), "lights": len(one), "of the free ones, wholly on the three phases": int(round(sum(strong[i] for i in range(21) if i < 15 and abs(T[i][3]).max() < 1e-12 and not (abs(T[i] - np.diag(np.diag(T[i]))).max() < 1e-12 and abs(T[i][2, 2]) < 0)))), "of the free ones, the left hand's label": float(sum(strong[15:18])), "the same free waves as with pairs on that terminal": float(abs(stay.T @ stay - same.T @ same).max())}
    both = free(G, [right, left]); light = lights(G, both)
    v = volts(G, light[0], 14, 15).reshape(4, 2, 2)
    out["four strands, both coats"] = {"free": len(both), "lights": len(light), "voltages: phase, left up, left down, right up, right down": v[0].ravel().round(12).tolist(), "the neutral": v[3].ravel().round(12).tolist(), "phases alike": bool(abs(v[:3] - v[0]).max() < 1e-9)}
    # the W's weight beside the Z's, strengths where they meet, the left coat a small share of the right one
    s = json.load(open("../cable/strengths.json"))["Q725"]["and at the second"]
    g4, g2 = math.sqrt(4 * math.pi / s[2]), math.sqrt(4 * math.pi / s[1])
    push = np.array([g4] * 15 + [g2] * 6)
    def weigh(fillings, gens):
        M = sum(2 * np.array([[(a @ f).conj() @ (b @ f) for b in gens] for a in gens]).real for f in fillings)
        return np.sort(np.linalg.eigvalsh(push[:, None] * M * push[None]))
    eps = 1e-3
    for name, m in (("single units on the left", weigh([right, eps * left], G)), ("like pairs on the left", weigh([np.kron(right, right), eps * np.kron(left, left)], pairs))):
        gy2 = 1 / (1 / g2 ** 2 + 2 / 3 / g4 ** 2)
        cos2 = g2 ** 2 / (g2 ** 2 + gy2)
        out.setdefault("W beside Z", {})[name] = {"weightless waves": int((m < 1e-12).sum()), "W over Z over cos": float(math.sqrt(m[9] / m[11] / cos2)), "the two W alike, to": float(abs(m[10] / m[9] - 1))}
    json.dump(out, open("count.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
