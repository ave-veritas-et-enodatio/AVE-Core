# If lines break by themselves on one side of the voxels' surface, does free light need the rule that a full twist counts minus? Definitions and tests

**Date:** 2026-12-25, 00:56Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, Q437 to Q444. **None is worked by script at this commit; section 5 says what is expected by head.** Paper only: states of least energy and levels of fixed media, counts, algebra. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the ends of two-wire lines, as in section 9CD of the living document, many at once, in the state of least energy. *Where:* bulk, alike at every grain; then on the voxels' surface. *How fast:* at rest, and light at long waves. *How strong:* large signal for the ends, which fill the medium; small signal for light. *Depends on our net:* only Q441 does.
**Inputs, named as Grant's ruling asks.** Planck's constant: it turns strengths into rates, and it is the unit of all turning here. The strength of light's hold on a charge, 1/137.
**Put in by hand:** the medium of section 9CD and its strengths; that an end costs less than nothing on one side, so that lines break by themselves there; in most lines, that at most one end stands on a grain; light's speed set equal to the ends' top speed.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

One rule, "one full twist in a line counts minus", gives an electron half spin and exclusion together, and with a line that is a pair of wires it also ties spin to motion (sections 9CA and 9CC). It is put in by hand. Section 9CA found that light in an empty medium does not notice it, so that light cannot choose it. But there an end of a line always cost something.

Section 9CD changed that. One light electron is left only if an end costs less than nothing on one side of the surface. Lines then break there by themselves, until exclusion stops them. So the question comes back: **if a full twist counts plus, what do such ends do, and does light still run?** If it does not, the minus is no longer a free choice in this medium.

*Grant* has not chosen this step. It was the recommended option on a card, and the coordinator picked it at 00:37Z; Grant can redirect it. It bears on two things *Grant* has said. On cavitation, at 19:14Z on 2026-12-24: "Feels like this should map pretty cleanly to cavitation. What do you think? A consistent cavitation rate?" And on a superconducting coat over every voxel and port, at 04:49Z that day: "So it would be continuous."

## 2. Words, defined

- **The medium, its strengths and its ends** are those of section 9CD: a cubic grain of spacing $a$; 24 ways for an end to stand; turning on the spot $T=6$; sliding and stepping $L=W=1$; making a pair $D=3$; a shared flow with half a unit of turning of its own. All in units of $\hbar v/a$, with $v$ the electron's top speed there.
- **The minus rule:** a way of standing that is reached by one full turn more counts minus. So an end turns by half units and ends exclude each other.
- **The plain rule:** it is the same way of standing and counts plus. So an end turns by whole units, and two ends that change places count plus. *Nothing else is changed.*
- **The added cost** of an end is what is put in by hand on each side. It is chosen as in section 9CD, so that *with the minus* the lightest end at rest costs $-\frac12$ on the *cheap side* and $+\frac12$ on the *dear side*. It is the same number for both rules. A **plain end's cost** $K$ is the energy of its lightest state at rest without pair-making.
- **At most one end on a grain.** The strongest push that two ends on one grain can have. Between grains there is no push unless a line says so.
- **Mean field:** every grain is given a state of its own, and the sum of the energies is made as low as it goes. It is a true upper bound for the least energy.
- **In step:** in the state of least energy the amplitude between "no end" and "one end" on a grain is not nought and runs with one common phase through the medium. A grain then has no whole charge of its own. This is what a superconductor is.
- **The twist test.** Close the medium to a ring and let a charge that goes round it once pick up half a turn of phase, as one fluxoid $h/2e$ through the ring does. In a superconductor the energy rises in step with the ring's cross-section over its length, as in a coil. In an insulator the rise dies off with the ring's length, and light is left free.
- **The stiffness** $J$: the energy of one link rises by $J(1-\cos\delta)$ for a step $\delta$ of phase along it.
- **Light's rest rate** in a medium with stiffness $J$ is $\omega_0=\frac ca\sqrt{4\pi\alpha\,Jv/c}$, with $J$ in units of $\hbar v/a$ (*standard*: London's equation, on a grid).
- **Full:** every grain holds one end and none moves. **Empty:** no end comes up.

## 3. What is worked on what

Q437 and Q438 keep all 24 ways to stand. Q439, Q441 and Q442 keep the plain end's lightest state only; by head the next one lies 12 higher. Q443 and Q444 use the four lowest states with the minus. Q441 uses the balanced four-port surface of section 9DB with a voxel radius of $R$ grains; a grain counts as voxel if its middle lies in one, and as gap otherwise, so that a grain the surface cuts is wholly on one side.

With the plain end's lightest state only, a grain has three states: no end, one plus end, or one minus end. In the block of 2 by 2 by 3 a grain meets the same neighbor on both sides along the two short directions, and both links count. The mean field is worked on the same block with the same links.

