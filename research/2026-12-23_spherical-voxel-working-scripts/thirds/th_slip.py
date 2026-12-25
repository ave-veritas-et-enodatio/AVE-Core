"""What a slip in a line of voxels carries. A line's pattern repeats every p voxels; where one part of the line has started one voxel later than the rest there is a slip.
First half: r movable units to p voxels, one place to a voxel. Second half: one whole unit to every voxel, three places to a voxel, drawn at random, repeating every three.
Levels of fixed matrices, every one below the gap filled. Nothing is stepped in time. Writes slip.json here."""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def soft_step(x, soft): return .5 * np.vectorize(math.erfc)(-x / soft / math.sqrt(2))


def slip(own, hop, fixed, units, half):
    """The charge at a slip. The ring has twice half voxels; from the middle on every voxel starts one later, and the ring closes on the opposite slip. Own and hop are the matrices of a voxel and of its hop to the next one, by place in the pattern. Fixed is the charge that does not move, by place in a voxel."""
    p, m, n = len(own), len(fixed), 2 * half; start = (np.arange(n) - (np.arange(n) >= half)) % p; H = np.zeros((n * m, n * m), complex)
    for i, s in enumerate(start):
        a, b = slice(i * m, i * m + m), slice((i + 1) % n * m, (i + 1) % n * m + m); H[a, a] += own[s]; H[b, a] += hop[s]; H[a, b] += hop[s].conj().T
    e, u = np.linalg.eigh(H); choice = max((units - 1, units, units + 1), key=lambda k: e[k] - e[k - 1])        # a slip may hold a level in the gap; fill to the widest step
    q = np.tile(fixed, n) - (abs(u[:, :choice]) ** 2).sum(1); x = np.repeat(np.arange(n), m); w = soft_step(half / 2 - abs(x - half + .5), half / 12)
    return {"charge": float(q @ w), "step from full to empty": float(e[choice] - e[choice - 1])}


def share(p, r):
    """r units to p voxels, one place to a voxel, levels in a wave of p voxels."""
    own = [np.array([[3 * math.cos(2 * math.pi * (r * s - .3) / p)]]) for s in range(p)]; half = p * math.ceil(60 / p); out = slip(own, [np.array([[-1.]])] * p, np.array([r / p]), 2 * half * r // p, half); x = out["charge"] - r / p
    return {"voxels to a repeat": p, "units to a repeat": r, **out, "off r/p, up to whole units": abs(x - round(x))}


def whole(seed, least=.5):
    """One whole unit to every voxel, everything else drawn at random; draws with no gap are passed over."""
    r = np.random.default_rng(seed); z = lambda size: size * (r.normal(size=(3, 3, 3)) + 1j * r.normal(size=(3, 3, 3))); passed = 0
    while True:
        a, hop = z(1.), z(.35); own = (a + a.conj().transpose(0, 2, 1)) / 2; k = np.linspace(0, 2 * math.pi, 49); e = []
        for q in k:
            H = np.zeros((9, 9), complex)
            for s in range(3): t = (s + 1) % 3; H[3 * s:3 * s + 3, 3 * s:3 * s + 3] += own[s]; z1 = hop[s] * np.exp(-1j * q * (s == 2)); H[3 * t:3 * t + 3, 3 * s:3 * s + 3] += z1; H[3 * s:3 * s + 3, 3 * t:3 * t + 3] += z1.conj().T
            e.append(np.linalg.eigvalsh(H))
        gap = np.min(np.array(e)[:, 3]) - np.max(np.array(e)[:, 2])
        if gap > least: break
        passed += 1
    out = slip(own, hop, np.array([0, 1., 0]), 120, 60); full = np.array([(abs(np.linalg.eigh(own[s])[1][:, 0]) ** 2) for s in range(3)])
    return {"draw": seed, "draws passed over for want of a gap": passed, "the line's own gap": float(gap), **out, "off whole units": abs(out["charge"] - round(out["charge"]))}


if __name__ == "__main__":
    out = {"shares": [share(p, r) for p in range(2, 6) for r in range(1, p)], "whole units, period three": [whole(s) for s in range(1, 21)]}
    json.dump(out, open(os.path.join(HERE, "slip.json"), "w"), indent=1)
    for x in out["shares"]: print(x)
    print([round(x["off whole units"], 6) for x in out["whole units, period three"]], [round(x["charge"], 3) for x in out["whole units, period three"]], "passed over", sum(x["draws passed over for want of a gap"] for x in out["whole units, period three"]), "least own gap", min(x["the line's own gap"] for x in out["whole units, period three"]))
