# What happens when charge is pushed onto one voxel of a line made of loads? Does it give way or fill, does its voltage have a ceiling as in the books, and how many electron charges does that take? Definitions and tests

**Date:** 2026-12-25, 18:21Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Ten lines, Q1324 to Q1333. **None is worked by a script at this commit;** section 6 says what is known by head, from print or from the steps before. Paper only: levels of fixed nets and sums over them. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the electric half of the nonlinear element, the partner of section 9TB's port. *Where:* at one voxel, and with every port under the same voltage. *How fast:* steady; the noise takes in all beats down to a small store of the line's own. *How strong:* **large signal.** *Depends on our net:* yes, four ports, and the store of 4 hops that each wave has on a voxel.
**Inputs, named as Grant's ruling asks.** **Planck's constant.** Also: the weights and charges of the known particles, the measured strengths, and equal top speeds, an input that *Grant* has allowed by name.
**Working assumption** (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one. *Against it, as an estimate:* a definite voltage on one voxel, and a definite charge held on it from outside. That is good for many waves.
**Put in by hand:** the hop and the row's numbers of section 9DL; 15 waves a side for each known kind and the tied part 1.39 of section 9TA; a store of the line's own of 3 and 10 per cent, for the noise only.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

I offered this step to *Grant* at 18:04Z, and the project's coordinator picked it in the same minute. *Grant* can redirect it. It goes back to three things that *Grant* has written:

- 16:10Z: "We might have to think back to a Thevenin equivalent, but with a nonlinear portion." Section 9TB worked the coil of that portion. This is its capacitor.
- 16:07Z: "step back and physically define what that 68:1 ratio would mean from both the perspective of the voxels and of the electromagnetic lattice."
- 16:36Z, on new voxels: "Or like a voxel getting too much energy and breaking into another one." So, what does a voxel do that gets too much?

**What I told *Grant* beforehand:** that by a rough estimate a voxel fills up where a port gives way. That was the far end of the curve only. Section 6 says why I now expect more than that.

**The books' two electric laws** (`manuscript/vol_9_vacuum_datasheet/chapters/05_ac_electrical_characteristics.tex`:262 to 312, and `03a_device_circuit_models.tex`:41, 42), with one kernel, $S(x)=\sqrt{1-x^2}$:

- *Along the ports.* Charge $=C_0V/S(V/V_{snap})$, so the store grows and has no end at $V_{snap}=m_ec^2/e=511$ kV. The books' words: "pair production *is* channel formation". It gives way.
- *Across.* Store $=\varepsilon_0S(V/V_{yield})$, which falls to nought at 43.65 kV. It fills.

Written for a spacing $d$ in place of the electron's length, $V_{snap}$ is $\hbar c/(e\,d)$, and a cell's own capacitor $\varepsilon_0d$ then holds $1/(4\pi\alpha)=68.5/2\pi=10.9$ electron charges at that voltage (*arithmetic*).

## 2. The drives

- **(a) One voxel under voltage,** all others held at nought. This is the partner of "one port turned, all others at nought".
- **(b) An outside charge on one voxel in a cage.** The 34 voxels nearest to it each stay neutral, and all beyond are held at nought. On a line of loads only every voxel stays neutral as a whole, so the loads answer the outside charge with as much of the other sign on that same voxel.
- **(c) Every port under the same voltage:** the two kinds of voxel are pushed up and down in turn.
- **(d) From inside:** the line's own noise.

## 3. Definitions

- **Voltage** $V$: energy for each electron charge, in hops. A wave of charge $Q$ feels $QV$.
- **Charge on the voxel** $q$: what the loads hold on it over and above rest. **Room:** the most they can hold. A wave has four places on a voxel, two of them filled at rest, so its room is two charges either way. With 15 waves a side for each known kind the room is $90\times2\times(1+3\cdot\frac23+3\cdot\frac13)=720$ electron charges (*arithmetic*). $x$ is the charge over the room.
- **Store:** $dq/dV$. **Gives way:** the store grows with the voltage, and light is slower. **Fills:** the store falls.
- **Voltage ceiling** $V_c$: the least voltage at which a level of the voxel crosses nought, for a wave of charge one. Past it the charge on the voxel has jumped. The charge that comes is one half of a light pair, and the other half leaves.
- **Follows the books' curve:** up to 0.95 of the ceiling the charge and $C_0V/S(V/V_c)$, with $C_0$ the store at rest, differ by no more than so much of the charge.
- **One over light's strength at this spacing:** with voxels $8.9\times10^{-31}$ m apart the known particles have used up 13.0 of the 68.5 channels, so 55.5 are left, and $1/\alpha(d)=111$ (section 9TB).
- **The known mix, hop time, waves a side:** as in section 9TB.

## 4. What would count as what. Fixed now

- **The electric half of the books' law comes out by itself, at the voxel's level,** if the voltage has a ceiling and the charge follows the books' curve along the ports to 10 per cent.
- **In kind only,** if the store grows up to a voltage ceiling and the curve is missed by more.
- **No,** if the store falls from rest on, or if the voltage has no ceiling.
- **Whatever happens past the ceiling is said beside the verdict.** The books have nothing there.
- **No support for voxels can come from this.** A net and a line of loads are put in.
- **And no count.** The room goes with the number of waves, so it can not pick that number.

## 5. The lines, fixed before any is worked

One voxel under voltage, all others at nought:

- Q1324: "for waves of charge one the store grows from rest on, and at one voltage between 3 and 7 hops a level of the voxel crosses nought and the charge jumps; so for the row's waves with either tied part, wherever along the row, and for the single light wave"
- Q1325: "the books' curve with its ceiling put there is missed: at nine tenths of the ceiling the books' charge is at least one and a half times the loads'"
- Q1326: "in that jump the voxel takes between 40 and 85 per cent of its room, and at three times the ceiling less than 8 per cent of the room is left"
- Q1327: "the ceiling lies at 2 to 5 times the books' own formula written for this spacing, and it does not hang on how many waves there are"

An outside charge on one voxel, in the cage:

- Q1328: "a small charge makes 1.2 to 2 times the voltage that it makes with all others at nought; the ceiling is lower than there, by 10 to 50 per cent; and for waves of charge one the voltage then stays within a quarter of the ceiling until at least half of the room is taken"
- Q1329: "with 15 waves a side for each known kind the ceiling is reached at 28 to 140 electron charges, a quarter to five quarters of one over light's strength at this spacing; one electron charge makes less than 5 per cent of the ceiling's voltage, and up to there the voxel answers in a straight line to one part in a thousand"

Every port under the same voltage:

- Q1330: "the store grows to between 2 and 7 times its value at rest, at a voltage between 5 and 11 hops a port, and then falls, with no jump; and the light wave at a row's end, the light electron, is lost at 4.8 hops a port"

Both halves together:

- Q1331: "the voltage on a voxel works on its own ports as a gate does: up to the ceiling the largest current of a port changes by less than 40 per cent, and past the jump it is less than half of what it is at rest"
- Q1332: "to fill a voxel takes a finite energy, between 7 and 15 hops for each wave"

The line's own noise:

- Q1333: "with 240 waves and a store of the line's own of 3 or 10 per cent the net charge of a voxel jitters by 1 to 10 electron charges, so it uses less than 2 per cent of the room, where a port uses 13 per cent of its ceiling"

## 6. What I know before any is worked

- **Why it should first give way.** Each wave has two pairs of levels on a voxel, four hops above and below nought, one empty and one filled. That store of four hops is put in, to rid the net of extra copies (section 9DL). A small voltage moves the filled pair up towards the empty levels of the neighbors, so the voxel gets softer. A wave with no such store would fill from rest on. *By head:* for two levels held apart, whose filled one leans by the share $p$ to one side, the first bend goes as $(1-p^2)(5p^2-1)$, and here $p$ is about 0.8.
- **Why there should be a ceiling.** When the filled pair has been pushed up to nought it is as high as light particles far away. Then a pair is made: one half falls onto the voxel, the other leaves. The rule for the voltage is $V_c=1/b$, with $b$ the voxel's own answer at rest, and by head $b$ is 0.18 to 0.24 for each hop. So 4 to 5.5 hops.
- **The same is standard for a heavy nucleus.** For a point charge the vacuum sparks at $Z=1/\alpha=137$, for a real nucleus at about 173, because it has a size (*published*, for instance arXiv:1903.08546). No experiment has seen it with nuclei. In graphene, where light's strength is about 300 times larger, it has been seen: three calcium dimers on one spot do it (Wang and others, 2013, arXiv:1510.02890).
- **So that is one meaning of 68 to 1, in standard words** (*arithmetic*): twice 68.5 is the number of electron charges on one point at which the vacuum sparks. What is asked here is whether one voxel does it too, and at how many.
- **By head,** a level that has crossed leaves 15 to 25 per cent of the room, and far past the ceiling the room left falls as one over the voltage squared.
- **By head,** the store at rest is 0.07 to 0.08 charges a hop for each wave of charge one. Then 240 of them take 17 to 20 a hop.
- *Arithmetic* and *standard:* the 4.8 hops in Q1330. For the row the step at $k=0$ is $4(1+0.2\cos t)$ hops, and the wave at its end needs a store of 4 to lie between the least and the most of $\sqrt{V^2/4+16(1+0.2\cos t)^2}$. The room, and that the known mix comes in three steps at voltages 1 : 3/2 : 3.
- **An even voltage on all voxels does nothing at all** (*standard*, light's own freedom). So no such voltage is a drive.
- **Not asked here:** beats, so how light's speed changes on a voxel under voltage; anything past the first order in one over the number of waves; what a black hole does with a full voxel.

**Energy.** By the rule that *Grant* agreed to at 17:23Z the result has to say what goes in, what is stored and what goes out, and what pays for any gap.
