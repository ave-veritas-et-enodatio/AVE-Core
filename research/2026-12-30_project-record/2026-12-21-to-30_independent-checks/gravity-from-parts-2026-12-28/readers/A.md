# Sheet A: how far off does an edge reading have to be?

## 0. First, a breach of the blind rule
Before I had written anything down, I ran a version check with plain `python3` (not `python3 -I`) from the folder the session started in, `/home/user/audit51/rerun/scripts`. A file there called `numbers.py` hides Python's own module of that name, so it ran and printed what look like the project's own numbers. I did not look for it and opened nothing else there. What I saw: "least miss = hbar/(2 dt) = root(F)/2"; numbers for one and for 100,000 strontium atoms, a 2 MJ laser shot, 1 J of green light, merging black holes, the whole Earth, the 92 mg ball, aluminium against iron, scandium, and some lines on other topics (wave speeds, loops on a grain, swelling).

The formula of point 1, its proof, the ceiling for the Earth, the 92 mg ball and the 2 MJ laser were already in my working before that printout, but nobody can check that from outside. So **don't count agreement between this sheet and the project as fully independent.** The proof stands on its own and can be checked line by line. I left out black hole mergers, aluminium/iron and scandium because I met them there.

**Marks.** [Q] read as a quotation (through the summarizing reader). [S] read as a summary. [A] abstract only. [T] title only, from a search list. [M] memory. [O] own reasoning. [N] own sum or script (`A_work/`).

## 1. The smallest possible difference

### Set-up [O]
F commutes with everything inside, so also with H. Both can then be read in one run and subtracted. The difference D = F - H is an ordinary random number with an ordinary spread, so "the miss" has a clean meaning.
- rho = the state of the inside alone, with weights p_i on its own basis; H_ij = H in that basis.
- Main measure: root mean square, eps = sqrt(<(F-H)^2>).
- The outside may hold anything, including a perfect record ("twin") of the inside. That can only help F.

### Answer
**eps_min = sqrt(F_Q)/2, where F_Q(rho,H) = 2 sum_ij (p_i-p_j)^2/(p_i+p_j) |H_ij|^2.**

F_Q (the "quantum Fisher information") says how well the inside, on its own, shows the time: the best single-run time sharpness is dt = hbar/sqrt(F_Q). So

**eps_min x dt = hbar/2. The edge must miss the energy by exactly as much as the inside is a good clock.**

### Proof that it can't be smaller [O]
Take any inside hand A. F commutes with A, so <[H,A]> = <[H-F,A]>. Cauchy-Schwarz gives |<[H-F,A]>| <= 2 eps (spread of A). And <[H,A]> = -i hbar d<A>/dt. So

eps >= (hbar/2) x (speed of the hand)/(blur of the hand), for every hand A.

This step uses only the commuting. It also holds if H is the total energy of everything, edge and couplings included.

### Proof of the exact value, and that it is reached [O]
Give the outside the twin. The joint state can be written as the matrix sqrt(rho); then H acts as H sqrt(rho), and F acts as sqrt(rho) G, where G is any Hermitian matrix. Minimise the squared length of H sqrt(rho) - sqrt(rho) G. Each pair (i,j) stands alone. With G_ij = g H_ij the pair costs

|H_ij|^2 [ (sqrt(p_j) - g sqrt(p_i))^2 + (sqrt(p_i) - g sqrt(p_j))^2 ].

Setting the slope to nought gives g = 2 sqrt(p_i p_j)/(p_i+p_j), and the leftover is |H_ij|^2 (p_i-p_j)^2/(p_i+p_j). Summing over pairs gives F_Q/4. That G is a real reading on the twin, so the value is reached. Its average equals the average of H: the best F is right on average and wrong only run by run.

Check [N, `s1_floor.py`]: 48 random cases of size 2 to 5, minimised numerically over all F: agreement with F_Q/4 to 2e-15.

**In words:** a reading of F tells which pure piece the inside is in and reports that piece's average energy. What is left over is the energy spread inside the pieces, for the kindest way of cutting rho into pieces.

**Known in print?** The maths is. "Four times the minimum energy variance of all purifications", conjectured by Toth and Petz, proven by Yu [S: Marvian, arXiv 2112.04694, Dec 2021; Yu is arXiv 1302.5311, Feb 2013, T]. I didn't find anybody using it for an edge reading of gravity (one search only).

### When is it nought? [O]
Exactly when rho commutes with H, that is when nothing inside, looked at alone, changes with time. That is the frozen inside of the Marolf proof, now with a size attached. His paper: a Hamiltonian made of boundary readings "must commute with all local observables in the interior", and it has no passage on a nearly-true version [Q/S: arXiv 1409.2509, Sept 2014].