## 4. What would count

- **For "light needs the minus":** with the plain rule the medium is in step at both costs, not only in the mean field (Q438, Q439), and on the voxels' surface the necks do not part it (Q441). What would set light free has to be far stronger than anything the medium has (Q442). With the minus light is free by a wide margin (Q443, Q444).
- **Against it:** a state with whole charges on every grain that lies lower at either cost; an in-step state that the trembling destroys; necks so narrow that the voxels part; or a push of about light's own strength that already frees light.
- **Against its reach:** if other strengths often leave the plain medium empty or full (Q440), the claim holds for some media of this kind and not in general.

## 5. Expected by head before this note was fixed

- **One plain end.** Its lightest state has no turning at all, so it is one state, with no spin. Its energy on the spot is $-6(4+\sqrt2)=-32.49$, against $-6(2+2\sqrt2)=-28.97$ with the minus. So at the same added cost a plain end costs $6(2-\sqrt2)=3.51$ less: $K=-4.90$ on the cheap side and $-3.75$ on the dear one. Lines break by themselves on both.
- **With no push** nothing stops them. Ends that do not exclude each other can all take the lightest wave, and each one more lowers the energy. There is no state of rest.
- **With at most one end on a grain** the mean field gives, for $n$ ends to a grain, the energy $(K+6)\,n-9\,n(1-n)$. It is least at $n=(3-K)/18$, which is 0.44 and 0.37, and all of them are in step. The energy per grain is $-(3-K)^2/36$, or $-1.74$ and $-1.27$. The medium is in step for every $K$ between 3 and $-15$. In general the range is from $D$ down to $-D-4(L+W_f+W_m)$.
- **Why a push on one grain does not help.** It acts only where two ends meet. The first ends that come up are few, and few ends that do not exclude each other always share one wave (*standard*).
- **What it does to light.** $J=3n(1-n)=0.74$ and 0.70, so $\omega_0=0.26\,c/a$. Light would have a rest rate of a quarter of the grain's own. Its rest energy has been measured to be under $10^{-18}$ eV; with grains of $5\times10^{-28}$ m or less this would be over $10^{19}$ eV.
- **The voxels' surface.** At these strengths the gaps are in step as well. Even if they are closed to ends altogether, the voxels are joined by wide necks. Voxels take half of space, and a net of that share should pass about a third of the stiffness of a solid block, a little less at the edges: $\omega_0$ about $0.14\,c/a$. *What would part the voxels* is their own charging energy, $e^2/C$, at most $\alpha\hbar c/R$. It wins only if a neck couples two voxels by less than about an eighth of that (mean field, four neighbors; the published value for arrays is of that order). A neck of the balanced surface should be some 20,000 times above it.
- **A push between neighbors,** like ends pushing and unlike ends pulling with $V$ at one step, would let plus and minus ends take turns as in rock salt. That state has whole charges and leaves light free. It lies lower where $K+6-3V<-(3-K)^2/36$, so from $V=0.94$ on the cheap side and 1.17 on the dear one. Light's own push at one step is $1/137$ in these units.
- **With the minus** the half-full sea has a gap. Half a turn round a ring of $L$ grains should cost an amount that falls about as $e^{-0.76L}$ on the cheap side and $e^{-0.39L}$ on the dear one.
- **What could stop light with the minus** is a pull between two like ends strong enough to pair them, as electrons pair in a superconductor. With a gap it takes a least strength, by head 3 to 7 on one grain. Light's own force between like ends is a push, and $1/137$.
- **Other strengths.** Where the turning about the strip's normal is much stronger than the two others and the flow's own turning is large, a plain end cannot follow the flow and costs more than with the minus. Such media stay empty. I expect about 170 of the 222 in step, some 45 empty and a few full.
- **Could hardly fail:** Q437, most of Q438, and Q443 but for its last part on the dear side, where $e^{-0.39\cdot12}$ is $1/108$; they follow from the formulas above. **Could go either way:** Q439, Q440, the figures in Q441, Q442 and Q444.

## 6. The lines, fixed before any is worked by script

