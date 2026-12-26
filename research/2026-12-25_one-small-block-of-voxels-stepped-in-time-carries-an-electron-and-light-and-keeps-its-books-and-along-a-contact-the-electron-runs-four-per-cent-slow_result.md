# One small block of voxels, stepped in time with the port rule, carries an electron and light and keeps its books. Along an axis of the net the electron keeps Einstein's law to 0.2 per cent; along a contact it runs 4.4 per cent slow, and that shrinks with the voxels

**Date:** 2026-12-25, 22:19Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine*. **Checked on 2026-12-26 by another Claude thread, which replayed the saved runs and used its own code, and corrected in place at 01:51Z** (`research/2026-12-26_what-an-independent-check-corrects-in-the-two-stepped-blocks-and-in-the-electron-trapped-inside-a-port_note.md`, points B1 to B15). Every saved number came back. No person has checked it. **A run, on Grant's word** of 2026-12-25, 21:41Z: "yes run the sim, but i want a visual if it's a cool result, good or bad outcome". Five runs, those named in the test note and no others. No engine, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-25_one-small-block-of-voxels-stepped-in-time-with-the-port-rule-an-electron-at-rest-one-that-is-pushed-and-light-beside-it-definitions-and-tests_prereg.md`
Prereg-commit: `17142b9e` · Stepper, checks and outputs: `a7ef6bb4` · Moving picture of the recorded runs: https://claude.ai/artifact/3wnJc7RSBjmx72BH11Geaj (private to Grant)

**Tags.** *Kind:* one electron's wave and light, on one net. *Where:* the bulk, a block of 360,448 voxels with four ports each. *How fast:* one tick is a tenth of the electron's rest beat. *How strong:* a push of a fifth of the level that makes pairs. *Depends on our net:* yes, on four alike ports in good order.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, 1/137, the electron's weight.
**Put in, not derived:** that a port passes a wave of two halves; the tie between them; no losses; four alike ports; light as capacitors on the contacts and coils round the rings.
**Two dials, set before the run:** light's speed on the contacts, by hand and once (8.5 per cent above what the port rule has by itself), and the answer to the four numbers an electron does not use (a quarter turn, *added:* of −90 degrees; with +90 the electron is 4.7 per cent off along an axis). *Corrected:* light's speed is set once for each block, and what it takes goes with the particle's weight times the voxel's size, so another kind of particle would need another setting.
**Working assumption (Grant, 2026-12-25), used throughout:** no voxel has a state of its own. The eight numbers at a voxel are the whole wave's numbers at that place.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook. *Identity*: could hardly have failed. *Added after*: not in the test note.

