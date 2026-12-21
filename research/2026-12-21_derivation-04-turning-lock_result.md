# Derivation 4 — existence of a turning lock: a time-periodic pattern that does not leak — RESULT (paper part): OPEN, NEEDS A RUN; one exact confined vibration found

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Algebra on paper, one-dimensional
quadrature, and linear algebra (wave-vector matrices of 36 by 24; one real-space check on a
block of 512 spheres). No engine code, no time-stepped simulation, no KB or manuscript edit,
no claim minted, no matrix row, no status changed.

Prereg-file: research/2026-12-21_derivation-04-turning-lock_prereg.md
Prereg-commit: a1169abcf07ae38e3e7578b4629a14773e314e69

**What this is.** The result of the paper part of derivation 4 of the program in
`research/2026-12-21_spherical-voxel-derivation-program_note.md`. The claim, model, method and
pass tests were committed before anything was computed (commit `a1169ab`). Nothing in the
frozen part was changed afterwards. Read-outs that the frozen part did not list are marked
"extra".

**Standing.** As in the frozen note: the provisional medium *Grant* chose, with its three
open debts; derivations 1 to 3 did not pass on it.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch. Everything computed here is mine and has not been checked by anyone else.

---

## 0. One screen

1. **Outcome by the frozen rule: OPEN, NEEDS A RUN.** A turning sphere meets the two tests
   that can be checked with its neighbours held. Whether it survives with every sphere free
   cannot be decided on paper.
2. **A surprise, and my frozen expectation E1 was wrong: the medium does hold an exact
   confined vibration.** Eight of its 24 frequency branches are flat: four at
   $\omega^2 = \tfrac14 k_t d^2/I$ and four at $\tfrac12 k_t d^2/I$, at every wave vector.
   In terms of the speed of light of derivation 1 these are $\omega = 2c/d$ and
   $2\sqrt2\,c/d$ exactly.
3. **What it is.** Ten spheres in a closed ring, the shortest closed loop the net has. Each
   rocks about the contact that points out of the ring. Because twist about a contact is
   free, nothing is passed outward: the push on every sphere outside the ring is zero. In
   the rolling reading, which is exactly linear, this is an exact solution at any amplitude:
   periodic in time, confined to ten spheres, and it does not leak.
4. **What it is not.** It rocks to and fro; it does not turn. Its total angular momentum is
   zero at every instant. And its amplitude is free, so its energy is not fixed: the medium
   sets its frequency, not its mass.
5. **A swinging sphere leaks.** Its frequency is at most $0.866\sqrt{k_t d^2/I}$, inside the
   band of travelling waves, which runs without a gap from zero to
   $\omega_{max} = \sqrt{8/7}\,\sqrt{k_t d^2/I} = 4.28\,c/d$.
6. **A turning sphere need not.** With marked points, one sphere going round about the axis
   normal to its contacts is exactly a pendulum going over the top. Turning faster than
   $\omega_{max}$, every frequency in its push on its neighbours lies above the band. The
   least energy for that is $1.64\,k_t d^2$ (full spring) or $0.78\,k_t d^2$ (slide-only
   spring), that is 26 or 12.5 times $Ic^2/d^2$. Above that the rate is free.
7. **So, as stated in advance:** of the single-sphere motions, the ones that do not leak at
   first order are the ones that make whole turns, and there is a least energy for it. That
   is not yet one mass.
8. **What a run would decide.** Whether the turning sphere holds together with every sphere
   free, whether it tips over, and whether the ring vibration survives at large amplitude
   with marked points. That is a time-stepped calculation and needs Grant's GO.

---

## 1. What was run

Paper algebra for step (b). Two small scripts, in the appendix exactly as run: `d4.py` (the
24 branches on 5299 wave vectors; the single sphere with neighbours held, checked against
the closed forms; swinging and turning by quadrature; the leak condition) and `d4b.py`
(extra: the count of flat branches, the highest frequency, and a real-space check on a block
of $4^3$ cubic cells, 512 spheres, that the flat branches are vibrations of single
ten-sphere rings). Units: $d = k_t = I = 1$. With $c^2 = k_t d^4/16I$ from derivation 1,
$\sqrt{k_t d^2/I} = 4c/d$ and $k_t d^2 = 16\,Ic^2/d^2$.

## 2. The frozen tests, one by one

- Frozen (K1): "K1 exists: an exact solution of the full equations with every sphere free, periodic in time" **C0: holds** in the rolling reading (§3). **C1, C2: not decided**; they are exact only with neighbours held.
- Frozen (K2): "K2 confined: its energy is finite and held within a finite region" **C0: holds**, ten spheres. **C1, C2: not decided.**
- Frozen (K3): "K3 does not leak: no multiple of its frequency equals a frequency of a travelling wave of the medium, or its coupling to those waves vanishes exactly" **C0: holds**, the coupling vanishes exactly. **C1: fails** at first order. **C2: holds at first order** when it turns faster than $\omega_{max}$ (§5).
- Frozen (K4): "K4 turns: it carries angular momentum, which reverses when time is reversed" **C0: fails**: zero total angular momentum at every instant. **C1: fails**, it swings. **C2: holds**, mean angular momentum $I\Omega$.
- Frozen (K5): "K5 one energy: its energy is a fixed multiple of k_t d^2, with no free amplitude" **Fails for all three.** C0: any amplitude. C2: any rate above the threshold.
- Frozen (overall): "PASS if K1 to K5 hold for one candidate with no added law, shown on paper; OPEN, NEEDS A RUN if a candidate meets K3 and K4 with its neighbours held and K1 and K2 cannot be decided without integrating the full equations in time; FAIL if no candidate meets K3 with its neighbours held" **OPEN, NEEDS A RUN**, on C2. No candidate meets all five.

## 3. Step (a): the medium's frequencies, and the confined vibration (C0)

### 3.1 The branches

| Read-out | Found ($\omega^2$ in units $k_t d^2/I$) |
|---|---|
| At zero wave vector | 0 (three), 0.1096 (three), 1/4 (five), 1/2 (six), 1 (four), 1.1404 (three) |
| Highest | 8/7 to twelve figures, at a general wave vector (not derived); $\omega_{max} = 1.0690 = 4.276\,c/d$ |
| Gaps | none: the branches overlap all the way from zero to the top |
| Flat branches | **four at $\omega^2 = 1/4$ and four at $\omega^2 = 1/2$**, at every one of 5299 wave vectors sampled and 2000 more at random |

