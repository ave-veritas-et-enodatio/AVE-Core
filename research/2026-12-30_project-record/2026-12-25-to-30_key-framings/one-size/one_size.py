"""Test 10, "one voxel size for gravity and the hardest cosmic rays": its simple numbers worked again. By hand, no library.
python3 -I one_size.py     (runs at once)
b: how far light falls behind at short waves, pace = c (1 - b (k s)^2) for a wave of wave number k on voxels of width s. Here it is taken from the thread."""
from math import pi, sqrt

HBARC, EV, PLANCK = 3.16152677e-26, 1.602176634e-19, 1.616255e-35        # J m, J, m
E, NUCLEON, IRON = 3.2e20, 0.9383e9, 56                                  # the hardest cosmic ray, eV
WIDE = 3.5e-29


def told(text, here, there):
    print(f"   {text}: {here}   (thread: {there})")


print("1. Gravity's end: a slide between voxels costs 2.97 (their number), gravity's own term is s^2/16 pi with s in Planck lengths")
told("all three terms alike", f"{sqrt(2.97 * 16 * pi):.1f}", 12.2)
told("only bending matched, growth against pull 1.011 +- 0.018, two errors", f"{sqrt(2.97 * 16 * pi / (0.011 + 2 * 0.018)):.0f}", 56)
told("only bending matched, the closest limit, 0.0035", f"{sqrt(2.97 * 16 * pi / 0.0035):.0f}", 206)

print("2. The ray's end, where light falls behind. A particle of weight m gives off light of a share x of its energy once b (x E s)^2 > (m/E)^2 / 2(1-x); easiest at x = 2/3")
def widest(b, share=1.0, nucleons=1, energy=E):
    """In Planck lengths. A nucleon in a nucleus carries share x energy / nucleons."""
    e = share * energy / nucleons
    return NUCLEON * EV * HBARC / (sqrt(2 * b) * (2 / 3) * sqrt(1 / 3) * (e * EV) ** 2) / PLANCK
told("proton, b = 0.048, 0.0266 (voxels at rest) and 0.0065", ", ".join(f"{widest(b):.4f}" for b in (0.048, 0.0266, 0.0065)), "0.0009 to 0.0026")
told("iron, each nucleon with its even share", ", ".join(f"{widest(b, nucleons=IRON):.1f}" for b in (0.048, 0.0266, 0.0065)), "its kindest reading, with nucleons that carry more now and then, 2.6")
told("so that reading's nucleon carries", f"{sqrt(widest(0.0065, nucleons=IRON) / 2.6):.2f} times its even share", "-")
told("one error less energy, 2.26e20", f"{2.6 * (3.2 / 2.26) ** 2:.1f}", 5.1)
told("at 1e20 eV", f"{0.34 * 3.2 ** 2:.1f} to {2.6 * 3.2 ** 2:.0f}", "3.4 to 26")
print(f"   the gap to gravity's 12.2: {12.2 / 2.6:.1f} times at the kindest, {12.2 / 0.34:.0f} at the strictest; to the ray one error lower {12.2 / 5.1:.1f}")

print("3. By hand: how close to nought the slowing has to be brought, so that the ray allows gravity's least width (the width goes with 1/sqrt b)")
kind, strict = 2.6 * sqrt(0.0065 / 0.0266), 0.34 * sqrt(0.048 / 0.0266)
for s, said in ((12.2, "94 to 730"), (56, "2,000 to 16,000"), (206, "27,000 to 210,000")):
    told(f"iron, {s} Planck lengths, 1 part in", f"{(s / kind) ** 2:,.0f} to {(s / strict) ** 2:,.0f}", said)
told("proton, 12.2 Planck lengths, 1 part in", f"{(12.2 / widest(0.0266)) ** 2:.1e}", "100 million")
told("iron, the widest voxel, 1 part in", f"{(WIDE / PLANCK / kind) ** 2:.1e}, {WIDE / PLANCK / 1e6:.2f} million Planck lengths", "3e12, 2.2 million")

print("4. Where light runs ahead: the widths go with 1/sqrt |b| again")
told("iron breaks up, b = -0.04, -0.125, -0.216", ", ".join(f"{28 * sqrt(0.04 / b):.0f}" for b in (0.04, 0.125, 0.216)), "28, 16, 12")
told("light of 3.7 PeV splits, b = -0.01, -0.04, -0.125", ", ".join(f"{500 * sqrt(0.01 / b):.0f}" for b in (0.01, 0.04, 0.125)), "500, 250, 140")

print("5. The trembling: each voxel a mass on a spring of 95 beats/s^2, with 0.9 to 3 beats/c^2 of inertia, in three directions")
for mass, sway, rate in ((0.9, 0.23, 10.3), (3, 0.17, 5.6)):
    w = sqrt(95 / mass)
    beats = 1.5 * w
    told(f"inertia {mass}", f"{w:.1f} c/s, sways {sqrt(1 / (2 * sqrt(95 * mass))):.2f} of a width each way, holds {beats:.1f} beats, {beats * HBARC / WIDE:,.0f} J at the widest voxel,"
         f" {beats * HBARC / (12.2 * PLANCK):.1e} J at 12.2 Planck lengths", f"{rate}, {sway}, {'13,900 J, 2.5e9 J' if mass < 1 else '7,600 J, 1.3e9 J'}")

print("6. Energy")
told("the ray brings", f"{E * EV:.0f} J", 51)
told("it keeps 19 to 46 percent", f"{0.19 * E * EV:.0f} to {0.46 * E * EV:.0f} J, so {0.54 * E * EV:.0f} to {0.81 * E * EV:.0f} J go off as light", "10 to 23, 28 to 41")
