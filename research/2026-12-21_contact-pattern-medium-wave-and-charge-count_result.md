# A changed medium, one number per contact: the wave count and the charge count again — RESULT: WAVES PASS; CHARGE PASSES ONLY WITH THE ANGLE

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Counting, and linear algebra on small
matrices and on blocks of at most 768 contacts. No engine code, no time-stepped simulation,
no KB or manuscript edit, no claim minted, no matrix row, no status changed.

Prereg-file: research/2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md
Prereg-commit: 54e6b0ec7ac1f006347589600fbc8795ccdb4353

**What this is.** The result of a new attempt at derivations 1 (wave count) and 3 (charge
count) of the program in `research/2026-12-21_spherical-voxel-derivation-program_note.md`,
on the changed medium that *Grant* chose: one number at each contact. The claim, model,
method and pass tests were committed before anything was computed (commit `54e6b0e`).
Nothing in the frozen part was changed afterwards. Read-outs that the frozen part did not
list are marked "extra". Departures from the frozen method are listed in §9.

**Grant's choice.** *Grant* (2026-12-21): "Pattern at each contact", on the choice put to
him after the stock-take. His choice names the variable. What the number is, the rule that
no sphere has a preferred zero (M2), and the option that the number is an angle (P) are
choices of mine in the frozen note, each his to overrule.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch. Everything computed here is mine and has not been checked by anyone else.

---

## 0. One screen

1. **Waves: PASS.** With one number per contact and no preferred zero on any sphere, the
   medium carries exactly two waves at every wavelength and nothing else. Both are sideways,
   both travel at $c = 4\sqrt2\,d\sqrt{\kappa/\rho}$ in every direction, and there is no rest
   frequency.
2. **No handedness at all.** The net is one-handed, yet the two waves have the same
   frequency at every one of 5,096 sampled wave vectors, to one part in $10^{15}$. The gear
   medium of derivation 1 needed a grain below about $10^{-50}$ m to hide its handedness.
   This medium has none to hide. The bound on its grain comes from the spread of arrival
   times instead: $d$ below about $5\times10^{-28}$ m.
3. **Charge: PASS ONLY WITH THE ANGLE.** If the number is an angle, each cell between the
   spheres holds a whole number of turns. That count is kept, its field falls as the inverse
   square with Coulomb's energy to within 1 per cent beyond eight diameters, it keeps its
   sign under time reversal, and the row of rings that joins two counts stores nothing.
   Without the angle there is no such count. A count built from the rates fails: it is not
   a whole number and it reverses with time.
4. **Structure, and a point for the corpus.** The ten-sphere rings close into cells, exactly
   one cell per sphere, each bounded by three rings. The cells form the same net in mirror
   image. The corpus records a surplus among its rings that it could not resolve; the
   surplus is these cells.
5. **What it rests on.** Two assumptions that are mine and not derived: no sphere has a
   preferred zero for its pattern, and the number is an angle. A cost for the number itself
   gives light a rest frequency at once (§3.6).
6. **A frozen expectation of mine was wrong.** I expected the two waves to differ away from
   the net's axes. They do not differ anywhere.
7. **The next difficulty is the mass.** *Extra:* the field of one unit count holds an energy
   $0.87\,\alpha\hbar c/d$. That equals the electron's rest energy only for $d = 2.4$ fm,
   which the bound in item 2 excludes by a factor of about $5\times10^{12}$ (§6.2).

## 1. The frozen tests and how each came out

Structure:

- Frozen (K1): "K1 alike: every contact lies on the same number of ten-rings and every ten-ring has the same set of distances between its spheres" **Holds.** Ten rings through every contact; all ring distance sets agree to $3\times10^{-15}$ (§2).
- Frozen (K2): "K2 cells: the ten-rings close into cells, as many cells as spheres, each bounded by exactly three rings, every ring shared by exactly two cells" **Holds.** 216 cells at 216 spheres, 512 at 512 (§2).
- Frozen (K3): "K3 mirror: the cells, joined wherever two share a ring, form the srs net of the opposite hand" **Holds.** The cell centres are the sphere centres turned through a point, joins kept, and are not a shift of them (§2).

Wave count:

- Frozen (T1): "T1 count: at every sampled wave vector exactly two branches have a nonzero frequency, and in every sampled direction both go to zero in proportion to |k|" **Holds.** Two at all 5,096 wave vectors (§3.1, §3.3).
- Frozen (T2): "T2 sideways: the vector fitted to each of those two waves is perpendicular to k, with the squared along-k fraction below 1e-6 at kd = 1e-3" **Holds.** Largest fraction $7\times10^{-18}$ (§3.3).
- Frozen (T3): "T3 nothing else: no third branch has a nonzero frequency at any sampled wave vector" **Holds.** The other four frequencies are below $8\times10^{-15}$ everywhere (§3.1).
- Frozen (T4): "T4 isotropy: the two speeds are equal to each other and the same in all sampled directions to a relative 1e-9 at leading order in k" **Holds.** Spread $3\times10^{-14}$ over 25 directions (§3.3).
- Frozen (T5): "T5 handedness: along [100] and [111] the two waves have the same speed, with |g| below 1e-6 where (w_plus - w_minus)/w_mean = g k d" **Holds.** $|g| < 4\times10^{-13}$ there and $< 5\times10^{-13}$ in all 25 directions (§3.4).

Charge count:

- Frozen (F1): "F1 inverse square: the count is kept exactly in time, and the field of the object has the same flux through every closed surface around it" **Reading R: holds. Reading S: every count is zero without P; holds with P** (§4.1, §4.2).
- Frozen (F2): "F2 Coulomb energy: two such objects at distance R have a least energy proportional to the product of their counts over R, with R times that energy within 2 per cent of one constant along [100], [110] and [111] at every sampled R of 8 d and beyond" **Holds for both readings.** Within 0.9 per cent (§4.3).
- Frozen (F3): "F3 whole number: the count cannot change continuously, with no added law and no tuning" **Reading R: fails**, the count is any real number. **Reading S: holds only with P** (§4.4).
- Frozen (F4): "F4 time reversal: the count and its field keep their sign when every velocity is reversed" **Reading R: fails**, the count is built from rates. **Reading S: holds** (§4.4).
- Frozen (F5): "F5 nothing else: apart from its far field the object leaves no line or sheet that stores energy" **Reading R: holds. Reading S: holds with P**, two different rows of rings give the same least energy to $10^{-15}$ (§4.5).

Overall:

- Frozen (Waves): "WAVES PASS if K1 and T1 to T5 all hold under M0 to M3 with no added law; FAIL otherwise" **WAVES PASS.**
- Frozen (Charge): "CHARGE PASS if F1 to F5 all hold for reading R or for reading S under M0 to M3 alone; PASS ONLY WITH THE ANGLE if they hold only with assumption P; FAIL otherwise" **PASS ONLY WITH THE ANGLE**, for reading S. Reading R fails F3 and F4.

## 2. Structure of the net (K1 to K3)

The corpus's whole-number tables were used as they stand for blocks of $3^3$ and $4^3$
cubes. Its counts are reproduced: 216 spheres, 324 contacts, 324 rings; 512, 768, 768.

| | $3^3$ block | $4^3$ block |
|---|---|---|
| rings through each contact | 10 | 10 |
| largest difference between the distance sets of any two rings | $2\times10^{-15}$ | $3\times10^{-15}$ |
| pairs of different rings whose contacts cancel | 0 | 0 |
| sets of three rings whose contacts cancel (cells) | 216 | 512 |
| cells that each ring belongs to | 2 | 2 |
| spheres on each cell | 14 | 14 |
| independent cells | 215 | 511 |
| closed sheets left once the cells are counted | 3 | 3 |
| spheres − contacts + rings − cells | 0 | 0 |
| distance from a cell's centre to the nearest sphere centres | 1.2247 $d$ | 1.2247 $d$ |
| distance between the centres of two cells that share a ring | 1.0000 $d$ | 1.0000 $d$ |
| cell centres = sphere centres turned through a point, joins kept | yes | yes |
| cell centres = sphere centres shifted, joins kept | no | no |

**In words.** Two spheres at five contacts' distance are joined by three separate paths of
five contacts. Each pair of paths is a ten-ring, and the three rings close up a cell. There
is one such cell for every sphere. The centre of each cell lies in the gap between spheres,
1.22 diameters from the nearest sphere centres. Joining cells that share a ring gives a net
with three joins per cell and the same spacing: the srs net of the other hand, threaded
through the first. So this net of spheres and the net of its own gaps are mirror images of
each other.

**The corpus's surplus.** The corpus found 218 dependencies among the rings of its $3^3$
block and 514 for $4^3$, called the ring set over-complete, and built its later work on the
net having rings but no cells (quotes in §8). The dependencies are the cells: 215 and 511
independent cells, plus the 3 closed sheets that any periodic block has. Nothing is left
over. The rings are not too many; they are the walls of a complete set of cells.

## 3. Waves

Units $d = \kappa = \rho = 1$ unless shown.

### 3.1 The count

Per repeating cell there are four spheres, six contacts, six rings and four cells. The
squared frequencies at wave vector $k$ are the eigenvalues of a 6 by 6 matrix. Shifting the
zero marks of the four spheres gives four patterns of the six numbers that no ring can see,
which leaves two.

Sampled: a 16 by 16 by 16 grid over the cell of wave vectors and 1,000 random ones. At all
5,096 the matrix has exactly two nonzero eigenvalues. The largest of the other four
frequencies anywhere is $7\times10^{-15}$. The smallest of the two moving frequencies in the
sample is 0.78, the largest 6.91.

Check against the corpus's block: the 768 squared frequencies of its $4^3$ block and the
768 from this wave-vector form at the block's own wave vectors agree to $1\times10^{-13}$.

**So this medium has light and nothing else.** There is no third wave at any wavelength, no
branch that stays at one frequency, and so no ring vibration of the kind derivation 4 found
in the gear medium.

### 3.2 The frequency, in closed form (extra)

The two waves share one frequency (§3.4), and it is

$$\omega^2 = \frac{\kappa}{\rho}\Big[\,30 - 24\cos X\cos Y\cos Z - 2\,(\cos 2X + \cos 2Y + \cos 2Z)\Big],\qquad X = \sqrt2\,k_x d,\ \text{and so on.}$$

Read off from the matrix as a sum of cosines and checked at a wave vector (34.3904 from the
formula and from both eigenvalues). It gives $c^2 = 32\,\kappa d^2/\rho$, a highest frequency
$4\sqrt3\,\sqrt{\kappa/\rho} = 1.22\,c/d$, and for long waves

$$\omega = c\,k\,\Big[1 - \beta(\hat n)\,(kd)^2\Big],\qquad \beta = \frac{3}{16} - \frac{1}{24}\,(n_x^4 + n_y^4 + n_z^4),$$

which is $7/48 = 0.1458$ along [100], $1/6$ along [110], $25/144 = 0.1736$ along [111].
Measured at $kd = 0.01$ in six directions: 0.14583, 0.16667, 0.17361, 0.15917, 0.16667,
0.16667, against 0.14583, 0.16667, 0.17361, 0.15917, 0.16667, 0.16667 from the formula.

### 3.3 Long waves: speed, isotropy, sideways

Twenty-five directions ([100], [110], [111], [210], [321] and 20 random), at
$kd = 10^{-3}$ and $2\times10^{-3}$, leading order by extrapolating the two.

| Read-out | Value | Frozen mark |
|---|---|---|
| $c^2$, mean over directions and both waves | 31.999999999997 | |
| spread of $c$ over directions and both waves | $3.0\times10^{-14}$ | $10^{-9}$ |
| largest squared along-$k$ fraction of the fitted vector | $7\times10^{-18}$ | $10^{-6}$ |
| largest part of a wave that the fitted vector misses | $3\times10^{-8}$ | |
| third largest frequency at $kd = 10^{-3}$ | of order $10^{-16}$ | |

### 3.4 Handedness: none, at any wavelength

| Read-out | Value |
|---|---|
| $\lvert g\rvert$ along [100] and [111] (frozen mark $10^{-6}$) | below $4\times10^{-13}$ |
| $\lvert g\rvert$ over all 25 directions | below $5\times10^{-13}$ |
| extra: largest relative difference between the two waves, 5,096 wave vectors | $1.3\times10^{-15}$ |
| extra: the same along [100], [111], [110] for $kd$ from 0.05 to 6 | below $2\times10^{-14}$ |

The two waves are not close. They are equal, to the last digit the arithmetic keeps, at
every wave vector tried, in a net that has one hand.

**Why (mine; an argument, not a proof anyone has checked).** By K3 the same motion can be
described on the net of cells, where the ring sums sit on the joins and the rates sit on the
rings: the two fields change places. That net is the first one turned through a point. So
"change the two fields over, turn through a point, and run time backwards" maps the medium
onto itself and each wave vector onto itself. For long waves, doing this twice reverses
every sideways vector. A symmetry of that kind, one that includes running time backwards
and that reverses on being done twice, forces the states it acts on to come in pairs of
equal frequency. The numbers say the pairing holds at every wavelength, not only for long
waves.

