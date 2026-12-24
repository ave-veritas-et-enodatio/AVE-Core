# Does an end that reaches into voxel and gap leave just one light electron, and what then has to run along its two wires? Definitions and tests

**Date:** 2026-12-24, 23:45Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, Q429 to Q436 (the Q300s, Q500s and Q600s are kept for steps that run beside this one). **None is worked by script at this commit; section 5 says what is expected by head.** Paper only: levels of fixed media, counts, algebra. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the end of a line of flow, as in section 9CC of the living document, now free to stand any way in space; the electron's wave on the surface between voxels and gaps, at rest. *Where:* bulk, alike at every voxel; the wave sits within a few grains of the surface. *How fast:* levels near nought and up to the next ones. *How strong:* small signal, except that ends fill places one at a time. *Depends on our net:* the count of electrons needs a surface that balances, which the four-port net has; the rest does not depend on it.
**Inputs, named as Grant's ruling asks.** Planck's constant: it turns strengths into rates, and it is the unit of all turning here.
**Put in by hand:** the one rule of section 9CA, that one full twist in a line counts minus; that a line of flow is a strip with a flow out along one edge and back along the other (section 9CC); that this flow has some turning of its own where it goes round an end; that voxel and gap treat an end differently; a grain finer than a voxel; the strengths.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

Section 9CC found that one rule gives half spin, exclusion and the tie of spin to motion at the end of a two-wire line. Its largest mark against: an end that only walks on the surface has further waves without weight, about 1.6 strip widths long. They would be twins of the electron, and nature has none (section 9DD). Section 9DB had found, for a wave put in by hand, that a single one lives only on a wall between two media that send it back in opposite ways.

At 23:26Z *Grant* chose "Get rid of the extra electrons" by a tap. It chooses the step and is not a ruling. So: let the end reach a little way into voxel and gap, put in nothing about its wave but what the strip gives, and count.

*Grant* has also said, of the voxel, "we don't know what's inside of the voxel", and at 22:01Z asked whether it is "just the boundary conditions that differ". So "voxel" and "gap" here are what the two sides of the surface present to an end. Q435 asks how far in that has to reach.

## 2. Words, defined

- **A line, a strip, an end** are as in section 9CC. In open space an end can stand in any way. It has three directions at right angles: $N$, the way its line leaves; $f$, the way the flow runs across where it turns round; and $m=f\times N$, the strip's normal, round which the flow turns. A *plus end* and a *minus end* carry one unit of charge each. A strip between them is one loop of flow, and at its two ends the flow turns the same way round.
- **The rule.** Any way of standing that is reached by one full turn more counts minus. So an end turns by half units, and ends exclude each other.
- **Time run backward** reverses the flow: $f\to-f$, $m\to-m$, $N$ stays. **Turned inside out:** $N\to-N$, $f\to-f$, $m$ stays.
- **What flows.** Swapping plus and minus can do two things to the flow. If it is an *electric current*, it reverses. If it is a *shared flow*, one that is the same for both charges, as a flow of weight or of power is, it stays. So if plus and minus are to be alike, a plus end holds its spin to the flow as a minus end does with a shared flow, and the other way round with an electric current.
- **The flow's own turning** $S$, in units of Planck's constant over two pi, points along $m$. With $0<S<1$ the lowest end has its spin along the flow's turning, the next one against it. Half the difference in energy is **the hold** $M$.
- **The moves,** each one step on a cubic grain of spacing $a$, finer than a voxel. *Turning on the spot* by a quarter turn about $N$, $f$ or $m$, strength $T$ each; about $m$ with the phase $\pm\varphi$, $\varphi=S\times90^\circ$, that a turning of its own gives. *Sliding,* the line getting one step longer or shorter, $L$. *Stepping sideways* along $f$ or along $m$, $W$ each. *Making a pair,* $D$: a straight untwisted strip one step long appears out of nothing, with a minus end and a plus end, or goes back to nothing. Every strength is plain: it lowers the energy. The only minus signs are those of the rule, counted along the turns.
- **The cost of an end** is the energy of the lightest end at rest, pair-making included. Where it is less than nothing, ends come up in pairs by themselves until exclusion stops them. No sea is put in. The state of rest is whatever has the least energy.
- **A weightless wave** is a wave of ends with a level at nought. One such wave in space is one light electron, with its two spins and with its positron.
- **The whole number** is that of section 9DB, nought or one. It is found from the signs that the filled levels have when a medium is turned inside out (*standard*, Fu and Kane). A flat wall between an even and an odd medium carries an odd number of weightless waves.
- **Plain medium:** all strengths plain, as above. **Medium drawn at random:** every way for an end to go (staying, or one step in any of the six directions as the end sees them, with any of the 24 turns) and every way to make a pair (the same list) has a complex strength from a bell curve, times $e^{-1}$ if it takes a step. The likenesses named in the line are then imposed by averaging.