Reaching it: the edge must hold the full twin. With no record at all the best F is the constant <H>, and the miss is the whole energy spread:

sqrt(F_Q)/2 <= miss of a best-used edge <= spread of H.

If the inside is in a pure state the two ends coincide, and no record can help.

### Other measures
| measure | smallest value | proof |
|---|---|---|
| root mean square | sqrt(F_Q)/2 | above, exact |
| largest miss, one given state | **W/2**, W = the widest energy gap over which rho still has coherence | below, exact for finitely many levels |
| largest miss, one fixed F, all states allowed | (E_max - E_min)/2 | product states: F reads f while H reads either end; reached by the constant in the middle |
| per level | e_a + e_b >= \|E_a-E_b\| x \|rho_ab\|/sqrt(p_a p_b) | below, a bound; I did not prove it can always be met |
| whole distribution of D | \|<exp(-iDt/hbar)>\| <= overlap of the inside now with the inside at t | Uhlmann's theorem, a bound |

- *Largest miss, not smaller:* if every run had |f-h| <= c, each piece belonging to a reading f would sit in energies [f-c, f+c], so rho would have no coherence beyond 2c. *Reached:* write rho = L L^+ (Cholesky). If rho has no coherence beyond W, every column of L spans at most W. The columns are the pieces, and F reports the middle of each [O; N: 200 random cases].
- *Per level:* e_a is the rms miss in runs where the inside is found at E_a. Write (E_a-E_b) rho_ab as <psi_b|(E_a-F)+(F-E_b)|psi_a> and use Cauchy-Schwarz. No violation in the random cases [N].
- *Whole distribution:* if the inside becomes clearly different (orthogonal) within tau, then eps >= pi hbar/(2 tau). This form also survives when the rms is spoilt by rare huge misses.

**What this means for a law instead of one state [O].** The best F depends on the state. A law of nature has one F. If a law promises "never off by more than eps", then nothing inside may ever show coherence across more than 2 eps, so no clock step above 2 eps. One strontium clock already asks for eps >= 0.89 eV; every larger coherent energy width raises it.

**Sure?** About 99% for the rms formula and its proof, 97% for W/2.

## 2. How it grows with size

### Rules [O]
- **Independent clocks:** F_Q adds, so eps = sqrt(N) x eps_1. The energy grows as N, so the relative miss falls as 1/sqrt(N).
- **All clocks in one entangled "cat" state:** N x eps_1.
- **Hot lump at true rest:** nought, however large its energy spread T sqrt(kC), *provided the edge holds the record*. If it doesn't, or if the lump is really in one pure state, the miss is T sqrt(kC).
- **Lump with flows:** eps = (hbar/2) x rms of d(ln rho)/dt. Heat makes hands blurry, so heat lowers the floor.
- **Body at rest:** nought if its place is spread evenly. A pure packet of width s costs hbar^2/(4 sqrt2 M s^2): for 1 g and 1 nm that is 2e-48 J. Moving past the edge at speed v with place blur dx: hbar v/(2 dx); 1 g at 1 m/s known to 1 nm: 5e-26 J.
- **Swinging body:** pure swing sqrt(hbar w E); warm swing hbar w sqrt(E/2kT).

### Numbers [N, `s3_numbers.py`; inputs M]
| inside | miss | as mass |
|---|---|---|
| 1 strontium atom, half up (step 1.78 eV) | 1.4e-19 J | 1.6e-36 kg |
| optical clock, 1e5 such atoms, not entangled | sqrt(1e5) x 1.42e-19 = 4.5e-17 J (281 eV) | 5.0e-34 kg |
| the same atoms in one cat state | 1.4e-14 J | 1.6e-31 kg |
| gram of water, 300 K, at true rest, edge has the record | 0 | 0 |
| the same with 1 K per cm across it (crude, gas formula) | ~2e-21 J | ~2e-38 kg |
| the same, stirred at 1 cm/s over 1 cm (crude) | ~1e-23 J | ~1e-40 kg |
| **the same, no record or one pure state** | 300 x sqrt(1.38e-23 x 4.18) = 2.3e-9 J | 2.5e-26 kg |
| 1000 kg on a scale, swinging 1 micron at 1 Hz, warm | 1.0e-27 J | 1e-44 kg |
| the same swing, perfectly pure | 3.6e-21 J | 4e-38 kg |
| 1000 kg of steel, ceiling (no record) | 7.8e-7 J | 8.7e-24 kg |
| 1 J of infrared light, one wave of sharp phase | 4.3e-10 J | 4.8e-27 kg |
| 2 MJ laser shot at 351 nm, if it were one such wave | 1.1e-6 J | 1.2e-23 kg |
| Earth, heat flow only (crude) | ~3e-13 J | ~4e-30 kg |
| Earth, ceiling (3500 K, 1000 J/kg K) | 1.0e6 J | 1.1e-11 kg |
| Sun, heat flow only (crude) | ~5e-9 J | ~6e-26 kg |
| Sun, ceiling | ~5e12 J | ~5e-5 kg |