**What it depends on.** The frozen energy: one $\rho$ for every contact, one $\kappa$ for
every ring, and no other terms. Terms that couple two rings or two contacts were left out.
Whether the equality survives them was not tested.

### 3.5 What the measurements now ask of the grain

*Measured, retrieved today (stored copy of 2026-10-07).* The arrival times of photons from
the gamma-ray burst GRB 221009A, seen by LHAASO, show no dependence of speed on energy. For
a dependence going as the square of the energy the limit is $E_{QG,2} > 6\times10^{-8}$
Planck energies at 95 per cent confidence (LHAASO Collaboration, Phys. Rev. Lett. 133,
071501 (2024), arXiv:2402.06009).

*Mine.* With the usual convention $E^2 = p^2c^2\,[1 - (E/E_{QG,2})^2]$ (*from memory, not
retrieved today*), the long-wave formula of §3.2 gives $d = \hbar c/(E_{QG,2}\sqrt{2\beta})$.
With $E_{QG,2} > 7.3\times10^{11}$ GeV and the smallest $\beta$:

$$d \lesssim 5\times10^{-28}\ \text{m}.$$

| Medium | What sets the bound on the grain | Bound |
|---|---|---|
| gear medium, derivation 1 | rotation of polarization (handedness) | about $10^{-50}$ m |
| one number per contact | spread of arrival times | about $5\times10^{-28}$ m |

The Planck length, $1.6\times10^{-35}$ m, is inside the second bound and was outside the
first by fifteen orders.

### 3.6 A cost for the number itself

If the energy also charged for the number, as $\tfrac12\mu^2\sum a^2$, every squared
frequency rises by $\mu^2/\rho$. Checked at one wave vector with $\mu^2 = 0.01$: the four
still patterns move to 0.0100 and the two waves from 2.740567 to 2.750567. So light gets a
rest frequency and four further motions appear. The two-wave result needs the cost for the
number itself to be exactly zero. That is assumption M2, and it is this medium's form of the
debt that derivation 1 found.

## 4. The charge count

### 4.1 Reading R: the rate as the field

The count on a sphere is the sum of $\rho\dot a$ outward over its three contacts. Its rate
of change is the sum over that sphere's contacts of the forces from the rings. Every ring
that passes through a sphere comes in by one contact and leaves by another, so the sum is
zero: exactly zero in whole numbers on both of the corpus's blocks, and below
$6\times10^{-15}$ in the wave-vector form. The count is kept for any motion whatever, and
the flux of $\rho\dot a$ through any closed surface equals the counts inside.

It fails as a charge twice over. Nothing makes it a whole number. And it is built from
rates, so it reverses when every velocity is reversed, as spin does and charge does not. One
more point (*mine*): if the zero mark of a sphere may also be moved in time without effect,
this count is identically zero.

### 4.2 Reading S: the ring sum as the field

The count in a cell is the sum of the three ring sums outward. For numbers that are plain
real numbers this is identically zero (below $6\times10^{-15}$; exactly zero on the blocks):
every contact on a cell belongs to two of its three rings and is counted once each way.
There is no count.

With P it is different. The ring sum is then known only up to whole turns, each ring holds
a whole number $m$ of them, and the count in a cell is the sum of its three $m$. It is a
whole number. It can change only when one ring gains or loses a turn, and that moves one
unit into the cell on the other side of that ring. So the count is kept, cell by cell, and
the total over any closed surface made of rings equals the counts inside.

### 4.3 Coulomb's energy (both readings)

For reading R the least energy at fixed counts is set by the matrix of the sphere net; for
reading S by the matrix of the cell net. The two matrices have the same eigenvalues at every
wave vector tried (largest difference $6\times10^{-15}$), as K3 requires, so one table
serves both.

Long-wave stiffness of the net: 0.176777 in four directions, which is $\sqrt2/8$. So the
far energy of two counts should be $(\sqrt2/\pi)\,q_1q_2\,d/R$ in units of $1/\rho$ (reading
R) or $(2\pi)^2\kappa$ (reading S). The table gives $R$ times the energy, divided by
$\sqrt2/\pi$, for two counts on like sites; where two values are shown, sites of different
kinds differ.

| Direction | $R/d$ | frozen method | extra: block term removed |
|---|---|---|---|
| [100] | 2.83 | 0.988 | 0.988 |
| [100] | 5.66 | 0.995 | 0.995 |
| [100] | 8.49 | 0.996 | 0.997 |
| [100] | 11.31 | 0.996 | 0.998 |
| [100] | 14.14 | 0.995 | 0.999 |
| [100] | 16.97 | 0.993 | 0.999 |
| [110] | 4.00 | 0.975, 1.015 | 0.975, 1.015 |
| [110] | 8.00 | 0.994, 1.005 | 0.995, 1.006 |
| [110] | 12.00 | 0.996, 1.001 | 0.998, 1.003 |
| [110] | 16.00 | 0.994, 0.997 | 0.999, 1.002 |
| [111] | 2.45 | 0.887, 1.071 | 0.887, 1.071 |
| [111] | 4.90 | 0.974, 1.030 | 0.974, 1.030 |
| [111] | 7.35 | 0.989, 1.010 | 0.989, 1.011 |
| [111] | 9.80 | 0.993, 1.004 | 0.994, 1.005 |
| [111] | 12.25 | 0.994, 1.001 | 0.996, 1.003 |
| [111] | 14.70 | 0.993, 0.998 | 0.997, 1.002 |
| [111] | 17.15 | 0.992, 0.995 | 0.998, 1.001 |

From $8\,d$ outward every value is within 0.9 per cent of 1 by the frozen method (0.992 to
1.005). The slow fall below 1 at the largest distances is the finite grid of wave vectors,
not the medium: with the known next term of a periodic block taken out the values are 0.994
to 1.006 and close on 1 as the distance grows. Nearer than $8\,d$ the net shows: at 2.45 $d$
along [111] the energy is 11 per cent low or 7 per cent high, depending on the pair of
sites.

The energy stored in the field of one unit by itself, from the same sum: 0.7822, in the same
units.

### 4.4 Whole number, and time reversal

Reading R: fails both, as in §4.1.

Reading S with P: the count is a number of whole turns. Nothing continuous can change it, no
constant is tuned, and no law is added beyond P itself. It is built from the numbers as they
stand, with no rate in it, so it keeps its sign when every velocity is reversed. The rates
are then the other field, the one that reverses, as the magnetic field does. This is the
assignment derivation 3 used: the strain stands for the electric field and the rate of
turning for the magnetic one.

### 4.5 The row of rings stores nothing (with P)

On the corpus's $4^3$ block (512 cells): one cell is given $+1$ and another $-1$ by a row of
rings each holding one whole turn, and the numbers are then relaxed to least energy. Two
different rows are tried for each pair of cells. Energies in units of $\kappa$.

| Cells apart | Rings in the two rows | Energy before relaxing | Least energy, row 1 | Least energy, row 2 | From the cell net alone | Block part | Largest ring field, in turns |
|---|---|---|---|---|---|---|---|
| 1 | 1, 9 | 19.7, 177.7 | 13.2109 | 13.2109 | 13.1338 | 0.0771 | 0.67 |
| 2 | 2, 8 | 39.5, 157.9 | 19.8934 | 19.8934 | 19.6621 | 0.2313 | 0.50 |
| 4 | 4, 6 | 79.0, 118.4 | 24.8047 | 24.8047 | 24.2650 | 0.5397 | 0.38 |
| 6 | 6, 8 | 118.4, 157.9 | 27.8112 | 27.8112 | 26.3462 | 1.4650 | 0.36 |
| 8 | 8, 8 | 157.9, 157.9 | 28.3837 | 28.3837 | 26.6103 | 1.7734 | 0.36 |
| 10 | 10, 10 | 197.4, 197.4 | 30.0638 | 30.0638 | 26.9795 | 3.0843 | 0.35, 0.36 |

- The two rows give the same least energy to $7\times10^{-16}$ or better in every case,
  including a row of one ring against a row of nine.
- The least energy does not grow with the length of the row. Before relaxing it is 19.7 per
  ring; after, it is the energy of two counts and their attraction.
- It equals the value from the cell net alone plus a part that is the uniform field of a
  pair in a periodic block. That part depends on where the two counts are and not on the
  row; it would be absent in an unbounded medium.
- *Extra.* For cells 2 to 8 apart the two rows differ by whole turns of 62 to 95 single
  contacts, to $2\times10^{-15}$: turning a contact through a whole turn is what moves the
  row, and it costs nothing. For the pair 10 apart the two rows go opposite ways round the
  periodic block.
- *Extra, and a limit on the first two lines of the table.* P says each ring takes the whole
  number that makes its energy least, which requires every ring field to stay under half a
  turn. One cell apart the ring between the two counts holds 0.67 of a turn, and two apart
  0.50. Those two states are therefore not states of least energy under P: the pair falls
  back together. From four cells apart the largest is 0.38 or less, and around a single unit
  it tends to one third. A single unit count is stable against the loss of a turn.

## 5. The frozen expectations

| | Expectation | Outcome |
|---|---|---|
| E1 | two branches everywhere, nothing else | right |
| E2 | sideways, isotropic; the number in $c^2$ unknown | right; the number is 32 |
| E3 | one cell per sphere, three rings each, mirror net | right |
| E4 | no handedness along the axes, exactly | right |
| E5 | the two waves differ at order $(kd)^2$ away from the axes | **wrong**: they do not differ anywhere |
| E6 | charge passes only with the angle; reading R fails F3 and F4 | right |
| E7 | a cost for the number gives a rest frequency | right |

## 6. Extras that bear on what comes next

### 6.1 What the two constants are worth

If the unit count of reading S is the unit of charge, the far energy of §4.3 is Coulomb's:
$4\sqrt2\,\pi\,\kappa\,d/R = \alpha\hbar c/R$. With $c^2 = 32\,\kappa d^2/\rho$ that fixes both
constants for any $d$:

$$\kappa = \frac{\alpha\hbar c}{4\sqrt2\,\pi\,d},\qquad \rho = \frac{4\sqrt2}{\pi}\,\frac{\alpha\hbar\,d}{c},\qquad \sqrt{\kappa\rho} = \frac{\alpha\hbar}{\pi}.$$

This is bookkeeping, not a derivation of $\alpha$: the size of the unit of charge goes in. It
agrees with the earlier finding on this branch that reading $\alpha$ as a ratio of two
impedances is a relabelling until the medium supplies both
(`research/2026-12-21_two-layer-reading-and-alpha-as-layer-ratio_note.md`).

### 6.2 The energy in the field of one unit

From §4.3 the field of a single unit count stores $\tfrac12(2\pi)^2\,0.7822\,\kappa =
15.4\,\kappa$, which by §6.1 is

$$E_{\text{field}} = 0.87\,\frac{\alpha\hbar c}{d}.$$

*Standard:* this is the old problem of the electron's field energy, here with the grain as
the cut-off. It equals the electron's rest energy for $d = 2.4$ fm. The bound of §3.5 puts
$d$ below $5\times10^{-28}$ m, where the field energy would be about $5\times10^{12}$
electron masses. Even at the weaker bound from fast electrons on this branch
($6\times10^{-18}$ m, `research/2026-12-21_voxel-pitch-node-locked-matter-kill-tests_note.md`,
its table of bounds) it is about 400 electron masses.

Two cautions. The number 0.87 uses the small-signal energy right up to the unit's own cell,
where each ring holds a third of a turn, so it is good to a factor of order one and no
better. And it is the energy of a bare unit sitting in one cell; a pattern spread over many
cells would store less. Either way, on this medium the mass is not explained by the field of
a unit count, and it is the place where the program's success test (the muon's mass ratio)
will be hardest.

### 6.3 Where the two kinds of count sit

Reading S's count sits in the cells, that is, in the gaps between spheres, and is read from
the patterns on the three rings round the gap. Reading R's count sits on the spheres, is
built from the field that reverses with time, and is zero if the zero marks are free in time
as well. Judged by time reversal alone, the first behaves as electric charge and the second
as magnetic charge, which is not seen. *Grant* asked aloud what the gaps between voxels
contribute (`research/2026-12-21_spoken-discussion-after-the-turning-lock-run_note.md`,
item 4, parked). On this medium the gap is where the count is read, from the patterns on the
three rings round it.

## 7. How this sits against the stock-take, and what it still owes

Against the five requirements of
`research/2026-12-21_what-derivations-1-to-4-require-of-the-medium_note.md`:

