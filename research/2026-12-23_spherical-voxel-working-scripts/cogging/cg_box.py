"""Three more questions to the box of cg_turn.py: rotors of ten numbers, 64 parts a place, the grip as strong as one hop.

cg_box.py lowest N A SHARP DRAWS    the lowest level with rotors that point by chance: does the box make it? Line Q968. Added after: SHARP 0, grains.
cg_box.py jump N A SHARP DRAWS      one rotor turned at once by 90 degrees among like ones, line Q969. With S the sign of H before and after, the chance to
                                    find the waves already in their new state is at most exp(-|S1 - S2|^2 / 16). Added after: among rotors by chance.
cg_box.py pairs N A SHARP DRAWS     the pull in turning as a sum over pairs of rotors (first three shells), from the short waves' part, and how far over
                                    the lock's edge it lies: first(pulls) / 9. Lines Q965 to Q967.
Writes out/box_TASK_N_A_SHARP.json."""
import json, math, os, sys, time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "hidden")]
import cg_turn as ct                                          # noqa: E402
from hd_band import first                                     # noqa: E402
from hd_free import Waves, draw, patches                      # noqa: E402


def lowest(N, a, sharp, draws):
    W, out = ct.weights(N, a, sharp), []
    for d in range(draws):
        rng = np.random.default_rng(1000 * a + d)                                   # the draws of ../hidden/hd_free.py for the same A
        X, _ = ct.field(N, a, W, draw(len(patches(N, a)[0]), rng))
        out.append(Waves(N, 1., [X]).lowest(rng)[0])
        yield {"lowest level over the grip": out, "mean": float(np.mean(out))}


def jump(N, a, sharp, draws):
    W, count, rows = ct.weights(N, a, sharp), len(patches(N, a)[0]), {"like ones": [], "chance ones": []}
    for d in range(draws):
        for name in rows:
            rng = np.random.default_rng([a, d, 9])
            P = np.tile(np.eye(10)[0], (count, 1)) if name == "like ones" else draw(count, rng)
            Q = P.copy()
            new = rng.normal(size=10); new -= (new @ P[0]) * P[0]
            Q[0] = new / np.linalg.norm(new)
            z = ((rng.normal(size=(2, 32, N, N, N)) + 1j * rng.normal(size=(2, 32, N, N, N))) / 2 ** .5).astype(np.complex64)
            S, low = [], []
            for R in (P, Q):
                H = Waves(N, 1., [ct.field(N, a, W, R)[0]])
                low.append(H.lowest(rng)[0])
                S.append(ct.sign(H, z, *ct.zolotarev(low[-1] * .9, 5.7)[:2])[0])
            rows[name].append({"least size of the exponent": float(np.linalg.norm(S[0] - S[1]) ** 2 / 16), "lowest levels": low})
        yield {k: {"least size of the exponent": [r["least size of the exponent"] for r in v], "lowest levels before and after": [r["lowest levels"] for r in v]} for k, v in rows.items()}


def pairs(N, a, sharp, draws):
    at, _ = patches(N, a)
    d = (at[:, None] - at[None]) / a
    d -= N / a * np.round(d / (N / a))
    r = np.linalg.norm(d, axis=2)
    shells = [np.argwhere(np.triu(abs(r - x) < 1e-6)) for x in (3 ** .5 / 2, 1., 2 ** .5)]
    rng, rows, cost = np.random.default_rng(3), [], []
    for _ in range(draws):
        P = ct.partly(len(at), 0, rng)
        cost.append(ct.local(N, a, sharp, P))
        rows.append([1.] + [sum(P[i] @ P[j] for i, j in s) / len(at) for s in shells])
    rows, cost = np.array(rows), np.array(cost)
    fit, *_ = np.linalg.lstsq(rows, cost, rcond=None)
    k = 2 * np.pi * np.fft.fftfreq(N)
    G0 = 4 * float((1 / (1 + k[:, None, None] ** 2 + k[None, :, None] ** 2 + k[None, None] ** 2)).mean())
    J = -fit[1:] * G0
    yield {"g a rotor in chance surroundings": float(cost.mean() * G0), "pulls by pair at spacings 0.866, 1, 1.414 cubes": J.tolist(), "share of the spread that pairs explain": float(1 - (cost - rows @ fit).var() / cost.var()),
           "over the lock's edge": first(J) / 9, "middle-field pull that locks": float(J @ [8, 6, 12] / first(J) * 9)}


if __name__ == "__main__":
    task, N, a, sharp, draws = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    start = time.time()
    for r in {"lowest": lowest, "jump": jump, "pairs": pairs}[task](N, a, sharp, draws):
        r = {"box": N, "cube": a, "sharp": sharp, "K": a / 2 ** (1 / 3), "rotors": len(patches(N, a)[0]), "draws": draws, **r}
        print(task, N, a, sharp, {k: v for k, v in r.items() if k not in ("box", "cube", "sharp", "rotors", "draws")}, round(time.time() - start), "s", flush=True)
        json.dump(r, open(os.path.join(HERE, "out", f"box_{task}_{N}_{a}_{sharp:g}.json"), "w"), indent=1)
