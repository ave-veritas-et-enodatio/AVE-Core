# The electron in the vacuum's noise: what jitters and what is exact at a voxel's ports, what its own field weighs, why its magnet is a little too strong, and how far it is shaken. Definitions and tests

**Date:** 2026-12-25, 10:59Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Ten lines, Q860 to Q869. **None is worked by script at this commit.** Section 7 says which are known by head. Paper only: sums over the waves of fixed nets, to first order in light's strength, and arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* one electron, with the field it carries and the trembling of light and of pairs around it. *Where:* local, at one voxel's four ports (Q860, Q861); the electron's surroundings out to its own length (Q862 to Q867); an atom (Q868); bulk for the noise itself, which is alike everywhere. *How fast:* from one hop, $1.7\times10^{-36}$ s at a spacing of $5\times10^{-28}$ m, down to an atom's own rate. Every line says how fast. *How strong:* small signal, first order in light's strength. *Depends on our net:* the figures of Q860, Q861, Q863 and Q864 do. The rest should not, and Q865 tests that on two nets.
**Inputs, named as Grant's ruling asks.** **Planck's constant, which sets how strong the noise is.** Also light's strength, 1/137 from afar; the electron's weight, *as one given number, whatever makes it*; half a unit of spin, with Dirac's equation for long waves; and the measured strengths at higher energies, for Q869.
**Put in, not derived:** the spacing of the voxels, for which $5\times10^{-28}$ m is only an example (four-port nets ask for $3.5\times10^{-29}$ m or finer); equal top speeds of light and the electron, an input that *Grant* has allowed by name; and that nothing unknown takes part between the electron's own length and the voxel. **Nothing here rests on sections 9HE and 9HF,** which nobody independent has checked. Nothing is said of what is inside a voxel.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly fail.

---

## 1. Why this step, and by whose choice

**Grant has not chosen this step.** It was the option I recommended on a card. The project's coordinator picked it at 10:35Z, on paper only, and *Grant* can redirect it. It serves the question *Grant* typed at 01:48Z: "I don’t care about our medium as much as I care about answering “what is an electron”. What does standard physics say that we aren’t looking at through a physical vacuum lens?"

So far this branch has treated the electron as if the vacuum around it were quiet. It is not. Light's waves tremble in the vacuum's lowest state, half a quantum in each, and pairs of electrons and positrons come and go. *Standard physics* says that this leaves marks on the electron, and one of them is measured better than any other property of any particle. The branch has worked two pieces: the electron's own steady field (section 9DD) and the jitter of the lines on one contact (section 9FB). It says of the magnet: "The measured excess of g, about 0.1 per cent, comes from the push of light and is not worked here." This step works it.

*In circuit words:* the electron sits on a line, light's, and can send power down it. So the line is a resistor to it. Every resistor has noise, and at zero temperature half a quantum in each wave is left. One cannot have the load without the noise.

## 2. Words, defined

- **Own field:** the lines that an electron carries. The *steady part* is Coulomb's field. The *moving part* is what the electron does to light's waves and gets back.
- **Noise:** the zero-point trembling of light's waves, *with no electron there*. *Pairs' noise* is that of electrons and positrons that come and go.
- **Own length:** $\hbar/mc=3.86\times10^{-13}$ m, $7.7\times10^{14}$ hops at the example spacing. **Own rate:** $7.8\times10^{20}$ radians a second.
- **Hop time:** the time light needs from one voxel's middle to the next.
- **Averaged softly over a time $T$, or in a soft ball of radius $R$:** weighted with a bell curve whose standard deviation is $T$, or $R$. The ball's weight is one in the middle.
- **The net that keeps the halves apart,** and **the net whose own links turn them.** On the first a left half hops only as a left half, and the electron's weight comes from one extra term. On the second each hop also turns a share of the halves, and the electron is light only because of a balance. Both kinds occur on this branch (section 9DD: with a partner, and four alike ports balanced against the store). **My stand-ins** are the plain cubic net for the first, twins and all, and the same net with one whole turning share for the second.
- **Weight:** the energy at rest over light's speed squared. **Inertia:** what a push has to overcome. For an electron that is as fast as light they are the same number.
- **The magnet's excess:** in a magnet's field the electron goes round, and its spin turns. If the two kept step exactly, the electron's $g$ would be 2. The spin gains one turn in about 862 rounds. Excess $a=(g-2)/2=0.00115965218059(13)$, measured. The leading calculated value is $\alpha/2\pi=0.0011614$.
- **What the own field adds** to a weight, an inertia or a moment is counted against the same electron with its charge taken away.
- **Band:** all of light's waves whose wave number, in the electron's rest frame, lies between two limits. The bands of Q867 are a quarter of a power of ten wide, for voxels so close that their spacing does not matter.

