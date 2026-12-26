"""Energy in, stored and out, for each gap and for a voxel, and what a way around the snap would give. Joules at 3.5e-29 m.
Added after the lines were fixed: the ladder with rails. If the like coils of neighboring places are tied with strength K and that tie may have a phase, which phase do the filled levels choose? And what if the step itself may turn as well?
Writes out/ledger.json."""
import json

import sn_row as sn
from sn_row import np, sb

import sn_hold as hold

GRID = sb.waves(24)


def main():
    c, x, J, out = sn.C, sn.LEAN, sn.BEAT, {}
    even = sn.slopes(GRID, 2 * c, 0.0)
    E = lambda y, f=1.0: sn.lean(GRID, c, y, f)[0]                            # noqa: E731
    # coils that slide, bell-shaped law, the net's own contact tie
    L = np.log(sn.OWN / c)
    f = np.exp(-x * x / (4 * L))
    steps = even[0] - sn.slopes(GRID, 2 * c * f * np.cosh(x), 2 * c * f * np.sinh(x), 1.0)[0]
    both = even[0] - sn.slopes(GRID, 2 * c * f * np.cosh(x), 2 * c * f * np.sinh(x), f)[0]
    out["slide"] = dict(steps=steps, own=both - steps, net=both)
    print(f"coils slid to the trial's steps, for a place: the steps' share of the levels gives {steps:+.4f} beats, {steps * J:+.1f} J; the own ties take {both - steps:+.4f}, {(both - steps) * J:+.1f} J; "
          f"left {both:+.4f}, {both * J:+.1f} J, which somebody would have to pay")
    # a core
    give = even[0] - E(x)
    beta, F0 = 3.0078, c * even[2]
    push = 2 * F0 / beta * (np.cosh(beta * x) - 1)
    out["core"] = dict(give=give, push=push, out=give - push)
    print(f"a core leaning to the trial's steps, for a gap: levels give {give:.4f} beats, {give * J:.1f} J; a push that falls {beta:.2f} times as fast stores {push:.4f}, {push * J:.1f} J; out {give - push:.4f}, {(give - push) * J:.1f} J")
    n = 15
    piece = [sb.levels(*GRID, c * np.exp(y), c * np.exp(-y), traffic=False) for y in (np.zeros(n - 1), np.full(n - 1, x))]
    vox = 2 * (piece[0] - piece[1])
    out["voxel"] = dict(give=vox, hard_stop_out=vox, push_out=vox - 28 * push)
    print(f"a voxel, one kind, two pieces of 15: levels give {vox:.3f} beats, {vox * J:.0f} J; with nothing but hard stops all of it goes out; with that push {28 * push:.3f} are stored, {28 * push * J:.0f} J, and {vox - 28 * push:+.3f} go out, {(vox - 28 * push) * J:+.0f} J")
    press = sn.lean(GRID, c, x)[1]
    out["press"] = press
    print(f"the levels press on a hard stop with {press:.4f} beats for each unit of lean, {press * J:.0f} J; one per cent of its place costs {press * x * 0.01 * J:.2f} J")
    # rails
    s, d = sb.REACH, sb.A - sb.B
    rows = []
    for t in (0, 15, 30, 45, 60, 75, 90):
        e = sn.slopes(GRID, s, d * np.sin(np.radians(t)))[0]                  # the rest, d cos t cos q, adds to both levels alike and to nought over a row
        rows.append([t, e])
    out["rails"] = rows
    print("ladder with rails as strong as the trial's arrow: energy a place against rails without a phase, by phase in degrees: " + ", ".join(f"{t}: {e - rows[0][1]:+.4f}" for t, e in rows) +
          f"; a quarter turn gives {(rows[0][1] - rows[-1][1]) * J:.1f} J a place")
    # and if the whole step may turn its phase against the own ties, or only its even part (the rival of sb_rivals.py)
    S, T, w = GRID
    q = 2 * np.pi * (np.arange(96) + 0.5) / 96
    turned = lambda even, arrow: -2 * float(w @ np.sqrt(S[:, None] + np.abs(T[:, None] - s * np.cos(q) * np.exp(1j * even) + 1j * d * np.sin(q) * np.exp(1j * arrow))**2).mean(axis=1))  # noqa: E731
    out["turned"] = dict(whole=turned(np.pi / 2, np.pi / 2) - turned(0, 0), even=turned(np.pi / 2, 0) - turned(0, 0))
    print(f"if the whole step can turn as well it goes a quarter turn from the own ties, {out['turned']['whole']:+.4f} beats a place; if its even part turns by itself, {out['turned']['even']:+.4f}: the light halves are gone")
    # how firmly light would hold a coil or a core, if it held it as it holds a voxel (section 9DU: 450 beats for each spacing squared, corrected there from 570)
    for name, k in (("two combs, half the slide each", 450 / 4), ("a core", 450 / 2)):
        print(f"if light held {name} as it holds a voxel: the lean still pays if a tie falls to 1/e within {np.sqrt(0.2078 / k):.4f} of a voxel's spacing")
    json.dump(out, open(sn.os.path.join(sn.HERE, "out", "ledger.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