| | Requirement | On this medium |
|---|---|---|
| R1 | exactly two sideways waves, no rest frequency | met, given M2 |
| R2 | no handedness | met, for the frozen energy; a one-handed net with no handedness in its light |
| R3 | a bend, and the ratio 7 to 4 | not attempted. P supplies a bend in the ring energy; a bend of that kind alone gave 3 to 1 in derivation 2 |
| R4 | a kept Coulomb field and a count | met, given P |
| R5 | a lock that is steady, has one energy and can move | not attempted. The unit count is a candidate: it is stable, and it moves when a ring gains a turn |

Debts, all of them *Grant's* to rule on:

1. **M2, no preferred zero on a sphere.** Assumed. Everything in §3 needs it exactly (§3.6).
2. **P, the number is an angle.** Assumed. Everything in §4 that passes needs it.
3. **What the number is.** Not said. The rigid turn of a sphere, the variable of derivations
   1 to 4, is not in this model, so nothing here spins.
4. **Only the nearest terms were kept.** The exact equality of the two waves was shown for
   that energy only.
5. **The mass** (§6.2).
6. **Centres.** The spheres' positions do not enter this model at all. Whether that removes
   the "centres held" debt or hides it was not examined.

Not attempted: a lock, inertia, the bend, 7 to 4, why one unit, what it costs to make a
pair.

**2026-12-22, correction and addition.** The entry under R3 above, that P supplies a bend in
the ring energy, was loose. With the ring energy of the frozen note the medium is exactly
linear until a ring reaches half a turn, so it has no bend
(`research/2026-12-21_contact-pattern-medium-lock-and-mass_result.md`, §5). For that ring
energy the caution in §6.2 does not apply either: the figure 0.87 is exact. That note also
records that this medium is, in standard terms, compact lattice electrodynamics, and that
the count of reading S is what that literature names a magnetic monopole of the lattice.

## 8. Corpus points (nothing edited)

The operators and counts used, and reproduced:

- `src/ave/topological/srs_dec.py`:33: "1-cochains  scalars on oriented edges (n_edges)"
- `research/2026-07-03_srs-dec-operators_result.md`:74: "| 3 | 216 | 324 | 324 | 10 (every edge) | 10 |"
- `research/2026-07-03_srs-dec-operators_result.md`:198: "`b₁ = E − rank(∂₁) − rank(∂₂) = 324 − 215 − 106 = 3`"

The surplus that §2 resolves, and a conclusion that was drawn from the net having no cells:

- `research/2026-07-03_srs-dec-operators_result.md`:195: "OVER-COMPLETE on the full 10-ring face set"
- `src/ave/topological/srs_dec_punctured.py`:34: "complex is a 2-COMPLEX (0-,1-,2-cells; NO 3-cells). On a 2-complex:"
- `src/ave/topological/srs_dec_punctured.py`:38: "doc §4). => the BALL puncture opens NO source-free harmonic DOF on this"

That module says in its own words that a freedom for the flux enclosed by a ball is what a
net with cells would have. §2 shows the net has cells, one per sphere, fixed by the rings
with no choice to make. The count of reading S is that enclosed-flux freedom. Whether this
changes the outcome of that earlier line of work was not examined here; it is flagged for
*Grant*.

## 9. Checks, and departures from the frozen method

- **Loading the corpus's operators.** The corpus package would not load as a whole on this
  machine (a library it imports at start-up is absent). Its two files, the net builder and
  the operator module, were loaded directly and run unchanged. A numeric library they need
  was installed outside the repository.
- **Grid for the static field.** The frozen note asked for at least $64^3$ wave vectors.
  Used: $48^3$ and $96^3$, extrapolated in the grid size to remove the constant that a
  finite grid adds. The column "block term removed" is an extra.
- **With P.** The frozen note asked for two rows between the same two cells. Done for six
  pairs of cells.
- **Identities.** Zero-mark shifts are invisible to every ring, and ring sums cancel over
  every cell: below $6\times10^{-15}$ at 200 random wave vectors; exactly zero on both
  blocks.
- **Two builds agree.** The independent wave-vector form and the corpus's $4^3$ block give
  the same 768 squared frequencies to $10^{-13}$.
- **No frozen test was changed.** One frozen expectation was wrong (E5).
- No engine code was run and nothing was stepped in time.

## 10. Sources

On this branch: the frozen note; the result notes of derivations 1, 2, 3 and 4; the
stock-take; the two-layer note; the kill-test note.

*Retrieved today (stored copy of 2026-10-07):* LHAASO Collaboration, "Stringent Tests of
Lorentz Invariance Violation from LHAASO Observations of GRB 221009A", Phys. Rev. Lett. 133,
071501 (2024), arXiv:2402.06009.

*From memory, not retrieved today:* the convention for $E_{QG,2}$; the Planck energy
$1.22\times10^{19}$ GeV; $\hbar c = 1.973\times10^{-16}$ GeV m; $\alpha\hbar c = 1.44$ MeV fm;
the description of srs in the crystal-net literature as its own dual.

Scripts and outputs: appendix below; copies are kept with the project's working files.

---

## Appendix: scripts and outputs

Run with the corpus's source folder unchanged. Python 3.13, numpy 2.5.

### Script: corpus_loader.py

```python
"""Load the corpus's net builder and whole-number operators as they stand, without running the
package's top-level start-up files (which need a library that is not on this machine)."""
import sys, types
SRC = "/home/user/ave-core/src"
for name, sub in (("ave", "ave"), ("ave.core", "ave/core"), ("ave.topological", "ave/topological")):
    m = types.ModuleType(name); m.__path__ = [f"{SRC}/{sub}"]; sys.modules[name] = m
from ave.topological.srs_dec import build_srs_dec  # noqa: E402
from ave.core.chiral_lattice import build_srs_net   # noqa: E402
```

### Script: cp_struct.py

```python
"""Structure of the srs net with its ten-rings: counts, cells, net of cells.
Uses the corpus's whole-number operators (build_srs_dec). Static combinatorics and
linear algebra only; no time step."""
import sys, itertools, json
import numpy as np
from corpus_loader import build_srs_dec

def unwrap(net, ring):
    """positions of a ring's spheres, walked along contacts with nearest images"""
    box = net.box
    p = [net.pos[ring[0]].copy()]
    for a, b in zip(ring[:-1], ring[1:]):
        dlt = net.pos[b] - net.pos[a]
        dlt -= box * np.round(dlt / box)
        p.append(p[-1] + dlt)
    return np.array(p)

def main(L):
    dec = build_srs_dec(L=L)
    net = dec.net
    V, E, F = dec.n_nodes, dec.n_edges, dec.n_faces
    D1 = dec.D1.toarray(); D2 = dec.D2.toarray()
    out = {"L": L, "V": V, "E": E, "F": F}
    out["max_abs_D1D2"] = float(np.abs(D1 @ D2).max())
    r1 = int(np.linalg.matrix_rank(D1)); r2 = int(np.linalg.matrix_rank(D2))
    out.update(rank_D1=r1, rank_D2=r2, b1=E - r1 - r2, b2=F - r2)
    # nearest-neighbour distance
    box = net.box
    u = 0; v = net.neighbors[0][0]
    dl = net.pos[v] - net.pos[u]; dl -= box * np.round(dl / box)
    out["contact_length"] = float(np.linalg.norm(dl))
    # K1: rings per contact; distance sets of rings
    rings_per_edge = np.abs(D2).sum(axis=1)
    out["rings_per_contact_min_max"] = [int(rings_per_edge.min()), int(rings_per_edge.max())]
    sig = []
    for ring in dec.faces:
        p = unwrap(net, list(ring))
        dd = np.sort(np.linalg.norm(p[:, None, :] - p[None, :, :], axis=2)[np.triu_indices(10, 1)])
        sig.append(dd)
    sig = np.array(sig)
    out["ring_distance_sets_max_spread"] = float(np.abs(sig - sig[0]).max())
    # closing check: the walk round each ring returns to its start
    close = 0.0
    for ring in dec.faces:
        p = unwrap(net, list(ring) + [ring[0]])
        close = max(close, float(np.linalg.norm(p[-1] - p[0])))
    out["ring_closure_max"] = close
    # K2: cells. Edge sets of rings
    eidx = {e: i for i, e in enumerate(dec.edges)}
    esets = []
    for ring in dec.faces:
        n = len(ring)
        esets.append(frozenset(eidx[(min(ring[i], ring[(i + 1) % n]), max(ring[i], ring[(i + 1) % n]))] for i in range(n)))
    by_edge = {}
    for f, es in enumerate(esets):
        for e in es:
            by_edge.setdefault(e, []).append(f)
    key2ring = {es: f for f, es in enumerate(esets)}
    shared_hist = {}
    cells = set()
    pairs_cancel = 0
    for f in range(F):
        nb = set(g for e in esets[f] for g in by_edge[e] if g > f)
        for g in nb:
            sh = len(esets[f] & esets[g])
            shared_hist[sh] = shared_hist.get(sh, 0) + 1
            sym = esets[f] ^ esets[g]
            if len(sym) == 0:
                pairs_cancel += 1
            h = key2ring.get(frozenset(sym))
            if h is not None:
                cells.add(tuple(sorted((f, g, h))))
    cells = sorted(cells)
    out["pairs_of_distinct_rings_that_cancel"] = pairs_cancel
    out["shared_contacts_between_ring_pairs_hist"] = {str(k): v for k, v in sorted(shared_hist.items())}
    out["cells_found"] = len(cells)
    # signed check and D3
    D3 = np.zeros((F, len(cells)))
    bad = 0
    for c, (f, g, h) in enumerate(cells):
        ok = False
        for sg, sh_ in itertools.product((1, -1), repeat=2):
            if np.abs(D2[:, f] + sg * D2[:, g] + sh_ * D2[:, h]).max() == 0:
                D3[f, c], D3[g, c], D3[h, c] = 1, sg, sh_; ok = True; break
        bad += (not ok)
    out["cells_failing_signed_check"] = bad
    out["max_abs_D2D3"] = float(np.abs(D2 @ D3).max())
    cells_per_ring = np.abs(D3).sum(axis=1)
    out["cells_per_ring_min_max"] = [int(cells_per_ring.min()), int(cells_per_ring.max())]
    r3 = int(np.linalg.matrix_rank(D3))
    out["rank_D3"] = r3
    out["b2_with_cells"] = F - r2 - r3          # closed sheets left over once cells are filled in
    out["b3"] = len(cells) - r3
    out["euler_V-E+F-C"] = V - E + F - len(cells)
    # spheres of a cell
    cell_nodes = []
    for (f, g, h) in cells:
        cell_nodes.append(sorted(set(dec.faces[f]) | set(dec.faces[g]) | set(dec.faces[h])))
    out["spheres_per_cell_min_max"] = [min(map(len, cell_nodes)), max(map(len, cell_nodes))]
    # K3: net of cells
    nbrs = [[] for _ in cells]
    for f in range(F):
        cs = np.nonzero(D3[f])[0]
        if len(cs) == 2:
            nbrs[cs[0]].append(cs[1]); nbrs[cs[1]].append(cs[0])
    deg = [len(set(n)) for n in nbrs]
    out["cell_net_degree_min_max"] = [min(deg), max(deg)]
    # centres of cells: unwrap the cell's spheres from its first ring
    centres = []
    for c, (f, g, h) in enumerate(cells):
        pts = {}
        ring = list(dec.faces[f]); p = unwrap(net, ring)
        for n_, q in zip(ring, p): pts[n_] = q
        for other in (g, h):
            ring = list(dec.faces[other])
            # start from a sphere already placed
            i0 = next(i for i, n_ in enumerate(ring) if n_ in pts)
            ring = ring[i0:] + ring[:i0]
            p = unwrap(net, ring); p += pts[ring[0]] - p[0]
            for n_, q in zip(ring, p):
                if n_ in pts: assert np.linalg.norm(pts[n_] - q) < 1e-9
                pts[n_] = q
        centres.append(np.mean(list(pts.values()), axis=0))
    centres = np.array(centres)
    # distance from each cell centre to the nearest sphere centre, and to neighbours
    def mi(dv):
        return dv - box * np.round(dv / box)
    dmin = [np.linalg.norm(mi(net.pos - c), axis=1).min() for c in centres]
    out["cell_centre_to_nearest_sphere_min_max"] = [float(min(dmin)), float(max(dmin))]
    dn = [np.linalg.norm(mi(centres[j] - centres[i])) for i in range(len(cells)) for j in set(nbrs[i])]
    out["cell_centre_to_neighbour_cell_min_max"] = [float(min(dn)), float(max(dn))]
    # is the set of cell centres the image of the sphere centres under a point inversion,
    # with joined cells mapping to touching spheres?
    def key(p):
        q = np.mod(p, box); q = np.where(np.abs(q - box) < 1e-6, 0.0, q)
        return tuple(np.round(q, 5))
    node_key = {key(p): i for i, p in enumerate(net.pos)}
    inv_ok = None
    for j in range(V):
        t = centres[0] + net.pos[j]            # x -> t - x maps sphere j to cell 0
        m = [node_key.get(key(t - c)) for c in centres]
        if None in m or len(set(m)) != V: continue
        adj_ok = all(set(m[k] for k in set(nbrs[i])) == set(net.neighbors[m[i]]) for i in range(len(cells)))
        if adj_ok: inv_ok = j; break
    out["cells_are_point_inversion_of_spheres_with_joins_kept"] = inv_ok is not None
    # is the set of cell centres also a pure shift of the sphere centres? (it must not be, if the hand differs)
    shift_ok = False
    for j in range(V):
        t = centres[0] - net.pos[j]
        m = [node_key.get(key(c - t)) for c in centres]
        if None in m or len(set(m)) != V: continue
        if all(set(m[k] for k in set(nbrs[i])) == set(net.neighbors[m[i]]) for i in range(len(cells))):
            shift_ok = True; break
    out["cells_are_a_pure_shift_of_spheres_with_joins_kept"] = shift_ok
    print(json.dumps(out))

if __name__ == "__main__":
    main(int(sys.argv[1]))
```

