"""Q2657 to Q2673 put together: every share in beats for each x = R s^2 = 1, and the size s = sqrt(16 pi kappa) Planck lengths that gravity's strength then gives.

Reads out/even_K.json, out/exact.json, out/tremble.json, out/slide.json and section 9UD's bending/out/bend_thrown.json. Writes out/shares.json and out/shares.txt.

After the independent check (2026-12-28): the foams evened by 200 are read without the strongest bending, for with it the fits for walls and noise are poor (its point
T4); the springy wall of stiffness 6.25 is out, for on these foams a wall squeezed flat would give energy back (T10); light's sliding is worked by gs_slide.py on every kind."""
import json
import os

import gs_lib as gs
import numpy as np

say = gs.Say("shares.txt")
read = lambda p: json.load(open(p))
KINDS = [("as they fell", 0), ("evened, 10 moves", 10), ("evened, 60 moves", 60), ("evened, 200 moves", 200)]
even = {k: read(f"{gs.OUT}/even_{k}.json")["fits"] for _, k in KINDS}
for q in even[200].values():
    if "slope" in q:
        q.update(slope=q["slope_without_strongest"], slope_error=q["slope_without_strongest_error"], flat=q["flat_without_strongest"])
old = read(os.path.join(gs.HERE, "..", "bending", "out", "bend_thrown.json"))["fits"]
exact = read(f"{gs.OUT}/exact.json")
N, A1, X = gs.N, gs.A1, gs.planck
out = {}

say(f"N = {N:.4f} beats, Kelvin's walls {A1:.5f}, so a film of 1 N pulls with {N / A1:.4f} beats for each s^2")
say("\n1. THE WALLS (Q2657, Q2658)")
film = {}
for nm, k in KINDS:
    w = even[k]["walls"]
    film[k] = -w["slope"] / A1 * N
    say(f"  {nm:20s} walls {w['flat']:.4f}, less {-w['slope']:.4f} +- {w['slope_error']:.4f} for each x: {-100 * w['slope'] / w['flat']:.3f} per cent of itself, {-100 * w['slope'] / A1:.3f} of Kelvin's; "
        f"a film of f N: kappa = {film[k]:.4f} f; k of the hand estimate {1 / (2 * -w['slope'] / A1):.1f}")
more = dict(ball=exact["ball_of_kelvin"], chance=exact["chance_slope"] / A1)
by = {r["foam"]: r for r in exact["rows"]}
end = by["120 alike, closed"]
for q in ("Kelvin", "A15", "C15", "twelve walls"):
    more[q + " to the 120"] = (by[q]["walls"] - end["walls"]) / end["x"] / A1
more["soap without order to the 120"] = (2.665 - end["walls"]) / end["x"] / A1
for q, v in more.items():
    say(f"  {q:32s} {100 * v:.3f} per cent of Kelvin's, kappa = {N * v:.4f} f")
every = [film[k] / N for k in film] + list(more.values())
lo, hi = min(every), max(every)
say(f"  all: {100 * lo:.3f} to {100 * hi:.3f} per cent; kappa = {N * lo:.3f} to {N * hi:.3f} f; k = {1 / (2 * hi):.1f} to {1 / (2 * lo):.1f}")
for f in (0.85, 1.0, 7.0):
    say(f"  the film alone at {f} N: {X(N * lo * f):.2f} to {X(N * hi * f):.2f} Planck lengths; on foams without order {X(min(film.values()) * f):.2f} to {X(max(film.values()) * f):.2f}")
say(f"  the hand estimate with k = 1: {np.sqrt(8 * np.pi * N * .85):.1f} to {np.sqrt(8 * np.pi * N * 7):.1f}")
out["film"] = {str(k): v for k, v in film.items()}

say("\n2. LIGHT'S NOISE (Q2661)")
noise, springs, strong = {}, {}, {}
for nm, k in KINDS:
    f = old if k == 0 else even[k]
    a, b = f["noise, whole lines"], f["noise, tick 0.0" if k == 0 else "noise, springs"]
    noise[k], springs[k] = -a["slope"], -b["slope"]
    t = ""
    if k:
        strong[k] = -even[k]["noise, whole lines, charge 1/50"]["slope"]
        t = f"; whole lines at charge 1/50 {strong[k]:.3f} +- {even[k]['noise, whole lines, charge 1/50']['slope_error']:.3f}"
    say(f"  {nm:20s} noise {a['flat']:.3f}, kappa {noise[k]:.3f} +- {a['slope_error']:.3f} with whole lines: {X(noise[k]):.2f} Planck lengths; {springs[k]:.3f} +- {b['slope_error']:.3f} with springs: {X(springs[k]):.2f}{t}")
out["noise"] = {str(k): v for k, v in noise.items()}
out["springs"] = {str(k): v for k, v in springs.items()}