- Q437: "one plain end: with the strengths of section 9CD the lightest state of a plain end is single, has no spin and lies 3.515 lower than the lightest with the minus, to 0.001; and if ends do not push each other the plain medium has no state of least energy at either cost"
- Q438: "in step: with all 24 ways to stand and at most one end on a grain, the mean field of the plain medium is in step at both costs, with 0.44 and 0.37 ends to a grain and an energy of -1.74 and -1.27 a grain, each to 0.03; and it is in step where a plain end costs K = 2.9, every whole number from 2 down to -14, and -14.9, but not at 3.1 nor at -15.1"
- Q439: "not only in the mean field: on a closed block of 2 by 2 by 3 grains, worked exactly with the plain end's lightest state, half a turn of phase round the ring of three costs at least half of what the mean field says at both costs; with K at plus 10 it costs less than a tenth of what it does on the cheap side; and in the endless medium the harmonic trembling about the mean field takes fewer than one grain in ten out of its mean-field state at both costs"
- Q440: "other strengths: of the 222 random media of Q431 in which with the minus a single light wave at rest comes first, at that same added cost and with the plain rule at least 145 are in step in the mean field with all 24 ways to stand, at most 15 are full, and all the others are empty"
- Q441: "on the voxels' surface: on the balanced four-port net with 5 and with 7 grains to a voxel radius, with the cheap side's cost in the voxels and the gaps closed to ends, the plain medium's mean field is in step through all the necks; it has at least 0.15 of the stiffness of a solid block, alike along the three axes to 1 per cent; light's rest rate is at least 0.1 c/a; and a neck couples two voxels at least 1,000 times more strongly than an eighth of a voxel's charging energy"
- Q442: "what would free light without the minus: in the mean field with two kinds of place the plain medium stays in step at both costs for every push V between neighbors up to 0.7, and gives way to plus and minus ends that take turns, one on each grain, somewhere between 0.7 and 1.5"
- Q443: "with the minus light is left alone: round a ring of 24 grains with an endless cross-section half a turn of phase costs less than a ten-thousandth of what it costs with the plain rule, on both sides, and from a ring of 12 grains to one of 24 it falls by at least a hundredfold"
- Q444: "what would stop light with the minus: a pull between two like ends of opposite spin on one grain has to be stronger than 2 before the half-full sea pairs them, on both sides"

**What each outcome would show.** Q437 failing: I have the plain rule wrong. Q438 failing: a plain medium can stay whole and leave light free, and the answer is no. Q439 failing: the mean field misleads. Q440 failing: the claim belongs to these strengths and not to media of this kind. Q441 failing: the voxels part by themselves, and light can run through a medium of superconducting voxels. Q442 failing low: a mild push would do in place of the minus. Q443 or Q444 failing: the minus does not protect light, and the argument has no second half.

**What it cannot show.** Why a full twist counts minus: at best that a medium of this kind with the plain rule would have no light in it. Nothing here makes a medium choose the minus; the plain state lies lower (section 9CA). Why an end costs less than nothing on one side stays put in; if ends cost something everywhere, light does not ask for the minus. The pull and push between ends through light's own field are only estimated.

## 7. Sources

From the branch:

- `research/2026-12-25_an-end-that-reaches-into-voxel-and-gap-leaves-exactly-one-light-electron-if-what-runs-along-its-two-wires-is-the-same-for-electron-and-positron-as-power-is-and-none-with-an-electric-current_result.md`:32: "On the cheap side lines break by themselves,"
- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:20: "Light does not notice the rule."
- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:79: "Where there are charges they do differ, and the plain one lies lower"
- `research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md`:41: "This state is a superconductor, and it is the first thing on"
- `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md`:223: "all take one state, so the in-step state of the one-angle step, as found there, would not"
- `research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md`:127: "Light is free and Coulomb's law holds. So the vacuum is not in step."
- `research/2026-12-24_one-superconducting-coat-is-the-surface-light-already-rides-in-step-on-each-voxel-and-loose-across-the-ports-and-one-blocked-voxel-traps-no-current-round-its-outside_result.md`:50: "So empty space is loose across"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3359: "What do you think? A consistent cavitation"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2388: "continuous. And for a soliton to form, it would have to be a discontinuity in that. Something has"

Looked up on 2026-12-25, as summarized to me and not read in full:

- A gas of charged things that pile up in one wave is a superconductor, with London's equation: *Superconductivity of a Charged Ideal Bose Gas*, Physical Review 100, 463 (1955), Schafroth (name from memory), <https://www.scilit.net/publications/d0fb9b093480d19463c6777607392d3f>
- Arrays of superconducting islands turn into insulators where the charging energy wins; the border "in all cases" lies close to a ratio of one: Fazio and van der Zant, <https://arxiv.org/pdf/cond-mat/0011152>
- Light's rest energy is under $10^{-18}$ eV: Particle Data Group, <https://pdglive.lbl.gov/view/S000M>
- Without exclusion matter made of charges would fall in on itself (Dyson and Lenard's proof and Dyson's estimate, told by Straumann): <https://arxiv.org/pdf/quant-ph/0403199>
- A lattice medium with both light and ends that exclude each other: Levin and Wen, *Quantum ether*, <https://arxiv.org/abs/hep-th/0507118>

*Standard, from memory:* few whole-spin particles with a push share one wave at rest; a filled set of waves with a gap carries no steady current; mean field for islands with charging energy.