### Script: cp_bloch.py

```python
"""Wave-vector form of the one-number-per-contact medium on the srs net.
Independent builder: repeating cell of 4 spheres, 6 contacts, 6 ten-rings, 4 cells.
Positions and joins are read from the corpus's net (L = 3 block); everything else is rebuilt.
Static linear algebra only."""
import itertools, json
import numpy as np
from corpus_loader import build_srs_net

A_CUBE = 2.0 * np.sqrt(2.0)          # cube side in units of the sphere diameter d
PRIM = 0.5 * A_CUBE * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]], float)   # body-centred translations
PINV = np.linalg.inv(PRIM)

def lattice_coords(v):
    """integer coordinates of a translation in the body-centred basis, or None"""
    c = v @ PINV
    r = np.round(c)
    return tuple(int(x) for x in r) if np.abs(c - r).max() < 1e-6 else None

class Cell:
    def __init__(self):
        net = build_srs_net(L=3)
        box = net.box
        pos = net.pos
        # basis: 4 spheres, no two related by a body-centred translation
        basis = []
        for i in range(net.n_nodes):
            if all(lattice_coords(pos[i] - pos[j]) is None for j in basis):
                if all(lattice_coords(pos[i] - pos[j] - box * np.round((pos[i] - pos[j]) / box)) is None for j in basis):
                    basis.append(i)
            if len(basis) == 4: break
        self.bpos = pos[basis].copy()
        # joins of each basis sphere: (beta, T)
        self.nb = []
        for a, i in enumerate(basis):
            lst = []
            for p, j in enumerate(net.neighbors[i]):
                dl = pos[j] - pos[i]; dl -= box * np.round(dl / box)
                tgt = self.bpos[a] + dl
                found = None
                for b in range(4):
                    T = lattice_coords(tgt - self.bpos[b])
                    if T is not None: found = (b, T); break
                assert found is not None
                lst.append(found)
            self.nb.append(lst)
        # canonical contacts: (a, b, T) once each
        self.edges = []
        self.eidx = {}
        for a in range(4):
            for (b, T) in self.nb[a]:
                rev = (b, a, tuple(-t for t in T))
                if rev in self.eidx: continue
                if (a, b, T) not in self.eidx:
                    self.eidx[(a, b, T)] = len(self.edges); self.edges.append((a, b, T))
        assert len(self.edges) == 6
        self.evec = np.array([self.bpos[b] + np.array(T) @ PRIM - self.bpos[a] for (a, b, T) in self.edges])
        self.emid = np.array([self.bpos[a] + 0.5 * v for (a, b, T), v in zip(self.edges, self.evec)])
        self._rings()
        self._cells()

    def step(self, a, Ta, b, Tb):
        """directed step (a,Ta)->(b,Tb): (contact index, sign, translation R of the contact)"""
        T = tuple(y - x for x, y in zip(Ta, Tb))
        if (a, b, T) in self.eidx:
            return self.eidx[(a, b, T)], +1, Ta
        return self.eidx[(b, a, tuple(-t for t in T))], -1, Tb

    def _rings(self):
        found = {}
        def dfs(path):
            a, Ta = path[-1]
            if len(path) == 10:
                for (b, T) in self.nb[a]:
                    if (b, tuple(x + y for x, y in zip(Ta, T))) == path[0]:
                        steps = []
                        cyc = path + [path[0]]
                        for (p, q) in zip(cyc[:-1], cyc[1:]):
                            steps.append(self.step(p[0], p[1], q[0], q[1]))
                        key_edges = sorted((e, R) for (e, s, R) in steps)
                        # canonical up to translation: shift so the smallest translation is zero
                        R0 = min(R for (e, R) in key_edges)
                        key = tuple(sorted((e, tuple(x - y for x, y in zip(R, R0))) for (e, R) in key_edges))
                        if key not in found:
                            found[key] = [(e, s, tuple(x - y for x, y in zip(R, R0))) for (e, s, R) in steps]
                return
            for (b, T) in self.nb[a]:
                nxt = (b, tuple(x + y for x, y in zip(Ta, T)))
                if nxt in path: continue
                path.append(nxt); dfs(path); path.pop()
        for a in range(4):
            dfs([(a, (0, 0, 0))])
        self.rings = list(found.values())
        self.ring_keys = list(found.keys())

    def _cells(self):
        """cells: three rings whose contacts cancel; found in absolute labels"""
        # absolute ring instances near the origin
        shifts = list(itertools.product(range(-3, 4), repeat=3))
        inst = {}
        for f, key in enumerate(self.ring_keys):
            for S in shifts:
                es = frozenset((e, tuple(x + y for x, y in zip(R, S))) for (e, R) in key)
                inst[es] = (f, S)
        cells = {}
        base = [frozenset(key) for key in self.ring_keys]
        by_edge = {}
        for es, lab in inst.items():
            for x in es: by_edge.setdefault(x, []).append(es)
        for f, es in enumerate(base):
            for other in set(o for x in es for o in by_edge[x]):
                if other == es: continue
                sym = es ^ other
                if sym in inst and len(sym) == 10:
                    trip = [(f, (0, 0, 0)), inst[other], inst[sym]]
                    S0 = min(S for (_, S) in trip)
                    key = tuple(sorted((g, tuple(x - y for x, y in zip(S, S0))) for (g, S) in trip))
                    cells[key] = True
        self.cells = list(cells.keys())

    # ---- matrices at wave vector k (Cartesian, units 1/d) ----
    def ph(self, k, T):
        return np.exp(1j * (k @ (np.array(T) @ PRIM)))

    def d0(self, k):
        M = np.zeros((6, 4), complex)
        for e, (a, b, T) in enumerate(self.edges):
            M[e, b] += self.ph(k, T); M[e, a] -= 1.0
        return M

    def d1(self, k):
        M = np.zeros((len(self.rings), 6), complex)
        for f, steps in enumerate(self.rings):
            for (e, s, R) in steps:
                M[f, e] += s * self.ph(k, R)
        return M

    def d2(self, k):
        """cells x rings; signs fixed so that d2 d1 = 0"""
        M = np.zeros((len(self.cells), len(self.rings)), complex)
        d1 = self.d1(k)
        for c, trip in enumerate(self.cells):
            rows = [d1[g] * self.ph(k, S) for (g, S) in trip]
            ok = False
            for s1, s2 in itertools.product((1, -1), repeat=2):
                if np.abs(rows[0] + s1 * rows[1] + s2 * rows[2]).max() < 1e-9:
                    sg = (1, s1, s2); ok = True; break
            assert ok, "cell does not close"
            for (g, S), s in zip(trip, sg):
                M[c, g] += s * self.ph(k, S)
        return M

if __name__ == "__main__":
    C = Cell()
    out = {"contacts": len(C.edges), "rings": len(C.rings), "cells": len(C.cells)}
    rng = np.random.default_rng(1)
    w1 = w2 = 0.0
    for _ in range(200):
        k = rng.uniform(-3, 3, 3)
        w1 = max(w1, np.abs(C.d1(k) @ C.d0(k)).max()); w2 = max(w2, np.abs(C.d2(k) @ C.d1(k)).max())
    out["max_abs_rings_of_zero_mark_shift"] = float(w1); out["max_abs_cells_of_ring_sums"] = float(w2)
    out["contact_lengths"] = [float(np.linalg.norm(v)) for v in C.evec]
    print(json.dumps(out))
```

### Script: cp_waves.py

```python
"""Wave count on the one-number-per-contact medium. Units d = kappa = rho = 1.
Static linear algebra on 6 by 6 matrices; one check against the corpus's 4-cube block."""
import json, sys
import numpy as np
from cp_bloch import Cell, PRIM, PINV, A_CUBE
from corpus_loader import build_srs_dec

C = Cell()
B = 2 * np.pi * PINV.T            # rows: reciprocal vectors of the repeating cell
out = {}

def freqs(k):
    """all six frequencies at k (singular values of contacts->rings), ascending"""
    s = np.linalg.svd(C.d1(k), compute_uv=False)
    return np.sort(s)

# ---- 0. check against the corpus's block: same list of squared frequencies ----
L = 4
dec = build_srs_dec(L=L)
D2 = dec.D2.toarray()
ev_block = np.sort(np.linalg.eigvalsh(D2 @ D2.T))
ev_bloch = []
for n1 in range(2 * L):
    for n2 in range(L):
        for n3 in range(L):
            k = 2 * np.pi / (L * A_CUBE) * np.array([n1, n2, n3], float)
            ev_bloch.extend(freqs(k) ** 2)
ev_bloch = np.sort(np.array(ev_bloch))
out["block_vs_wavevector_form_max_diff"] = float(np.abs(ev_block - ev_bloch).max())
out["block_number_of_values"] = int(len(ev_block))

# ---- 1. T1 / T3: number of nonzero branches over the whole cell of wave vectors ----
N = 16
counts = {}
top = 0.0; low_nonzero = 1e9; big_zero = 0.0
ks = [((np.array([i, j, l]) + 0.5) / N) @ B for i in range(N) for j in range(N) for l in range(N)]
rng = np.random.default_rng(7)
ks += [rng.uniform(0, 1, 3) @ B for _ in range(1000)]
for k in ks:
    s = freqs(k); lam = s ** 2
    n = int((lam > 1e-10 * lam.max()).sum())
    counts[n] = counts.get(n, 0) + 1
    top = max(top, s.max()); low_nonzero = min(low_nonzero, s[-2]); big_zero = max(big_zero, s[-3])
out["T1_T3_wave_vectors_sampled"] = len(ks)
out["T1_T3_nonzero_branch_count_histogram"] = {str(a): b for a, b in counts.items()}
out["largest_frequency"] = float(top)
out["smallest_of_the_two_moving_frequencies_sampled"] = float(low_nonzero)
out["largest_of_the_four_still_frequencies_sampled"] = float(big_zero)

# ---- 2. long waves ----
dirs = {"[100]": [1, 0, 0], "[110]": [1, 1, 0], "[111]": [1, 1, 1], "[210]": [2, 1, 0], "[321]": [3, 2, 1]}
for i in range(20):
    v = rng.normal(size=3); dirs[f"random{i+1}"] = list(v)
lw = {}
c_all = []
for name, v in dirs.items():
    n = np.array(v, float); n /= np.linalg.norm(n)
    rec = {}
    sp = {}
    for kd in (1e-3, 2e-3):
        s = freqs(kd * n)
        sp[kd] = s[-2:] / kd
        rec[f"speeds_kd={kd:g}"] = [float(x) for x in sp[kd]]
        rec[f"third_largest_frequency_kd={kd:g}"] = float(s[-3])
    c0 = (4 * sp[1e-3] - sp[2e-3]) / 3
    rec["speeds_leading_order"] = [float(x) for x in c0]
    rec["g=(w+-w-)/(w_mean k d) at kd=1e-3"] = float((sp[1e-3][1] - sp[1e-3][0]) / np.mean(sp[1e-3]) / 1e-3)
    # polarization fit at kd = 1e-3
    k = 1e-3 * n
    U, S, Vh = np.linalg.svd(C.d1(k))
    order = np.argsort(S)[-2:]
    fr = []; res = []
    G = np.array([C.evec[e] * np.exp(1j * (k @ C.emid[e])) for e in range(6)])
    for o in order:
        a = Vh[o].conj()
        Afit, *_ = np.linalg.lstsq(G, a, rcond=None)
        res.append(float(np.linalg.norm(G @ Afit - a) ** 2 / np.linalg.norm(a) ** 2))
        fr.append(float(abs(Afit @ n) ** 2 / np.linalg.norm(Afit) ** 2))
    rec["along_k_fraction_of_fitted_vector"] = fr
    rec["fit_residual_fraction"] = res
    # next order: w/(c0 k) - 1 = beta (kd)^2
    nxt = {}
    cm = float(np.mean(c0))
    for kd in (0.02, 0.05, 0.1, 0.2):
        s = freqs(kd * n)[-2:]
        nxt[f"kd={kd:g}"] = [float((x / (cm * kd) - 1) / kd ** 2) for x in s]
    rec["(w/(c k)-1)/(kd)^2 for the two waves"] = nxt
    lw[name] = rec; c_all.extend(c0)
c_all = np.array(c_all)
out["long_waves"] = lw
out["speed_mean"] = float(c_all.mean())
out["speed_squared_mean"] = float((c_all ** 2).mean())
out["speed_relative_spread_all_directions_both_waves"] = float((c_all.max() - c_all.min()) / c_all.mean())
out["max_abs_g_100_111"] = float(max(abs(lw["[100]"]["g=(w+-w-)/(w_mean k d) at kd=1e-3"]), abs(lw["[111]"]["g=(w+-w-)/(w_mean k d) at kd=1e-3"])))
out["max_abs_g_all_directions"] = float(max(abs(r["g=(w+-w-)/(w_mean k d) at kd=1e-3"]) for r in lw.values()))
out["max_along_k_fraction"] = float(max(max(r["along_k_fraction_of_fitted_vector"]) for r in lw.values()))
out["max_fit_residual"] = float(max(max(r["fit_residual_fraction"]) for r in lw.values()))

# ---- 3. the two waves along the axes at all wavelengths: are they exactly equal? ----
ax = {}
for name in ("[100]", "[111]", "[110]"):
    n = np.array(dirs[name], float); n /= np.linalg.norm(n)
    d = []
    for kd in np.linspace(0.05, 6.0, 120):
        s = freqs(kd * n)[-2:]
        d.append(abs(s[1] - s[0]) / np.mean(s))
    ax[name] = float(max(d))
out["max_relative_difference_of_the_two_waves_for_kd_up_to_6"] = ax

# ---- 4. a cost for the number itself: mu2 * sum a^2 ----
mu2 = 0.01
k = 0.3 * np.array([0.3, -0.5, 0.8])
M = C.d1(k).conj().T @ C.d1(k) + mu2 * np.eye(6)
out["with_a_cost_0.01_for_the_number_itself_squared_frequencies"] = [float(x) for x in np.sort(np.linalg.eigvalsh(M))]
out["same_wave_vector_without_it"] = [float(x) for x in freqs(k) ** 2]
print(json.dumps(out))
```

