"""Who pays, and what else hangs on it. An open row of 28 places at the pull that fits the trial, and the endless one.
  gain        what a row wins by making its arrow: the squares it pays, the levels' gain, for a voxel and one kind of wave
  ends        what the two light halves cost
  sheets      a border between a region with the arrow up and one with it down (textbook formula for a two-way latch, from the answer at long wavelengths)
  own tie     how the weight that the row leaks swings with a place's own tie
Writes out/ledger.json."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "4")
import numpy as np                                                                                            # noqa: E402

import sb_open as so                                                                                          # noqa: E402
import sb_row as sb                                                                                           # noqa: E402
import sb_steps as ss                                                                                         # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
HBARC = 3.16152677e-26                                                        # J m
SPACING = 3.5e-29                                                             # m, the widest voxel on four ports
BEAT = HBARC / SPACING


def parts(x, N, U, given, grid):
    z = x.reshape(2, -1)
    squares = float(((z - given)**2).sum() / U)
    return squares, sb.levels(*grid, z[0], z[1], traffic=False)


def main():
    U, a0, _, arrow_from = so.fit()
    grid, N, out = sb.waves(16), 28, dict(beat_J=BEAT, beat_GeV=BEAT / 1.602176634e-10)
    print(f"a beat at {SPACING} m: {BEAT:.0f} J, {out['beat_GeV']:.2e} GeV")
    E1, arrow, _ = sb.downhill(N, U, a0, grid, np.concatenate([np.full(N - 1, sb.A), np.full(N - 1, sb.B)]))
    E0, plain, _ = sb.downhill(N, U, a0, grid, np.full(2 * (N - 1), sb.REACH / 2))                           # alike stays alike all the way down
    assert np.abs(plain[:N - 1] - plain[N - 1:]).max() < 1e-9
    (q1, l1), (q0, l0) = parts(arrow, N, U, a0, grid), parts(plain, N, U, a0, grid)
    out["row of 28"] = dict(gain=E0 - E1, squares_more=q1 - q0, levels_win=l0 - l1, squares=q1, levels=l1)
    print(f"row of 28, one kind, one voxel: the arrow costs {q1 - q0:.5f} beats in squares, the levels win {l0 - l1:.5f}, net {E0 - E1:.5f} beats = {(E0 - E1) * BEAT:.1f} J")
    print(f"   in all: squares {q1:.4f} beats, filled levels {l1:.3f} beats, {l1 / N:.4f} a place = {-l1 / N * BEAT:.0f} J a place")

    S, T, w = grid
    s, d = sb.REACH, sb.A - sb.B
    a, b = arrow.reshape(2, -1)
    # the two ends: this row against one of 56 and 27 more places of the same middle
    E2 = sb.downhill(56, U, a0, grid, np.concatenate([np.full(55, sb.A), np.full(55, sb.B)]))[0]
    each = (E2 - E1) / 28
    plain2 = sb.downhill(56, U, a0, grid, np.full(110, s / 2))[0]
    out["both ends"] = dict(arrow=E1 - 28 * each, plain=E0 - 28 * (plain2 - E0) / 28, place=each)
    print(f"both ends together cost {E1 - 28 * each:.4f} beats with the arrow, {E0 - (plain2 - E0):.4f} without")

    r = [ss.answer((np.array([2 * np.pi * n / 32, 0, 0]), 0.0, 32, 24))["arrow"] for n in (0, 1, 2)]
    q = 2 * np.pi * np.array([0, 1, 2]) / 32
    c = 2 * (r[0] - r[1]) / q[1]**2 / 2
    excess, gain = r[0] - 1 / U, (E0 - E1) / N
    width = float(np.sqrt(c / excess))
    even = 0.000281                                                           # gain a place in the middle of the row, sb_rivals.py
    even = json.load(open(os.path.join(HERE, "out", "rivals.json")))["0.0"]["1 plain"][0]["gain"]
    sheet = 8 * np.sqrt(2) / 3 * even * width                                 # beats for a voxel face, a place and a kind
    face = sheet * N * 24 * BEAT / SPACING**2
    allowed = 1.602176634e-13**3 / HBARC**2                                   # 1 MeV^3
    out["sheet"] = dict(answers=r, width=width, beats=sheet, J_m2=face, allowed_J_m2=allowed)
    print(f"a border between up and down is {width:.2f} spacings wide and costs {sheet:.5f} beats for a face, a place and a kind; for 28 places and 24 kinds {face:.1e} J/m2; "
          f"the sky allows some {allowed:.0e} (1 MeV cubed)")

    m = np.linspace(-s, s, 4001)[1:-1]
    low = np.array([sb.low(a, b, x)[0][0] for x in m])
    det = np.array([np.linalg.slogdet(sb.table(np.zeros(1), a, b, x)[0])[0] for x in m])
    turns = int((np.diff(det) != 0).sum())
    out["own tie"] = dict(sign_changes=turns, at_nought=float(low[len(m) // 2]), largest=float(low.max()))
    print(f"moving every place's own tie through the reach takes the leaked weight through nought {turns} times; it is {low[len(m) // 2]:.2e} beats at nought, {low[abs(m) < .5].max():.1e} at most within half a beat")
    json.dump(out, open(os.path.join(HERE, "out", "ledger.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