![The recorded run at tick 100 of 150: each dot a voxel, its size the electron's share, red the field of the light flash; beside it the power triangle](2026-12-23_spherical-voxel-working-scripts/voxelrun/electron_and_light_in_a_block_of_voxels.jpg)

## 1. In short

- **The block runs as a machine.** The same net carries an electron and light at once, 150 ticks long, with nothing that grows by itself, drifts or goes missing.
- **At rest** the electron stands still, 0.000 of a contact in 150 ticks, and gives nothing off.
- **Pushed along an axis of the net** it goes 31.95 contacts where Einstein's law says 32.00, and ends at 0.860 of light's speed where the law says 0.858.
- **The weight is the reactive power** in the run too: it stays put to 1.3 per cent while the power factor climbs from 0 to 0.861, and that is the measured speed. *Corrected:* along an axis. Along a contact it falls by 4.9 per cent, 2.4 on the finer block.
- **Light goes through the electron and stays ahead.** What the push pays is what is stored, to 0.05 keV in 498.
- **The bad part is the grain.** Pushed along a contact the electron ends 4.4 per cent slower than along an axis. With voxels half as large it is 1.4. Light's speed had to be set by hand once, and with that the slide to the side that comes from the spin is still a fifth short (a tenth on the finer block).
- **Score.** Of nine lines five hold, three fail in one clause each, one fails as I said it would. The electron's equation and light's went in through the rule, so this says that the rule can carry both and keep its books. *It is no support for voxels.*

## 2. The nine lines

| Line | What came out | Verdict |
|---|---|---|
| Q2226, at rest | Way 0.000 of a contact by what crossed the contacts. Energy 530.34 to 530.40 keV. Share in step steady to 5 parts in 100,000. Width 3.05, 3.10, 3.10 to 3.86, 3.96, 3.96 electron lengths; the line said 3.00 to 3.80, 3.74, 3.74 | **Fails in its width clause.** The rest holds |
| Q2227, pushed | 31.95 contacts and 0.860. The line said 32.15 and 0.858, to 1 per cent | **Holds** (and see section 6) |
| Q2228, power factor | Reactive part never more than 1.3 per cent below its start. At the end S = 1,028, P = 885, Q = 524 keV; P/S = 0.861, speed 0.860 | **Holds** |
| Q2229, ledger | Gap at most 0.054 keV, 0.011 per cent of 498.4. The field round the electron took 0.27 keV; the line said 0.3 to 3 | **Fails in the light's clause,** by a little. The gap holds |
| Q2230, four unused numbers | 0.060 per cent at rest, 2.331 at the end; the levels say 2.333 | **Holds** |
| Q2231, light beside it | Ahead at every look (every fifth tick), 21.3 contacts at the end. Lends at most 0.18 keV. Ran at 0.9817 of long light's speed; the line said 0.9885 | **Fails in its speed clause** |
| Q2232, charge | 1 to 2 parts in $10^{14}$; at every voxel the four fields add up to the charge to $10^{-17}$ | **Holds.** *Identity* |
| Q2233, direction | Along a contact 3.0 per cent less way and 4.4 per cent less speed. *Paper:* 3.0 and 4.3 | **Fails, as foreseen** |
| Q2234, finer voxels | Direction 4.36 to 1.39 per cent, light's lag 1.83 to 0.50, unused share 2.33 to 0.67, set by hand 8.5 to 4.6 | **Holds** |

**Why the three clauses fail** (*added after*). All three were yardsticks of mine for a room without walls or a single wave, and in each the right one is met.
*Width:* a cloud made of the electron's own waves only starts at 3.05 and not 3.00, and its thin tails meet round so small a block. The same free cloud on the closed block, each wave turned by its own level and nothing stepped, ends at 3.85, 3.96, 3.96. The run gives 3.86, 3.96, 3.96.
*The field's share:* Larmor's rule holds for a point in the open. **Maxwell's equations without any voxels, for a smooth charge cloud as wide as this one on the same way in the same closed room, take 0.274 keV. The run took 0.275.** Of it 0.156 is an even field over the whole closed block, 0.147 is carried along or given off, and 0.029 comes back because the cloud widens.
*The flash's speed:* 0.9885 is one wave's figure. The flash holds shorter waves too, and weighted by their energy they run at 0.9818. The run gave 0.9817, and on the finer block 0.9950 against 0.9950.

## 3. Energy ledger, keV

| Run | In, from the push | In, lent by the flash | Stored in the electron | Stored in its own field | Out | Largest gap at any tick |
|---|---|---|---|---|---|---|
| At rest | 0 | none there | +0.058 | −0.063 | 0 | 0.005 |
| Along an axis, light beside | 498.43 | −0.12 | +497.98 | +0.27 | 0 | 0.054 |
| Along a contact | 488.65 | none there | +488.31 | +0.29 | 0 | 0.050 |
| Along an axis, voxels half as large | 498.30 | −0.11 | +497.92 | +0.27 | 0 | 0.009 |
| Along a contact, voxels half as large | 495.38 | none there | +495.07 | +0.31 | 0 | 0.010 |

*In* is current times voltage at every contact, tick by tick. *Stored in the electron* is how fast its wave turns, read from three ticks in a row, so the two sides of the book are taken from different things. *Out* is nothing, because the block closes on itself. **What pays for the gap:** nothing physical; it is the finite tick, and it falls to about a fifth when the tick is halved (*added:* two errors of opposite sign, one in how the energy is read and one while the push sets in). The minus sign of the flash says that the electron worked on the flash's field and not the other way round. The flash itself holds 1,827 keV, spread over the whole cross-section of the block, and keeps it to $10^{-12}$ (*added:* it is stepped as a field of its own that the electron can not change, which is allowed because light adds up). At rest the cloud's own field pays for its spreading; a real single electron does not repel itself so (section 7).
Where the electron keeps it, along an axis: in the tie 495 keV at the start and 299 at the end, in motion 35 and 729. The tie gives 196 back while the push gives 498.

## 4. Against Dirac's equation (*added after*)

Dirac's equation solved for the same cloud and the same push, no net and no light, goes 8.814 electron lengths. The run goes 8.833 along an axis and 8.570 along a contact, 0.2 per cent more and 2.8 less. On the finer block it is 0.1 more and 0.8 less. The electron alone on the net, wave by wave and with no light, goes 31.954 contacts and the run 31.950: light's back action is that small.

**The slide.** The electron spins, so a push along $x$ with the spin along $z$ carries it sideways, toward $-y$. *Standard:* half of $v/c$ in electron lengths. For this cloud Dirac's equation gives 0.418, the run 0.340, the finer run 0.378. At rest the net's own figure is 0.837 of the standard one at this voxel size, and 0.910, 0.953, 0.976 at a half, a quarter and an eighth of it. So the miss goes down with the first power of the voxel's size. *Added:* so does the largest miss of all, which I had not looked at: the electron's magnet, by the levels $g=1.54$ on this block and 1.74 on the finer one, and 2 for fine voxels (the check's figures).

**The shake.** After the push 0.05 per cent of the wave is left on another level and the share in step swings a little, at about four times the rest rate (*corrected;* I had put twice). Dirac's equation leaves 0.06. It is the push that was not slow, not the net.

## 5. What the datasheet rule says

Calibrate once, and everything else must come out with the same number. One number was set by hand: light's speed on the contacts, so that a slow electron's inertia is its rest energy over $c^2$.

| Reads right with that one number | Does not, on this block |
|---|---|
| Einstein's law along an axis up to 0.86 of light's speed, 0.2 per cent | the same law along a contact, 4.4 per cent (1.4 on the finer block). It goes with the square of the voxel's size: 4.3, 1.3, 0.36 and 0.10 per cent for one wave at four sizes, each half the last |
| power factor against speed along an axis, 0.1 per cent | the same along a contact, 0.869 against 0.822 (0.863 against 0.847) |
| the field that a moving charge takes along, 0.4 per cent | the slide to the side, a fifth short (a tenth). It goes with the first power |

So on voxels this coarse the part does not meet its datasheet in every direction. At a contact of $3.5\times10^{-29}$ m the same misses at this speed would be of the order of $10^{-16}$ (first power) and $10^{-32}$ (second). The second grows with the square of the momentum. *Section 9YA* had already found that for the fastest electrons and the fastest light seen it is too much at that spacing, with a trim of light's speed or without one, and that this net needs voxels under $7\times10^{-32}$ m. This run stops at 0.86 of light's speed and changes nothing there.

## 6. A mistake in the test note, and runs made more than once

- **Half a tick too much.** The figures 32.15 (Einstein) and 32.20 (net) in Q2227 were added up over 151 ticks where the electron makes 150. The right ones are 32.00 and 32.05 (61.69 and 61.75 on the finer block, not 61.83 and 61.90). The line holds either way: the run is 0.6 per cent under the first and 0.15 under the second. Found when the moving picture was made; `vb_paper.py` stands as it was committed and `vb_read.py` puts it right.
- The coarse run at rest was made three times and the coarse run along an axis twice, because I changed how the starting fields are worked out (first by iteration, then in one step, then a slip in that step mended, which the checks had shown). All figures printed came out the same. The checks were run again after the last change and all pass: one tick against section 9HA's table, fifty pushed ticks against tables wave by wave, light's beats against the closed form, field against charge, and light's energy against the work done on it, each to about $10^{-15}$.
- The even clause "at every tick" of Q2231 was read at every fifth tick.

## 7. What this does not show

- **No sign of voxels.** Known physics was put in through the port rule and came out again.
- **The scale is wrong on purpose.** The contact is $1.07\times10^{-13}$ m, a quarter of the electron's own length and $3\times10^{15}$ times what light allows. What it says of fine voxels goes only by how the misses shrink, from two sizes.
- **One electron.** No second one, no exclusion, no pairs, no light in whole counts. The flash is a classical wave that fills the whole cross-section.
- **The cloud feels its own field.** A single electron in the usual theory does not. Here that field holds 0.14 keV at the start and 0.41 at the end, so it can move no line above by more than a part in a thousand.
- **Voxels in good order.** Whether voxels without a pattern even out the directions was not tried. That is where the direction miss would have to go away by itself, and it is a further run that needs Grant's word.
- No person has checked it.

## Files

`research/2026-12-23_spherical-voxel-working-scripts/voxelrun/`: `vb_lib.py` (all inputs), `vb_paper.py` (before the run), `vb_step.c` and `vb_block.py` (the stepper), `vb_check.py`, `vb_run.py`, `vb_read.py` (lines clause by clause, and what was added after), `vb_picture.py`, `run_all.sh` (two minutes on four cores), outputs in `out/`.
