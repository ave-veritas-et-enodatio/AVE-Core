# Put one line end into the bulk and let the vacuum's bias answer it. Which waves stay trapped round it, at what ratios, and who pays for the trap? Definitions and tests

**Date:** 2026-12-25, 17:48Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Fifteen lines, Q1600 to Q1614. **None is worked by a script at this commit;** section 7 says what is known by head or from print. Paper only: levels of fixed fields, resting shapes, sums and arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* waves that stay round one spot, and what the spot costs. *Where:* bulk, round one point (for comparison: at the end of a guided line). *How fast:* standing waves, from the electron's own beat up to the weak force's; the vacuum itself stands still. *How strong:* the wave is small signal, the end's own field and a hole or a twist in the bias are **large signal**. *Depends on our net:* **nothing here does.** A voxel's size enters Q1603, Q1610 and Q1612 as a length only.
**Inputs, named as Grant's ruling asks.** **Planck's constant, which ties a weight to a beat and an own length.** Also measured: 1/137.036; one top speed for light and for both halves of the electron (section 9SA found nothing that ties them, so it counts as an input beside 1/137); the bias's level 174.1 GeV, its ripple 125.2 GeV, the weights of W, Z and top quark, 80.37, 91.19 and 172.6 GeV, and the weak mixing 0.2312; the electron's weight 0.511 MeV, which only sets the scale.
**Put in, not derived:** that a charge is a whole number of lines; that the bias's bowl has the textbook's shape away from its bottom, where nobody has measured it; exclusion among waves.
**Working assumption** (*Grant*, 2026-12-25: no voxel has a state of its own, only the whole vacuum has one): not used here. Nothing is said of what is inside a voxel.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, 2026-12-25, 17:13Z: "I think a better framing is the comparison of modeling water molecules vs a wave. Does that make sense? an electron would be the smallest stable "whirpool"?" The project's coordinator offered to work that on paper as a search for eigenmodes: put one line end in the bulk medium, let the vacuum's bias respond to it, and ask which modes stay trapped around it. *Grant*, 17:19Z: "yes". Two rules of his go with it:

- *Grant*, 17:21Z: "the eigenmode search is only for ratios, where the calibration from measuring material properties sets the scales". So every ratio that comes out is listed beside the measured numbers that went in.
- *Grant*, 17:23Z, "yes" to the rule that every result states its energy in, stored and out, and says what pays for a gap. For this step the danger is to count the field's energy twice.

An electron is taken as the end of a field line, *Grant's* choice of 16:59Z.

**The old search.** In August an eigenmode search on `main`'s side was found dead as posed (branch `hb-lens`): something always came out, spread over most of the lattice, and it went over without a break into waves of the empty lattice. So here a wave counts only if it lies in the stop band, where the empty bulk has none.

## 2. Words

- **Bulk:** two waves that run at light's speed, the left and the right half. The bias turns one into the other at a fixed rate. That is like a grating that couples a forward and a backward wave, and it opens a **stop band.**
- **Free rate:** the beat at the edge of the stop band, where the wave stands still. Times Planck's constant it is the wave's **free weight.**
- **Own length:** light's speed over the free rate, $\hbar/mc$, $3.86\times10^{-13}$ m for the electron.
- **Trapped:** inside the stop band, with a finite reach and no leak. **Trapped rate:** its beat over the free rate, between $-1$ and $+1$. Below nought the opposite charge is meant.
- **Bias:** what is in step everywhere at 174.1 GeV and turns left halves into right ones. As measured it has four numbers: one level (the ripple at 125 GeV) and three turns (they are the long parts of $W^+$, $W^-$ and $Z$). **Grip:** a wave's free weight over the bias's level, $2.9\times10^{-6}$ for the electron, 0.99 for the top quark.
- **Whole weight:** everything that has to be brought in to have the end with its wave, counted from the vacuum without it: the field, the change in the bias, the wave, the change in the filled sea below. **It is not the trapped rate.**
- **On the electron's bill:** what comes with each electron and is given back when it meets its opposite. Light pays 1.022 MeV for a pair and gets 1.022 MeV back (*measured*), so all of that fits into 0.511 MeV an end. **On the vacuum's bill:** what is there with no electron about.
- **Held end:** an end that is kept at one spot by something heavy. A proton holds one to 1 part in 1,836.