So E3 holds and E1 does not.

### 3.2 What the flat branches are (extra, `d4b.py`)

A flat branch means the medium has vibrations that do not travel. On the block of 512
spheres:

| Read-out | Found |
|---|---|
| Shortest closed loop of the net | 10 spheres; 15 such rings pass through each sphere; 12 rings per cubic cell of 8 spheres |
| Size of a ring | 3.00 $d$ across at its widest; mean distance from its centre 1.43 $d$ |
| Motion tried | each ring sphere turns only about its outward contact, the one that points out of the ring |
| Result | **every one of the 768 rings carries one vibration at $\omega^2 = 1/4$ and one at $\omega^2 = 1/2$**, with equal amplitude on all ten spheres and a fixed pattern of signs |
| Exactness | residual of the full small-turn equations over all 512 spheres $3\times10^{-16}$; largest push on any sphere outside the ring $5\times10^{-17}$ |
| Total angular momentum | zero (the ten amplitudes times their axes add to zero) |
| Do they account for the flat branches? | they span 254 of the 256 flat-branch vibrations of the block at each frequency |

**Why nothing gets out.** A ring sphere has two contacts in the ring and one pointing out.
Turning about the outward contact is a pure twist of that contact, and twist is free in this
medium. So the outside neighbour feels nothing. No smaller object can do this: a sphere with
two outward contacts would have to twist about both at once. The shortest closed loop is
therefore the smallest confined vibration.

**Exact at any amplitude, in the rolling reading.** Derivation 2 showed that with rolling
contacts and held centres the equations are exactly linear. Each ring sphere turns about a
fixed axis, so the solution is exact however large the swing. Its energy is
$5I\omega^2A^2$ for an angle amplitude $A$: $20\,A^2$ and $40\,A^2$ times $Ic^2/d^2$ at
the two frequencies.

**With marked points** the ring is still cut off from the outside exactly, as long as each
sphere stays on its outward axis: the marked point of the outward contact lies on that axis
and does not move. Whether the ring's own motion keeps each sphere on its axis at large
amplitude was not worked out. Its frequency lies inside the band, so if it does not, it
leaks.

### 3.3 Two conditions it rests on

- **Twist must be exactly free.** Any grip on twist lets a ring sphere push its outside
  neighbour. This is the same condition that kept light without a rest frequency in
  derivation 1, the second of the three open debts.
- **Centres held.** As everywhere on this medium.

### 3.4 Steady turning without cost (extra, inferred)

The medium's zero-frequency motions are the three uniform alternating turns at zero wave
vector and one for each wave vector in the four planes perpendicular to the body diagonals
(derivation 3). Wave vectors confined to a plane describe a pattern that does not vary along
the perpendicular line. So the only steady turning the springs do not resist is that of
whole lines of gears along the body diagonals, from wall to wall. Those are not confined
objects. This is inferred from the wave vectors and was not built in real space.

## 4. Step (b): one sphere, its neighbours held

The three contacts of a sphere lie in one plane at $120°$. Turned by an angle $\alpha$ about
the axis normal to that plane:

| | Slide-only spring (G1a) | Full spring (G1b) |
|---|---|---|
| Energy | $\tfrac38 k_t d^2\sin^2\alpha$ | $\tfrac34 k_t d^2(1-\cos\alpha)$ |
| Agreement with the exact energy at 24 angles | $4\times10^{-16}$ | $2\times10^{-15}$ |
| Torque off the axis | below $1.2\times10^{-10}$ (finite differences) | the same |
| Barrier | $\tfrac38 k_t d^2$ at a quarter turn; a second rest position at half a turn | $\tfrac32 k_t d^2$ at half a turn |
| Small swings | $\omega_0^2 = \tfrac34 k_t d^2/I$ | the same |
| Kind of motion | a pendulum in twice the angle | a pendulum |
| Push on each neighbour | torque $-\tfrac14 k_t d^2\sin\alpha$ along the axis | the same |
| Stiffness against tipping the axis (extra) | $\tfrac38\cos^2\alpha$: never negative | $\tfrac38\cos\alpha$: negative over the far half of the turn, zero on average |

E2 holds exactly. The closed forms for the tipping stiffness are read from five angles.

Swinging (full spring): the frequency falls from 0.866 at small swings to zero at the
barrier. Turning: the mean rate rises from zero just above the barrier (the sphere lingers at
the top) without limit; for the full spring it is 0.70, 1.00, 1.46, 2.08 and 2.90 at
energies 1.51, 1.6, 2, 3 and 5.

## 5. Step (c): the leak condition at first order

The push on the neighbours goes as $\sin\alpha(t)$. For a swing its frequencies are
multiples of the swing frequency; for whole turns, multiples of the rate of turning.

- **Swinging sphere (C1).** Its frequency is at most $\omega_0 = 0.866$, and the band has no
  gap, so it always lies inside the band. It leaks, unless its coupling to those waves
  happens to vanish, which was not checked. E4 holds.
- **Turning sphere (C2).** Slow turning also lies inside the band. Turning faster than
  $\omega_{max} = 1.069$, every multiple is above the band.

| | Full spring | Slide-only spring |
|---|---|---|
| Least energy with the rate above the band | $1.638\,k_t d^2 = 26.2\,Ic^2/d^2$ | $0.782\,k_t d^2 = 12.5\,Ic^2/d^2$ |
| of which kinetic at that rate | $0.571\,k_t d^2$ | the same |
| Mean angular momentum at that rate | $4.28\,Ic/d$ | the same |

E5 holds. The rate is free above the threshold, so the energy is a family with a lowest
member, not one value.

## 6. Step (d): what is left undecided

1. Whether the turning sphere survives with its neighbours free. Their response to a push
   above the band should die away with distance, but they also change the potential the
   sphere turns in. That needs the full equations integrated in time.
2. Whether the turning sphere tips over. With the full spring the stiffness against tipping
   is negative over half of each turn.
