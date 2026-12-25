"""Q1200: waves that run along contacts through voxels that store nothing, with ports all round.

A wave whose spin has the part h along its contact comes to a voxel in patterns j = h, h+1, h+2, ... (the ways in which its strength can hang together from port to port).
A voxel that passes the first N patterns at rest gives long waves the speeds w * (the levels of cos(angle to the way) within those patterns). This is the rule of section 9HA:
the first pattern alone gives h/(h+1). cos(angle) is a three-diagonal matrix there, known in closed form. Nothing is stepped in time.
"""
import json, os
import numpy as np
from scipy.linalg import eigh_tridiagonal

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def top_speed(h, N):
    """largest level of cos(angle) over the patterns j = h .. h+N-1, over all parts m of the turning along the way of travel; unit: a contact's speed"""
    best = 0.
    ms = [h] if N > 12 else np.arange(-(h + N - 1), h + N)          # m = h is the fastest, checked for small N
    for m in ms:
        j = np.arange(max(h, abs(m)), h + N)
        if len(j) == 0:
            continue
        diag = np.where(j > 0, m * h / np.where(j > 0, j * (j + 1), 1), 0.)
        k = j[1:]
        off = np.sqrt((k ** 2 - m ** 2) * (k ** 2 - h ** 2)) / (k * np.sqrt(4 * k ** 2 - 1.))
        best = max(best, eigh_tridiagonal(diag, off, eigvals_only=True)[-1] if len(j) > 1 else diag[0])
    return float(best)


if __name__ == "__main__":
    out = {"rows": []}
    for N in (1, 2, 3, 4, 5, 6, 8, 10, 12, 20, 40, 80, 160, 320):
        half, light, volt = top_speed(.5, N), top_speed(1., N), top_speed(0., N + 1)
        out["rows"].append({"patterns": N, "halves": half, "light": light, "plain voltage, one more pattern": volt, "difference": light - half})
        print(N, round(half, 6), round(light, 6), "volt", round(volt, 6), "diff %.3e" % (light - half))
    r = {x["patterns"]: x["difference"] for x in out["rows"]}
    out["power"] = {"%d to %d" % (a, 2 * a): float(np.log(r[2 * a] / r[a]) / np.log(2)) for a in (20, 40, 80, 160)}
    N = 320 * (r[320] / 2.45e-20) ** (1 / 3)
    out["patterns for 2.45e-20"] = float(N); out["ports for that"] = float(N ** 2)     # N patterns of spin on a ball are some N^2 different directions
    # which m is the fastest, small N
    print(out["power"], "N for 2.45e-20: %.3g, ports %.3g" % (N, N ** 2))
    json.dump(out, open(os.path.join(OUT, "patterns.json"), "w"), indent=1)