### Script: cp_waves2.py

```python
"""Extra read-outs for the wave count: are the two waves equal over the whole cell of wave
vectors; the squared frequency as a sum of cosines; the next-order coefficient."""
import json
import numpy as np
from cp_bloch import Cell, PRIM, PINV
C = Cell(); B = 2 * np.pi * PINV.T
out = {}
rng = np.random.default_rng(7)
N = 16
ks = [((np.array([i, j, l]) + 0.5) / N) @ B for i in range(N) for j in range(N) for l in range(N)]
ks += [rng.uniform(0, 1, 3) @ B for _ in range(1000)]
worst = 0.0
for k in ks:
    s = np.sort(np.linalg.svd(C.d1(k), compute_uv=False))[-2:]
    worst = max(worst, (s[1] - s[0]) / s.mean())
out["max_relative_difference_of_the_two_waves_over_5096_wave_vectors"] = float(worst)
# squared frequency = half the trace of (contacts->rings)^dagger (contacts->rings): a sum of cosines
coef = {}
for steps in C.rings:
    for (e1, s1, R1) in steps:
        for (e2, s2, R2) in steps:
            if e1 != e2: continue
            T = tuple(x - y for x, y in zip(R1, R2))
            coef[T] = coef.get(T, 0.0) + 0.5 * s1 * s2
# group by Cartesian translation
cart = {}
for T, c in coef.items():
    v = tuple(np.round(np.array(T) @ PRIM / (np.sqrt(2.0)), 6))   # in units of d*sqrt(2) = half the cube side
    cart[v] = cart.get(v, 0.0) + c
shells = {}
for v, c in cart.items():
    key = (round(float(np.dot(v, v)), 6), round(c, 9))
    shells[key] = shells.get(key, 0) + 1
out["squared_frequency_cosine_series: (|T|^2 in units of (cube side/2)^2, coefficient) -> number of translations"] = {str(k): n for k, n in sorted(shells.items())}
def lam_series(k):
    return sum(c * np.cos(k @ (np.array(T) @ PRIM)) for T, c in coef.items())
k = np.array([0.31, -0.7, 1.3])
s = np.sort(np.linalg.svd(C.d1(k), compute_uv=False))[-2:]
out["series_check_at_one_wave_vector"] = [float(lam_series(k)), float(s[0] ** 2), float(s[1] ** 2)]
# next-order coefficient against 3/16 - (1/24) sum n^4
chk = []
for v in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [2, 1, 0], [3, 2, 1], [0.3, -0.5, 0.8]):
    n = np.array(v, float); n /= np.linalg.norm(n)
    kd = 0.01
    s = np.sort(np.linalg.svd(C.d1(kd * n), compute_uv=False))[-1]
    beta = -(s / (np.sqrt(32.0) * kd) - 1) / kd ** 2
    chk.append([v, float(beta), float(3 / 16 - (n ** 4).sum() / 24)])
out["next_order: direction, measured beta at kd=0.01, 3/16 - (1/24) sum n_i^4"] = chk
print(json.dumps(out, indent=1))
```

### Script: cp_charge.py

```python
"""Charge count, static part. Units d = kappa = rho = 1.
Least energy of two counts on the sphere net (reading R) from the 4 by 4 matrix
(zero-mark shifts -> contacts)^dagger (same), summed over N^3 wave vectors; the same matrix for
the net of cells (reading S). Static linear algebra and sums only."""
import json, sys
import numpy as np
from cp_bloch import Cell, PRIM, PINV, A_CUBE
C = Cell(); B = 2 * np.pi * PINV.T
out = {}
VCELL = abs(np.linalg.det(PRIM))
out["volume_of_repeating_cell"] = float(VCELL)

# reading S uses cells x rings; its 4x4 matrix has the same eigenvalues as the sphere net's
rng = np.random.default_rng(3)
w = 0.0
for _ in range(300):
    k = rng.uniform(0, 1, 3) @ B
    e0 = np.sort(np.linalg.eigvalsh(C.d0(k).conj().T @ C.d0(k)))
    e2 = np.sort(np.linalg.eigvalsh(C.d2(k) @ C.d2(k).conj().T))
    w = max(w, np.abs(e0 - e2).max())
out["sphere_net_vs_cell_net_matrix_eigenvalues_max_diff"] = float(w)

# long-wave stiffness of the sphere net
sig = {}
for name, v in (("[100]", [1, 0, 0]), ("[110]", [1, 1, 0]), ("[111]", [1, 1, 1]), ("[321]", [3, 2, 1])):
    n = np.array(v, float); n /= np.linalg.norm(n)
    kd = 1e-3
    lam = np.sort(np.linalg.eigvalsh(C.d0(kd * n).conj().T @ C.d0(kd * n)))[0]
    sig[name] = float(4 * lam / kd ** 2 / VCELL)
out["sigma_by_direction"] = sig
sigma = np.mean(list(sig.values()))
out["sigma"] = float(sigma)
out["1/(4 pi sigma)"] = float(1 / (4 * np.pi * sigma))

def greens(N, Rs):
    """G[alpha][R] = potential at sphere (alpha, R) from a unit count on sphere (alpha, 0), N^3 grid"""
    idx = np.arange(N) / N
    res = np.zeros((4, len(Rs)))
    Tedge = np.array([np.array(T) @ PRIM for (a, b, T) in C.edges])
    for i in range(N):                      # slab by slab to keep memory small
        n2, n3 = np.meshgrid(idx, idx, indexing="ij")
        frac = np.stack([np.full_like(n2, idx[i]), n2, n3], axis=-1).reshape(-1, 3)
        k = frac @ B
        Lm = np.zeros((len(k), 4, 4), complex)
        for e, (a, b, T) in enumerate(C.edges):
            ph = np.exp(1j * (k @ Tedge[e]))
            Lm[:, a, a] += 1; Lm[:, b, b] += 1
            Lm[:, a, b] -= ph; Lm[:, b, a] -= ph.conj()
        if i == 0:
            Lm[0] = np.eye(4)               # k = 0 is left out below
        Gk = np.linalg.inv(Lm)
        if i == 0:
            Gk[0] = 0.0
        for j, R in enumerate(Rs):
            ph = np.exp(1j * (k @ R))
            for a in range(4):
                res[a, j] += (ph * Gk[:, a, a]).sum().real
    return res / N ** 3

a1, a2, a3 = PRIM
sep = []
for n in range(1, 7): sep.append(("[100]", n * (a2 + a3)))
for n in range(1, 5): sep.append(("[110]", n * (a1 + a2 + 2 * a3)))
for n in range(1, 8): sep.append(("[111]", n * (a1 + a2 + a3)))
sep.append(("zero", np.zeros(3)))
Rs = [s[1] for s in sep]
N1, N2 = int(sys.argv[1]), int(sys.argv[2])
G1 = greens(N1, Rs); G2 = greens(N2, Rs)
Ginf = (N2 * G2 - N1 * G1) / (N2 - N1)
# extra: remove the known next term of a periodic block, R^2/(6 sigma V), before extrapolating
rr = np.array([np.dot(R, R) for R in Rs])
H1 = G1 - rr / (6 * sigma * VCELL * N1 ** 3); H2 = G2 - rr / (6 * sigma * VCELL * N2 ** 3)
Ginf2 = (N2 * H2 - N1 * H1) / (N2 - N1)
rows = []
for j, (name, R) in enumerate(sep):
    r = float(np.linalg.norm(R))
    g = Ginf[:, j]
    rows.append({"direction": name, "R": r, "G_by_sublattice": [float(x) for x in g],
                 "R*G": [float(r * x) for x in g], "R*G*4*pi*sigma": [float(r * x * 4 * np.pi * sigma) for x in g],
                 "extra: R*G*4*pi*sigma with the block term removed": [float(r * x * 4 * np.pi * sigma) for x in Ginf2[:, j]],
                 f"G_N{N1}": float(G1[0, j]), f"G_N{N2}": float(G2[0, j])})
out["pairs"] = rows
far = [x for row in rows if row["R"] >= 8 for x in row["R*G*4*pi*sigma"]]
out["R*G*4*pi*sigma for R>=8: min, max"] = [float(min(far)), float(max(far))]
out["R*G for R>=8: min, max, spread/mean"] = [float(min(far) / (4 * np.pi * sigma)), float(max(far) / (4 * np.pi * sigma)), float((max(far) - min(far)) / np.mean(far))]
far2 = [x for row in rows if row["R"] >= 8 for x in row["extra: R*G*4*pi*sigma with the block term removed"]]
out["extra: with the block term removed, R*G*4*pi*sigma for R>=8: min, max"] = [float(min(far2)), float(max(far2))]
print(json.dumps(out))
```

### Script: cp_angle.py

