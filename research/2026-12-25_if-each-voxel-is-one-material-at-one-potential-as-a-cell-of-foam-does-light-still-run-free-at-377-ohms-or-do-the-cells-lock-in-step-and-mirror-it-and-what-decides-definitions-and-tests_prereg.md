# If each voxel is one material at one potential, as a cell of foam: does light still run free at 377 ohms and one speed, or do the cells lock in step and mirror it, and what decides? Definitions and tests

**Date:** 2026-12-25, 19:25Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Twelve lines, Q1917 to Q1928. **None is worked by a script at this commit;** section 6 says which I have by head, and that is about half. Paper only: waves of fixed foams, one wave number at a time, steady fields, sums and arithmetic. No engine, nothing stepped in time, nothing weighed by chance (the foams without order are drawn by chance and then only solved), no file on `main` edited, no claim minted.

**Tags.** *Kind:* light on voxels that have nothing inside, and the state in which their phases go together. *Where:* rules at one voxel, one wall, one seam; the waves, the speed and the lock are bulk. *How fast:* from rest to light's end at the voxel's own beat. *How strong:* light is **small signal.** Whole charges on a voxel are **large signal.** *Depends on our net:* no, on purpose. Every line names its foams.
**Inputs, named as Grant's ruling asks.** Light's speed and 377 ohms. **Planck's constant and the electron's charge, which make charges whole and tie a voltage to the pace of a phase:** so 1/137 is put in. The spacing $3.5\times10^{-29}$ m only where a number needs a scale; it was the most that four ports allow, and no limit for foam is worked here. Measured limits: section 8.
**Put in by hand:** voxels that fill space as foam (*Grant's* lean, not a ruling), each at one potential throughout (*Grant's* picture, section 1); what a wall is made of, that is its own speed, its own ohms and its thickness; no losses.
**Working assumption** (*Grant*, 2026-12-25: no voxel has a state of its own, only the whole vacuum has one). On the free side of the edge every voxel here has a sharp count, nought, and what the vacuum shares is how many lines cross each wall. On the locked side it shares one phase. The two ways of finding the edge let neighbors act by their averages, so there they go against it.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Identity*, *arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, project chat, typed 2026-12-25, 18:56Z: "ok, anything we should document, focus on, evaluate from this? And the voxels creating this sponge, where each voxel is a material at the same potential is starting to feel like the missing piece". And 18:34Z, on foam against round balls: "I'd say foam, but the spherical might be the perspective if you were inside a voxel looking out."

**This step is the project coordinator's pick from that message, and not Grant's.** In its words: "redraw the voxel as a foam cell that is at one potential throughout, so that all L, C and phase difference sit in the walls. On paper: does light still run free at 377 ohms and one speed through such a foam, or do the cells lock in step and reflect it like a superconductor, and what decides between the two?" And how this differs from today's voxel (section 9YA) and from the earlier one angle on each sphere.

**What was found an hour earlier, and is built on here.** Another step of this project, on Volume 9's nodes and bonds (19:10Z, not on this branch), put a capacitor on each wall, its area over the distance between the voxels' middles, and a coil round each seam. It finds exactly two long waves at one speed on five foams. It says of itself that it did not test thin walls with an even potential right up to them, nor when voxels lock. Those two are this step. I check its count and speed with code of my own on the way, without a line.

## 2. Words

- **Wall:** where two voxels meet. **Seam:** the line where three walls meet. **Corner:** where four seams meet.
- **Even inside:** one potential throughout a voxel, at every beat that light uses. Then no electric field is in it, and by Faraday's law no alternating magnetic field either (*standard*). So **both** halves of light are in the walls: the electric one stands across a wall, the magnetic one lies along it.
- **Thin wall:** a parallel-plate line. Per square metre it is a capacitor $\varepsilon_w/t$ and per square a coil $\mu_wt$, with $t$ its thickness. **The wall's own speed** $c_w=1/\sqrt{\varepsilon_w\mu_w}$ and **own ohms** $\eta_w=\sqrt{\mu_w/\varepsilon_w}$.
- **Share** $\kappa$: a wall's thickness over the distance $h$ between the middles of its two voxels. **Middles:** the points round which the foam's flat walls stand halfway (Voronoi). $d$: the cube root of the space of one voxel.
- **A seam in circuit words:** a series tee of three lines. The three voltages round it add to nought and one and the same current runs round all three.
- **Phase of a voxel:** what its potential winds up over time, $\dot\varphi=eV/\hbar$ (*standard*). A voxel at one potential has one phase throughout.
- **In step:** neighbors hold a fixed phase to each other, because something crosses the wall between them as one shared wave. **Coupling** $J$: the most energy that a wall can hold that way, $-J\cos(\varphi_1-\varphi_2)$. For small swings it is a coil across the wall's capacitor (*standard*, Josephson).
- **Sum of a voxel:** the couplings of all its walls together. **Cost of a charge:** the field energy of one whole charge on one voxel, all others neutral, through the walls' capacitors alone.
- **The edge:** where the state with the phases loose and the state in step change places.
- **Plain charge:** one that may share its place with others, so that all of them can run as one wave. An electron is not one: it keeps others like it out (*standard*).