Against the Earth's rest energy, 5.4e41 J, even the ceiling is 2 parts in 1e36.

**The big lesson:** for warm bodies the answer spans 12 to 21 powers of ten, depending on who holds the record of the small motions. Clocks have no such freedom.

**Sure?** 97% for clocks, light and swings; 95% for ceilings; the "crude" lines only within a factor of about 10, and they count only the named flow.

## 3. One moment or a long time

**No contact between inside and edge during T [O].** Every outside reading over T, and every average of them, still commutes with the inside, and F_Q doesn't change as the inside runs. *Averaging removes none of the floor.* It only removes what lies above it.

**What averaging can remove:**
1. The edge's own jitter: as 1/sqrt(T) for white noise.
2. Fast wiggles of the pull at the clock's own beat: as 1/(wT). Printed example: the pulling mass of an atom in a superposition oscillates at (E1-E2)/hbar, and its time average equals the energy [S: Lebed, arXiv 1609.06358, Sept 2016].
3. If the pull is carried by an ordinary light-speed field with its own zero-point jitter, a *one-moment* reading is far worse than the floor: about 0.9 m_Planck/sqrt(ln(size ratio)), a few micrograms, ~4e8 J. Averaging gives about 0.4 m_Planck x r/(cT): 3e-17 kg after 1 s at 1 m. [O/N, order of magnitude only, 60% sure. In Einstein's gravity this part isn't free to jitter.]

**What it can't remove for free: the floor itself.** If inside and edge touch, the edge can learn H over time. But at each T the edge commutes with the inside as it is at T, so

**eps(T) x dt(T) >= hbar/2 at every T.**

The miss shrinks only as the inside loses its sense of time. For a two-level clock with step dE: **2 eps/dE >= contrast left.** Example [N, `s2_time.py`, six-level clock read by a pointer]:

| strength x time | floor | best use of the pointer | clock blur |
|---|---|---|---|
| 0 | 1.118 | 1.118 | 0.45 |
| 1 | 0.744 | 0.745 | 0.67 |
| 2 | 0.435 | 0.454 | 1.15 |
| 4 | 0.088 | 0.174 | 5.7 |

The product of floor and blur stays 0.50 throughout. The same trade is a theorem in print: what the inside loses in time information equals what the outside gains in energy information, F_Bob/(4 s^2) + s^2 F_Eve = 1, with s the energy spread, for a pure start [S: Faist et al., arXiv 2207.13707, July 2022, version of Feb 2024]. Put together with point 1: eps_min^2/s^2 = 1 - s^2 F_Eve [O].