3. Whether leaks appear at higher order, through the neighbours' own nonlinearity.
4. Whether the ring vibration survives at large amplitude with marked points (§3.2).
5. Whether a ring, or any set of several spheres, can turn and not only rock. Not examined.
6. Whether any of these can move. A flat branch has zero group velocity, so the ring
   vibration, as it stands, cannot travel at all. That belongs to derivation 5.

## 7. What was expected, against what was found

| | Expected (frozen) | Found |
|---|---|---|
| E1 | No flat branch above zero frequency; "I am not confident of this" | **Wrong.** Eight flat branches; exact confined vibrations on every ten-sphere ring |
| E2 | Torque on the axis; the two energies; $\omega_0^2 = 3/4$ | Holds exactly |
| E3 | $\tfrac34 \le \omega_{max}^2 \le \tfrac32$; no gap at the bottom | Holds: 8/7, and no gap anywhere |
| E4 | A swinging sphere leaks | Holds at first order |
| E5 | A turning sphere above the threshold does not leak at first order; K4 holds; K5 fails; a least energy of order $k_t d^2$ | Holds, with the numbers of §5 |
| E6 | OPEN, NEEDS A RUN on the turning sphere; FAIL for the rolling reading | The overall outcome is as expected. The rolling reading does better than expected: C0 passes K1 to K3 |

## 8. What this says (mine)

**8.1 Against the approved claim.** Its first sentence asks for "a time-periodic, non-leaking
solution". In the rolling reading there is one, exact, on ten spheres. Its second sentence,
"Its energy sets the electron mass as a calibration", is not met: the amplitude is free. What
the medium fixes is the frequency, $2c/d$ or $2\sqrt2\,c/d$.

**8.2 On Grant's question of 2026-12-21.** He asked: "What is the size of the voxel if an
electron is the strain pattern of the smallest number of spheres required to lock their
boundary phase spaces together?" In this medium the smallest set of spheres that holds a
confined vibration is the ring of ten, 3 $d$ across. That is a statement about this medium
only, and the vibration is not shown to be the electron.

**8.3 A calibration that measurement closes.** If the vibration's energy were read as
$\hbar\omega$, which the model does not contain, the electron's mass would put $d$ at 2 or
$2\sqrt2$ times $\ell_{node}$. The first note on this branch showed that a grain of that
size is excluded: fast electrons exist, which bounds the pitch near $6\times10^{-18}$ m
(`research/2026-12-21_voxel-pitch-node-locked-matter-kill-tests_note.md`, table of upper
bounds). At a pitch that small, $\hbar\omega = 2\hbar c/d$ is above 66 GeV. So the ring
vibration with $E = \hbar\omega$ is not the electron at any allowed pitch.

**8.4 Swinging against turning.** Among single-sphere motions, swinging always leaks and
fast whole turns do not, at first order. The frozen note said in advance that this would
bear on item 10 (why only whole turns detach) and on Grant's question "There must be a
minimum energy required to reach another voxel? Is that the quanta?". It gives a least
energy, not a single one, and it is not established until the run of §6 is done.

**8.5 One thread through derivations 1, 3 and 4.** Free twist gives light no rest frequency
(1). The balanced count, three conditions against three freedoms, removes the kept field
(3). The same free twist and the same count give the flat branches and the ring vibration
(4). The medium's good and bad properties come from the same two facts.

## 9. Against the corpus (at `main` @ `73e324b5ab`)

Nothing here was edited.

- `src/ave/topological/srs_dec.py`:131: "minimal cycles ARE the 10-rings; they are the natural 2-cells of the complex."

The corpus already treats the ten-sphere rings as the net's natural faces. I did not check
whether any corpus mode is a vibration of a single ring, or whether the corpus engine has
flat branches.

## 10. Limits

- The medium is provisional and carries the three open failures of derivation 1.
- Centres held; twist and roll exactly free.
- "Exact at any amplitude" is for the rolling reading. For marked points only the cut-off
  from the outside is exact; the ring's internal motion at large amplitude was not examined.
- The single sphere is exact only with its neighbours held. The leak condition is first
  order.
- One axis of turning (normal to the contact plane) and single spheres only.
- 8/7 for the highest frequency is a numerical value to twelve figures, not derived. The
  tipping stiffness is read from five angles.
- §3.4 is inferred, not constructed.
- The bound on the pitch in §8.3 is taken from the first note on this branch and was not
  re-derived.
- Numerical work with numpy only; nobody else has checked it.

## 11. Sources

*Retrieved today (stored copies of the abstracts, for the frozen note).* Borexino
Collaboration, "A test of electric charge conservation with Borexino", arXiv:1509.01223,
Phys. Rev. Lett. 115, 231802. Flach, Kladko and MacKay, "Energy thresholds for discrete
breathers in one-, two- and three-dimensional lattices", arXiv:patt-sol/9701003, Phys. Rev.
Lett. 78, 1207 (1997).

*From memory, not retrieved today.* Flat branches and confined vibrations in balanced
frames; MacKay and Aubry (1994) on the persistence of confined vibrations; Takeno and
Peyrard (1996) on rotobreathers; the pendulum's period in terms of the complete elliptic
integral.

*Corpus line.* Quoted where used, at `main` @ `73e324b5ab`.

---

## Appendix. The scripts, exactly as run

Both import the nets of `d1.py`, which is in the appendix of
`research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`. Python 3 with numpy.

**`d4.py`** — steps (a), (b) and (c) of the frozen method; the tipping stiffness is extra.