```python
"""With assumption P (the number is an angle): a row of rings each holding one whole turn,
between two cells of the corpus's 4-cube block; the numbers relaxed to least energy by one
linear solve. Units d = kappa = 1. Static linear algebra only."""
import itertools, json, collections
import numpy as np
from corpus_loader import build_srs_dec

dec = build_srs_dec(L=4)
D2 = dec.D2.toarray()                       # contacts x rings
E, F = D2.shape
# cells, as in cp_struct.py
eidx = {e: i for i, e in enumerate(dec.edges)}
esets = []
for ring in dec.faces:
    n = len(ring)
    esets.append(frozenset(eidx[(min(ring[i], ring[(i + 1) % n]), max(ring[i], ring[(i + 1) % n]))] for i in range(n)))
by_edge = collections.defaultdict(list)
for f, es in enumerate(esets):
    for e in es: by_edge[e].append(f)
key2ring = {es: f for f, es in enumerate(esets)}
cells = set()
for f in range(F):
    for g in set(g for e in esets[f] for g in by_edge[e] if g > f):
        h = key2ring.get(frozenset(esets[f] ^ esets[g]))
        if h is not None: cells.add(tuple(sorted((f, g, h))))
cells = sorted(cells); NC = len(cells)
D3 = np.zeros((F, NC))
for c, (f, g, h) in enumerate(cells):
    for sg, sh in itertools.product((1, -1), repeat=2):
        if np.abs(D2[:, f] + sg * D2[:, g] + sh * D2[:, h]).max() == 0:
            D3[f, c], D3[g, c], D3[h, c] = 1, sg, sh; break
# orient the cells so that every ring is seen with opposite signs from its two cells
ring_cells = [np.nonzero(D3[f])[0] for f in range(F)]
nb = [[] for _ in range(NC)]
for f in range(F):
    u, v = ring_cells[f]; nb[u].append((v, f)); nb[v].append((u, f))
seen = {0}; queue = collections.deque([0])
while queue:
    u = queue.popleft()
    for v, f in nb[u]:
        if v not in seen:
            if D3[f, v] == D3[f, u]: D3[:, v] *= -1
            seen.add(v); queue.append(v)
out = {"cells": NC, "max_abs_row_sum_after_orienting": float(np.abs(D3.sum(axis=1)).max()),
       "max_abs_D2D3": float(np.abs(D2 @ D3).max())}

def path(src, dst, banned=()):
    prev = {src: None}; q = collections.deque([src])
    while q:
        u = q.popleft()
        if u == dst: break
        for v, f in nb[u]:
            if v not in prev and v not in banned:
                prev[v] = (u, f); q.append(v)
    p = []; u = dst
    while prev[u] is not None:
        p.append(prev[u]); u = prev[u][0]
    return p[::-1]                      # list of (cell left, ring crossed)

def row(p):
    m = np.zeros(F)
    for (u, f) in p: m[f] += D3[f, u]
    return m

Lc = D3.T @ D3
Lc_pinv = np.linalg.pinv(Lc)
dist = {0: 0}; q = collections.deque([0])
while q:
    u = q.popleft()
    for v, f in nb[u]:
        if v not in dist: dist[v] = dist[u] + 1; q.append(v)
res = []
for target_d in (1, 2, 4, 6, 8, 10):
    cands = [c for c, dd in dist.items() if dd == target_d]
    if not cands: continue
    dst = cands[0]
    p1 = path(0, dst)
    # a second row: forbid the first cell that the first row passes through (or, for neighbours, go round)
    banned = {p1[1][0]} if len(p1) > 1 else set()
    if len(p1) == 1:
        # go round: forbid nothing, but remove the direct ring by banning nothing and choosing a longer route by hand
        f_direct = p1[0][1]
        prev = {0: None}; qq = collections.deque([0])
        while qq:
            u = qq.popleft()
            for v, f in nb[u]:
                if f == f_direct: continue
                if v not in prev: prev[v] = (u, f); qq.append(v)
        p2 = []; u = dst
        while prev[u] is not None: p2.append(prev[u]); u = prev[u][0]
        p2 = p2[::-1]
    else:
        p2 = path(0, dst, banned=banned)
    rec = {"cells_apart_along_the_cell_net": target_d, "rings_in_row_1": len(p1), "rings_in_row_2": len(p2)}
    qv = np.zeros(NC); qv[0] = 1; qv[dst] = -1
    e_c = 0.5 * (2 * np.pi) ** 2 * qv @ Lc_pinv @ qv
    rec["least_energy_from_the_cell_net_alone"] = float(e_c)
    for name, p in (("row_1", p1), ("row_2", p2)):
        m = row(p)
        assert np.abs(D3.T @ m - qv).max() < 1e-12
        a, *_ = np.linalg.lstsq(D2.T, 2 * np.pi * m, rcond=None)
        r = D2.T @ a - 2 * np.pi * m
        en = 0.5 * r @ r
        psi = Lc_pinv @ (D3.T @ r)
        h = r - D3 @ psi
        rec[name] = {"energy_before_relaxing": float(0.5 * (2 * np.pi) ** 2 * (m @ m)),
                     "least_energy": float(en),
                     "part_that_is_a_uniform_sheet_of_the_periodic_block": float(0.5 * h @ h),
                     "largest_ring_field_over_2pi": float(np.abs(r).max() / (2 * np.pi)),
                     "count_check_max_dev": float(np.abs(D3.T @ r + 2 * np.pi * qv).max())}
    # are the two rows the same up to whole turns of single contacts?
    dm = row(p1) - row(p2)
    nvec, *_ = np.linalg.lstsq(D2.T, dm, rcond=None)
    rec["rows_differ_by_whole_turns_of_contacts: residual, max distance of n from whole numbers"] = [
        float(np.abs(D2.T @ nvec - dm).max()), float(np.abs(nvec - np.round(nvec)).max())]
    rec["relative_difference_of_the_two_least_energies"] = float(abs(rec["row_1"]["least_energy"] - rec["row_2"]["least_energy"]) / rec["row_1"]["least_energy"])
    res.append(rec)
out["pairs"] = res
out["self_term_G0_on_this_block"] = float(Lc_pinv[0, 0])
print(json.dumps(out))
```

### Script: cp_angle_whole.py

```python
"""Extra: do two rows of rings joining the same two cells differ by whole turns of single
contacts? Solve for contact numbers n with (contacts->rings) n = row_1 - row_2, then use the
two freedoms n has (zero marks on spheres; the three uniform patterns of a periodic block)
to look for a whole-number form."""
import json, collections
import numpy as np
import cp_angle as A          # reruns the block set-up (prints its own JSON first)
D2, D3, nb, dec = A.D2, A.D3, A.nb, A.dec
net = dec.net; V = dec.n_nodes; box = net.box
D1 = dec.D1.toarray()
emap = {e: i for i, e in enumerate(dec.edges)}
# spanning tree with image bookkeeping
img = {0: np.zeros(3)}; parent = {}; order = [0]; q = collections.deque([0])
def cross(u, v):
    dl = net.pos[v] - net.pos[u]
    return -np.round(dl / box)            # +1 when the step u->v wraps forward
while q:
    u = q.popleft()
    for v in net.neighbors[u]:
        if v in img: continue
        img[v] = img[u] + cross(u, v); parent[v] = u; order.append(v); q.append(v)
tree = set((min(v, p), max(v, p)) for v, p in parent.items())
res = []
for target_d in (2, 4, 6, 8, 10):
    dst = [c for c, dd in A.dist.items() if dd == target_d][0]
    p1 = A.path(0, dst); p2 = A.path(0, dst, banned={p1[1][0]})
    dm = A.row(p1) - A.row(p2)
    n, *_ = np.linalg.lstsq(D2.T, dm, rcond=None)
    resid = float(np.abs(D2.T @ n - dm).max())
    chi = {0: 0.0}
    for v in order[1:]:
        u = parent[v]; e = emap[(min(u, v), max(u, v))]
        chi[v] = chi[u] - n[e] if u < v else chi[u] + n[e]
    n2 = n + D1.T @ np.array([chi[i] for i in range(V)])
    # winding of the loop closed by each contact that is not in the tree
    W = np.zeros((len(dec.edges), 3))
    for (u, v), e in emap.items():
        if (u, v) in tree: continue
        W[e] = img[u] + cross(u, v) - img[v]
    frac = n2 - np.round(n2)
    c, *_ = np.linalg.lstsq(W, frac, rcond=None)
    n3 = n2 - W @ c
    res.append({"cells_apart": target_d, "rings_in_rows": [len(p1), len(p2)], "residual_of_the_solve": resid,
                "uniform_part_c": [float(x) for x in c],
                "max_distance_from_whole_numbers": float(np.abs(n3 - np.round(n3)).max()),
                "contacts_turned": int((np.abs(np.round(n3)) > 0).sum())})
print(json.dumps({"whole_turn_check": res}))
```

### Outputs

Output file: struct_L3.json

```text
L: 3
V: 216
E: 324
F: 324
max_abs_D1D2: 0.0
rank_D1: 215
rank_D2: 106
b1: 3
b2: 218
contact_length: 1.0000000000000009
rings_per_contact_min_max: [10, 10]
ring_distance_sets_max_spread: 2.220446049250313e-15
ring_closure_max: 1.7763568394002505e-15
pairs_of_distinct_rings_that_cancel: 0
shared_contacts_between_ring_pairs_hist: {"1": 4212, "2": 2592, "3": 648, "5": 648}
cells_found: 216
cells_failing_signed_check: 0
max_abs_D2D3: 0.0
cells_per_ring_min_max: [2, 2]
rank_D3: 215
b2_with_cells: 3
b3: 1
euler_V-E+F-C: 0
spheres_per_cell_min_max: [14, 14]
cell_net_degree_min_max: [3, 3]
cell_centre_to_nearest_sphere_min_max: [1.2247448713915872, 1.2247448713915898]
cell_centre_to_neighbour_cell_min_max: [0.9999999999999987, 1.0000000000000024]
cells_are_point_inversion_of_spheres_with_joins_kept: true
cells_are_a_pure_shift_of_spheres_with_joins_kept: false
```

Output file: struct_L4.json

```text
L: 4
V: 512
E: 768
F: 768
max_abs_D1D2: 0.0
rank_D1: 511
rank_D2: 254
b1: 3
b2: 514
contact_length: 0.9999999999999991
rings_per_contact_min_max: [10, 10]
ring_distance_sets_max_spread: 3.1086244689504383e-15
ring_closure_max: 1.8410966031475738e-16
pairs_of_distinct_rings_that_cancel: 0
shared_contacts_between_ring_pairs_hist: {"1": 9984, "2": 6144, "3": 1536, "5": 1536}
cells_found: 512
cells_failing_signed_check: 0
max_abs_D2D3: 0.0
cells_per_ring_min_max: [2, 2]
rank_D3: 511
b2_with_cells: 3
b3: 1
euler_V-E+F-C: 0
spheres_per_cell_min_max: [14, 14]
cell_net_degree_min_max: [3, 3]
cell_centre_to_nearest_sphere_min_max: [1.2247448713915865, 1.2247448713915898]
cell_centre_to_neighbour_cell_min_max: [0.9999999999999968, 1.0000000000000042]
cells_are_point_inversion_of_spheres_with_joins_kept: true
cells_are_a_pure_shift_of_spheres_with_joins_kept: false
```

Output file: waves2.json

```text
max_relative_difference_of_the_two_waves_over_5096_wave_vectors: 1.2758009017922476e-15
squared_frequency_cosine_series: (|T|^2 in units of (cube side/2)^2, coefficient) -> number of translations: {"(0.0, 30.0)": 1, "(3.0, -3.0)": 8, "(4.0, -1.0)": 6}
series_check_at_one_wave_vector: [34.390411617415346, 34.39041161741533, 34.39041161741535]
next_order: direction, measured beta at kd=0.01, 3/16 - (1/24) sum n_i^4: [[[1, 0, 0], 0.14583175782179048, 0.14583333333333334], [[1, 1, 0], 0.16666583333324603, 0.16666666666666669], [[1, 1, 1], 0.17360954716827415, 0.1736111111111111], [[2, 1, 0], 0.15916556114548008, 0.15916666666666668], [[3, 2, 1], 0.16666548348309718, 0.16666666666666666], [[0.3, -0.5, 0.8], 0.16666542534293782, 0.16666666666666666]]
```

Output file: charge.json