## 3. The kinds of end

1. **Plain, bias stiff.** $Z$ lines end on one spot and pull or push on the charge of the wave.
2. **Plain, bias free to give way.** The bias may sink or rise round the end.
3. **A hole.** The bias gives way to the wave itself, and the wave sits in the hole it digs.
4. **A twist.** The bias keeps its level far out but points another way in each direction, so that at the middle it has to pass through nought or turn through all its ways. Two sub-cases: a bias with *three* numbers, which can be locked like that, and one with *four*, as measured, which can unwind.
5. **The end of a guided line** with a stop band, for comparison, since there *Grant's* bench has it all.

## 4. When it counts as an electron. Fixed now

- **E1.** A wave stays trapped round the end.
- **E2.** End and wave together have exactly two lowest states, alike but for the way of the spin, and no other of nearly the same weight. (*Measured:* nothing else up to 103 GeV, two hundred thousand electron weights: hep-ex/0206061.)
- **E3.** The **whole weight** is below a thousandth of the bias's level, with no number of the trap set closer than 1 part in 100. The electron's own figure is 2.9 parts in a million.

If E1 fails, nothing there is an electron. If E2 fails, it brings states that nature does not have. If E3 fails, the electron is light only because it was set so, or because the bill was not read to its end. **A trapped rate near nought with nothing set, while the whole weight is large, does not count.** It is reported by itself, as "the rate is earned, the weight is not".

## 5. The lines, fixed before any is worked

A plain end, bias stiff:

- Q1600: "round one held line end the opposite charge stays and the like charge does not; the first two trapped rates lie 26.6 and 6.66 parts in a million under the free one; their depths are as 4 to 1 with no number put in; both agree with measured hydrogen to 1 part in 10,000 once the proton's recoil is let in; and round a uranium nucleus the rate is 0.74, its depth within half a per cent of the measured one"
- Q1601: "a trapped rate of nought asks for 137 line ends on one spot, and nothing holds it there: with the ends spread over a ball of a nucleus's size the rate goes through nought between 140 and 160 lines and on down, without a stop"
- Q1602: "a ball in which the wave has no rest rate at all traps nothing unless its radius is at least 1.17 own lengths; a ball of that size with the bias switched off would cost some 1e22 electron weights"

The bias's answer:

- Q1603: "next to a plain end with the electron's charges the bias rises and does not sink: by less than 1 part in 100 at any distance down to 3.5e-29 m, and nowhere does it sink by more than 1 part in a million; that moves the trapped rate of Q1600 by less than 1 part in 1e15 of the free rate"
- Q1604: "a wave alone digs itself a hole and gains by it only with a grip of 3 or more, six waves that share a hole only with 1.5 or more; the top quark's 0.99 is too small, and the electron's by six powers of ten"
- Q1605: "the lightest thing made that way weighs at least 500 GeV, a million electron weights, and a fifth to a half of that is the hole and not the wave"

The bias twisted round the end:

- Q1606: "with a bias of three numbers the lowest trapped rate is nought to 1 part in 100,000 for each of 200 shapes drawn at random, with nothing set"
- Q1607: "with four numbers, as measured, the rate of the same twist runs from +1 to -1 as the twist is made larger and passes nought at one size only, between 0.4 and 2.5 own lengths; over random shapes and four decades of size less than 1 per cent come within a hundredth of nought"
- Q1608: "with the weak force's own field let in there is one place where the measured bias gives nought with nothing set, the top of the pass between two neighboring vacua; it costs 8.5 to 9.6 TeV, some 52 times the bias's level and 18 million electron weights, it is a top and not a valley, and an electron's wave stays trapped there only within 2e-6 to 3e-5 of a radian of the very top"
- Q1609: "a trap at nought brings twins: one such wave makes two states of the same weight, half a unit of charge to either side and without spin; two that make up half a unit of spin make four states, two with half a unit of spin and two without spin, one unit of charge to either side; the charge's own field parts them by less than 1 per cent of the free rate; three waves without charge that turn into each other make exactly two states with half a unit of spin and no twin"

Ends in general:

- Q1610: "at the end of a guided line half of all end phases trap a wave, at the cosine of the phase, and a ladder of coils and capacitors agrees to 1 per cent; for 2.9e-6 the phase has to be right to 3 parts in a million; a plain core of a voxel's size in the bulk, 3.5e-29 m, traps anything at all only for 6e-17 of its inner phases"

The bill:

- Q1611: "the rate is not the weight: in the one case that is solved with the sea on the bill, a bias along one line that is twisted by the waves it traps, the rate is nought at half filling and the whole still weighs 2/pi, 64 per cent, of the free waves; my own sum over the sea gives the whole weight to 1 per cent at three fillings"
- Q1612: "an end held on one voxel of 3.5e-29 m stores 4e13 electron weights in its field; an end that weighs what an electron does and is free to move stores 8 to 10 per cent of its weight there by the same formula, because the filled sea spreads its charge; so an electron is not a held end"
- Q1613: "the charge's own push against the bias's bowl comes to rest at 2e-19 to 3e-19 m with 3 to 5 GeV, over a million times shorter than the electron's own length and some 7,600 times too heavy, so these two are not what balances at that length"

All together:

- Q1614: "no end in this note meets E3: none gives a whole weight below a thousandth of the bias's level with nothing set closer than 1 part in 100"

## 6. The energy ledger, how it is kept

For each end: **in** (what has to be brought from far away), **stored** (field, bias, wave, sea, each once), **out** (light that goes off when the wave falls in). In minus out is stored. A trapped wave's rate already holds its pull towards the end's field and its push against the bias, so neither may be added to it again. Where bias and wave set each other, the sum is wave plus bias's own cost, and a second formula, how the parts change when all is stretched by a little, has to agree. What pays for a gap is named, or it is said that nothing does.

## 7. What I know before any is worked

- **By head.** The formulas of Q1600 and Q1601 are the textbook's (*standard*, Dirac and Coulomb), and the ions are measured. If these fail my solver is wrong. For Q1602 the smallest ball solves $x\cot x=1/2$, $x=1.166$. For Q1610 the end's phase $\theta$ gives the rate $\cos\theta$ and the reach $1/\sin\theta$. A plain core of radius $a$ traps for a share $(2/\pi)\,a$ over the own length.
- **By head, the bias near an end.** The $Z$ and $W$ fields of the end lift it, as a charge pulls the pairs of a superconductor towards itself, by $1.8\times10^{-4}$ of its level for each factor of $e$ in distance on a left half and by $2.6\times10^{-5}$ on a right one. Light's own field lifts it through pairs, by about $10^{-7}$. Only the end's grip pulls it down, by less than $10^{-7}$.
- **From print.** A wave digs itself a hole in a classical bias from a coupling of about 4 on, a grip near 6 (hep-ph/9209283), and holes play "no major role" for the top quark. The top of the pass costs 9.08 TeV (2505.05607), and there every wave has a rate of nought, whatever its weight (hep-ph/9403216). The exact twisted case has the rate $\cos\pi\nu$ and the weight $\sin(\pi\nu)/\pi$ for a filling $\nu$ (Shei 1976; 1710.03420 has the shape and the rate). A trap of three numbers with one wave in mid-gap was built in sound in 2024, and its beat stayed in mid-gap when the trap was made larger (2210.09056). In polyacetylene kinks without spin carry charge and kinks with spin carry none (Su, Schrieffer and Heeger), as Q1609 says for a pair of waves. The formula of Q1612 is Weisskopf's (hep-ph/9802437).
- **Expected.** E1 is met by atoms and by twists. E2 fails for twists. E3 fails for all. **So I expect that no electron comes out,** and what is open is by how much each kind misses, whether a three-number twist can do without a large bill, and what is left.
- **Open to me now:** Q1604 and Q1605 in numbers, Q1607's size and share, Q1608's width, and the last clause of Q1609 as a way out.