```python
"""Derivation 4, paper part. (a) the 24 frequency branches of the gear medium (small turns; the same for G0, G1a, G1b);
(b) one sphere with its three neighbours held, marked-point readings G1a (slide-only spring) and G1b (full spring): exact energy,
torque, swinging and turning about the axis normal to the plane of its contacts; (c) the first-order leak condition.
Linear algebra on matrices of 36 by 24 and one-dimensional quadrature. Units d = 1, k_t = 1, I = 1: frequency in sqrt(k_t d^2/I), energy in k_t d^2.
With c^2 = k_t d^4/16 I (derivation 1): k_t d^2 = 16 I c^2/d^2 and sqrt(k_t d^2/I) = 4 c/d. Imports the nets of derivation 1 (d1.py)."""
import numpy as np
from math import sqrt, pi, cos, sin
from d1 import net, bonds
np.set_printoptions(precision=6, suppress=True, linewidth=220)
def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
def rot(m, al):
    m = np.array(m, float)/np.linalg.norm(m); K = skew(m); return np.eye(3) + sin(al)*K + (1 - cos(al))*(K @ K)
A8, B8 = net('srs8'); bl = bonds(A8, B8); N = len(B8); acell = A8[0, 0]
con = [(a, b, v) for (a, b, v) in bl if a < b]; assert len(con) == 12
def Cmat(k):
    C = np.zeros((36, 24), complex)
    for c, (i, j, n) in enumerate(con):
        X = -0.5*skew(n)
        C[3*c:3*c + 3, 3*i:3*i + 3] += X*np.exp(-0.5j*(k @ n)); C[3*c:3*c + 3, 3*j:3*j + 3] += X*np.exp(0.5j*(k @ n))
    return C
def w2(k): C = Cmat(np.array(k, float)); return np.linalg.eigvalsh(C.conj().T @ C)

print("(a) frequency branches, omega^2 in units k_t d^2 / I")
print("   at zero wave vector:", np.round(w2([0, 0, 0]), 6))
ng = 16; allw = []
for n1 in range(ng):
    for n2 in range(ng):
        for n3 in range(ng):
            allw.append(w2(2*pi/acell*np.array([n1, n2, n3])/ng))
rng = np.random.default_rng(11)
for t in range(600): allw.append(w2(2*pi/acell*rng.uniform(0, 1, 3)))
for d_ in ([1, 0, 0], [1, 1, 0], [1, 1, 1]):
    for t in np.linspace(0, 1, 201): allw.append(w2(2*pi/acell*t*np.array(d_, float)))
allw = np.array(allw); lo = allw.min(axis=0); hi = allw.max(axis=0)
print(f"   wave vectors sampled: {len(allw)} (a {ng}^3 grid, 600 random, 603 on the lines [100], [110], [111])")
print(f"   highest omega^2 found: {allw.max():.9f}  (3/2 = 1.5); omega_max = {sqrt(allw.max()):.6f} sqrt(k_t d^2/I) = {4*sqrt(allw.max()):.6f} c/d")
imax = np.unravel_index(allw.argmax(), allw.shape); print(f"   it is reached at sample {imax[0]} (0 is zero wave vector), branch {imax[1]}; number of branches equal to it at zero wave vector: {int((abs(w2([0,0,0]) - allw.max()) < 1e-9).sum())}")
print("   range of each branch (sorted by size at each wave vector):")
for b in range(24): print(f"      branch {b:2d}: {lo[b]:.6f} to {hi[b]:.6f}" + ("   <-- flat" if hi[b] - lo[b] < 1e-9 else ""))
gaps = [(hi[b], lo[b + 1]) for b in range(23) if lo[b + 1] - hi[b] > 1e-6]
print("   gaps between branches (none means the band is continuous from 0 to the top):", gaps if gaps else "none")
v0 = allw[ng**3 + 5]; flat = [v for v in v0 if all(np.abs(row - v).min() < 1e-9 for row in allw)]
print("   values that are a frequency at every sampled wave vector (flat branches):", np.round(flat, 9) if flat else "none")
# density of states, coarse, to see whether the band is thin anywhere
h, edges = np.histogram(allw[:ng**3].ravel(), bins=30, range=(0, 1.5)); print("   share of the grid's frequencies in 30 equal bins of omega^2 from 0 to 1.5 (per cent):"); print("     ", np.round(100*h/h.sum(), 1))

print("(b) one sphere, its three neighbours held")
i0 = 0; ns = [v if a == i0 else -v for (a, b, v) in con if i0 in (a, b)]; assert len(ns) == 3
m = np.cross(ns[0], ns[1]); m /= np.linalg.norm(m)
print("   contact directions of sphere 0:", [np.round(n, 4).tolist() for n in ns], "; axis normal to their plane:", np.round(m, 4), "; n.m =", np.round([n @ m for n in ns], 12), "; angles between them (deg):", np.round([np.degrees(np.arccos(ns[a] @ ns[b])) for a, b in ((0, 1), (1, 2), (0, 2))], 6))
def V(R, full):
    e = 0.0
    for n in ns:
        s = 0.5*(n - R @ n)
        if not full: s = s - n*(n @ s)
        e += 0.5*(s @ s)
    return e
def torque(R, full, h=1e-6):
    return -np.array([(V(rot(e, h) @ R, full) - V(rot(e, -h) @ R, full))/(2*h) for e in np.eye(3)])
print("   angle   V slide-only   (3/8) sin^2   V full spring   (3/4)(1-cos)   torque off the axis (slide-only, full)   torque along the axis (slide-only, full)   -(3/8) sin 2a, -(3/4) sin a")
worst = [0.0, 0.0, 0.0, 0.0]
for al in np.linspace(0, 2*pi, 25)[:-1]:
    R = rot(m, al); Va, Vb = V(R, False), V(R, True); ta, tb = torque(R, False), torque(R, True)
    offa, offb = np.linalg.norm(ta - m*(ta @ m)), np.linalg.norm(tb - m*(tb @ m))
    worst = [max(worst[0], abs(Va - 0.375*sin(al)**2)), max(worst[1], abs(Vb - 0.75*(1 - cos(al)))), max(worst[2], offa, offb), max(worst[3], abs(ta @ m + 0.375*sin(2*al)), abs(tb @ m + 0.75*sin(al)))]
    if abs((al/(pi/6)) - round(al/(pi/6))) < 1e-9 and round(al/(pi/6)) % 2 == 0 or abs(al - pi/2) < 1e-9:
        print(f"   {np.degrees(al):6.1f}   {Va:.6f}       {0.375*sin(al)**2:.6f}      {Vb:.6f}        {0.75*(1 - cos(al)):.6f}        {offa:.1e}, {offb:.1e}                         {ta @ m:+.6f}, {tb @ m:+.6f}                    {-0.375*sin(2*al):+.6f}, {-0.75*sin(al):+.6f}")
print(f"   over 24 angles: largest difference from the closed forms: slide-only {worst[0]:.1e}, full {worst[1]:.1e}; largest torque off the axis {worst[2]:.1e}; largest difference of the axial torque from the closed forms {worst[3]:.1e}")
# is the axis stable against tilting? second derivative of V for small rotations about the two axes perpendicular to m, at angle al
e1 = ns[0] - m*(ns[0] @ m); e1 /= np.linalg.norm(e1); e2 = np.cross(m, e1)
def tilt_stiff(al, full, h=1e-4):
    R = rot(m, al); out = []
    H = np.zeros((2, 2))
    for a, ea in enumerate((e1, e2)):
        for b, eb in enumerate((e1, e2)):
            f = lambda x, y: V(rot(ea, x) @ rot(eb, y) @ R, full)
            H[a, b] = (f(h, h) - f(h, -h) - f(-h, h) + f(-h, -h))/(4*h*h)
    return np.linalg.eigvalsh(0.5*(H + H.T))
print("   stiffness against tilting the axis (two values; negative means the turning sphere would tip over at that angle if left alone), by angle:")
for al in (0, pi/4, pi/2, 3*pi/4, pi):
    print(f"      angle {np.degrees(al):5.1f}: slide-only {np.round(tilt_stiff(al, False), 4)}, full {np.round(tilt_stiff(al, True), 4)}")
# torque on a held neighbour (what the sphere pushes with)
def torque_on_neighbour(al, full, n):
    R = rot(m, al); s = 0.5*(n - R @ n)
    if not full: s = s - n*(n @ s)
    return np.cross(-0.5*n, -s)                              # force on the neighbour's marked point is -k_t s, lever arm -(d/2) n
tw = max(np.linalg.norm(torque_on_neighbour(al, f, n) + 0.25*sin(al)*m) for al in np.linspace(0, 2*pi, 37) for f in (False, True) for n in ns)
print(f"   torque on each held neighbour: -(1/4) k_t d^2 sin(angle) along the axis, in both readings; largest difference {tw:.1e}")

def agm_K(k):                                                # complete elliptic integral K(k) by the arithmetic-geometric mean
    a, b = 1.0, sqrt(1 - k*k)
    for _ in range(40): a, b = 0.5*(a + b), sqrt(a*b)
    return pi/(2*a)
def turn_rate(E, Vf, period):                                # mean rate of turning (angle per time) at energy E > barrier, by quadrature over one period of the potential
    al = (np.arange(200000) + 0.5)*period/200000; T = np.sum(1/np.sqrt(2*(E - Vf(al))))*period/200000
    return period/T
Va = lambda al: 0.375*np.sin(al)**2; Vb = lambda al: 0.75*(1 - np.cos(al))
print("   small swings: omega_0^2 = 3/4 in both readings; omega_0 = %.6f" % sqrt(0.75))
print("   swinging (full spring; the slide-only reading is the same pendulum in twice the angle, barrier 3/8): energy, frequency")
for E in (0.01, 0.3, 0.75, 1.2, 1.45, 1.4999): print(f"      E = {E:6.4f}: omega = {pi*sqrt(0.75)/(2*agm_K(sqrt(E/1.5))):.6f}")
print("   turning: energy, mean rate (full spring, barrier 3/2; slide-only, barrier 3/8)")
for E in (1.51, 1.6, 2.0, 3.0, 5.0): print(f"      E = {E:5.2f}: full {turn_rate(E, Vb, 2*pi):.6f}" + f"   | E = {E/4:6.4f}: slide-only {turn_rate(E/4, Va, pi):.6f}")

print("(c) leak condition at first order: the push on the neighbours is sin(angle(t)), with frequencies at multiples of the rate of whole turns")
wmax = sqrt(allw.max())
def bis(f, a, b):
    for _ in range(200):
        c_ = 0.5*(a + b)
        if f(c_) > 0: b = c_
        else: a = c_
    return 0.5*(a + b)
Eb = bis(lambda E: turn_rate(E, Vb, 2*pi) - wmax, 1.5 + 1e-9, 50); Ea = bis(lambda E: turn_rate(E, Va, pi) - wmax, 0.375 + 1e-9, 50)
print(f"   band top omega_max = {wmax:.6f}; small-swing frequency {sqrt(0.75):.6f} is inside the band: {sqrt(0.75) < wmax}")
for lab, E, bar in (("full spring", Eb, 1.5), ("slide-only", Ea, 0.375)):
    print(f"   {lab}: least energy with the rate of turning above the band top: E = {E:.6f} k_t d^2 = {16*E:.4f} I c^2/d^2 (barrier {bar}); kinetic part at that rate (1/2) I omega_max^2 = {0.5*wmax**2:.6f}; mean angular momentum I*omega_max = {wmax:.6f} sqrt(k_t d^2 I) = {4*wmax:.6f} I c/d; E/(L*rate) = {E/wmax**2:.6f}")
print("   rate of turning just above the barrier tends to zero (the sphere lingers at the top), so slow turning sits inside the band:")
for lab, Vf, bar, per in (("full spring", Vb, 1.5, 2*pi), ("slide-only", Va, 0.375, pi)):
    print(f"      {lab}: " + ", ".join(f"E = barrier*{f}: rate {turn_rate(bar*f, Vf, per):.4f}" for f in (1.0001, 1.01, 1.1, 1.5, 2.0)))
```