## 3. What would count as what

| Answer | if |
|---|---|
| **Light runs free through such voxels** | Q1917 holds: two waves from nought, one speed, on foams with order and without |
| **377 ohms asks something of the walls** | Q1919 holds: equal thickness is not enough, a fixed share is |
| **The cells can lock, and then light is mirrored** | Q1922 holds |
| **What decides is known** | Q1923 and Q1926 hold: a sum over a voxel's walls against the cost of one charge, and on which side plain charges and electrons fall |

If Q1917 fails on any foam, voxels with an even inside are no home for light and *Grant's* picture is in trouble. If Q1926 fails, 377 ohms and 1/137 could keep the cells apart by themselves, and the electron's rule would not be needed for that.

## 4. The lines, fixed before any script

**Nothing crosses the walls**

- Q1917: "if a voxel's inside is even and its walls are thin, each as thick as one fixed share k of the distance between the two middles, an even field sees eps_w/k across the walls and 2 k mu_w along them, alike in every direction, on cubes, Kelvin's foam, Weaire and Phelan's and ten foams without order; so two waves and no third start from nought, both at 1/sqrt 2 of the wall's own speed, to 1e-5 at a thousand voxels to a wave"
- Q1918: "with walls all equally thick the square of the index lies between 1.9 and 2.2 on all of these foams; on Kelvin's foam settled to 120 degrees at its seams light's magnetic half is exactly two thirds of the walls' sum, to 1e-4, and the square is between 2.00 and 2.02"
- Q1919: "with walls all equally thick a foam without order has one speed and not one number of ohms: from box to box the ohms spread at least three times as wide as the speed, and light of 3.3 PeV from 8 kpc would be fogged unless voxels were closer than the Planck length; with walls as thick as a share of the distance an even field is left with no spread at all"
- Q1920: "light ends on cubes along an axis where sin(pi f a/c_w) = sin(ka/2)/sqrt 2 says, at 0.3536 c/a, and on Kelvin's foam between 0.30 and 0.65 c/d in all three main directions"
- Q1921: "walls that are not thin: on cubes the square of the index is between 1.75 and 1.95 with walls of a tenth of the spacing and between 1.1 and 1.4 with walls of half of it; so whatever the thickness the wall's own speed lies between 1 and 1.414 times light's"

**The cells in step**

- Q1922: "a coil across every wall, in one fixed ratio to the wall's capacitor, lifts every wave of every foam by one and the same floor, f^2 = f0^2 + (the free wave's f)^2, to 1e-9, a charge at rest included; under the floor light comes back with -1"
- Q1923: "what one more charge on a voxel costs through its walls' capacitors is between 1.5 and 2.1 times e^2/(4 pi eps0 d) on all of these foams in the mean, so 1/137 and the spacing set it and no new number does; the cells go into step once the couplings of all walls of a voxel together pass 0.5 to 1.3 times that cost, by averages and by a second way"
- Q1924: "wall for wall the foam locks more easily than the older nets: one of its 14 walls needs a quarter to six tenths of the coupling that one of three contacts needs"
- Q1925: "on the free side the floor is nought, and charges that only try the walls add less than a fifth to light's store, right up to the edge"
- Q1926: "one plain charge to a voxel, as free to cross as an electron, puts the sum 300 to 1,000 times above the edge; so 377 ohms and 1/137 do not keep such cells out of step, and only a rule that keeps charges out of each other's place does"
- Q1927: "the least floor that measurement still allows, 2.4e-4 Hz, would take a sum within one part in 1e70 of the edge, so a weak lock is out"

**Energy**

- Q1928: "a running wave on the walls has half its store across them and half along them and none in the voxels, and the power is the store times the pulse's speed to 1e-3, at a tenth, a half and nine tenths of light's end"

## 5. How each is worked

