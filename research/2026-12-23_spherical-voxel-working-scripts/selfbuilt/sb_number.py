"""What sets the number of places? Line Q2261. How much energy does a place bring, and does the row feel its own length?
Writes out/number.json. The change of the gain from one place to the next falls below what adding levels in ordinary numbers can show (1e-13) from some 22 places on;
the figure for 28 is carried on from the fall between 12 and 20."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "2")
import numpy as np                                                                                            # noqa: E402

import sb_row as sb                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def energies(Ns, L):
    S, T, w = sb.waves(L)
    return np.array([sb.levels(S, T, w, np.full(N - 1, sb.A), np.full(N - 1, sb.B), traffic=False) for N in Ns])


def main():
    out = {}
    Ns = np.arange(2, 41)
    for L in (16, 24, 32):
        E = energies(Ns, L)
        gain = -np.diff(E)
        bend = np.diff(gain)
        S, T, w = sb.waves(L)
        bulk = -sb.endless(S, T, w, sb.REACH, sb.A - sb.B)[0]
        ends = float(E[-1] + bulk * Ns[-1])
        out[f"grid {L}"] = dict(least_gain=float(gain.min()), largest_gain=float(gain.max()), endless=bulk, both_ends_cost=ends, gain={int(n): float(g) for n, g in zip(Ns[1:], gain)},
                                bend={int(Ns[i + 1]): float(bend[i]) for i in range(len(bend)) if Ns[i + 1] in (3, 4, 5, 6, 8, 10, 12, 14, 16, 20, 24, 28, 32, 36)})
        print(f"grid {L}: a place gives off {gain.min():.4f} to {gain.max():.4f} beats, endless {bulk:.6f}; ends cost {ends:.5f}")
        fall = (np.log(abs(bend[10])) - np.log(abs(bend[18]))) / 8              # N = 12 to 20
        out[f"grid {L}"]["change of the gain at 28, carried on"] = float(abs(bend[18]) * np.exp(-8 * fall))
        print("   carried on to 28: %.1e" % out[f"grid {L}"]["change of the gain at 28, carried on"])
        print("   change of the gain at N:", {k: f"{v:.1e}" for k, v in out[f"grid {L}"]["bend"].items()})
    json.dump(out, open(os.path.join(HERE, "out", "number.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