## 3. By head

1. **A port tells nothing, all ports together tell all.** The number of lines on a contact jitters by 3.1 at 1/137 (section 9FB). An electron held on a voxel adds a quarter of a line to each of its four ports. That is 22 dB under the jitter. But lines do not end in an empty voxel, so what jitters in by one port goes out by the others. The sum is exactly one, at every moment. *That is Kirchhoff's law.* It holds for light's noise alone. With pairs the count itself jitters (Q862).
2. **The noise is blue.** Slow waves are few and weak. A meter that waits $T$ sees a jitter that falls as $1/T^2$, and the electron's steady share stays.
3. **The same ratio at every distance.** At a distance $r$ the electron's own field and light's noise both fall as $1/r^2$, if one averages as long as light takes for that distance. Their powers then stand as $3\pi\alpha$ to one, 11.6 dB under, from the next voxel to a meter away. So *light's strength says how far an electron's field lies under the vacuum's noise.* That is an identity and explains nothing about 1/137.
4. **The own field cannot be the weight.** Outside its own length it holds half of 1/137 of the electron's weight, 0.36 per cent. Further in *standard physics* lets it grow only by $3\alpha/2\pi$, 0.35 per cent, for every factor of $e$. That is 11.9 per cent down to $5\times10^{-28}$ m.
5. **The magnet's excess is a small leftover.** The own field makes the electron harder to swing round and makes its spin's moment weaker. *Published* for slow waves: the first is the larger, and "the positive sign of g - 2 is entirely due to the radiation reaction which slows down the cyclotron motion".
6. **An electron in an atom is shaken.** *Standard* (Welton, 1948): the noise makes it feel the nucleus a little blurred, and that lifts the state that comes closest.
7. **From close by the electron pushes harder,** since the pairs in between are out of the way.

## 4. The pictures that are tested

- P1: "an electron's weight is the energy of its own field"
- P2: "its magnet is too strong because the noise shakes its spin"
- P3: "the noise ends at the electron's own length, below which there is nothing"
- P4: "the vacuum is quiet"
- P5: "an electron can be seen by a quick look at one port"
- P6: "an electron is a soft ball, as wide as it is shaken"

## 5. When a picture drops out

Fixed beforehand:

- **P1** if the own field, from the electron's own length down to $5\times10^{-28}$ m, makes less than half of its weight.
- **P2** if in every band the own field and the noise together take from the spin's moment.
- **P3** if such a noise leaves the magnet's excess short by more than 1 part in 1,000. It is measured to 1 in 9 billion.
- **P4** if without the noise the lift of hydrogen's 2S over its 2P misses by more than a tenth.
- **P5** if the electron's share lies under the port's jitter.
- **P6** if a ball of that width would show in the hardest hits on electrons, and does not.
- *A picture that stays is a candidate and no finding.* **What I expect:** all six drop out.

## 6. The lines, fixed before any is worked by script

*At a voxel's ports.*

- Q860: "with light's noise alone and no pairs, an electron held still on a voxel of the four-port net puts a quarter of a line on each of its ports, 20 to 23 dB under the jitter that the port has anyway, at a strength of light between 1/137 and 1/115; on the six-port net it is a sixth of a line and 23 to 26 dB; yet the ports together do not jitter at all, to 1 part in 1e12, and carry exactly one line"
- Q861: "the jitter of a port, averaged softly over a time T, falls as 1/T^2 to within 10 per cent from 3 hop times on, and the electron's quarter of a line stands 20 dB above it after 4 to 8 hop times, which is within 2e-35 s at 5e-28 m"
- Q862: "with pairs the count is sharp only for a slow meter: in a soft ball as wide as the electron's own length the charge jitters by one whole unit for a meter that averages over a time between 5e-23 and 1e-22 s, by a tenth of a unit at between 3e-22 and 1e-21 s, and by less than a thousandth beyond 3e-21 s"

