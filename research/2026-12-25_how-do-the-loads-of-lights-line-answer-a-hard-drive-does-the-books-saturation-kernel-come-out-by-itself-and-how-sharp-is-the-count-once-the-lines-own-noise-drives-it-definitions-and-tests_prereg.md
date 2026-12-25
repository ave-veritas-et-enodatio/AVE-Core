# How do the loads of light's line answer a hard drive? Does the books' saturation kernel come out by itself, and how sharp is the count of 68 once the line's own noise is the drive? Definitions and tests

**Date:** 2026-12-25, 17:38Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Eight lines, Q1311 to Q1318. **None is worked by a script at this commit;** section 6 says what is known by head, from print or from the step before. Paper only: levels of fixed nets and sums over them. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* light's line, driven by a steady field, by one port turned, and by its own noise. *Where:* at one port and in bulk. *How fast:* steady drives; the noise takes in all of light's beats down to a small store of the line's own. *How strong:* **large signal,** that is the point. *Depends on our net:* Q1313 to Q1318 are worked on four ports. Q1311 and Q1312 hold on any net.
**Inputs, named as Grant's ruling asks.** **Planck's constant, which ties a wave's level to its beat, and an angle at a port to a flux.** Also: the weights and charges of the known particles, the measured strengths, and equal top speeds, an input that *Grant* has allowed by name.
**Working assumption** (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one. *Against it, as an estimate:* turning one port by a definite angle, a definite flux through every ring, and noise that is frozen, all give contacts definite angles. That is good for many waves.
**Put in by hand:** the hop and the row's numbers of section 9DL; 15 waves a side for each known kind and the part of a step that ties spin to its way at 1.39, both from section 9TA; a store of the line's own of 3 to 10 per cent of what the waves bring.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, 2026-12-25, 16:10Z: "What electrical engineering, fundamental analysis tools, and first principles thinking can we apply here? We might have to think back to a Thevenin equivalent, but with a nonlinear portion." Section 9TA worked the linear part: light's line can be nothing but the charged waves that load it, and its 377 ohms can be a count. This step takes the nonlinear portion. I chose it myself as the next small step and said so to *Grant*, who can redirect it.

*Grant*, 2026-12-24, 01:56Z, on what fills up or gives way: "I think it's actually the surface or the pores saturating, so only the boundary conditions and transfer energy, not the actual voxel itself." On a line of loads only, all there is to give way is what crosses the ports. So this step also puts that idea to the test.

**The books' law** (`manuscript/vol_9_vacuum_datasheet/chapters/10_magnetic_microrotational_characteristics.tex`:58). One kernel, $S(x)=\sqrt{1-x^2}$, with the drive over its ceiling as $x$. A coil that gives way, $L=L_0/S(I/I_{max})$, with $I_{max}=e\,c/\ell_{node}=124.4$ A. A capacitor keyed on voltage. The kernel is an axiom there. Here nothing of the kind is put in.

## 2. The three drives

- **From outside, at the electron's level.** A steady field on the known loads.
- **From outside, at the voxel's level.** (a) One port is turned by an angle $\theta$ and all others stay at nought. That puts $\pm\theta$ through the six smallest rings that use the port. (b) The same flux through every ring of two of the four kinds, as a steady magnet makes it.
- **From inside.** The line's own noise. It is the source in the Thevenin picture, and it drives the nonlinear element all the time.

## 3. Definitions

- **Angle at a port** $\theta$: by how much a wave of charge one is turned on its way through. It is $e/\hbar$ times the flux. A wave of charge $Q$ is turned by $Q\theta$.
- **Cost** $\varepsilon(\theta)$: how much the filled levels rise, per wave, in hops. **Current:** $(e/\hbar)\,d\varepsilon/d\theta$. **Slope:** $d^2\varepsilon/d\theta^2$ over its value at rest, which is $L_0/L$.
- **Gives way:** the slope falls as the drive grows, the coil gets larger and light slower. **Fills:** the other way round. **Ceiling:** the largest current. There the slope is nought.
- **Follows the kernel:** the slope and $\sqrt{1-(I/I_{max})^2}$, both taken at the same current, differ by no more than so much of the slope at rest, up to 0.95 of the ceiling.
- **The known mix:** in each family one wave of charge 1, three of 2/3, three of 1/3.
- **Hop time:** the spacing over light's speed, $d/c$.
- **Average step:** the factor by which noise weakens a step through a port, the sixth root of the mean cosine of a ring's flux (*standard*, the mean link of lattice work).

## 4. What would count as what. Fixed now

- **The kernel comes out by itself, at the voxel's level,** if the loads give way with a ceiling and follow the kernel to 10 per cent, for one wave and for the known mix (Q1313, Q1314).
- **In kind only,** if they give way with a ceiling and miss the kernel by more.
- **No,** if they fill, or have no ceiling before half a turn of the largest charge.
- **The count is sharp,** if the noise moves the miss of the best number of waves a side by less than two points. **It is not sharp,** if it moves it by more. Then the misses of section 9TA for waves side by side speak neither for that count nor against it, and I have to say so there. **No count can be earned here:** what I have for the noise is an estimate.

## 5. The lines, fixed before any is worked

At the electron's level:

- Q1311: "of the bend that a weak steady field puts on light's line the electron's load alone makes all but one part in a billion, while it brings only 4 of the 68.5 channels; so the bend at any drive within reach says nothing of what fills the rest"
- Q1312: "no ceiling at the electron's level: a steady magnet takes the electron's long octaves off one after the other, and at 1e11 T, a magnetar's, less than a tenth of one of the 68.5 channels is gone"

At the voxel's level, on the four-port net:

- Q1313: "one port turned, charge one: the cost has one hill, at half a turn; the current has its ceiling between 80 and 100 degrees; the loads give way and follow the kernel to 10 per cent; so for the row's waves with either tied part and for the single light wave"
- Q1314: "the known mix gives way too, with its ceiling between 110 and 130 degrees, and follows the kernel to 10 per cent"
- Q1315: "a flux through all rings of two kinds: the current has a ceiling before a third of a turn a ring; up to there the cost lies below that of a single ring's cosine with the same slope at rest, by no more than 15 per cent"
- Q1316: "with 15 waves a side for each known kind a port carries between 10 and 40 electron charges in a hop time before it gives way, where the books' formula written for this spacing has one"

The line's own noise:

- Q1317: "frozen noise of light's own shape, with 0.2 square radians through a ring, weakens the line by 5 to 15 per cent, and a single ring's rule, the exponential of minus half the jitter, gives that to a factor of two"
- Q1318: "with the average steps in, and the rows' stores set anew so that the light waves stay, the best number of waves a side for each known kind moves by three at the most, and its miss lies between 4 and 13 per cent for stores of 3 and of 10 per cent"

## 6. What I know before any is worked

- **By head, for pure sines.** If the cost of one wave is $1-\cos\theta$, the slope is $\cos\theta=\sqrt{1-\sin^2\theta}$, which is the kernel exactly. For the known mix of pure sines the ceiling is at 120 degrees and the kernel is met to 1.2 per cent. **So the kernel is a mild test.** Any line whose angle closes on itself in one smooth hill comes near it. A line with a stiffness of its own that runs straight up to half a turn and then slips, as the first medium of the branch did, misses it altogether.
- **Why a sine is to be expected.** Among waves that are heavy against a hop the shortest closed way counts most, and it gives a cosine of the ring's flux (*standard*, heavy fermions on a lattice shift the strength of the ring term: Hasenfratz and DeGrand, hep-lat/9304001). The row's waves weigh about one hop out of eight, so that need not hold here.
- **From section 9TA.** One whole turn through a block of three cells, 40 degrees a ring, costs 5 per cent less than the small-signal rule, where a cosine has 4. The jitter of a ring with 240 waves is 0.29 to 0.45 square radians with stores of 10 and 3 per cent and the tied part 1.39.
- **By head.** For Q1311 the muon's part is the fourth power of the ratio of weights, $5\times10^{-10}$. For Q1312 the known limit for strong magnets gives 0.04 of a channel. These two are *standard* and could hardly fail.
- **Measured, and known to me before this note.** The books' electric law gives way at $1.13\times10^{17}$ V/m. An x-ray laser experiment of this autumn (BIREF@HIBEF, arXiv 2610.39867 and 2611.04531) allows at most $7\times10^4$ times the count of flipped photons that the electron's load gives, and that law asks for $4.9\times10^{10}$ times. So at the electron's level the kernel is out for a laser's field, and what is asked here is whether it has a place at the voxel's.
  *Corrected at 17:58Z, after another thread of the project had checked the comparison:* that goes too far. The experiment ran at $2.4\times10^{14}$ V/m. What is out is the first bend of that one curve with that one scale. A curve that stays flat for longer is not touched. No line below or above rests on this.
- **Not asked here:** the electric side on the net, which needs beats and not only steady angles; a drive by strong light; what the ceiling means for a black hole.

---

## 7. Added at 17:46Z, on *Grant*'s question about harmonics and power

*Grant*, 17:41Z: "did we do any FFT or 3rd order harmonics/power type analysis or apply any of that theory here? Might help with the 68 and the thevenin equivalent". The project's coordinator asked me to take it into this step.

**What was worked before this was written:** Q1313 to Q1316 (`out/drive_port.json`, `out/drive_all.json`) and the shape of light's own noise (`out/noise_shape.json`). I have seen the port's curves and the sizes of their cosines. **Not worked:** Q1311, Q1312, Q1317, Q1318, and all that follows here.

**Three tools, and what each can say.**

- **Harmonics (FFT) of one port.** The port's angle is swung slowly as $A\cos\omega t$ and the current is read off its own curve, moment by moment. No time stepping: the drive is taken far slower than the loads' threshold. Even harmonics are nought because plus and minus charges answer alike. The *third-order intercept* is the swing at which the third-order product would be as large as the first-order one.
- **Power spectrum, first order.** Whatever a load takes out of a wave at one beat, over that beat squared, summed over all beats, is what it adds to the capacitance at rest (*standard*, Kramers and Kronig). In channels: $68.5=\frac{1}{3\pi}\int R\;d\ln E$, with $R$ the pairs made at the level $E$ in units of what a wave of charge one makes there. **So 68.5 is an area under a power spectrum.** The step before had used that without saying so: of its 4.0 channels seen directly, the quarks' part is read off measured pair making.
- **Power spectrum, third order** (*published*, Pascalutsa and Vanderhaeghen, arXiv:1008.1088). The same holds one order up. The two numbers that say how light bends light are the pairs made by two photons, over the fourth power of the level, summed over all levels.

**Lines, fixed now:**

- Q1319: "the electron's first-order load is spread evenly over the octaves above 1.022 MeV; of its third-order load at least nine tenths comes from the first two octaves, so from pairs of 1.0 to 4.1 MeV; the sum over the two-photon spectrum gives the known 4 and 7 to one per cent"
- Q1320: "on the four-port net the row's waves take no power from long light below 1.7 hops, and at least nine tenths of the store that they give comes from beats between there and 8 hops: one band at the voxel's own beat"
- Q1321: "one port of known charges, swung just to its ceiling, gives back a third harmonic of 8 to 16 per cent of the first"
- Q1322: "with 240 waves of unit charge and an own store of 3 per cent, more than half of the jitter through a ring lies at beats above 1.7 hops, so noise that is held frozen is too harsh a drive"
- Q1323: "if the steps are made stronger so that their average is as before, frozen noise of one square radian through a ring changes the line's stiffness by less than 15 per cent"

**How Q1318 is read, fixed now, before it is worked.** The strength of a line is taken from the product of its two sides, which is its ohms. With weaker steps the rows of quarks run slower than the rows of leptons, and that goes against the input of equal top speeds. If each row's steps are made stronger by hand until all run alike again, the average step drops out of everything, by construction. What is left then is Q1323. So I give the count both ways, and if the two give unlike answers to "sharp or not", the verdict is that this estimate does not decide it.

**Known to me before this:** light has been seen to bend light in lead-lead collisions, at pair levels of 5 to about 30 GeV. The average of the measured rates is $115\pm19$ nb where the known loads give 77 to 80 (arXiv:2204.02845). That is third order far above most thresholds, where all light kinds count by the fourth power of their charge and none by its weight. A single beam of light makes no harmonics in empty space: both of the field's invariants are nought in it. Two beams have to cross.