## 8. If a line fails

- **Q1600 or Q1601:** my solver is wrong, and the rest waits.
- **Q1603:** the bias opens at a plain end after all. Then kind 2 has to be worked again with wave and bias together, before anything is said of the electron.
- **Q1604, Q1605:** holes are cheaper than thought. A failure by powers of ten would bring the hole back as an electron.
- **Q1606, Q1607:** the difference between three and four numbers is not what makes a zero safe.
- **Q1612:** the ledger's gap of $4\times10^{13}$ electron weights stays open, and I have to say so.
- **Q1614:** one of the ends is the prize, and it has to be checked by somebody else before it is told as a result.

## 9. What this cannot show

- Nothing about what a voxel is, nor for or against voxels. All of it holds in a smooth vacuum.
- Not why 1/137 or 174 GeV or the electron's weight are what they are.
- Holes and twists of a bias that nobody has seen yet are covered only as kinds, with their cost in units of that bias.
- A trap that runs through all of space, such as a layer in depth between voxel and gap (sections 9DJ to 9DN), is not a line end. It comes in only where the bill is compared.
- The sea's share is left out in Q1604, Q1605 and Q1608. It is on the bill in Q1611 and Q1612.

## 10. Second ways, fixed now

Closed formula against my own solver for Q1600 to Q1602. A closed first order formula against a solved shape for Q1603. Two grids and the stretching rule for Q1604 and Q1605. A solver of the first order equations against levels on a grid for Q1606 to Q1608, and the published 9.08 TeV. Counting states by matrices for Q1609. A ladder and a random draw for Q1610. The published closed form against my own sum for Q1611. The classical formula as the heavy limit of the published one for Q1612.

## 11. Sources

On this branch: sections 9CD, 9DD to 9DN, 9E, 9HD, 9HE, 9HF, 9HG, 9KA, 9KB and 9SA of the living document; the step of 2026-12-24 on whether light's own wave can hold itself (scripts in `trap/`). On `origin/hb-lens`: `research/2026-08-25_autonomous-hb-lens-audit_RESULT.md`, section 6.

Published, looked up on 2026-12-25: hydrogen-like ions, measured and worked, <https://arxiv.org/abs/1909.06274>, <https://arxiv.org/abs/1506.01885>. Holes dug by heavy waves: <https://arxiv.org/abs/hep-ph/9209283>, <https://arxiv.org/abs/1006.0645>, <https://arxiv.org/abs/hep-th/0112217>. The top of the pass: <https://arxiv.org/abs/2505.05607>, <https://arxiv.org/abs/hep-ph/9403216>. Twisted kinks: <https://arxiv.org/abs/1710.03420>, <https://arxiv.org/abs/0806.2659>. A three-number trap in sound: <https://arxiv.org/abs/2210.09056>. Polyacetylene: <https://www.physics.rutgers.edu/~coleman/603/texts/SuSchriefferHeeger.pdf>. No excited electron: <https://arxiv.org/abs/hep-ex/0206061>, <https://arxiv.org/abs/2001.04521>. The electron's own field: <https://arxiv.org/abs/hep-ph/9802437>. No locked points, lines or walls in the measured bias: <https://arxiv.org/abs/hep-ph/9904229>.
