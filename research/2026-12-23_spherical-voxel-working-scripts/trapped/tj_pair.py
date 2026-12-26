"""Two half turns at a distance, and the sizes that go into the ledger. Lines Q2249 (first clause), Q2254 and the figures of Q2248 and Q2255.

pair        a coat plus, minus, plus on an endless line, the minus stretch L depths long. A level that both walls trap has to die out on both sides. The
            small level is found from what is left over, not from a difference of large numbers. Second way: plane waves in a closed box.
ladder      the row at rest taken apart: two ladders of single waves with a strong and a weak tie in turn; which of them has a level at its ends.
cut         added after the lines were worked: a row whose middle step is weakened, as it is where only the coat of 174 GeV can join a piece that wears the weak
            label to one that does not. How many light levels are there, and how heavy? At rest, one spin.
hand        added after: a flip at every wall, the wave that runs across them, its spin along its way. How much more right than left is it? That is held against
            its speed.
sizes       plain arithmetic in SI units.
Writes out/pair.json."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "2")
import numpy as np                                                                                            # noqa: E402
from scipy.optimize import brentq                                                                             # noqa: E402

import tj_row as tr                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
X, Z = np.array([[0, 1], [1, 0]], complex), np.diag([1, -1]).astype(complex)
HBAR, C, E0 = 1.054571817e-34, 299792458.0, 1.602176634e-19
dB = lambda x: float(20 * np.log10(x))


def shared(L):
    """H = Z p + X m(z), m = 1, -1 (length L), 1. In the middle stretch the wave is A e^(-kz) + B e^(kz); both edges together: E^2 = e^(-2kL)"""
    def miss(E):                                                              # carried through by hand, wave by wave
        k = np.sqrt(1 - E * E)
        out = lambda m, s: np.array([m, E - 1j * s * k])                      # the wave e^(s k z): (E - Z p) v = m X v with p = -i s k
        v = out(1, 1)                                                         # grows toward the first wall from the left
        a, b = np.linalg.solve(np.stack([out(-1, 1), out(-1, -1)], axis=1), v)
        w = a * np.exp(k * L) * out(-1, 1) + b * np.exp(-k * L) * out(-1, -1)
        last = out(1, -1)
        return (w[0] * last[1] - w[1] * last[0]) / np.exp(k * L)
    f = lambda E: miss(E)
    grid = np.exp(-L) * np.geomspace(0.3, 3, 400)
    grid = grid[grid < 1]
    g = np.array([f(E) for E in grid])
    turn = np.exp(-1j * np.angle(g[np.argmax(abs(g))]))
    r = (g * turn).real
    i = int(np.where(np.sign(r[1:]) != np.sign(r[:-1]))[0][0])
    return float(brentq(lambda E: (f(E) * turn).real, grid[i], grid[i + 1], xtol=1e-18, rtol=1e-14)), float(np.max(abs((g * turn).imag)) / np.max(abs(r)))


def on_waves(L, count=500, soft=0.02):
    """The same on plane waves, the box twice as long as needed, the other two walls far off"""
    box = 2 * (L + 30.0)
    n = np.arange(-count, count + 1)
    z = np.arange(8 * count) * box / (8 * count)
    zone = lambda c: np.tanh((z - c + L / 2) / soft) - np.tanh((z - c - L / 2) / soft)
    m = 1 - zone(box / 4) - zone(3 * box / 4)
    F = (np.fft.fft(m) / len(z))[(n[:, None] - n[None, :]) % len(z)]
    e = np.linalg.eigvalsh(np.kron(np.diag(2 * np.pi * n / box), Z) + np.kron(F, X))
    return float(np.min(abs(e)))


def ladder(N=28):
    W = tr.steps(N)
    left = lambda n: ("L", n)
    seen, out = set(), []
    for start in (("L", 1), ("R", 1)):
        chain, ties, now = [start], [], start
        while True:
            side, n = now
            nxt = None
            for m in (n + 1,):
                if m <= N:
                    t = W[n - 1, m - 1] if side == "L" else W[m - 1, n - 1]
                    nxt, tie = (("R" if side == "L" else "L", m), float(-t.real))
            if nxt is None:
                break
            chain.append(nxt)
            ties.append(tie)
            now = nxt
        h = -np.diag(ties, 1) - np.diag(ties, -1)
        e = np.sort(abs(np.linalg.eigvalsh(h)))
        out.append(dict(begins=start[0] + "1", ends=chain[-1][0] + str(chain[-1][1]), first_ties=ties[:3], last_tie=ties[-1], two_least_levels=[float(x) for x in e[:2]],
                        next_level=float(e[2])))
    return out


def cut():
    """Two pieces of n waves each, the two steps between them scaled by `joint`. Light levels: the lowest two of the row's table"""
    out = []
    for n in (14, 15):
        for joint in (1.0, 0.3, 0.1, 1e-2, 1e-3, 1e-4, 1e-6):
            W = tr.steps(2 * n)
            W[n - 1, n] *= joint
            W[n, n - 1] *= joint
            low = np.linalg.svd(W, compute_uv=False)[::-1][:3]
            out.append(dict(waves_a_piece=n, joint=joint, lowest=float(low[0]), second=float(low[1]), third=float(low[2]),
                            lowest_over_joint_dB=dB(joint * tr.REACH / low[0]), second_over_joint=float(low[1] / (joint * tr.REACH))))
    return out