say("\n3. WALLS AND NOISE TOGETHER, LIGHT ALONE (Q2659, Q2660, Q2662, Q2663)")


def springy(k, stiff):
    """a springy wall set to rest at level nought on this very foam: c0 A + c1 A l + c2 A l^2, c2 = stiff N / 2 A1"""
    f = even[k]
    e0 = (old if k == 0 else f)["noise, whole lines"]["flat"]
    m = [f[q]["flat"] for q in ("walls", "walls x span", "walls x span^2")]
    d = [f[q]["slope"] for q in ("walls", "walls x span", "walls x span^2")]
    c2 = stiff * N / (2 * A1)
    c0, c1 = np.linalg.solve([[m[0], m[1]], [2 * m[0], 3 * m[1]]], [-e0 - c2 * m[2], e0 - 4 * c2 * m[2]])
    return -(c0 * d[0] + c1 * d[1] + c2 * d[2])


table = {}
for nm, k in KINDS:
    row = {"favorite size": (0.0, noise[k])}
    for f in (0.85, 1, 2, 4, 5, 7):
        row[f"film {f:g} N"] = (film[k] * f, noise[k] + film[k] * f)
    for s in (10, 19):
        q = springy(k, s)
        row[f"springy {s:g}"] = (q, noise[k] + q)
    table[k] = row
    say(f"  {nm}")
    for law, (pull, all_) in row.items():
        say(f"    {law:16s} the wall {pull:+.3f}, with the noise {all_:.3f} beats: {X(all_):6.2f} Planck lengths; the wall's part {100 * pull / all_:5.1f} per cent")
sizes = np.array([X(v[1]) for r in table.values() for v in r.values()])
with_springs = np.concatenate([sizes, [X(springs[k] + film[k] * f) for k in film for f in (0, .85, 7)]])
even_f = [noise[k] / film[k] for k in film]
say(f"  whole lines: {sizes.min():.2f} to {sizes.max():.2f} Planck lengths, a factor of {sizes.max() / sizes.min():.2f}; with springs too {with_springs.min():.2f} to {with_springs.max():.2f}, {with_springs.max() / with_springs.min():.2f}")
say(f"  noise and film give the same at f = {min(even_f):.1f} to {max(even_f):.1f}")
say("  a guide: from foams in good order in flat space to the foam of 120")
guide = []
for q in ("Kelvin", "A15", "C15", "twelve walls"):
    w = by[q]["whole"] if q != "twelve walls" else by[q]["finer"] + by["Kelvin"]["whole"] - by["Kelvin"]["finer"]
    a, b = (w - end["whole"]) / end["x"], more[q + " to the 120"] * N
    guide += [X(a + b * f) for f in (0, .85, 7)]
    say(f"    {q:14s} noise {a:.2f}, a film {b:.3f} f: {X(a):.1f} Planck lengths with a favorite size, {X(a + b * .85):.1f} to {X(a + b * 7):.1f} with films; the film's part at 7 N {100 * 7 * b / (a + 7 * b):.0f} per cent")
out["ordered_guide"] = [float(min(guide)), float(max(guide))]
# a plain wave shut in a ball with hard walls: on the unit closed space w^2 = (pi/r)^2 - 1, room pi (2r - sin 2r), so w falls by (2/15 + 1/pi^2)/2 r0^2, and r0^2 = (3/4 pi)^(2/3) x/6
shut = (2 / 15 + 1 / np.pi ** 2) / 2 * (3 / (4 * np.pi)) ** (2 / 3) / 6
say(f"  not counted above: if what a film seals in is a wave, it feels the bending too. In a ball with hard walls a plain wave loses {100 * shut:.3f} per cent of its rate for each x = 1; a film of f N shuts in (2f - 1) N: " +
    ", ".join(f"f = {f:g}: {(2 * f - 1) * N * shut:.2f} beats, evened by 60 {X(noise[60] + film[60] * f + (2 * f - 1) * N * shut):.1f} Planck lengths in place of {X(noise[60] + film[60] * f):.1f}" for f in (0.85, 2, 7)))
out["table"] = {str(k): {l: dict(wall=v[0], all=v[1], size=float(X(v[1]))) for l, v in r.items()} for k, r in table.items()}
out["light_alone"] = [float(sizes.min()), float(sizes.max())]
out["noise_alone"] = [float(X(min(noise.values()))), float(X(max(noise.values())))]
out["film_alone"] = [float(X(min(film.values()) * .85)), float(X(max(film.values()) * 7))]

say("\n4. WHAT ELSE RIDES ON THE WALLS (Q2664 to Q2666)")
for nm, k in KINDS:
    p = even[k]["plain wave"]
    say(f"  {nm:20s} a plain wave {p['flat']:.4f} beats, kappa {-p['slope']:.4f} +- {p['slope_error']:.4f}: {noise[k] / -p['slope']:.0f} times less than light")