```text
volume_of_repeating_cell: 11.313708498984765
sphere_net_vs_cell_net_matrix_eigenvalues_max_diff: 6.217248937900877e-15
sigma_by_direction: {"[100]": 0.1767766885699377, "[110]": 0.17677668071946423, "[111]": 0.1767766782063972, "[321]": 0.17677668103345318}
sigma: 0.17677668213231307
1/(4 pi sigma): 0.4501581916012309
pairs:
  {"direction": "[100]", "R": 2.8284271247461903, "G_by_sublattice": [0.15728268664002262, 0.1572826866400228, 0.1572826866400228, 0.15728268664002257], "R*G": [0.4448626171455952, 0.4448626171455957, 0.4448626171455957, 0.44486261714559505], "R*G*4*pi*sigma": [0.9882361921776897, 0.9882361921776908, 0.9882361921776908, 0.9882361921776893], "extra: R*G*4*pi*sigma with the block term removed": [0.9882645992293173, 0.9882645992293182, 0.9882645992293182, 0.9882645992293166], "G_N48": 0.1452231912111069, "G_N96": 0.15125293892556477}
  {"direction": "[100]", "R": 5.656854249492381, "G_by_sublattice": [0.07915927887129469, 0.07915927887129486, 0.07915927887129486, 0.07915927887129481], "R*G": [0.44779250306983576, 0.4477925030698367, 0.4477925030698367, 0.4477925030698365], "R*G*4*pi*sigma": [0.9947447617847844, 0.9947447617847865, 0.9947447617847865, 0.9947447617847861], "extra: R*G*4*pi*sigma with the block term removed": [0.9949720181978048, 0.9949720181978068, 0.9949720181978068, 0.9949720181978061], "G_N48": 0.06713137362770584, "G_N96": 0.07314532624950026}
  {"direction": "[100]", "R": 8.485281374238571, "G_by_sublattice": [0.05285447749145337, 0.05285447749145344, 0.05285447749145344, 0.052854477491453354], "R*G": [0.4484851134033411, 0.4484851134033417, 0.4484851134033417, 0.44848511340334096], "R*G*4*pi*sigma": [0.996283354986969, 0.9962833549869703, 0.9962833549869703, 0.9962833549869687], "extra: R*G*4*pi*sigma with the block term removed": [0.9970503453809118, 0.9970503453809131, 0.9970503453809131, 0.9970503453809112], "G_N48": 0.04087907370697721, "G_N96": 0.04686677559921529}
  {"direction": "[100]", "R": 11.313708498984761, "G_by_sublattice": [0.03964616491468336, 0.03964616491468334, 0.03964616491468335, 0.03964616491468336], "R*G": [0.4485451529474046, 0.4485451529474044, 0.44854515294740444, 0.4485451529474046], "R*G*4*pi*sigma": [0.9964167293100041, 0.9964167293100037, 0.9964167293100037, 0.9964167293100041], "extra: R*G*4*pi*sigma with the block term removed": [0.9982347806141647, 0.998234780614164, 0.9982347806141646, 0.9982347806141649], "G_N48": 0.027743954354474114, "G_N96": 0.033695059634578736}
  {"direction": "[100]", "R": 14.142135623730951, "G_by_sublattice": [0.03168246431071214, 0.031682464310712095, 0.031682464310712095, 0.03168246431071212], "R*G": [0.4480577071761066, 0.448057707176106, 0.448057707176106, 0.4480577071761064], "R*G*4*pi*sigma": [0.9953338971403525, 0.9953338971403511, 0.9953338971403511, 0.995333897140352], "extra: R*G*4*pi*sigma with the block term removed": [0.9988847785937912, 0.9988847785937904, 0.9988847785937904, 0.998884778593791], "G_N48": 0.019873839086154116, "G_N96": 0.025778151698433123}
  {"direction": "[100]", "R": 16.970562748477143, "G_by_sublattice": [0.026344448019990006, 0.026344448019989992, 0.026344448019989978, 0.02634444801999003], "R*G": [0.4470801081972348, 0.4470801081972346, 0.4470801081972343, 0.4470801081972352], "R*G*4*pi*sigma": [0.9931622183902792, 0.9931622183902787, 0.9931622183902781, 0.9931622183902802], "extra: R*G*4*pi*sigma with the block term removed": [0.9992981415418221, 0.999298141541821, 0.9992981415418208, 0.9992981415418225], "G_N48": 0.014649428390268629, "G_N96": 0.02049693820512932}
  {"direction": "[110]", "R": 4.0, "G_by_sublattice": [0.10977093165394446, 0.1142648358131189, 0.10977093165394443, 0.11426483581311896], "R*G": [0.4390837266157778, 0.4570593432524756, 0.4390837266157777, 0.4570593432524758], "R*G*4*pi*sigma": [0.9753987260654732, 1.015330503320837, 0.9753987260654731, 1.0153305033208375], "extra: R*G*4*pi*sigma with the block term removed": [0.9754790733408304, 1.0154108505961947, 0.9754790733408303, 1.015410850596195], "G_N48": 0.09772199111670644, "G_N96": 0.10374646138532545}
  {"direction": "[110]", "R": 8.0, "G_by_sublattice": [0.05593515252202847, 0.05657175973203086, 0.055935152522028485, 0.05657175973203091], "R*G": [0.44748122017622777, 0.45257407785624687, 0.4474812201762279, 0.45257407785624726], "R*G*4*pi*sigma": [0.9940532651078036, 1.0053667495118164, 0.9940532651078037, 1.0053667495118173], "extra: R*G*4*pi*sigma with the block term removed": [0.9946960433106623, 1.0060095277146748, 0.9946960433106625, 1.0060095277146757], "G_N48": 0.04394955481851073, "G_N96": 0.049942353670269606}
  {"direction": "[110]", "R": 12.000000000000002, "G_by_sublattice": [0.03734803104417056, 0.03754025316545117, 0.03734803104417056, 0.03754025316545111], "R*G": [0.4481763725300468, 0.4504830379854141, 0.4481763725300468, 0.45048303798541334], "R*G*4*pi*sigma": [0.9955975052589077, 1.0007216271751664, 0.9955975052589077, 1.0007216271751649], "extra: R*G*4*pi*sigma with the block term removed": [0.9977668816935552, 1.0028910036098144, 0.9977668816935552, 1.0028910036098126], "G_N48": 0.02546813440852049, "G_N96": 0.03140808272634552}
  {"direction": "[110]", "R": 16.0, "G_by_sublattice": [0.02795602830024668, 0.028037695025602993, 0.027956028300246683, 0.02803769502560305], "R*G": [0.44729645280394686, 0.4486031204096479, 0.4472964528039469, 0.4486031204096488], "R*G*4*pi*sigma": [0.9936428152354517, 0.9965455006248991, 0.9936428152354517, 0.9965455006249012], "extra: R*G*4*pi*sigma with the block term removed": [0.99878504085832, 1.0016877262477677, 0.9987850408583201, 1.0016877262477695], "G_N48": 0.016224338034880107, "G_N96": 0.022090183167563393}
  {"direction": "[111]", "R": 2.4494897427831783, "G_by_sublattice": [0.16301503447503793, 0.19689182759221027, 0.19689182759221027, 0.19689182759221038], "R*G": [0.3993036548660516, 0.48228451212495305, 0.48228451212495305, 0.4822845121249533], "R*G*4*pi*sigma": [0.8870296316184149, 1.0713667353457406, 1.0713667353457406, 1.071366735345741], "extra: R*G*4*pi*sigma with the block term removed": [0.8870480825396819, 1.0713851862670072, 1.0713851862670072, 1.0713851862670085], "G_N48": 0.15095290594923474, "G_N96": 0.15698397021213634}
  {"direction": "[111]", "R": 4.898979485566357, "G_by_sublattice": [0.08946670429763719, 0.09463763672658433, 0.09463763672658432, 0.09463763672658454], "R*G": [0.438295548995356, 0.46362784088601783, 0.4636278408860178, 0.4636278408860189], "R*G*4*pi*sigma": [0.9736478357448545, 1.0299220352669245, 1.0299220352669243, 1.0299220352669267], "extra: R*G*4*pi*sigma with the block term removed": [0.9737954431149904, 1.0300696426370604, 1.0300696426370604, 1.030069642637063], "G_N48": 0.07742832865537441, "G_N96": 0.08344751647650579}
  {"direction": "[111]", "R": 7.348469228349535, "G_by_sublattice": [0.060556859931470176, 0.06188997655834277, 0.06188997655834278, 0.061889976558342774], "R*G": [0.44500022177188153, 0.4547965882822559, 0.454796588282256, 0.45479658828225594], "R*G*4*pi*sigma": [0.9885418727780956, 1.0103039259699487, 1.010303925969949, 1.0103039259699487], "extra: R*G*4*pi*sigma with the block term removed": [0.9890400476523054, 1.0108021008441581, 1.0108021008441586, 1.0108021008441586], "G_N48": 0.048558129934632224, "G_N96": 0.054557494933051204}
  {"direction": "[111]", "R": 9.797958971132713, "G_by_sublattice": [0.04561068820213451, 0.04612915243165345, 0.046129152431653435, 0.046129152431653435], "R*G": [0.4468916516496408, 0.4519715428984673, 0.4519715428984672, 0.4519715428984672], "R*G*4*pi*sigma": [0.9927435732315103, 1.004028253469711, 1.0040282534697105, 1.0040282534697105], "extra: R*G*4*pi*sigma with the block term removed": [0.9939244321926002, 1.005209112430801, 1.0052091124308007, 1.0052091124308007], "G_N48": 0.03366758564819811, "G_N96": 0.03963913692516631}
  {"direction": "[111]", "R": 12.247448713915892, "G_by_sublattice": [0.036528291867633365, 0.03678479049639169, 0.036784790496391696, 0.03678479049639171], "R*G": [0.4473783812557906, 0.4505198350566979, 0.450519835056698, 0.4505198350566982], "R*G*4*pi*sigma": [0.9938248144823215, 1.0008033697091696, 1.00080336970917, 1.0008033697091703], "extra: R*G*4*pi*sigma with the block term removed": [0.9961311796407004, 1.0031097348675484, 1.0031097348675488, 1.003109734867549], "G_N48": 0.02465692876994676, "G_N96": 0.03059261031879006}
  {"direction": "[111]", "R": 14.69693845669907, "G_by_sublattice": [0.03042502798745748, 0.03057111128338913, 0.03057111128338913, 0.030571111283389116], "R*G": [0.4471547638750094, 0.4493017410848686, 0.4493017410848686, 0.44930174108486837], "R*G*4*pi*sigma": [0.9933280615964398, 0.9980974454484193, 0.9980974454484193, 0.9980974454484188], "extra: R*G*4*pi*sigma with the block term removed": [0.9973134605901183, 1.002082844442098, 1.002082844442098, 1.0020828444420973], "G_N48": 0.01864169335533537, "G_N96": 0.02453336067139642}
  {"direction": "[111]", "R": 17.146428199482248, "G_by_sublattice": [0.02603517792142812, 0.02612635904374826, 0.026126359043748267, 0.026126359043748253], "R*G": [0.44641030889051275, 0.4479737394575232, 0.44797373945752333, 0.4479737394575231], "R*G*4*pi*sigma": [0.9916742985451698, 0.9951473677821179, 0.9951473677821182, 0.9951473677821178], "extra: R*G*4*pi*sigma with the block term removed": [0.9980029645397616, 1.0014760337767097, 1.0014760337767097, 1.0014760337767095], "G_N48": 0.014356391794611399, "G_N96": 0.02019578485801976}
  {"direction": "zero", "R": 0.0, "G_by_sublattice": [0.782198257676486, 0.7821982576764862, 0.7821982576764861, 0.7821982576764865], "R*G": [0.0, 0.0, 0.0, 0.0], "R*G*4*pi*sigma": [0.0, 0.0, 0.0, 0.0], "extra: R*G*4*pi*sigma with the block term removed": [0.0, 0.0, 0.0, 0.0], "G_N48": 0.7701282171942339, "G_N96": 0.7761632374353599}
R*G*4*pi*sigma for R>=8: min, max: [0.9916742985451698, 1.0053667495118173]
R*G for R>=8: min, max, spread/mean: [0.44641030889051275, 0.4525740778562473, 0.01373539286742265]
extra: with the block term removed, R*G*4*pi*sigma for R>=8: min, max: [0.9939244321926002, 1.0060095277146757]
```

Output file: angle.json

