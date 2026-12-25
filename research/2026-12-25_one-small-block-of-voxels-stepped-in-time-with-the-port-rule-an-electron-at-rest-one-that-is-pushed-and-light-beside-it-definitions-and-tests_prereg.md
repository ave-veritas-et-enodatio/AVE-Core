# One small block of voxels, stepped in time with the port rule: an electron at rest, one that is pushed, and light beside it. Definitions and tests

**Date:** 2026-12-25, 21:55Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Nine lines, Q2226 to Q2234. **Nothing has been stepped in time at this commit.** What the rule should give is worked beforehand from its levels alone, wave number by wave number (`voxelrun/vb_paper.py`, output `voxelrun/out/paper.json`, in this commit).
**This is a run, on Grant's word.** *Grant*, typed 2026-12-25, 21:41Z: "yes run the sim, but i want a visual if it's a cool result, good or bad outcome". It answers the coordinator's question whether a little block of voxels may be stepped through time with the port rule, as one simulates a drive, apart from the AVE-Core engine and with nothing changed there. So: no engine, no file on `main` edited, no claim minted. Five runs in all, named below, and nothing beyond them.

**Tags.** *Kind:* one electron's wave and light, on one net. *Where:* the bulk, a block of 360,448 voxels with four ports each. *How fast:* one tick is a tenth of the electron's rest beat. *How strong:* a push of a fifth of the level that makes pairs. *Depends on our net:* yes, on four alike ports in good order.
**Inputs.** Planck's constant, light's speed, 1/137, the electron's weight. **Put in:** a port passes a wave of two halves; the tie between them; no losses; four alike ports; light as capacitors on the contacts and coils round the rings (section 9YA). **Two dials set before the run and named:** (1) *light's speed on the contacts,* 0.3617 contacts a tick on the coarse block, once and by hand, so that a slow electron's inertia is its rest energy over $c^2$. The port rule by itself would have 1/3, and an inertia 15 per cent too small. (2) *The answer to the four numbers at a voxel that an electron does not use,* a quarter turn, $\delta=-90°$. With $+90°$ Einstein's law would be off by 4.8 per cent at the top speed on so coarse a block, with $-90°$ by 0.4.
**Working assumption:** no voxel has a state of its own (*Grant*, 2026-12-25). The eight numbers at a voxel are the whole wave's numbers at that place.
**Labels.** *Grant*: Grant's own words. *Identity*: could hardly fail. *Paper*: worked from the levels beforehand. *Standard*: textbook.

**Scale.** The coarse block's contact is $1.07\times10^{-13}$ m, 3.6 to one electron length $\hbar/mc$. That is $3\times10^{15}$ times what light allows on four ports. It is a model at the wrong scale, as a ship's model is, and what it shows about fine voxels goes by how its misses shrink.

## The rule that is stepped

At every tick, at every voxel, with $w_j$ the two numbers that come in at port $j$ and $\mu$ the electron's rest rate for one tick:
$$A=\tfrac14\sum_l w_l,\quad B=\tfrac14\sum_l(\mathbf n_l\!\cdot\!\boldsymbol\sigma)w_l,\quad \text{out}_j=e^{-i\mu}A-e^{i\mu}(\mathbf n_j\!\cdot\!\boldsymbol\sigma)B+e^{i\delta}\big(w_j-A-(\mathbf n_j\!\cdot\!\boldsymbol\sigma)B\big).$$
What leaves crosses its contact in that tick and is turned by that contact's Park angle $\theta$, one way going out and the other coming back. Light on each contact is that same angle: its force is $F=-\Delta\theta$, one ring of six contacts gives a flux $\Theta$, and
$$F(t{+}1)=F(t)+\tfrac{3}{16}c^2\,(\text{ring sums of }\Theta)-g\,J,\qquad g=\sqrt3\,\pi\,c/137.036,$$
with $J$ the strength that crossed the contact in the tick. So the electron feels light and light feels the electron, with the measured charge.