tie = {k: even[k]["plain wave, mean of 1/rate"]["flat"] for _, k in KINDS}
say(f"  the Higgs's four waves with a tie xi: kappa shifts by -xi x (mean of 1/rate) = {min(tie.values()):.3f} to {max(tie.values()):.3f} xi; as much as light's whole share at |xi| = {min(noise[k] / tie[k] for k in tie):.1f} to {max(noise[k] / tie[k] for k in tie):.1f}; measured: under 2.6e15 (arXiv 1211.0281)")
twelve = {k: noise[k] + 11 * strong[k] for k in strong}
for k, v in twelve.items():
    say(f"  light and eleven kinds like it at charge 1/50, evened by {k}: {v:.1f} beats, {X(v):.1f} Planck lengths; all twelve at 1/137: {12 * noise[k]:.1f}, {X(12 * noise[k]):.1f}")
say(f"  as they fell, with the strengths of the independent check (1.63, 1.50, 1.37, 1.32 beats for 1/137, 1/71, 1/42, 1/36): 16.2 beats, {X(16.2):.1f} Planck lengths")
# one electron beside light: the independent check's share for each place of its row (sums2.py), by how strongly it steps
PLACE = {1.0: -0.0565, 0.5: -0.0145, 0.3: 0.001, 0.1: 0.011}
one = {(n, q): n * v for n in (14, 28) for q, v in PLACE.items()}
say("  one electron beside light, in the row that keeps its halves apart, by how strongly it steps (the check's shares for each place, sums2.py):")
for n in (14, 28):
    say(f"    {n} places: " + ", ".join(f"step {q:g}: {one[n, q]:+.2f} beats" for q in PLACE))
beside = [v[1] + w for r in table.values() for v in r.values() for w in one.values()]
say(f"    with every wall law and all four kinds of foam: {min(beside):.2f} to {max(beside):.2f} beats, so from the wrong sign to {X(max(beside)):.1f} Planck lengths; "
    f"evened by 60 with a favorite size {noise[60] + min(one.values()):.2f} to {noise[60] + max(one.values()):.2f} beats, up to {X(noise[60] + max(one.values())):.1f}")
out["with_electron"] = float(X(max(beside)))
say("  the independent check's sums for all known waves on the voxels (challenge-kinds/sums2.out): twelve kinds and 24 electrons that step with 0.1 to 1: on one place 14.8 to 16.6 beats, "
    f"{X(14.8):.1f} to {X(16.6):.1f} Planck lengths; in rows of 14 places -2.8 to 19.9; in rows of 28 -21.8 to 23.6")
say(f"  so from the wrong sign to {X(23.6):.1f} Planck lengths, by how an electron is put on the voxels")
walls = {k: [v[0] for v in table[k].values()] for k in table}
all12 = {**twelve, 0: 16.2}
got = [X(all12[k] + w) for k in all12 for w in walls[k]]
say(f"  so if all twelve force waves ride on the walls and nothing else counts, every wall law and all four kinds of foam give {min(got):.1f} to {max(got):.1f} Planck lengths; the wall's part is {100 * min(min(walls[k]) / (all12[k] + min(walls[k])) for k in all12):.0f} to {100 * max(max(walls[k]) / (all12[k] + max(walls[k])) for k in all12):.0f} per cent")
out["twelve"] = {str(k): float(X(v)) for k, v in twelve.items()}
out["twelve_laws"] = [float(min(got)), float(max(got))]
out["all_known"] = float(X(23.6))

say("\n5. THE VOXELS' OWN TREMBLING, A GUIDE")
if os.path.exists(f"{gs.OUT}/tremble.json"):
    tr = read(f"{gs.OUT}/tremble.json")
    span = []
    for law, v in tr.items():
        f = float(law.split()[2]) if law.startswith("sealed") else 0.0
        for tag, s in (("0.91", 1.0), ("12", (0.91 / 12) ** .5)):
            tot = noise[60] + film[60] * f + s * v["share"]
            span += [X(noise[k] + film[k] * f + s * v["share"]) for k in film]
            say(f"  {law:22s} inertia {tag:5s} share {s * v['share']:+.2f} +- {s * v['error']:.2f} (Kelvin to the 120 {s * v['share_exact']:+.2f}); with walls and noise (evened by 60) {tot:.2f} beats, {X(tot):.1f} Planck lengths in place of {X(noise[60] + film[60] * f):.1f}")
    out["with_trembling"] = [float(min(span)), float(max(span))]
    say(f"  on all four kinds of foam, with the share as it is on the ones evened by 60: {min(span):.1f} to {max(span):.1f} Planck lengths")