## 3. The strengths used

$T=6$, $L=W=1$, $D=3$, $S=\frac12$, so $M=\sqrt2\,T\sin\varphi=6$. They are in units of $D/3$, which by head is the top speed along a flat wall in grains (section 5). An end costs $+\frac12$ on one side of a wall and $-\frac12$ on the other, and in Q435 $+1$ and $-1$. The change is spread evenly over one grain. All 24 ways to stand are kept unless a line says "the four lowest", which are the four of Q429.

The voxels' surface is the balanced four-port surface of section 9DB, with $R$ the voxel's radius and levels in $v/R$, $v$ the top speed above.

## 4. What would count

- **For the picture:** exactly one light electron on the voxels' surface, with nothing about its wave put in.
- **Against it:** none, or more than one, with a shared flow. Then the end of a two-wire line is not the electron.
- **Against my reading of what flows:** an electric current that leaves one as well.

## 5. Expected by head before this note was fixed

- **Four states.** An end that turns freely has its lowest level at spin one half. That is two ways for the spin to point times two ways for it to lie to the flow. Turned inside out, the two ways to lie to the flow count opposite. These are the four parts of Dirac's wave, and the end's own directions act in it: $f$ as the velocity, $m$ as the magnet, $N$ as an electric moment, a third of each.
- **The levels** of the four lowest states of both charges, for a wave $k$, with $K$ the cost without pair-making, $A=M+K+\frac23(L+2W)\sum_i(1-\cos k_i)$, $c=\frac13\sum_i\cos k_i$ and $s^2=\sum_i\sin^2k_i$:

$$\text{shared flow:}\quad E^2=\left(M-\sqrt{A^2+D^2c^2}\right)^2+\left(\tfrac D3\right)^2s^2,\qquad\text{electric current:}\quad E^2=\left(M-\sqrt{A^2+\left(\tfrac D3\right)^2s^2}\right)^2+D^2c^2.$$