**The push** is a steady ramp of the Park angle at all contacts, as between two plates. It rises in 2.5, stays at 0.2 of $1.32\times10^{18}$ V/m and falls in 2.5, in units of $\hbar/mc^2=1.29\times10^{-21}$ s, and hands over a momentum of $\sqrt3\,mc$ in all. A weight that obeys Einstein then goes at 0.866 of light's speed.
**The cloud** is 3 electron lengths wide (rms, each way), made of the electron's own waves only, spin up. Its spread of momentum makes its mean speed 0.858 at the end and its energy at rest 530.3 keV and not 511.0. **The light beside it** is a weak flat pulse, 2 lengths half wide, from the same start line.
**The runs.** Coarse block ($\mu=0.1$, 150 ticks): *at rest*; *pushed along a cube axis with light beside*; *pushed along a contact*. The same room with voxels half as large ($\mu=0.05$, 2,583,168 voxels, 300 ticks): the two pushes again. Before them the stepper is tried on a few voxels against known answers.

**How things are read.** *Energy of the electron, S:* from how fast its wave turns, $\langle\omega\rangle=(8\sin-\sin2)/6$ from three ticks in a row. *Momentum, P:* what the push has handed over. *Speed:* the sum over all contacts of what crossed times the way it went. *Handed over:* at each contact current times voltage, tick by tick. *Light's energy:* the sum over contacts and rings that leapfrog keeps exactly.

## The lines, fixed before any step in time

- Q2226, **at rest:** "the middle of the cloud moves by less than 0.05 of a contact in 150 ticks. The cloud widens from 3.00 to 3.80 and 3.74 electron lengths, as a free electron's does, to 1 per cent. Its energy stays at 530.3 keV to 0.1 per cent. Nothing in it swings: the share that is in step at the four ports keeps its value to 1 part in 1,000"
- Q2227, **pushed:** "the middle keeps to Einstein's law for the same cloud, to 1 per cent: 32.15 contacts of way, 8.9 electron lengths, and 0.858 of light's speed at the end. *Paper* for this net: 32.20 and 0.861"
- Q2228, **power factor:** "with S the electron's energy and P its momentum times c, the reactive part, the root of S^2 - P^2, stays within 1.5 per cent of its start, while S goes from 530 to 1,030 keV and P from 0 to 885 keV. The power factor P/S is the measured speed over c, to 1 per cent at the end"
- Q2229, **ledger:** "at every tick what the push has handed over is what the electron has gained and what has gone into the light field around it. The gap stays under 0.1 per cent of the 499 keV handed over in all. The light field takes between 0.3 and 3 keV (Larmor's rule for what a pushed charge gives off: 0.80). Nothing leaves the block"
- Q2230, **the four numbers an electron does not use:** "they stay as quiet as the levels say: 0.06 per cent of the whole at rest and 2.3 at the end of the push, to a tenth of that. The push shakes nothing loose"
- Q2231, **light beside it:** "the pulse goes through the electron, and at every tick from the first contact on its middle is ahead of the electron's. It runs at 0.9885 of long light's speed, to 0.2 per cent; the 1.15 it lacks is the voxels' grain. It lends the electron less than 0.3 keV on the way"
- Q2232, **charge** (*identity*): "the whole charge stays 1 to 1e-12, and at every voxel the fields of its four contacts add up to the charge on it"
- Q2233, **direction:** "pushed along a contact, the electron goes as far and as fast as along a cube axis, to 1 per cent. *I expect this to fail on the coarse block.* *Paper:* 0.824 against 0.861, 4.3 per cent slower, and 3.0 per cent less way"
- Q2234, **finer voxels:** "with voxels half as large each of these misses shrinks to a third or less: the direction's (*paper* 4.3 to 1.3 per cent), the light pulse's (1.15 to 0.31), and the share of the unused numbers (2.3 to 0.67). What has to be set by hand in light's speed shrinks to about half (8.5 to 4.6 per cent)"

**What would count against the model as a machine.** A cloud at rest that drifts, swings or gives off light; energy that comes from nowhere or goes missing; an electron that passes light; waves that grow by themselves; the push waking the numbers that should stay quiet. Q2226 to Q2231 could each fail in the coupled run, though the paper says they should hold for the electron alone. Q2233 should fail.

**What no outcome can show.** That there are voxels. The electron's equation and light's are put in through the port rule, so a pass says that this rule carries both at once and keeps its books, and not that the vacuum is made this way. One electron only: no second one, no pairs, no whole count of light. **Known flaw, named beforehand:** the electron is stepped as a wave whose cloud makes a field and feels it. In the usual theory a single electron does not repel itself so. The cloud's own field holds 0.35 keV at the start, so this can move any line here by less than that.

**Energy ledger to be given,** at every tick: *in*, from the push and lent by the light pulse; *stored*, in the electron's tie, in its motion and in the field around it; *out*, nothing, since the block closes on itself; and the gap.
