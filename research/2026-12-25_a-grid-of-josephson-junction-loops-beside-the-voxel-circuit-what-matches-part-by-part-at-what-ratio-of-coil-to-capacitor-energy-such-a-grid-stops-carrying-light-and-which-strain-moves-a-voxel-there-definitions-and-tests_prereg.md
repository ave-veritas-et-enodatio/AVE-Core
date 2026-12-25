# A grid of Josephson junction loops beside the voxel circuit: what matches part by part, at what ratio of coil to capacitor energy such a grid stops carrying light, and which strain moves a voxel there. Definitions and tests

**Date:** 2026-12-25, 22:45Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Ten lines, Q1974 to Q1983. **None is worked by a script at this commit;** section 6 says what I have by hand. Paper only: stored numbers of earlier steps, published numbers, sums over fixed foams. No engine, nothing stepped in time, no file on `main` edited, no claim minted.
**Taken ahead of** the step on exclusion (Q1960 to Q1973), whose lines are fixed and not worked yet.

**Tags.** *Kind:* light, and the two states of the medium in which it does not run. *Where:* parts at one voxel, wall and seam; both edges are bulk. *How fast:* at rest. *How strong:* light is small signal, the edges are large signal. *Depends on our net:* every number names its net.
**Inputs, named as Grant's ruling asks.** **Planck's constant and the electron's charge,** and with them 1/137; light's speed; 377 ohms; the lab's junctions as measured. The spacing only where a number needs a scale.
**Put in by hand:** foam (*Grant's* lean); no field inside a voxel (*Grant's* picture); walls that store as plates (question 210, *Grant* has not ruled); that charge on a wall comes whole, so that a ring's coil repeats with each whole unit of flux; no loss.
**Working assumption** (*Grant*, 2026-12-25: no voxel has a state of its own, only the whole vacuum has one). An island in a chip does have one, its phase. That is a difference and not a match.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*: worked without a script. *Known beforehand*: could hardly fail.

---

## 1. What is asked, and by whom

*Grant*, project chat, typed 2026-12-25, 22:35Z: "lossless seems right, and jospehson junction is essentially the closest to voxel circuit example we have right?" And 22:36Z, to the coordinator's yes: "perfect, let's explore that".

**The coordinator's cut of it, not Grant's:** map walls and seams of the ideal circuit part by part against a 3D grid of junction loops, with what matches, what is missing and what differs (pairs, spin, locked phases). Then "at what ratio of coil to capacitor energy does such a grid stop carrying light, and how far from it does our 68 to 1 sit?", with published results and the net each belongs to. And whether strain would push a voxel toward that point or away, for the step on black holes. An electron caught in a junction is left to another thread.

## 2. Words

- **Junction:** two pieces of superconductor with a thin barrier. It is a capacitor, and beside it a coil whose current goes as the sine of the phase difference. **Plain grid:** islands with a junction between neighbors.
- **Ring:** a closed round of neighbors. In our circuit the three voxels round a seam. **Loop:** the same in a chip.
- **Coil energy** $E_L=(h/2\pi e)^2/L$: what a coil would hold at one radian of phase. **Capacitor energy** $E_C=e^2/2C$: what one electron's charge costs on that capacitor. **The ratio** $r=E_L/E_C=2(\hbar/e^2)^2\,C/L$.
- **The 68 to 1:** $h/e^2$ over 377 ohms, 25,813 over 376.7. On a net whose parts are $\varepsilon_0d$ and $\mu_0d$ the ratio is $r=68.5^2/2\pi^2=238$.
- **Locked:** neighbors hold one phase, every wave has a floor, light under it comes back. **Tied up:** field lines cost energy for every voxel they cross, and there is no light. **Free:** light runs. The melt that is asked about is the edge between free and tied up.
- **Jitter rule** (section 9TD): on every net worked there the edge lies where one ring's flux jitters by about one radian, 0.78 to 1.08.
- **Share:** a wall's thickness over the distance between the middles of its two voxels.

## 3. What would count as what

| Answer | if |
|---|---|
| **The grid of loops is the right picture for the part of a voxel that carries light** | Q1974 holds: no part that light needs is without a counterpart |
| **The 68 to 1 is a clue, because it sits at the melt** | Q1976 fails by a factor of ten or more |
| **The rule we use for locking is good enough for real junctions** | Q1977 holds against the lab's number |
| **Strain near a black hole can melt voxels** | Q1979 or Q1982 fails |

## 4. The lines, fixed before any script

**The map**

- Q1974: "seven parts match one for one: an island with no field inside, a capacitor between neighbors, charge in whole units, a coil that repeats with every whole flux unit, a voltage that is a beat difference, no loss, a coil in a ring. Two differ: a plain grid has its coil across each junction and ours has it round each seam, and a junction passes pairs, so its flux unit is half of ours. Missing in the chip is all that makes an electron, and that 377 ohms and one top speed are the same for everything"

**Where light stops**