Output of `d4.py`:

```text
(a) frequency branches, omega^2 in units k_t d^2 / I
   at zero wave vector: [0.       0.       0.       0.109612 0.109612 0.109612 0.25     0.25     0.25     0.25     0.25     0.5      0.5      0.5      0.5      0.5      0.5      1.       1.       1.       1.       1.140388 1.140388 1.140388]
   wave vectors sampled: 5299 (a 16^3 grid, 600 random, 603 on the lines [100], [110], [111])
   highest omega^2 found: 1.142857133  (3/2 = 1.5); omega_max = 1.069045 sqrt(k_t d^2/I) = 4.276180 c/d
   it is reached at sample 4518 (0 is zero wave vector), branch 23; number of branches equal to it at zero wave vector: 0
   range of each branch (sorted by size at each wave vector):
      branch  0: -0.000000 to 0.018824
      branch  1: -0.000000 to 0.028382
      branch  2: 0.000000 to 0.075624
      branch  3: 0.018824 to 0.109612
      branch  4: 0.065862 to 0.205289
      branch  5: 0.076792 to 0.205289
      branch  6: 0.188955 to 0.250000
      branch  7: 0.205289 to 0.250000
      branch  8: 0.250000 to 0.250000   <-- flat
      branch  9: 0.250000 to 0.250000   <-- flat
      branch 10: 0.250000 to 0.333064
      branch 11: 0.250000 to 0.500000
      branch 12: 0.500000 to 0.500000   <-- flat
      branch 13: 0.500000 to 0.500000   <-- flat
      branch 14: 0.500000 to 0.500000   <-- flat
      branch 15: 0.500000 to 0.500000   <-- flat
      branch 16: 0.500000 to 0.889670
      branch 17: 0.738604 to 1.000000
      branch 18: 0.889670 to 1.063137
      branch 19: 0.889670 to 1.077297
      branch 20: 1.000000 to 1.136217
      branch 21: 1.093712 to 1.140388
      branch 22: 1.110960 to 1.142857
      branch 23: 1.121024 to 1.142857
   gaps between branches (none means the band is continuous from 0 to the top): none
   values that are a frequency at every sampled wave vector (flat branches): [0.25 0.25 0.25 0.25 0.5  0.5  0.5  0.5 ]
   share of the grid's frequencies in 30 equal bins of omega^2 from 0 to 1.5 (per cent):
      [11.8  6.8  5.1  1.   7.9 13.3  1.9  1.   0.6  5.4 11.7  0.3  0.4  0.7  1.2  2.3  2.5  0.5  0.5  2.4  4.5  4.4 13.7  0.   0.   0.   0.   0.   0.   0. ]
(b) one sphere, its three neighbours held
   contact directions of sphere 0: [[-0.7071, 0.7071, 0.0], [0.7071, 0.0, -0.7071], [0.0, -0.7071, 0.7071]] ; axis normal to their plane: [-0.5774 -0.5774 -0.5774] ; n.m = [-0.  0. -0.] ; angles between them (deg): [120. 120. 120.]
   angle   V slide-only   (3/8) sin^2   V full spring   (3/4)(1-cos)   torque off the axis (slide-only, full)   torque along the axis (slide-only, full)   -(3/8) sin 2a, -(3/4) sin a
      0.0   0.000000       0.000000      0.000000        0.000000        1.6e-17, 1.6e-17                         +0.000000, +0.000000                    -0.000000, -0.000000
     60.0   0.281250       0.281250      0.375000        0.375000        2.3e-11, 2.3e-11                         -0.324760, -0.649519                    -0.324760, -0.649519
     90.0   0.375000       0.375000      0.750000        0.750000        2.3e-11, 4.5e-11                         -0.000000, -0.750000                    -0.000000, -0.750000
    120.0   0.281250       0.281250      1.125000        1.125000        2.3e-11, 9.1e-11                         +0.324760, -0.649519                    +0.324760, -0.649519
    180.0   0.000000       0.000000      1.500000        1.500000        5.6e-17, 0.0e+00                         +0.000000, +0.000000                    +0.000000, -0.000000
    240.0   0.281250       0.281250      1.125000        1.125000        4.5e-11, 9.6e-17                         -0.324760, +0.649519                    -0.324760, +0.649519
    300.0   0.281250       0.281250      0.375000        0.375000        4.8e-17, 2.3e-11                         +0.324760, +0.649519                    +0.324760, +0.649519
   over 24 angles: largest difference from the closed forms: slide-only 4.4e-16, full 1.8e-15; largest torque off the axis 1.2e-10; largest difference of the axial torque from the closed forms 1.5e-10
   stiffness against tilting the axis (two values; negative means the turning sphere would tip over at that angle if left alone), by angle:
      angle   0.0: slide-only [0.375 0.375], full [0.375 0.375]
      angle  45.0: slide-only [0.1875 0.1875], full [0.2652 0.2652]
      angle  90.0: slide-only [-0. -0.], full [-0.  0.]
      angle 135.0: slide-only [0.1875 0.1875], full [-0.2652 -0.2652]
      angle 180.0: slide-only [0.375 0.375], full [-0.375 -0.375]
   torque on each held neighbour: -(1/4) k_t d^2 sin(angle) along the axis, in both readings; largest difference 1.9e-16
   small swings: omega_0^2 = 3/4 in both readings; omega_0 = 0.866025
   swinging (full spring; the slide-only reading is the same pendulum in twice the angle, barrier 3/8): energy, frequency
      E = 0.0100: omega = 0.864579
      E = 0.3000: omega = 0.819674
      E = 0.7500: omega = 0.733708
      E = 1.2000: omega = 0.602670
      E = 1.4500: omega = 0.438174
      E = 1.4999: omega = 0.219614
   turning: energy, mean rate (full spring, barrier 3/2; slide-only, barrier 3/8)
      E =  1.51: full 0.699983   | E = 0.3775: slide-only 0.349991
      E =  1.60: full 1.003113   | E = 0.4000: slide-only 0.501556
      E =  2.00: full 1.456791   | E = 0.5000: slide-only 0.728396
      E =  3.00: full 2.075240   | E = 0.7500: slide-only 1.037620
      E =  5.00: full 2.898258   | E = 1.2500: slide-only 1.449129
(c) leak condition at first order: the push on the neighbours is sin(angle(t)), with frequencies at multiples of the rate of whole turns
   band top omega_max = 1.069045; small-swing frequency 0.866025 is inside the band: True
   full spring: least energy with the rate of turning above the band top: E = 1.637884 k_t d^2 = 26.2061 I c^2/d^2 (barrier 1.5); kinetic part at that rate (1/2) I omega_max^2 = 0.571429; mean angular momentum I*omega_max = 1.069045 sqrt(k_t d^2 I) = 4.276180 I c/d; E/(L*rate) = 1.433148
   slide-only: least energy with the rate of turning above the band top: E = 0.781734 k_t d^2 = 12.5077 I c^2/d^2 (barrier 0.375); kinetic part at that rate (1/2) I omega_max^2 = 0.571429; mean angular momentum I*omega_max = 1.069045 sqrt(k_t d^2 I) = 4.276180 I c/d; E/(L*rate) = 0.684017
   rate of turning just above the barrier tends to zero (the sphere lingers at the top), so slow turning sits inside the band:
      full spring: E = barrier*1.0001: rate 0.4541, E = barrier*1.01: rate 0.7389, E = barrier*1.1: rate 1.0879, E = barrier*1.5: rate 1.6423, E = barrier*2.0: rate 2.0752
      slide-only: E = barrier*1.0001: rate 0.2271, E = barrier*1.01: rate 0.3694, E = barrier*1.1: rate 0.5439, E = barrier*1.5: rate 0.8212, E = barrier*2.0: rate 1.0376
```