**Gravity does this by itself [O].** A probe mass m of place spread Dx at distance r, watched for T, tells the energy to eps = hbar c^2 r^2/(2 G m T Dx). Its uncertain pull shifts the inside clock by dt = G m T Dx/(c^2 r^2). Product: exactly hbar/2 (Bohr's weighed box, M). So ordinary quantum theory with Newton's pull pays the same price over a long reading. **Only the one-moment edge reading separates Einstein from the "parts" kind.** Before a signal has crossed (T < r/c) the edge has only its old records.

**Sure?** 95%, except item 3.

## 4. What one would see, and the best experiment

**What one would see [O].** Put a body in a pure superposition of two energies. Read its pull. Then read its energy inside.

| | pull reading, sharp enough | later energy reading | clock contrast |
|---|---|---|---|
| Einstein's edge plus ordinary quantum rules | one of the two values | agrees every time | lost |
| parts, edge without record | always the mean | no link to the pull | untouched |
| parts, in general | misses by eps | partly linked | at most 2 eps/dE |

The *average* pull is right in all three, so every test that averages over many bodies or runs is blind to the miss. A body at true rest shows nothing.

**Best experiment in principle:** the energy superposition with the largest mass difference, its pull read run by run and compared with the energy found afterwards, plus an echo to check the contrast. Nearest proposal found: cold polar molecules, and 1e16 thorium nuclear clocks at 1e-7 m with 1 fm/s^2 resolution, to test the pull of a body in superposed energies [S: arXiv 2503.16198, 21 March 2025]. By my sum that acceleration is the *mean* pull of 1e16 excited nuclei (G x 1.5e-19 kg/(1e-7 m)^2 = 1e-15 m/s^2). The run-by-run scatter is 1e8 times smaller unless all sit in one cat state [O].

**How far today's tools are [N]:**
- **Pull of a small source:** gold ball of 92.1 mg, about 1% statistical error after ~350 h, result about 9% off, put down to known systematics [S: arXiv 2009.09546, Sept 2020]. Resolution ~0.9 mg = 8e10 J. Too coarse by
  - 3e29 for one atom's step,
  - 2e27 for 1e5 strontium atoms,
  - 4e19 for the ceiling of a warm gram,
  - 2e20 for 1 J of perfect light.

  To close the gap: 6e29 atoms (85 tonnes of strontium) in *one* cat state, or 3e59 unentangled atoms (25,000 Suns).
- **Force sensor:** 0.43 mg levitated particle, 0.5 fN per root Hz, 30 aN signal seen [S: arXiv 2303.03545, March 2023]. The miss of the 1e5-atom clock at 1 mm is 1.4e-44 N: about 4e49 years.
- **Optical clocks:** 8.1e-19 systematic [S: arXiv 2403.10664, March 2024]; 7.6e-21 in comparison [M, paper is arXiv 2109.12238, Sept 2021, T]. The shift made by that miss at 1 mm is 4e-58, so 2e37 away.
- **Interferometers:** a probe mass spread over 1 mm at 1 mm for 1000 s would need about 1600 kg for the 1e5-atom clock, or 5 kg for the cat state. The largest matter-wave test is about 170 kDa, 3e-22 kg [T: arXiv 2507.21211, July 2025].
- **Weighing by inertia is already there, but it's the wrong quantity:** a trapped rhenium ion had a 4.86e16 Hz (201 eV) step weighed at 1e-11 [A: arXiv 2005.04892, 11 May 2020]. By my sum that is 1.7 eV resolution, the size of one optical step. It says nothing about the pull the ion makes.

**Near relatives, not the same test.** Classical-channel gravity blurs clocks: 1e-42 Hz for two petahertz clocks 300 nm apart [S: arXiv 1611.09919, 29 Nov 2016]. Ordinary gravity should entangle clocks and spoil their joint time [S: arXiv 1507.01955, July 2015]. A trade between decoherence and jitter of the pull holds if gravity is classical [S: arXiv 2203.01982, 3 March 2022]. Entanglement of two small masses through gravity (about 1e-14 kg, M) is some 4e7 times above today's superposed mass. It is the nearest quantum-gravity test, but parts can carry entanglement too, so a "yes" there would not rule out the parts kind [O].

**Verdict:** at the floor, "nearly" can't be told from Einstein by any tool I know, by 19 to 30 powers of ten. The commuting argument forbids exactness but doesn't push "nearly" into conflict with any measurement. That is not evidence that nearly works: the floor is a must, not a promise.

**Sure?** 90% on the powers of ten; 75% that no much better experiment exists.

## 5. What I would attack first
**That a real clock, as we read it, is an inside-only thing.** Every real clock carries its own pull with it. In a parts world the far tail of that pull belongs to the edge. Lasers turn the clock together with its tail, so the clock may show full contrast in the lab while the inside alone does not. Then "we see clocks tick, so the edge must miss" isn't airtight.
My own test: for a field-like tail, the overlap lost between "up" and "down" is about (dm/m_Planck)^2 x a few = 8e-56 for one atom. So the tail knows nothing and the floor stands. For mass differences well above a few micrograms the tail knows everything and the attack bites. [O, 60%]

Then, in order:
2. **That the edge holds the perfect twin.** This is the kindest edge possible. A real edge knows less, so the true miss is likely nearer the ceiling. It decides 12 to 21 powers of ten for warm bodies.
3. **One F for one state.** A law needs one F for all states, for all times, that also gives the place and motion of the source. I did not show that any one-clock parts model gets near the floor.
4. **A clean cut between inside and outside.** In quantum field theory the commuting is exact but the perfect twin may not exist without a gap between the regions. The lower bound survives; "reached" may not.
5. **Root mean square.** Rare huge misses can spoil it; the overlap bound of point 1 is the cure.

## What I did not find
- Any paper giving a size for the miss in "nearly emergent" gravity (one search).
- The numerical limits in arXiv 2203.01982: the parts I reached had none.
- A pull measured from a source smaller than 92 mg (one search).
- A checked figure for how well a ton can be weighed today.
- The exact least value for the average size |F-H|, or for the per-level sums.

All 14 page fetches were used (two of them on one article).

Scripts, each run with OMP_NUM_THREADS=1 and python3 -I, a few seconds each: `A_work/s1_floor.py`, `A_work/s2_time.py`, `A_work/s3_numbers.py`.