def hand(count=300):
    """(right, left) on plane waves; the tie is +1 and -1 on alternate stretches of length x; one period is two stretches"""
    out = []
    for x in (0.01, 0.1, 0.5, 1.0, 2.0, 4.0):
        box = 2 * x
        n = np.arange(-count, count + 1)
        d = n[:, None] - n[None, :]
        F = np.where(d % 2 != 0, 2 / (1j * np.pi * np.where(d == 0, 1, d)), 0)  # Fourier numbers of a square wave
        def low(k):
            e, V = np.linalg.eigh(np.kron(np.diag(2 * np.pi * n / box + k), Z) + np.kron(F, X))
            i = int(np.argmin(np.where(e > 0, e, np.inf)))
            return e[i], V[:, i].reshape(len(n), 2)
        k = 1e-3 / box
        e, v = low(k)
        out.append(dict(x=x, speed=float((low(1.001 * k)[0] - low(0.999 * k)[0]) / (0.002 * k)), right_less_left=float((abs(v[:, 0])**2).sum() - (abs(v[:, 1])**2).sum()),
                        formula=float(x / np.sinh(x))))
    return out


def main():
    res = dict(pair=[], sizes={})
    for L in (1, 2, 4, 6, 8, 12, 16, 20):
        E, stray = shared(L)
        own = np.exp(-np.sqrt(1 - E * E) * L)
        res["pair"].append(dict(depths=L, level=E, formula=float(own), off=float(E / own - 1), plain=float(np.exp(-L)), dB=dB(E), stray=stray,
                                on_waves=on_waves(L) if L in (1, 2, 4, 6) else None))
        print("two half turns %2d depths apart: level %.6e of the coat (%.1f dB), exp(-kL) %.6e, on waves %s" % (L, E, dB(E), own, res["pair"][-1]["on_waves"]))
    res["dB_a_depth"] = (dB(res["pair"][-2]["level"]) - dB(res["pair"][-1]["level"])) / 4
    res["ladder"] = ladder()
    print("a depth further apart: %.2f dB" % res["dB_a_depth"])
    for r in res["ladder"]:
        print("ladder", r)

    res["hand"] = hand()
    for r in res["hand"]:
        print("a flip at every wall, x %.2f: speed %.5f, right less left %.5f, x/sinh x %.5f" % (r["x"], r["speed"], r["right_less_left"], r["formula"]))
    res["cut"] = cut()
    for r in res["cut"]:
        print("cut row, %d waves a piece, joint %.0e: lowest %.2e (%.1f dB under the joint), second %.2e (%.3f of the joint), next %.3f beats" % (
            r["waves_a_piece"], r["joint"], r["lowest"], r["lowest_over_joint_dB"], r["second"], r["second_over_joint"], r["third"]))
    hc, coat, rest = HBAR * C, 174.1e9 * E0, 510998.95 * E0
    s = res["sizes"]
    s["trap_depth_m_174GeV"] = hc / coat
    s["rms_width_m"] = hc / coat / np.sqrt(2)                                 # of exp(-|z|/depth) squared
    s["coat_needed_GeV_for_2.8e-19_m"] = hc / (2.8e-19 * np.sqrt(2)) / E0 / 1e9
    s["part_sent_back"] = rest / coat
    s["part_sent_back_dB"] = dB(coat / rest)
    s["power_sent_back"] = (rest / coat)**2
    for d in (3.5e-29, 1e-31, 1.616e-35):
        beat = hc / d
        x = d * coat / hc
        s["voxel %.3g m" % d] = dict(beat_J=beat, walls_in_a_depth=1 / x, short_of_light=x * x / 6, dB_at_every_wall=dB(beat / rest), ends_cost_J=0.0524 * beat,
                                     trapped_wave_as_fast_as_light=bool(x * x / 6 < 3.7e-20))
    s["x_allowed_by_speed"] = float(np.sqrt(6 * 3.7e-20))
    s["walls_at_least"] = 1 / s["x_allowed_by_speed"]
    s["row_steps_weak_over_strong"] = tr.B / tr.A
    s["dB_a_wave"] = dB(tr.A / tr.B) / 2
    s["waves_for_the_weight_by_the_rate"] = s["part_sent_back_dB"] / s["dB_a_wave"]
    s["waves_without_the_coat_3.5e-29_m"] = dB(hc / 3.5e-29 / rest) / s["dB_a_wave"]
    s["halfway_level_of_lab_contact_dB_0.994"] = dB(1 / np.sqrt(1 - 0.994))
    s["lab_coat_aluminium_eV"] = 1.8e-4                                        # and for a contact that lets 0.994 through, in eV:
    s["lab_half_turn_costs_eV"], s["lab_trapped_electron_adds_eV"] = 1.8e-4 * (1 - np.sqrt(0.006)), 1.8e-4 * np.sqrt(0.006)
    s["own_leak_of_14_waves_GeV_at_3.5e-29_m"] = float(np.linalg.svd(tr.steps(14), compute_uv=False)[-1]) * hc / 3.5e-29 / E0 / 1e9
    print(json.dumps(s, indent=1))
    json.dump(res, open(os.path.join(HERE, "out", "pair.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