- **So a shared flow can have an end that costs nothing at rest,** where $K=\sqrt{M^2-D^2}-M$, if the hold is stronger than pair-making, $M>D$. **With an electric current an end at rest always costs $D$ or more.** The reason in plain words: at the two ends of a short strip the flow turns the same way round. If both spins lie along a shared flow they add up to one unit, and nothing cannot turn into something with a unit of spin on the spot. With an electric current the plus end's spin lies the other way, the two cancel, and such a pair comes and goes on the spot by itself. That pushes the cost away from nought.
- **Why no twins.** A short wave costs more, because sliding and stepping lower a long wave the most. On the matched flat patch of section 9CC sliding could not be there. In each side by itself it can.
- **A rule for which wave comes first** as the cost falls. For $n=0,1,2,3$ half waves of one grain (at rest; three directions; three; the shortest wave) let $c_n=1-\frac{2n}3$ and $K_n=\sqrt{M^2-D^2c_n^2}-M-\frac43n\,(L+W_f+W_m)$, where $M>D\,|c_n|$. The largest $K_n$ comes first. If there is none, no weightless wave comes at all.
- **A strip that carries both** a shared flow of turning $S$ and an electric current of turning $C$: at rest the cost passes nought where the square of the hold by the shared part is larger than the squares of the hold by the electric part and of $D$ together. With these moves that is $\sin^2(90^\circ S)-\sin^2(90^\circ C)>D^2/2T^2=0.125$. In short, the shared flow has to be the stronger one.
- **What nature says.** The pair of the two lightest ends at rest is odd when turned inside out with a shared flow and even with an electric current. It has been measured: the two photons from an electron and a positron come out polarized at right angles, "showing that the electron and positron did have opposite parity" (Kasday, Ullman and Wu on Wu and Shaknov's measurement of 1950). That speaks for a shared flow.
- **Hollow voxels.** A skin has an inner face, and a second wave sits there. But the inner face does not balance: it encloses much less than half of space. So its wave should be heavy, some $0.5\,v/R$, and no twin.
- **What drops off the list of things put in by hand** if this holds: the tie of spin to motion, the half-full sea, and the term that kept extra electrons away in section 9DB.
- **Could hardly fail:** Q429, the first half of Q430, Q432 and Q434, which follow from the formulas above, and most of Q433, because for long waves this medium is that of section 9DB. **Could go either way:** the share in Q430, Q431, the figures in Q433, Q435, and how well the rule does in Q436 once all 24 ways to stand are kept.

## 6. The lines, fixed before any is worked by script

- Q429: "four states: of the 24 ways in which an end can stand on a cubic grain the lowest level, without a hold, has four states, a spin of one half times two ways for it to lie to the flow; within them the flow's direction at the turn, the strip's normal and the line's direction act as a third of the velocity, of the magnetic moment and of an electric moment in Dirac's equation, to 1e-12; and a pair of the two lightest ends at rest is odd when turned inside out if the flow is shared, and even if it is an electric current"
- Q430: "one or never one: of 2,000 media of ends drawn at random, each alike for plus and minus, alike when turned inside out and with no direction of time, none carries the odd whole number if the flow is an electric current, and at least one in ten does if it is shared"
- Q431: "which wave comes first: of 300 plain media with a shared flow of turning between 0.1 and 0.9, each of the seven strengths drawn at random over a factor of nine round those of section 3, at least 270 do what the rule of section 5 says as the cost of an end falls: the first weightless wave is a single one at rest, or it is another one that the rule names, or there is none"
- Q432: "a flat wall: with the strengths of section 3 and a shared flow a wall between a cost of plus one half and of minus one half carries one weightless wave and no other: two levels within 0.02 of nought at rest, a top speed of one to 10 per cent in every direction along the wall, and nothing under 0.4 further than 0.5 from rest on a grid of 24 by 24; with an electric current nothing lies under 1.5 anywhere; and with a shared flow but sliding and stepping left out there are two weightless waves, one at rest and one at the shortest wave"
- Q433: "the voxels' surface: on the balanced four-port net with a voxel radius of 5 grains and all 24 ways to stand, an end costing minus one half in voxels and plus one half in gaps, exactly four levels lie within 0.3 v/R of nought at the middle, two up and two down, which is one electron, and the next at least 1 v/R away; with a radius of 7 grains and the four lowest ways to stand the same holds; and with 5 grains and the four lowest ways no level on a grid of four by four by four places lies under 0.2 v/R further than 0.4/R from the middle"
- Q434: "an electric current on the voxels' surface: in the medium of Q433 with 5 grains, but with a flow that reverses with the charge, no level lies within 5 v/R of nought at the middle"
- Q435: "a skin is enough: with a voxel radius of 10 grains and the four lowest ways to stand, let an end cost minus one only in a skin under the voxels' surface, and plus one in the gaps and in the voxels' inside, that inside taking one fifth of all space: there is a share of the voxels between 0.40 and 0.60 at which exactly one electron weighs nought, and the next levels there are at least 0.3 v/R away"
- Q436: "two flows at once: let a strip carry a shared flow of turning S and an electric current of turning C, each from 0.025 to 0.975 in steps of 0.05, all else as in section 3; as the cost falls the first weightless wave is a single one at rest where sin squared of S quarter turns less sin squared of C quarter turns is more than 0.125, and nowhere else, with at most 20 of the 400 places wrong"

**What each outcome would show.** Q429 failing: the end is not Dirac's electron at all. Q430 failing in its first half: an electric current could do it, and my reading of what flows is wrong; in its second half: a shared flow does it only by rare luck. Q431 failing: the rule is too simple, and more than hold and pair-making matters. Q432 or Q433 failing: the extra electrons stay, and the picture falls. Q434 failing: as Q430. Q435 failing: the voxel's inside matters after all. Q436 failing: the two flows do not simply weigh against each other.

**What it cannot show.** Why a full twist counts minus, and what flows. Why an end should cost less than nothing on one side of the surface. Why the two sides are so nearly balanced, which is the electron's weight. Whether the electron's top speed is light's. Particles without charge. The pull between ends through light's own field is left out, and so is any pull between strips.

## 7. Sources

From the branch:

- `research/2026-12-24_a-line-with-a-current-out-along-one-edge-and-back-along-the-other-gives-half-spin-exclusion-and-the-tie-to-motion-by-one-rule-if-the-strip-is-limp-and-its-wires-are-whole_result.md`:22: "It has to be a current."
- `research/2026-12-24_a-line-with-a-current-out-along-one-edge-and-back-along-the-other-gives-half-spin-exclusion-and-the-tie-to-motion-by-one-rule-if-the-strip-is-limp-and-its-wires-are-whole_result.md`:26: "an end that only walks on the surface has other light waves too"
- `research/2026-12-24_a-line-with-a-current-out-along-one-edge-and-back-along-the-other-gives-half-spin-exclusion-and-the-tie-to-motion-by-one-rule-if-the-strip-is-limp-and-its-wires-are-whole_result.md`:123: "a hop that leaves the strip as it is cannot be there, and only the walking is left"
- `research/2026-12-24_one-electron-on-the-voxels-surface-means-voxel-and-gap-are-two-unlike-states-of-one-medium-a-one-sided-push-then-comes-by-itself-but-likeness-can-no-longer-be-why-they-are-nearly-equal-and-light-cannot-tell-which-is-which_result.md`:44: "needs a wall whose two sides send it back half a turn apart"
- `research/2026-12-24_one-electron-on-the-voxels-surface-means-voxel-and-gap-are-two-unlike-states-of-one-medium-a-one-sided-push-then-comes-by-itself-but-likeness-can-no-longer-be-why-they-are-nearly-equal-and-light-cannot-tell-which-is-which_result.md`:11: "the two-part wave with spin tied to motion, exclusion's sign, a half-full sea"
- `research/2026-12-24_with-a-partner-voxel-and-gap-can-be-exactly-alike-and-the-electrons-weight-is-the-small-difference-between-them-the-partner-nature-offers-is-the-up-and-down-quark-together-and-the-price-is-a-proton-that-may-decay_result.md`:22: "a second electron of the same weight would have shown in the electron's magnetism 85,000 times over"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2628: "Because we don't know what's inside of the voxel."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3014: "the vacuum. What if they don't, and it's just the boundary conditions that differ?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:927: "What leaves just one light wave to such an end?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:201: "photons on such ride the surface of the voxels"

Looked up on 2026-12-24 (as summarized to me, not the full papers):

- Kasday, Ullman and Wu, 1975, on the photons from an electron and a positron: "The results agree with standard quantum-mechanical calculations assuming opposite parity of the electron and the positron", <https://dpnc.unige.ch/~bravar/LaboIV/correlos/papers/Kasday_NCim25B_75_633.pdf>. The asymmetry that Wu and Shaknov found, 2.04 ± 0.08 against 2.00: <https://arxiv.org/abs/2502.06458>
- The whole number from the signs of the filled levels under turning inside out: Fu and Kane, <https://arxiv.org/abs/cond-mat/0611341>
- A single weightless wave where the sign of the weight changes, and its place on the surface of such media: <https://arxiv.org/abs/1511.08286>

*Standard, from memory:* the half units of a body that turns freely when a full turn counts minus; Dirac's four parts; the wall state of Jackiw and Rebbi (1976).