**`d4b.py`** — extra: the count of flat branches, the highest frequency, and the ten-sphere rings.

```python
"""Derivation 4, follow-up to step (a): the flat branches. Counts them, finds the highest frequency more closely, and tests whether the flat
branches are vibrations confined to single ten-sphere rings of the net (its shortest closed loops), each sphere turning about the contact that
points out of the ring. Real-space linear algebra on a block of 4x4x4 cubic cells (512 spheres) with periodic walls. Units d = k_t = I = 1."""
import numpy as np, itertools
from math import sqrt, pi
from d1 import net, bonds
np.set_printoptions(precision=6, suppress=True, linewidth=220)
def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
A8, B8 = net('srs8'); bl = bonds(A8, B8); N = len(B8); acell = A8[0, 0]
con = [(a, b, v) for (a, b, v) in bl if a < b]
def Cmat(k):
    C = np.zeros((36, 24), complex)
    for c, (i, j, n) in enumerate(con):
        X = -0.5*skew(n)
        C[3*c:3*c + 3, 3*i:3*i + 3] += X*np.exp(-0.5j*(k @ n)); C[3*c:3*c + 3, 3*j:3*j + 3] += X*np.exp(0.5j*(k @ n))
    return C
def w2(k): C = Cmat(np.array(k, float)); return np.linalg.eigvalsh(C.conj().T @ C)
rng = np.random.default_rng(5)
c25 = []; c50 = []
for t in range(2000):
    w = w2(2*pi/acell*rng.uniform(0, 1, 3)); c25.append(int((abs(w - 0.25) < 1e-9).sum())); c50.append(int((abs(w - 0.5) < 1e-9).sum()))
print(f"2000 random wave vectors: number of frequencies with omega^2 = 1/4: min {min(c25)}, max {max(c25)}; with omega^2 = 1/2: min {min(c50)}, max {max(c50)}")
best = (0, None)
for lab, kk in (("X (pi/a)(1,0,0)", [1, 0, 0]), ("M (pi/a)(1,1,0)", [1, 1, 0]), ("R (pi/a)(1,1,1)", [1, 1, 1]), ("(pi/2a)(1,1,1)", [.5, .5, .5]), ("(pi/2a)(1,0,0)", [.5, 0, 0]), ("(pi/2a)(1,1,0)", [.5, .5, 0])):
    w = w2(pi/acell*np.array(kk, float)); print(f"   at {lab}: top omega^2 = {w[-1]:.9f}; lowest above zero {w[w > 1e-9][0]:.6f}")
k = None; top = 0
for t in range(4000):
    kt = 2*pi/acell*rng.uniform(0, 1, 3); v = w2(kt)[-1]
    if v > top: top, k = v, kt
step = 0.2
for it in range(4000):
    kt = k + step*rng.normal(size=3); v = w2(kt)[-1]
    if v > top: top, k = v, kt
    elif it % 200 == 199: step *= 0.6
print(f"highest omega^2 after a random search and refinement: {top:.12f} at k a/pi = {np.round((k*acell/pi) % 2, 6)}   (8/7 = {8/7:.12f})")

# real-space block
L = 4; cells = list(itertools.product(range(L), repeat=3)); idx = {(s, c): n for n, (s, c) in enumerate((s, c) for c in cells for s in range(N))}
nbr = {}                                                     # (sphere, cell) -> list of (neighbour index, unit vector, true lattice offset of the cell)
Ainv = np.linalg.inv(A8)
for (s, c) in idx:
    lst = []
    for (a, b, v) in bl:
        if a != s: continue
        off = np.rint((v - (B8[b] - B8[a])) @ Ainv).astype(int)
        lst.append((idx[(b, tuple((np.array(c) + off) % L))], v, off))
    assert len(lst) == 3; nbr[idx[(s, c)]] = lst
NS = len(idx); D = np.zeros((3*NS, 3*NS))
for i in range(NS):
    for (j, n, off) in nbr[i]:
        P = 0.25*(np.eye(3) - np.outer(n, n)); D[3*i:3*i + 3, 3*i:3*i + 3] += P; D[3*i:3*i + 3, 3*j:3*j + 3] += P
assert np.allclose(D, D.T)
ev = np.linalg.eigvalsh(D); n25 = int((abs(ev - 0.25) < 1e-9).sum()); n50 = int((abs(ev - 0.5) < 1e-9).sum())
print(f"block of {L}^3 cells, {NS} spheres: frequencies with omega^2 = 1/4: {n25} (4 per cell would be {4*L**3}); with omega^2 = 1/2: {n50}; highest omega^2 in the block {ev[-1]:.9f}")
# ten-rings through sphere 0: closed walks of length 10 with no repeated sphere and zero net displacement
rings = set()
def walk(path, disp):
    i = path[-1]
    for (j, n, off) in nbr[i]:
        if len(path) == 10:
            if j == path[0] and np.linalg.norm(disp + n) < 1e-9:
                r = tuple(path); m_ = min(range(10), key=lambda t: r[t]); r1 = r[m_:] + r[:m_]; r2 = (r1[0],) + tuple(reversed(r1[1:])); rings.add(min(r1, r2))
            continue
        if j in path: continue
        walk(path + [j], disp + n)
allrings = set()
for start in range(NS):
    rings = set(); walk([start], np.zeros(3)); allrings |= rings
    if start == 0:
        print(f"ten-sphere rings through one sphere: {len(rings)}")
        short = [l for l in range(3, 10) if any(True for _ in [0])]
allrings = sorted(allrings); print(f"distinct ten-sphere rings in the block: {len(allrings)} = {len(allrings)/L**3:.1f} per cubic cell of 8 spheres")
# shortest closed loop is ten: no closed walk without repeats shorter than 10
def shorter(start, maxlen):
    found = []
    def w(path, disp):
        i = path[-1]
        for (j, n, off) in nbr[i]:
            if j == path[0] and len(path) >= 3 and np.linalg.norm(disp + n) < 1e-9: found.append(len(path))
            if j in path or len(path) >= maxlen: continue
            w(path + [j], disp + n)
    w([start], np.zeros(3)); return sorted(set(found))
print("lengths of closed loops through one sphere, up to 10:", shorter(0, 10))

def ring_modes(r):
    """restrict the equations to turns about the outward contact of each ring sphere; return eigenvalues, eigenvectors (amplitudes), outward axes"""
    out = []
    for t, i in enumerate(r):
        o = [(j, n) for (j, n, off) in nbr[i] if j not in (r[t - 1], r[(t + 1) % 10])]; assert len(o) == 1; out.append(o[0][1])
    M = np.zeros((10, 10))
    for a, i in enumerate(r):
        for b, j in enumerate(r): M[a, b] = out[a] @ D[3*i:3*i + 3, 3*j:3*j + 3] @ out[b]
    w, V = np.linalg.eigh(M); return w, V, out
r = allrings[0]; w, V, out = ring_modes(r)
print("one ring: restricted frequencies omega^2:", np.round(w, 6))
pos = {}                                                     # unwrapped positions along the ring
p = np.zeros(3); pts = [p.copy()]
for t in range(9):
    n = [n for (j, n, off) in nbr[r[t]] if j == r[t + 1]][0]; p = p + n; pts.append(p.copy())
pts = np.array(pts); ctr = pts.mean(axis=0)
print(f"   size of the ring: largest distance between two of its spheres {max(np.linalg.norm(a - b) for a in pts for b in pts):.4f} d; mean distance from its centre {np.mean(np.linalg.norm(pts - ctr, axis=1)):.4f} d; outward contacts point away from the centre: {[bool((pts[t] - ctr) @ out[t] > 0) for t in range(10)]}")
for target in (0.25, 0.5):
    sel = [q for q in range(10) if abs(w[q] - target) < 1e-9]
    print(f"   omega^2 = {target}: {len(sel)} of the ten restricted modes")
    for q in sel:
        th = np.zeros(3*NS)
        for t, i in enumerate(r): th[3*i:3*i + 3] = V[t, q]*out[t]
        res = D @ th - target*th; on = np.array(sorted(set(range(NS)) - set(r)))
        print(f"      amplitudes round the ring {np.round(V[:, q]/np.abs(V[:, q]).max(), 4)}; residual of the full equations over all {NS} spheres {np.abs(res).max():.1e}; largest push on a sphere outside the ring {max(np.abs((D @ th)[3*i:3*i+3]).max() for i in on):.1e}; sum of amplitude times axis (total angular momentum per unit rate) {np.round(sum(V[t, q]*out[t] for t in range(10)), 6)}")
# do the ring vibrations account for all the flat-branch modes?
for target, nflat in ((0.25, n25), (0.5, n50)):
    vecs = []
    for r in allrings:
        w, V, out = ring_modes(r)
        for q in range(10):
            if abs(w[q] - target) < 1e-9:
                th = np.zeros(3*NS)
                for t, i in enumerate(r): th[3*i:3*i + 3] = V[t, q]*out[t]
                assert np.abs(D @ th - target*th).max() < 1e-9; vecs.append(th)
    rk = np.linalg.matrix_rank(np.array(vecs), tol=1e-8)
    print(f"omega^2 = {target}: ring vibrations found on {len(vecs)} of {len(allrings)} rings; they span a space of dimension {rk}; flat-branch modes in the block {nflat}")
```