```text
cells: 512
max_abs_row_sum_after_orienting: 0.0
max_abs_D2D3: 0.0
pairs:
  {"cells_apart_along_the_cell_net": 1, "rings_in_row_1": 1, "rings_in_row_2": 9, "least_energy_from_the_cell_net_alone": 13.13377043999131, "row_1": {"energy_before_relaxing": 19.739208802178716, "least_energy": 13.210876724374822, "part_that_is_a_uniform_sheet_of_the_periodic_block": 0.07710628438351064, "largest_ring_field_over_2pi": 0.6692708333333335, "count_check_max_dev": 8.881784197001252e-16}, "row_2": {"energy_before_relaxing": 177.65287921960845, "least_energy": 13.210876724374813, "part_that_is_a_uniform_sheet_of_the_periodic_block": 0.07710628438351055, "largest_ring_field_over_2pi": 0.6692708333333329, "count_check_max_dev": 8.881784197001252e-16}, "rows_differ_by_whole_turns_of_contacts: residual, max distance of n from whole numbers": [7.320533068622126e-16, 0.3307291666666665], "relative_difference_of_the_two_least_energies": 6.723084608468e-16}
  {"cells_apart_along_the_cell_net": 2, "rings_in_row_1": 2, "rings_in_row_2": 8, "least_energy_from_the_cell_net_alone": 19.662102517795187, "row_1": {"energy_before_relaxing": 39.47841760435743, "least_energy": 19.893421370945738, "part_that_is_a_uniform_sheet_of_the_periodic_block": 0.2313188531505318, "largest_ring_field_over_2pi": 0.5039062500000002, "count_check_max_dev": 2.220446049250313e-16}, "row_2": {"energy_before_relaxing": 157.91367041742973, "least_energy": 19.893421370945738, "part_that_is_a_uniform_sheet_of_the_periodic_block": 0.23131885315053186, "largest_ring_field_over_2pi": 0.50390625, "count_check_max_dev": 1.0269562977782698e-15}, "rows_differ_by_whole_turns_of_contacts: residual, max distance of n from whole numbers": [7.320533068622126e-16, 0.3307291666666665], "relative_difference_of_the_two_least_energies": 0.0}
  {"cells_apart_along_the_cell_net": 4, "rings_in_row_1": 4, "rings_in_row_2": 6, "least_energy_from_the_cell_net_alone": 24.2649676469255, "row_1": {"energy_before_relaxing": 78.95683520871486, "least_energy": 24.804711637610126, "part_that_is_a_uniform_sheet_of_the_periodic_block": 0.5397439906845742, "largest_ring_field_over_2pi": 0.37523883208594977, "count_check_max_dev": 1.2212453270876722e-15}, "row_2": {"energy_before_relaxing": 118.4352528130723, "least_energy": 24.80471163761013, "part_that_is_a_uniform_sheet_of_the_periodic_block": 0.5397439906845742, "largest_ring_field_over_2pi": 0.3752388320859497, "count_check_max_dev": 1.7763568394002505e-15}, "rows_differ_by_whole_turns_of_contacts: residual, max distance of n from whole numbers": [7.320533068622126e-16, 0.3307291666666665], "relative_difference_of_the_two_least_energies": 1.432273727146943e-16}
  {"cells_apart_along_the_cell_net": 6, "rings_in_row_1": 6, "rings_in_row_2": 8, "least_energy_from_the_cell_net_alone": 26.346191561225627, "row_1": {"energy_before_relaxing": 118.4352528130723, "least_energy": 27.81121096451234, "part_that_is_a_uniform_sheet_of_the_periodic_block": 1.4650194032867017, "largest_ring_field_over_2pi": 0.36497918551945685, "count_check_max_dev": 1.2212453270876722e-15}, "row_2": {"energy_before_relaxing": 157.91367041742973, "least_energy": 27.811210964512345, "part_that_is_a_uniform_sheet_of_the_periodic_block": 1.4650194032867017, "largest_ring_field_over_2pi": 0.36497918551945674, "count_check_max_dev": 1.1657341758564144e-15}, "rows_differ_by_whole_turns_of_contacts: residual, max distance of n from whole numbers": [7.320533068622126e-16, 0.3307291666666665], "relative_difference_of_the_two_least_energies": 1.2774394050420295e-16}
  {"cells_apart_along_the_cell_net": 8, "rings_in_row_1": 8, "rings_in_row_2": 8, "least_energy_from_the_cell_net_alone": 26.61027190376706, "row_1": {"energy_before_relaxing": 157.91367041742973, "least_energy": 28.383716444587797, "part_that_is_a_uniform_sheet_of_the_periodic_block": 1.7734445408207442, "largest_ring_field_over_2pi": 0.3556185762208291, "count_check_max_dev": 1.2212453270876722e-15}, "row_2": {"energy_before_relaxing": 157.91367041742973, "least_energy": 28.383716444587797, "part_that_is_a_uniform_sheet_of_the_periodic_block": 1.7734445408207442, "largest_ring_field_over_2pi": 0.35561857622082904, "count_check_max_dev": 8.881784197001252e-16}, "rows_differ_by_whole_turns_of_contacts: residual, max distance of n from whole numbers": [8.98586760555986e-16, 0.28195651909071573], "relative_difference_of_the_two_least_energies": 0.0}
  {"cells_apart_along_the_cell_net": 10, "rings_in_row_1": 10, "rings_in_row_2": 10, "least_energy_from_the_cell_net_alone": 26.979541057549767, "row_1": {"energy_before_relaxing": 197.39208802178717, "least_energy": 30.06379243289024, "part_that_is_a_uniform_sheet_of_the_periodic_block": 3.084251375340424, "largest_ring_field_over_2pi": 0.34929315476190476, "count_check_max_dev": 8.881784197001252e-16}, "row_2": {"energy_before_relaxing": 197.39208802178717, "least_energy": 30.06379243289024, "part_that_is_a_uniform_sheet_of_the_periodic_block": 3.0842513753404246, "largest_ring_field_over_2pi": 0.36118239450363315, "count_check_max_dev": 1.3322676295501878e-15}, "rows_differ_by_whole_turns_of_contacts: residual, max distance of n from whole numbers": [0.031250000000001346, 0.1976288859896266], "relative_difference_of_the_two_least_energies": 0.0}
self_term_G0_on_this_block: 0.6686722659599739
```

Output file: angle_whole.json

```text
whole_turn_check:
  {"cells_apart": 2, "rings_in_rows": [2, 8], "residual_of_the_solve": 7.320533068622126e-16, "uniform_part_c": [-0.031250000000000305, 3.113725085361765e-16, 0.031249999999999917], "max_distance_from_whole_numbers": 8.881784197001252e-16, "contacts_turned": 62}
  {"cells_apart": 4, "rings_in_rows": [4, 6], "residual_of_the_solve": 7.320533068622126e-16, "uniform_part_c": [-0.031250000000000305, 3.113725085361765e-16, 0.031249999999999917], "max_distance_from_whole_numbers": 8.881784197001252e-16, "contacts_turned": 62}
  {"cells_apart": 6, "rings_in_rows": [6, 8], "residual_of_the_solve": 7.320533068622126e-16, "uniform_part_c": [-0.031250000000000305, 3.113725085361765e-16, 0.031249999999999917], "max_distance_from_whole_numbers": 8.881784197001252e-16, "contacts_turned": 62}
  {"cells_apart": 8, "rings_in_rows": [8, 8], "residual_of_the_solve": 8.98586760555986e-16, "uniform_part_c": [-0.06250000000000042, 0.031250000000000146, -0.0312499999999999], "max_distance_from_whole_numbers": 1.5230872119076366e-15, "contacts_turned": 95}
  {"cells_apart": 10, "rings_in_rows": [10, 10], "residual_of_the_solve": 0.031250000000001346, "uniform_part_c": [-0.029832287644788364, -0.03489985521235484, 0.03969594594594572], "max_distance_from_whole_numbers": 0.4915540540540544, "contacts_turned": 53}
```

Output file: waves.json

```text
block_vs_wavevector_form_max_diff: 1.0125233984581428e-13
block_number_of_values: 768
T1_T3_wave_vectors_sampled: 5096
T1_T3_nonzero_branch_count_histogram: {"2": 5096}
largest_frequency: 6.905873417943234
smallest_of_the_two_moving_frequencies_sampled: 0.7831948705781294
largest_of_the_four_still_frequencies_sampled: 7.262744053035291e-15
speed_mean: 5.656854249492096
speed_squared_mean: 31.999999999996774
speed_relative_spread_all_directions_both_waves: 2.998876596086161e-14
max_abs_g_100_111: 3.1401854625385863e-13
max_abs_g_all_directions: 4.710278161097628e-13
max_along_k_fraction: 7.453848986909117e-18
max_fit_residual: 3.127210444893743e-08
max_relative_difference_of_the_two_waves_for_kd_up_to_6: {"[100]": 1.6373492749177753e-14, "[111]": 7.425282682748124e-16, "[110]": 5.544278386444695e-15}
with_a_cost_0.01_for_the_number_itself_squared_frequencies: [0.009999999999999712, 0.009999999999999946, 0.010000000000000196, 0.010000000000000477, 2.750567315379721, 2.750567315379722]
same_wave_vector_without_it: [2.462530970715119e-34, 2.6868270488086467e-33, 1.3120586951035433e-32, 8.101825930601141e-32, 2.7405673153797214, 2.740567315379722]
long_waves (named directions; the 20 random ones enter the spreads above):
  [100]: {"speeds_kd=0.001": [5.6568534245345585, 5.6568534245345585], "third_largest_frequency_kd=0.001": 8.14362197864625e-17, "speeds_kd=0.002": [5.656850949662158, 5.656850949662161], "third_largest_frequency_kd=0.002": 5.11532282760856e-17, "speeds_leading_order": [5.656854249492025, 5.656854249492024], "g=(w+-w-)/(w_mean k d) at kd=1e-3": 0.0, "along_k_fraction_of_fitted_vector": [6.53275611615781e-30, 6.521199380860924e-30], "fit_residual_fraction": [3.122791052516801e-08, 3.127210444893743e-08], "(w/(c k)-1)/(kd)^2 for the two waves": {"kd=0.02": [-0.14582703125681773, -0.14582703125681773], "kd=0.05": [-0.14579395169818096, -0.14579395169813655], "kd=0.1": [-0.14567588380975935, -0.14567588380971494], "kd=0.2": [-0.14520476548716962, -0.14520476548716962]}}
  [110]: {"speeds_kd=0.001": [5.656853306683387, 5.656853306683387], "third_largest_frequency_kd=0.001": 1.0691532642367726e-18, "speeds_kd=0.002": [5.656850478256968, 5.656850478256968], "third_largest_frequency_kd=0.002": 1.879114575823187e-18, "speeds_leading_order": [5.656854249492194, 5.656854249492194], "g=(w+-w-)/(w_mean k d) at kd=1e-3": 0.0, "along_k_fraction_of_fitted_vector": [8.565802345660218e-29, 1.7365857475389508e-28], "fit_residual_fraction": [1.041666661051059e-08, 2.083333298258371e-08], "(w/(c k)-1)/(kd)^2 for the two waves": {"kd=0.02": [-0.16666333328307914, -0.16666333328307914], "kd=0.05": [-0.16664583456034163, -0.1666458345602084], "kd=0.1": [-0.16658335316858117, -0.16658335316855896], "kd=0.2": [-0.1663336506165319, -0.1663336506165319]}}
  [111]: {"speeds_kd=0.001": [5.656853267399719, 5.656853267399721], "third_largest_frequency_kd=0.001": 7.278431914437595e-17, "speeds_kd=0.002": [5.65685032112279, 5.656850321122791], "third_largest_frequency_kd=0.002": 6.307068393743269e-17, "speeds_leading_order": [5.656854249492029, 5.656854249492031], "g=(w+-w-)/(w_mean k d) at kd=1e-3": 3.1401854625385863e-13, "along_k_fraction_of_fitted_vector": [5.275399549230927e-29, 2.1239659664756233e-28], "fit_residual_fraction": [1.0416670862414226e-08, 1.0416673463045746e-08], "(w/(c k)-1)/(kd)^2 for the two waves": {"kd=0.02": [-0.17360485523504332, -0.1736048552339331], "kd=0.05": [-0.17357201502434802, -0.17357201502434802], "kd=0.1": [-0.17345475813564934, -0.17345475813564934], "kd=0.2": [-0.17298619925103784, -0.17298619925103229]}}
  [210]: {"speeds_kd=0.001": [5.6568533491098085, 5.65685334910981], "third_largest_frequency_kd=0.001": 6.634335607614416e-17, "speeds_kd=0.002": [5.656850647962843, 5.656850647962843], "third_largest_frequency_kd=0.002": 4.4170724834303844e-17, "speeds_leading_order": [5.65685424949213, 5.656854249492132], "g=(w+-w-)/(w_mean k d) at kd=1e-3": 3.14018541718036e-13, "along_k_fraction_of_fitted_vector": [2.777778800947248e-18, 3.472224595410304e-18], "fit_residual_fraction": [2.23611119575184e-08, 2.0138893472269246e-08], "(w/(c k)-1)/(kd)^2 for the two waves": {"kd=0.02": [-0.15916224452600103, -0.15916224452544592], "kd=0.05": [-0.1591390306715734, -0.1591390306715734], "kd=0.1": [-0.15905614726494652, -0.1590561472649243], "kd=0.2": [-0.1587249807973534, -0.15872498079735062]}}
  [321]: {"speeds_kd=0.001": [5.656853306683407, 5.656853306683409], "third_largest_frequency_kd=0.001": 3.778826251744186e-17, "speeds_kd=0.002": [5.656850478257286, 5.656850478257286], "third_largest_frequency_kd=0.002": 3.920510130180679e-17, "speeds_leading_order": [5.656854249492113, 5.656854249492117], "g=(w+-w-)/(w_mean k d) at kd=1e-3": 4.710278161097628e-13, "along_k_fraction_of_fitted_vector": [9.771515951127683e-25, 4.270680521616193e-18], "fit_residual_fraction": [2.0833339041790383e-08, 1.0416666612151359e-08], "(w/(c k)-1)/(kd)^2 for the two waves": {"kd=0.02": [-0.16666193384473615, -0.16666193384473615], "kd=0.05": [-0.16663708871940128, -0.16663708871931246], "kd=0.1": [-0.1665483760678987, -0.1665483760678765], "kd=0.2": [-0.16619384179498983, -0.16619384179498428]}}
```

**2026-12-23, a caveat that the one-screen summary left out.** Item 2 of §0 ("No
handedness at all") and the table of grain bounds in §3.5 hold for the energy as written
only, as §3.4 says. An independent re-derivation made today added the kind of term the
model left out, a coupling between two different rings, and found handedness back at first
order: $g$ about 4.2 times the coupling's relative size for rings sharing one or two
contacts, 1.4 times for three, and none for rings of one cell or for a coupling in
proportion to the number of contacts shared. With such a term present, the polarization
bound of derivation 1 applies to the coupling's size times the grain. The figures and what
follows from them are in
`research/2026-12-23_coupling-between-rings-toroids-and-the-short-circuit_note.md`, §3.