say("\n6. GRAVITY'S OTHER TWO TERMS (Q2668, Q2669)")
mine = read(f"{gs.OUT}/slide.json")
slide = {0: 3.34, **{int(k): v["sliding"] for k, v in mine.items()}}          # light's noise, voxels carried along evenly: section 9UD as they fell, gs_slide.py the others
for k, v in sorted(mine.items(), key=lambda q: int(q[0])):
    there = {"10": 1.956, "20": 1.666, "35": 1.424, "60": 1.173, "200": 0.900}
    say(f"  light's noise, sliding, on {v['foams']} foams evened by {k}: {v['sliding']:.3f} +- {v['error']:.3f}; the independent check had {there[k]}")
for nm, k in KINDS:
    s = 0.2 * N / A1 * even[k]["slide of a film"]["flat"]
    say(f"  {nm:20s} a film pays {s:.3f} f for sliding, {film[k]:.3f} f for bending, bending over sliding {film[k] / s:.2f}; with light's noise (sliding {slide[k]:.2f}) " +
        ", ".join(f"f = {f:g}: {(noise[k] + film[k] * f) / (slide[k] + s * f):.2f}" for f in (0, .85, 7)) + "; pace of gravity's waves over light's " +
        " to ".join(f"{np.sqrt((noise[k] + film[k] * f) / (slide[k] + s * f)):.2f}" for f in (0, 7)))
say("  if gravity's waves are to keep light's pace, bending has to equal sliding, and that asks for a film of")
for nm, k in KINDS:
    s = 0.2 * N / A1 * even[k]["slide of a film"]["flat"]
    up, down = noise[k] - slide[k], s - film[k]
    f = up / down if down else np.inf
    db = (even[k] if k else old)["noise, whole lines"]["slope_error"]
    de = even[k]["walls"]["slope_error"] / A1 * N
    t = f"{f:.0f} N, {X(noise[k] + film[k] * f):.1f} Planck lengths" if 0 < f < 1e4 else "none, at any pull"
    say(f"    {nm:20s} {t} (missing without a film {up:+.3f} +- {db:.3f}, each N of film gives back {down:+.4f} +- {de:.4f})")
X_, L_ = gs.hd.bcc(3)
F = gs.bd.Flat(X_ + 1e-7 * np.random.default_rng(2).standard_normal(X_.shape) + 0.1)
s = 0.2 * N / A1 * gs.around(F.raw).sum() / F.n
say(f"  Kelvin's foam: a film pays {s:.4f} f for sliding (by formula 0.2 x {N / A1:.4f} x 0.19018 = {0.2 * N / A1 * 0.19018:.4f})")

say("\n7. AT THE SIZE WE QUOTE (Q2673)")
want = (1e-31 / gs.LP) ** 2 / (16 * np.pi)
ks = [v[1] for r in table.values() for v in r.values()]
say(f"  1e-31 m is {1e-31 / gs.LP:.0f} Planck lengths and would take kappa = {want:.3e}; walls and light's noise give {min(ks):.2f} to {max(ks):.2f}, {1e6 * min(ks) / want:.2f} to {1e6 * max(ks) / want:.2f} millionths")
say(f"  so gravity from them alone would be {want / max(ks):.2g} to {want / min(ks):.2g} times too strong there")
s = X(noise[60] + film[60]) * gs.LP
say(f"  a voxel at {s / gs.LP:.2f} Planck lengths ({s:.3e} m): beat {gs.HBAR * gs.C / s:.4g} J, light's noise on evened foams {even[60]['noise, whole lines']['flat'] * gs.HBAR * gs.C / s:.4g} J, a film of 1 N {even[60]['walls']['flat'] / A1 * N * gs.HBAR * gs.C / s:.4g} J")

say("\n8. WHAT A VOXEL OF THAT SIZE FEELS OF THE LIST (Q2667)")
beat = gs.HBAR * gs.C / (10 * gs.LP)
ev = 1.602176634e-19
for nm, e in (("the electron's weight", 0.51099895e6), ("the heaviest particle's weight, the top quark", 172.6e9), ("the bias", 174.1e9)):
    say(f"  {nm}: {e * ev / beat:.1e} of a beat at 10 Planck lengths")
say(f"  dark energy's level: {5.25e-10 * (10 * gs.LP) ** 3 / beat:.1e} of a beat a voxel")
for nm, k in KINDS:
    say(f"  {nm:20s} 1/137 by way of whole lines: kappa {springs[k]:.3f} without, {noise[k]:.3f} with, {100 * (1 - noise[k] / springs[k]):.0f} per cent less; the size {100 * (1 - (noise[k] / springs[k]) ** .5):.0f} per cent less")
json.dump(out, open(f"{gs.OUT}/shares.json", "w"), indent=1)
say.keep()