- Q1975: "light's lines tie up at a ratio of 1.3 to 1.5 on nets with three, four and six ports, 0.9 with twelve, 1.1 on Kelvin's foam counted by its walls and 2.3 counted by its seams. The vacuum sits at 238 on the first three, and at 89 on the foam by its walls"
- Q1976: "so our ratio is 80 to 180 times above the melt, 50 to 120 times with the known particles' help taken out. In ohms that is 7 to 13 times, and about 20 as slow light reads it. The 68 to 1 is nowhere near it"
- Q1977: "a plain grid has the other edge. The rule of section 9YB, all couplings of an island against the cost of one charge on it, put on the lab's square films (pairs, 1.1 fF against 0.012 fF to ground), gives E_J/E_C between 0.3 and 1.1, and the measured 1/1.7 lies inside. On a cubic grid without a ground it gives 0.10 to 0.21"
- Q1978: "with pairs in place of single electrons every ohm falls by four: a grid of loops in a chip would stop carrying light of its own at some 2,400 to 2,600 ohms as slow light reads it, 0.37 to 0.40 of h/4e^2. For a single row of junctions 1/4 to 1/3 is predicted (published), so the row is a fair small model of it"

**Which strain moves a voxel there**

- Q1979: "a level that slows walls and seams alike, and a swelling that keeps a voxel's shape, do not move the ratio at all"
- Q1980: "stretching a foam along one line at equal room moves its melt point, by the jitter rule, by under 3 per cent at a stretch of 10 per cent and by under 15 at 30 per cent; and voxels as they fell melt within 20 per cent of Kelvin's foam"
- Q1981: "gaps that open while the voxels keep their size push toward the melt, as the square of the share, and gaps squeezed push away from it and toward the lock. To get there the share has to grow 7 to 13 times, so it cannot be done at all if walls are now thicker than 8 to 14 per cent of the spacing, and takes a stretch of 6 to 14 per cent if they are at one per cent"
- Q1982: "nothing known at a black hole's edge gets a voxel there. Clocks hold 1/137 to 14(11)e-9 of a change of level, so in proportion the edge moves it by under 1e-7, where a factor of 50 or more is asked; the tide over one voxel is 1e-66 for ten suns; and what falls in brings 1e-55 of what tying up a voxel's lines costs"
- Q1983: "a steady flux through every ring pushes toward the melt as it does in a junction loop, where the coil's spring goes as the cosine. It takes a quarter of a flux unit in each ring, 89 degrees or more, with 4 to 11 beats stored in each. So a drive reaches the melt only at the voxel's own level"

## 5. How each is worked

- **Q1975, Q1976:** from the stored edges of section 9TD (`traffic/out/edge_*.json`) with $r=2K/U$; ours from $1/\alpha=4\pi\sqrt{K/U}\times$ shape, and beside it from the actual parts of version 2.
- **Q1977:** the cost of a pair on an island of a square grid with ground, and of a cubic grid without, by the sum over waves; times 0.61 to 1.03 (section 9YB's range by averages and by swinging phases) and up to 1.2 (*published*, cubes).
- **Q1978, Q1979, Q1981 to Q1983:** closed formulas.
- **Q1980:** the jitter of each ring's flux at rest, $\frac{e^2}{2\hbar}\sqrt{L_s}\,[\sqrt M]_{ss}\sqrt{L_s}$ averaged over wave numbers, on Kelvin's foam, on the same stretched and cut anew, and on foams without order. The rule is then used at the same mean jitter.

## 6. What I have by hand already

- **All of Q1975, Q1976, Q1978, Q1979, Q1981 and Q1983,** from stored numbers and a calculator, and the sizes in Q1982. *Known beforehand.* Their weight is in being put on one scale.
- **Open:** Q1977 against the lab, and both numbers of Q1980.
- **What would surprise me most:** a stretch that moves the melt point by its own size or more.

## 7. Energy, as Grant's standing rule asks

For each edge: what goes in, what is stored, what comes out, who pays. Known already: at an edge both sides cost the same, and nobody pays for the way there.

## 8. Sources read for this note

*Published,* read today through a page reader: junction grids, their edge at "$E_C/E_J\approx1.7$" and $E_C=e^2/2C$, Fazio and van der Zant, <https://arxiv.org/abs/cond-mat/0011152>. A row of 33,000 junctions, "effective fine structure constant $\alpha=Z/R_Q$", up to 23,000 ohms, Kuzmin and others, <https://arxiv.org/abs/1805.07379>. A cubic grid of junctions 48 nm apart, built on DNA, Shani and others, <https://pmc.ncbi.nlm.nih.gov/articles/PMC7656258>. A model of islands on the links of a cubic net that carries light of its own, Motrunich and Senthil, <https://arxiv.org/abs/cond-mat/0205170>, and its origin, <https://arxiv.org/abs/cond-mat/0407368>. Two proposals for circuits with a coil energy in loops, both flat, <https://arxiv.org/abs/2410.11413> and <https://arxiv.org/abs/2601.23150>. Films reported as superinsulators, with lines tied into strings, "but not yet in the paradigmatic" junction grid, <https://arxiv.org/abs/2006.06477>. A crystal on the four-port net with signs of light of its own, Gao and others, <https://arxiv.org/abs/2404.04207>. Clocks and 1/137, Lange and others, <https://arxiv.org/abs/2010.06620>. *On this branch:* sections 9TD, 9YB, 9YC, and `research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md`, which has an older net as a grid of junctions.

**Nothing here is a ruling.**