- **The foams.** Cubes; Kelvin's (middles on the bcc points); Weaire and Phelan's (A15 points, its two kinds of voxel); ten boxes of 40 voxels without order, five round points thrown at random and five evened out by moving each point three times to the middle of its own voxel. All with flat walls. Kelvin's foam is also settled, by making its wall area least at a fixed shape of the box.
- **Q1917, Q1918, Q1920, Q1922, Q1928:** the voltage on every wall as a smooth function of place, on triangles with six points each; at a seam the three voltages add to nought, at the box's faces a wave picks up its phase. That is one matrix for each wave number. *A second way* for the long waves: the two steady problems, the even electric field on the net of capacitors and the even magnetic field along the sheets, each by itself.
- **Q1919:** those two steady problems on a few hundred boxes without order. The spread from box to box, times the number of voxels in a box, is the cloudiness $g$ of section 9EE, with $1/\ell_s=k^4d^3g/6\pi$.
- **Q1921:** the two steady problems round solid cubes in three dimensions, on a grid that is finer in the walls. *By head* there is a check: for round voxels of all sizes, each with a shell in proportion, the square is $2(1+2f)/(2+f)$ with $f$ the voxels' share of space (Hashin and Shtrikman's coated spheres). It is 2 for thin shells and 1 for small voxels.
- **Q1923, Q1924:** the cost is an integral over all waves of the net of capacitors, checked against the known one for cubes and against boxes without order. *The edge by averages:* a voxel feels its neighbors' mean phase. *The second way:* the phases swing like springs whose stiffness is weakened by their own swing. Both are first tried on the one case with a published answer, cubes with a store of their own, so that their error is known.
- **Q1925:** second order in the coupling, with the cost of moving one charge through one wall.
- **Q1926:** an electron that crosses walls with light's top speed has $\sum_jt_jh_j=3\hbar c$ over a voxel's walls. One plain charge to a voxel with those hops has $J_j=2t_j$.
- **Q1927:** near the edge the square of the floor grows in step with the distance from it (*standard*, up to slow factors).

## 6. What I know by head, and where it could fail

- **Q1917 I can prove.** Across: the three-dimensional form of an old identity, that a closed voxel's walls, as arrows, add to nought. Along: a wall is at right angles to the line between its two middles. At a seam the three lines close a triangle, so the flux along the three walls, each in proportion to its thickness, adds to nought. The 2 is the number of directions along a wall over the one across it. The scripts look for a slip of mine.
- **Published for cubes:** $\varepsilon\approx a/(a-b)$, $\mu\approx2(a-b)/a$, index 1.4 (Shin, Shen and Fan). The electric half for any foam is section 9EE's, and the Volume 9 step's.
- **Q1918:** at least 2 by head for a settled foam. How far flat foams without order stray I do not know. **Q1919, the numbers of Q1920 for Kelvin, of Q1921 and of Q1923 I do not have.** They are where it could fail.
- **Q1922** is an identity once the ratio is one and the same. **Q1927** is arithmetic. **Q1928** holds for any wave in any pattern without loss (*standard*).
- **Q1926:** section 9CE found the same kind of answer on another net by another way, "130 to 160 times". If mine came out near one, one of us would be wrong.
- **Reported without a line:** in the locked foam magnetic flux gets through only in whole threads, and a thread runs along seams, with the three voxels round it about a third of a turn apart each (*by head*). There *Grant's* two pictures, the foam's 120 degrees and three-phase power, are one. And of 14 walls one in ten, picked at random, is enough to tie the foam together (*published:* 0.1012), where four ports need 39 in a hundred.

## 7. Energy ledger, as far as it can be written now

*In:* a light wave from outside, or for the lock what the couplings give when the phases fall into step. *Stored:* half across the walls, half along them, nothing in the voxels. *Out:* the same power; from a locked foam, all of it back. *What pays for a gap:* there should be none in the wave. **Two bills that I do not expect to be paid here:** light's noise, as before; and the walls themselves. Two plates that conduct are pulled together by the noise between them (*standard*, Casimir). *By head* that pull stores $0.037/\kappa^3$ of $\hbar c/d$ for each voxel, more than all of light's noise for walls thinner than about a third of the spacing. Something has to hold such walls open.

## 8. Limits and sources

- Light's floor: under $10^{-18}$ eV, $2.4\times10^{-4}$ Hz, Particle Data Group, <https://pdglive.lbl.gov/view/S000M>.
- Light of 3.3 PeV from 8 kpc: as in section 9EE.
- Metal cubes with thin gaps: Shin, Shen and Fan, <https://www.arxiv.org/pdf/0804.2226>.
- Grains that go into step or not: Beloborodov, Efetov, Lopatin and Vinokur, "A granular metal is an array of metallic nano-particles imbedded into an insulating matrix", <https://arxiv.org/abs/cond-mat/0603522>.
- The published edge used as a check: Teichmann, Hinrichs, Holthaus and Eckardt, limiting value 0.299 for cubes, <https://ar5iv.arxiv.org/html/0810.0643>.
- One wall in ten: Xun, Hao and Ziff, 0.1012133 for 14 neighbors, <https://arxiv.org/abs/2111.10975v1>.
- The state with light free and the state with it stopped, on a net with whole charges: "the photon is massless at κ's smaller than κc (in the Coulomb phase)", <https://ar5iv.arxiv.org/html/hep-lat/9605043>.
- The Volume 9 step: `volume-9-through-foam_note.md` in the project's own files, 2026-12-25, 19:10Z.

## 9. What this can not show

That voxels exist: a smooth vacuum carries light as well. Why 377 ohms, why 1/137, what a wall is made of. How an electron runs on such voxels: its two halves have no place inside a voxel that has no inside, and where they sit is not worked. Whether voxels may swap neighbors while light runs.

**Nothing here is a ruling.**
