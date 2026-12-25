# The same electron and light, stepped on voxels without a pattern: does it still run true, and does the miss along a contact go? Definitions and tests

**Date:** 2026-12-25, 23:11Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Nine lines, Q2235 to Q2243. **No cloud has been stepped at this commit.** What the rule should give is worked beforehand from single even waves on small foams (`foamrun/fr_paper.py`, `fr_wave.py`, `fr_expect.py`, outputs in `foamrun/out/`, in this commit). While the code was written it was tried for 24 ticks on boxes far too small for the cloud; nothing was read from that but that the books close.
**This is a run, on Grant's word.** *Grant*, typed 2026-12-25, 22:38Z: "yes, rerun". It answers the coordinator's question whether the run of section 9ZB may be made once more on voxels without a pattern. So: one more simulation, small, outside the AVE-Core engine, no file on `main` edited, no claim minted. The runs are named below, and nothing beyond them.

**Tags.** *Kind:* one electron's wave and light, on foam. *Where:* the bulk, a block of 360,448 voxels. *How fast:* one tick is an eighth of the electron's rest beat. *How strong:* a push of a fifth of the level that makes pairs. *Depends on our net:* no pattern is left; the rule at a voxel is the one of the first run.
**Inputs.** Planck's constant, light's speed, 1/137, the electron's weight. **Put in:** a wall passes a wave of two halves; the tie between them; no losses; each voxel weighs what comes in at a wall by that wall's area; light as capacitors in the walls (area over gap, *the coordinator's pick, not yet ruled on by Grant*) and coils round the seams (length over the triangle between the three middles, section 9YD).
**Dials, set before the runs and named:** (1) *light's speed,* 0.3966 spacings a tick (finer: 0.3858), once and by hand, so that a slow electron's inertia is its rest energy over $c^2$. The rule by itself has twice the room over the surface, 0.3576; the dial adds 10.9 per cent (finer 7.9). (2) *The answer to the numbers at a voxel that an electron does not use,* a quarter turn, $\delta=-90°$, as before. (3) *How the middles are thrown:* at random, none nearer to another than 0.8 of the mean spacing.
**Working assumptions:** no voxel has a state of its own, only the whole does (*Grant*, 2026-12-25). The voxels stand still and keep their neighbors for as long as the run lasts, 15 rest beats or $2\times10^{-20}$ s.
**Labels.** *Grant*: Grant's own words. *Identity*: could hardly fail. *Paper*: worked from single waves beforehand. *Standard*: textbook.

**Scale.** A voxel has the room of a cube 0.32 electron lengths wide, $1.24\times10^{-13}$ m, the same room as in the first run. It is a model at the wrong scale, and what it shows about fine voxels goes by how its misses shrink.

## The foam and the rule

A voxel is a bubble: all that lies nearer to its middle than to any other. The middles are thrown into a box that closes on itself. A voxel has 15.1 walls and 13.1 seams on average, no two are alike, and their rooms spread by 14.5 per cent. One spacing is the side of a cube with a voxel's mean room.

At every tick, at every voxel, with $w_j$ the two numbers that come in at wall $j$, $a_j$ that wall's area and $S$ the voxel's whole surface, $c_j=\sqrt{a_j/S}$:
$$A=\sum_l c_lw_l,\quad B=\sum_l c_l(\mathbf n_l\!\cdot\!\boldsymbol\sigma)w_l,\quad \text{out}_j=c_j\big[e^{-i\mu}A-e^{i\mu}(\mathbf n_j\!\cdot\!\boldsymbol\sigma)B\big]+e^{i\delta}\big(w_j-c_jA-c_j(\mathbf n_j\!\cdot\!\boldsymbol\sigma)B\big).$$
With four alike walls this is the first run's rule to the last digit. It loses nothing on any bubble, because the areas of a closed surface times their directions add up to nought. An even wave turns by exactly $\mu$ a tick on any foam. Every wall takes one tick, whatever its gap. What leaves crosses its wall and is turned by the wall's Park angle, and light is that same angle, as before.

**The push, the cloud, the light and the box** are the first run's, in the electron's own lengths and times: a steady ramp of the Park angle that hands over $\sqrt3\,mc$ in all, a cloud 3 lengths wide with its spin up along $z$, a weak flat flash from the same start line, a box of 28.2 by 20.5 by 20.5 lengths.
**The runs, five.** Foam A, 360,448 voxels, 118 ticks: *at rest*; *pushed along x with the flash beside*; *pushed along the diagonal (1,1,1)*; *pushed along (1,−2,½)*. Foam B, another throw with voxels 0.7 times as large, 1,051,177 of them, 174 ticks: *pushed along x*. Before them the stepper was tried on 13 cases with known answers, and all 13 came out (`fr_check.py`).

**How things are read.** As in the first run. *New:* (1) the share *astray*, what is on smooth waves more than five of the cloud's own widths away from the momentum handed over, which is what a disordered net would throw off. (2) The table of single waves gives every number for the electron alone, on two foams of 60,000; the cloud's own spread of waves is taken from Dirac's equation.

## What single waves say beforehand

| | foam A | foam B, voxels 0.7 as large | Einstein's law, same cloud |
|---|---|---|---|
| level at momentum 1.75 $mc$ over Einstein's, along x, the diagonal, (1,−2,½) | 0.9897, 0.9897, 0.9897 | 0.9951, 0.9951, 0.9951 | 1 |
| way, electron lengths | 8.552, 8.552, 8.552 | 8.693 | 8.846 (Dirac 8.814) |
| speed at the end over $c$ | 0.821, 0.820, 0.819 | 0.841 | 0.858 (Dirac 0.857, 0.856, 0.855) |

So I expect no direction to stand out any more, **and every direction to be slow**: the slowness that neat rows had along some directions and not along others (none along an axis, 4 per cent along a contact, 2 on the mean) is here the same all round, and larger than their mean. It should shrink with the square of the voxel's size.

## The lines, fixed before any cloud is stepped

- Q2235, **at rest:** "the middle of the cloud moves by less than 0.05 of a spacing in 118 ticks. It widens as a free electron's cloud does in the same closed box, from 3.05, 3.10, 3.10 to 3.85, 3.96, 3.96 lengths, to 1 per cent. Its energy stays at 530.3 keV to 0.1 per cent, and the share in step at the walls keeps its value to 2 parts in 1,000"
- Q2236, **direction, the question of this run:** "along x, along the diagonal and along (1,−2,½) the electron goes equally far, to 0.5 per cent, and equally fast at the end, to 1 per cent. With neat rows it was 3.0 and 4.4 per cent apart"
- Q2237, **pushed:** "it goes 8.55 electron lengths, 26.7 spacings, and ends at 0.821, 0.820 and 0.819 of light's speed, each to 1 per cent. That is 3.3 per cent less way than Einstein's law gives the same cloud, and 4.4 per cent slower, in every direction. *So by the measure of the first run, 1 per cent off Einstein, I expect this foam to fail everywhere*"
- Q2238, **finer voxels:** "with voxels 0.7 times as large both misses fall to about half, to between 0.4 and 0.6 of what they were: 1.7 per cent of the way and 2.1 of the speed"
- Q2239, **power factor:** "the reactive part, the root of S^2 - P^2, falls by 5.0 per cent over the push, 2.8 on the finer foam and 0.9 by Einstein's law for the same cloud, each to half a point. The power factor at the end, 0.869, is therefore not the speed, 0.821; on the finer foam they lie half as far apart, 0.864 and 0.841"
- Q2240, **ledger and charge:** "at every tick what the push has handed over is what the electron has gained and what has gone into the light field round it, to 0.1 per cent of the 488 keV handed over in all. The field takes what Maxwell's equations without any voxels give the same cloud on the same way in the same closed box, to 5 per cent. Nothing leaves. The whole charge stays 1 to 1e-12, and on every voxel the field lines through its walls add up to the charge on it (*identity*)"
- Q2241, **fog:** "less than 1 per cent of the electron is astray at the end of any run. The numbers an electron does not use hold 3.6 per cent at the end, 1.8 on the finer foam, to a tenth of that"
- Q2242, **light beside it:** "the flash goes through the electron and its middle is ahead of the electron's from the first look on. It runs at 0.991 of long light's speed, to 0.2 per cent, its own mix of waves counted in. It lends the electron less than 0.3 keV"
- Q2243, **the slide to the side:** "the electron slides to the side that its spin asks for and nowhere else, but a quarter short: 0.311, 0.249 and 0.306 lengths where Dirac's equation has 0.418, 0.335 and 0.411, and 0.339 on the finer foam, each to a tenth"

**What would count against the model as a machine.** A cloud at rest that drifts or crumbles; one direction better than another; more than a few per cent gone astray; energy from nowhere or missing; an electron that passes light. **What would count against voxels without a pattern:** the same, and also a miss that does not shrink with finer voxels.

**What no outcome can show.** That there are voxels, with a pattern or without one: the electron's equation and light's are put in through the port rule. That a foam would stay as it is: here it is held still by hand, and what holds it, or what its rearranging does to the electron, is not asked. One electron only, no pairs, no whole count of light. **Known flaw, as before:** the electron's cloud makes a field and feels it.

**Energy ledger to be given,** at every tick: *in*, from the push and lent by the flash; *stored*, in the electron and in the field round it; *out*, nothing, since the box closes on itself; and the gap.