Output of `d4b.py`:

```text
2000 random wave vectors: number of frequencies with omega^2 = 1/4: min 4, max 4; with omega^2 = 1/2: min 4, max 4
   at X (pi/a)(1,0,0): top omega^2 = 1.121024103; lowest above zero 0.010086
   at M (pi/a)(1,1,0): top omega^2 = 1.140388203; lowest above zero 0.060850
   at R (pi/a)(1,1,1): top omega^2 = 1.136217081; lowest above zero 0.018824
   at (pi/2a)(1,1,1): top omega^2 = 1.142398854; lowest above zero 0.000856
   at (pi/2a)(1,0,0): top omega^2 = 1.137143393; lowest above zero 0.000711
   at (pi/2a)(1,1,0): top omega^2 = 1.140388203; lowest above zero 0.018766
highest omega^2 after a random search and refinement: 1.142857142857 at k a/pi = [1.129507 0.54647  1.186915]   (8/7 = 1.142857142857)
block of 4^3 cells, 512 spheres: frequencies with omega^2 = 1/4: 257 (4 per cell would be 256); with omega^2 = 1/2: 258; highest omega^2 in the block 1.142835378
ten-sphere rings through one sphere: 15
distinct ten-sphere rings in the block: 768 = 12.0 per cubic cell of 8 spheres
lengths of closed loops through one sphere, up to 10: [10]
one ring: restricted frequencies omega^2: [0.25     0.273873 0.273873 0.336373 0.336373 0.413627 0.413627 0.476127 0.476127 0.5     ]
   size of the ring: largest distance between two of its spheres 3.0000 d; mean distance from its centre 1.4292 d; outward contacts point away from the centre: [True, True, True, True, True, True, True, True, True, True]
   omega^2 = 0.25: 1 of the ten restricted modes
      amplitudes round the ring [ 1. -1.  1.  1. -1. -1.  1. -1. -1.  1.]; residual of the full equations over all 512 spheres 3.2e-16; largest push on a sphere outside the ring 4.9e-17; sum of amplitude times axis (total angular momentum per unit rate) [-0.  0. -0.]
   omega^2 = 0.5: 1 of the ten restricted modes
      amplitudes round the ring [ 1.  1.  1. -1. -1.  1.  1.  1. -1. -1.]; residual of the full equations over all 512 spheres 3.3e-16; largest push on a sphere outside the ring 4.9e-17; sum of amplitude times axis (total angular momentum per unit rate) [-0.  0.  0.]
omega^2 = 0.25: ring vibrations found on 768 of 768 rings; they span a space of dimension 254; flat-branch modes in the block 257
omega^2 = 0.5: ring vibrations found on 768 of 768 rings; they span a space of dimension 254; flat-branch modes in the block 258
```