*What the own field weighs.*

- Q863: "on the net that keeps the halves apart the electron's own field, steady and moving part together, adds 3 alpha over 2 pi of its weight for every factor of e between its own length and the spacing, to 3 per cent, two thirds of it by the steady part, and 11 to 14 per cent in all at 5e-28 m; two ways to split light's field give the same to 1 part in 1,000; on the net whose own links turn the halves the same field makes a weight of its own of more than 1e12 electrons"
- Q864: "the own field pulls the electron's top speed off light's: with equal speeds put into the links, and light's own line left as it is, the electron comes out slower than light by 0.2 to 3 per cent on both nets, and the two nets differ by more than a tenth of the larger"

*Why the magnet is a little too strong.*

- Q865: "the magnet's excess comes out on a net: with the halves kept apart it is alpha over 2 pi to 5 per cent at 20 hops to the electron's own length and to 1 per cent at 100, and what is left over falls with a power between 1.5 and 2.5 of the spacing; with links that turn the halves, and that net's own miss taken off, with a power between 0.7 and 1.3; so a spacing of 5e-28 m changes the magnet by less than 1 part in 1e14, where it is measured to 1.3 parts in 1e13"
- Q866: "which waves make it: half of the excess comes from waves under 0.15 to 0.6 of the electron's own wave number, nine tenths from waves under 1.5 to 6 of it; a noise that ended at the electron's own length would leave the excess 10 to 40 per cent short; and that calculation and measurement agree to 1 part in 1e9 of the excess asks that the noise goes on up to between 5 and 100 GeV"
- Q867: "it is not the noise shaking the spin: in every band from a thousandth to a thousand times the electron's own wave number the own field adds to the inertia with which the electron goes round and takes from its spin's moment, and the first is the larger; down to 5e-28 m each of the two comes to 11 to 14 per cent, and their difference to 0.116 per cent"

*In an atom, and from close by.*

- Q868: "light's noise between the atom's own rate and the electron's shakes the electron over 6.5e-14 to 8e-14 m, a fifth of its own length, and lifts hydrogen's 2S over its 2P by 1,000 to 1,080 MHz; the full leading sum comes to within 1 per cent of the measured 1,057.83; the blur from the electron's own turning, the root of three quarters of its own length, is 4 to 5 times wider"
- Q869: "from the next voxel, at 5e-28 m, an electron pushes 1.12 to 1.28 times as hard as from afar, and pairs of electrons alone make 7.0 to 7.6 of the 19 to 25 by which 1/alpha is smaller there"

**How they are worked.** Q860 and Q861: all waves of the net, from its contacts and rings. Q862: the known answer of pairs, a sum over their waves. Q863 to Q867: the electron gives a wave to light and takes it back, all ways to do so on the net with time left smooth, summed over all of light's waves; for the magnet a weak steady field is added. The sum is done in two ways of splitting light's field, which have to agree. For a fine net it has to give $\alpha/2\pi$. Q868: the shake summed over light's waves, then the published leading formula. Q869: the known growth of the strengths.

## 7. What I know beforehand

- **By head:** Q860, 21.9 and 21.1 dB, and 24.9 and 24.2, from the branch's own table. Q861, 5.3 and 5.1 hop times. Q862, a mean square of $R/16cT$ for a quick meter. Q863, 11.9 per cent. Q868, $7.3\times10^{-14}$ m, 1,047 and 1,052 MHz, and 4.6 times. Q869, 1.19 and 7.3 of 22.
- **A guess:** Q866. A curve that starts as slow waves have to, at $4\alpha/3\pi$, and has the right sum gives 0.3, 1.6, 18 per cent and 12 GeV.
- **Can hardly fail:** the last clause of Q860, Q861, Q862, the first clause of Q863, Q868 and Q869.
- **Could go otherwise:** Q864, whose sign I do not know; Q865 in how fast the nets come in; Q866 in its figures; Q867 in the middle bands, for which I know no reason.
- **Mine,** as far as I know: the reading at a voxel's ports and the two nets with smooth time. That the excess comes out on a net is published.

## 8. What it cannot show

- **Why light's strength is 1/137, why an electron has a weight, a half spin or a whole charge.** All are put in.
- **Why the noise itself does not weigh.** That is a known open question, and it is not touched.
- **Anything for voxels.** A smooth vacuum with nothing underneath gives the same numbers. If the lines hold, the net only does not disturb.
- **The working net itself.** The magnet is worked on two cubic stand-ins and not on four ports. That the outcome is the same there holds *by head*, as far as Dirac's equation holds for long waves.
- **More than first order,** and anything in time.

## 9. Sources

From the branch:

- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:78: "The measured excess of g, about 0.1 per cent, comes from the push of light and is not worked here."
- `research/2026-12-24_with-a-partner-voxel-and-gap-can-be-exactly-alike-and-the-electrons-weight-is-the-small-difference-between-them-the-partner-nature-offers-is-the-up-and-down-quark-together-and-the-price-is-a-proton-that-may-decay_result.md`:21: "The charge's own steady field changes it only in proportion, by 8.5 per cent for the electron."
- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:20: "The weight can be calibrated, but only against that pull, to a part in"
- `research/2026-12-25_equal-top-speeds-do-not-fix-one-over-137-they-make-it-lights-stiffness-in-the-electrons-own-moves-lights-parts-never-move-a-lines-end-and-moving-ends-give-light-too-little_result.md`:22: "at 1/137 the number of lines on any contact jitters by about three either way, on all three nets."
- `research/2026-12-24_nothing-in-the-matched-surface-ties-the-electrons-top-speed-to-lights-of-six-reasons-only-an-electron-made-of-lights-own-wave-passes-and-that-wave-brings-no-charge-half-spin-or-sharpness_result.md`:126: "A grain with a rest frame leaves differences of about a per cent unless set"
- *The books* reach $\alpha/2\pi$ in another way (`manuscript/vol_2_subatomic/chapters/06_electroweak_and_higgs.tex`:449-490). That is not used, not judged and not edited here.

Published, looked up for this note:

- The electron's magnet, "1.001 159 652 180 59 (13) [0.13 ppt]", and "the SM prediction agrees to 1 part in $10^{12}$": Fan and others, 2023, <https://ar5iv.labs.arxiv.org/html/2209.13084>. The coefficients of the higher orders: <https://pdf.arxiv.org/pdf/1412.8284>
- The sign of the excess for slow waves, "any attempt to understand the g - 2 anomaly as resulting from the vibration of the electric charge and of the spin moment in the vacuum fluctuations is doomed to failure": Dupont-Roc, Fabre and Cohen-Tannoudji, 1978, <https://www.phys.ens.psl.eu/~cct/articles/J-Phys-B/jphysB-v11-p563-1978.pdf>
- The excess worked on a net in all four directions: Kitano, Takaura and Hashimoto, 2021, <https://ar5iv.arxiv.org/html/2103.10106>
- The own field's weight grows only with the logarithm: Weisskopf, 1939, <https://www.doi.org/10.1103/PHYSREV.56.72>
- The shake in an atom: Welton, 1948, <https://www.scilit.com/publications/24e51e2b848031001668f7c48dda4212>. The lift measured, 909.8717(32) MHz to the 2P's upper level, or 1,057.8298(32): Bezginov and others, 2019, <https://indico.global/event/11231/attachments/47890/90695/1007.full.pdf>
- The jitter of a charge counted in a region: Heisenberg, 1934; Oppenheimer, 1935, <https://link.aps.org/doi/10.1103/PhysRev.47.144> (only the abstract read)
- The charge grows, "the no-running hypothesis" is excluded: L3 and OPAL, <https://ar5iv.arxiv.org/html/hep-ex/0610037>
- The hardest hits, under $2.8\times10^{-19}$ m: Bourilkov, 2000, <https://arxiv.org/abs/hep-ph/0002172>, as already used on this branch
- The strengths carried up: Buttazzo and others, 2013, <https://arxiv.org/abs/1307.3536>
- A grain with a rest frame pulls top speeds apart: Collins and others, 2004, <https://arxiv.org/abs/gr-qc/0403053>

*Standard, from memory:* zero-point noise and the link between loss and noise; Darwin's term; the leading sum for hydrogen's levels, with 2.8118 for 2S and -0.0300 for 2P; the pairs' answer to a charge.
