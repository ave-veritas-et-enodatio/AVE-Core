# Sheet D: the energy books of the liquid (blind answer)

Work folder: /home/user/audit53/run/D_work (sums.py, sums.out, sums2.py, sums2.out).
Web used: 5 searches, 8 fetches (budget 5 and 8). Files opened: setting.md, D-energy.md, my own folder. Nothing else.
Marks: [Q] quoted word for word through the fetch tool, [S] summarized by the fetch tool, [M] from memory, [O] own sum, [R] own reasoning. Percent = how sure I am.
"1 K per atom" means k_B times 1 K. At zero pressure 1 K per atom = 2.26e5 J per cubic meter [O, 97%].

## Short answers
1. Total: -2.47 K per atom = -5.6e5 J/m3 (measured). Motion: about +12 to 13 K (best calculations plus the newest neutron work), with one newer calculation at 10.2 K and older neutron work at 8 to 10 K. Attraction: total minus motion, about -14.5 to -15.5 K (or -12.6 K with the low value). Density 0.0163 atoms per cubic angstrom, 1.63e28 per m3, 82 kg/m3.
2. "Pays" is right as a one-time purchase, wrong as a running cost. Better: "The attraction outweighs the motion. Of about 15 K that falling together sets free, about 12.5 K stays as motion and 2.5 K leaves as heat."
3. Not the same thing. The motion of the atoms is +2.3 to +2.9 million J/m3. An inside observer's cut-off count for phase A is about -0.2 J/m3 from the fermionic waves and up to about +0.1 J/m3 from light-like waves. It is ten million times smaller, usually of the other sign, and it is not a correct reading of the liquid's energy either.
4. A drop with nothing around it has pressure zero and epsilon - mu n = zero, though epsilon is -5.6e5 J/m3. That is real, but it is a statement about pressure balance. "Weighs nothing" is an extra step. The argument in this form is tied to zero outside pressure. Phase A in zero field lives only above about 21.2 bar, so there it does NOT give zero.
5. Growth with new atoms: the liquid gets the atoms and pays nothing, it gives off 2.47 K per atom. Growth without new atoms: whoever pulls pays, and the liquid thins and soon tears. Neither is how space grows.

## 1. Energy per atom and per cubic meter (zero temperature, zero pressure)

| Item | K per atom | J per m3 | Kind | Mark, sure |
|---|---|---|---|---|
| Total | -2.47 (I remember -2.473) | -5.58e5 | measured, from heat of evaporation and vapor pressure carried to 0 K | [S] "-2.47 +/- 0.01" experimental, arXiv 1703.07412; third decimal [M]. 97% |
| Motion, diffusion Monte Carlo | 12 to 13 | 2.7e6 to 2.9e6 | calculated | [S] from arXiv 1610.09397 and 1703.07412. 90% that this is what those papers say |
| Motion, path integral 2017 | 10.16 +/- 0.05 | 2.29e6 | calculated, 54 atoms, fixed nodes | [S] arXiv 1703.07412 |
| Motion, neutrons 2016 | 12.5 +/- 1.2 (at 0.5 K) | 2.8e6 +/- 0.3e6 | measured, but needs a chosen curve for the fast tail | [S] arXiv 1610.09397 |
| Motion, older neutrons | 8 to 10 (one source says 8 to 11) | 1.8e6 to 2.3e6 | measured, tail probably missed | [S] same two papers |
| Attraction (net potential energy) | -14.5 to -15.5; about -14.9 for 12.4 | -3.3e6 to -3.5e6 | NOT measured directly: total minus motion | [O] 85% |
| Attraction, path integral 2017 | -12.75 | -2.88e6 | calculated | [S] |
| Density | 0.0163 per cubic angstrom, 36.84 to 36.85 cm3/mol | n = 1.635e28 per m3, 81.9 kg/m3 | measured | [S] 0.0163 in both papers, 36.846 cm3/mol in cond-mat/9906222; 98% |

Notes
- The total and the density are the solid entries. The split into motion and attraction is good to about 1 to 2 K. I would write "about 12 K, with 10 to 13 K in print". [R, 85%]
- The change from old to new neutron values is mainly a change in how the tail is modeled. The 2016 paper says of its two-curve fit: "the present results are in good agreement with theoretical predictions at all densities." [Q] The scattering data alone do not fix the shape of the tail. [S]
- Small flag: the 2017 numbers as handed to me (10.16 and -12.75, total -2.41) do not add up; they give -2.6. Possibly corrections for the small sample or a different force law, possibly the summarizer. Not chased, budget used. [O]
- 0.5 K versus 0 K matters by less than about 0.35 K per atom. [O, 85%]
- "Potential energy" is net: the attraction minus the hard-core push. The pure attractive part is larger. [R, 95%]
- About 3 K of the motion would be there even for free atoms of this density, because no two of the same spin may share a state (3/5 of a Fermi energy of 4.96 K). The other 7 to 10 K comes from each atom being boxed in by its neighbors. [O, 93%]
- Compare: the ordering into the superfluid is worth only about 0.13 J/m3 (phase B) and 0.11 J/m3 (phase A), weak-pairing formula with Tc = 0.929 mK, effective mass 2.80. That is 2e-7 of the total. So the books in this question are those of the plain liquid; superfluidity hardly touches them. [O, 85% within a factor 1.3]

## 2. Does the attraction "pay" for the zero-point motion?

Start: atoms far apart, at rest, energy 0. End: cold liquid. Per atom, using 12.4 K [O]:

| Line | K per atom | J/m3 |
|---|---|---|
| Set free as the atoms fall together (potential energy goes down) | 14.9 | 3.36e6 |
| Kept in the liquid as motion | 12.4 | 2.80e6 |
| Leaves as heat | 2.47 | 5.58e5 |
| Paid in from outside | 0 | 0 |

So:
- As a purchase, "the attraction pays" is correct: the only source is the fall in potential energy, and it covers the motion with 2.5 K to spare. [R, 95%]
- It misleads in three ways. (a) It sounds like a bill that keeps coming. Zero-point motion uses nothing up; the lowest state has no running cost. (b) It sounds like two steps. In the lowest state motion and attraction are fixed together; the split is ours. (c) It hides the heat. The 2.5 K must be carried off, by a cooler or by atoms that fly away, or no cold liquid forms. [R, 93%]
- There are two different balances. ENERGY does not balance: attraction wins by 2.47 K, and this is why the liquid exists. PRESSURE does balance: the motion alone would push outward with 2/3 n T, about 15 to 19 bar, and the net pull of the atoms cancels that to zero. Phrases like "the attraction balances the motion" are true of the pressure only. [O and standard virial theorem, 95%]
- For scale, the margin is thin: 2.5 out of about 15. Helium-3 only just makes a liquid. A pair of helium-3 atoms does not bind at all, and it takes some 30 atoms to make a bound drop. [M, 85%]

Better phrases: "The attraction outweighs the motion." Or: "Falling together sets free about 15 K per atom; 12.5 K of it is kept as motion, 2.5 K goes out as heat." If "pays" is kept: "pays once, at the moment of condensing, and has 2.5 K left over."

## 3. Is this motion "the vacuum's own noise" of an inside observer?

No. [R, 93%] Three quantities get mixed up:

A. The motion of the atoms, +2.3e6 to +2.9e6 J/m3. A property of the hardware. Always positive. Only an outsider who knows the atoms can name it.

B. The true energy of the lowest state, -5.58e5 J/m3. This already contains everything, A included, and the zero-point motion of every wave included.

C. What an insider would count: half a quantum for each mode of the waves he knows, up to a cut-off. Bosonic waves plus, fermionic waves minus (the filled sea below zero).

Numbers for C at zero pressure [O unless marked]:
- Phase A, fermions near the two nodes. Speeds 59 m/s along the axis and 3.1 cm/s across it (Volovik gives rounder values, about 100 m/s and 10 cm/s [S]). Cut off at the gap, 1.88 mK. Two nodes, two spins, and one half because each excitation is counted twice in this scheme: about -0.17 J/m3. Letting the spectrum bend as it really does gives -0.27 J/m3. Sure of the order of size: 85%.
- Light-like waves of phase A with the same cone and cut-off, two polarizations: about +0.085 J/m3. This is a paper count. In the real liquid these orbital waves are heavily damped and not clean light. 60%.
- Sound, cut where a sound quantum equals twice the gap: about +4e-9 J/m3, nothing. Sound cut at the atomic spacing: about +1.2e6 J/m3 (5 K per atom), but there it is no longer a wave, so this is a warning and not a result. 80%.
- The sum has no fixed sign. There is no rule that makes the fermion and boson parts cancel. In phase A the fermions win in this count. 75%.
- Volovik's form: bosons about +E_Planck^4/c^3, fermions about -E_Planck^4/(c_x c_y c_z), with a cut-off about 1 mK in phase A. [S, gr-qc/0405012] My numbers fill in the factors.

How C relates to the truth:
- C is about 6e-8 of A, and about 3e-7 of the size of B. [O]
- C is of the same order as the energy gained by becoming superfluid (0.17 against 0.11 J/m3). Part of that is built in: with the across speed equal to gap over Fermi momentum, the cone sum equals N Delta^2/4, the same form as the energy of the pairing. So the insider's naive sum feels the size of the last small step in the making of his vacuum, not the energy of the liquid. [O, 88%]
- C may not be added to B: that counts twice. Volovik: "Some people erroneously add the zero-point energy of the quantized phonon field to the energy of the liquid or solid." and "This leads, however, to the double counting." [Q, gr-qc/0604062]
- There is a real link. The atoms' motion, seen at long waves, is in part the zero-point motion of sound and of the pair field. So insider noise is a thin long-wave slice of the atoms' motion told in other words, plus a filled-sea bookkeeping term which is a difference and not a motion. "Is part of the same jitter" is fair for the boson part; "is the same thing" is not. [R, 80%]
- What the insider can really measure is differences, such as a force between plates. There his counting works and needs no cut-off. The absolute value he can't get from his waves. [R, 88%]

## 4. A drop with nothing around it

Values for a large drop at T = 0 [O, 95%]:
- pressure p = 0 (plus the skin's 2 sigma/R)
- energy density epsilon = -5.58e5 J/m3 (atoms at rest far apart = 0)
- mu = -2.47 K per atom, so mu n = -5.58e5 J/m3
- epsilon - mu n = -p = 0

At T = 0, epsilon - mu n = -p always holds. This has the form of a cosmological constant (energy density = minus pressure). Volovik: "epsilon(n) - mu n plays the role of the cosmological constant Lambda" and of the drop: "its pressure in the final equilibrium state will be zero, because the external pressure is absent". [Q, gr-qc/0604062]

A useful check on what is being said: epsilon depends on where zero is put. Count the rest energy and epsilon is +7.4e18 J/m3. The combination stays zero. So the "large part" is partly a matter of labels, and what is physical is the pressure. [O and R, 93%]

What the cancellation rests on [R, 88%]
1. The stuff holds itself together: a state with p = 0 exists at finite density. A gas can't do this. Volovik says gases "can be in equilibrium only at positive pressure". [Q]
2. Something is conserved (the number of atoms) and its density is free to settle.
3. It has settled: equilibrium, or at least a local minimum, at T = 0.
4. Nothing presses from outside, and the drop is large.
5. For the step to cosmology: that gravity responds to epsilon - mu n and not to epsilon. In helium-3 this is not observed. It is argued on paper. The liquid has no gravity of the Einstein kind for its insiders.

What it leaves unexplained
- Why the real value is small and not zero, and why it is close to the density of matter now. Volovik's drops give reasons for small leftovers (heat, skin, matter, being out of equilibrium), but no number derived from first principles. [S/R, 80%]
- How fast the vacuum settles. "However, at the moment we have no reliable theory describing the processes of relaxation of Lambda." [Q] And the dynamics "cannot be extracted from the analogy with quantum vacua in liquids". [Q as passed on by the fetch tool, gr-qc/0405012]
- What happens after a change of phase. He takes A turning into B: before, the potential is zero; just after, "the vacuum energy becomes negative"; it is zero again only after the hidden parts have rearranged. [Q/S] If our vacuum went through such changes, it had to settle again each time.
- Why nothing presses on the universe. "No outside" is put in, not derived. [R, 85%]

Is it tied to zero outside pressure?
Yes, in this form. With outside pressure P, epsilon - mu n = -P exactly. [O, 96%] What survives is weaker: the insider's sum never sets the value; the boundary does.

How good is the zero in a real drop? [O, 88%; surface tension 0.155 mN/m from M]
- Skin: 2 sigma/R = 0.3 Pa for R = 1 mm, so epsilon - mu n = -0.3 J/m3. Below 5.6e5, good to six places. But it is LARGER than the insider's naive sum of 0.17 J/m3 until the drop is wider than about 2 mm in radius. So a small real drop doesn't show an insider a vacuum quieter than his own estimate.
- On Earth, 1 mm of depth adds 0.8 Pa.
- A free drop of superfluid helium-3 has not been made, as far as I know; free helium-3 droplets in beams sit near 0.15 K, some 160 times too warm. [M, 80%] A cell with a free surface at 1 mK does give practically zero pressure, for phase B. [R, 90%]

Is "empty space that weighs nothing comes out by itself" fair?
Only half. [R, 88%]
- Comes out by itself: the pressure of an undisturbed free drop is zero, whatever its waves seem to add up to, without tuning. That is solid, and nearly as plain as "nothing pushes on it, so it doesn't push back".
- Doesn't come out by itself: "weighs nothing". To an outsider the drop weighs 82 kg per cubic meter. To an insider the statement needs a gravity that listens only to epsilon - mu n, and the liquid doesn't supply one.
- Better: "In a free drop the pressure, and with it the quantity that would act as a cosmological constant, settles to zero by itself. Whether gravity would listen to that quantity is assumed, not shown."

Phase A
- Zero field: stable only at high pressure, above the point where the A, B and normal phases meet, "at 21.22 bar and 2.273 mK" [Q, arXiv 2208.14981], up to freezing at about 34.4 bar [M, 92%], and only in a band below Tc. Towards absolute zero, phase B is the stable one at every pressure in zero field. [M, 92%]
- Supercooled: A "can persist down to extremely low temperatures for long times" at high pressure [Q], reached down to 18.6 bar in that work [S]. That is not zero pressure.
- In a magnetic field: A is stable at T -> 0 above about 0.34 T at zero pressure, and about 0.55 to 0.6 T near freezing. [M, 85% and 70%] Own check from the energy difference of A and B (0.015 J/m3) and the loss of magnetization in B: 0.35 to 0.36 T at zero pressure. [O, good agreement] I tried to source this value online and the page gave no number.
- Also in very thin layers (well below a micrometer) at low pressure, helped by the walls. [M, 80%]

Does the argument hold there?
- Phase A at 21 to 34 bar, no field: NO zero. epsilon - mu n = -2.1e6 to -3.4e6 J/m3, over ten million times the insider's naive sum, and set by the press outside. [O, 93%]
- Phase A at zero pressure in a field above 0.34 T: yes, after adding the magnetic term (epsilon - mu n - M B = 0, term of order 0.02 to 0.04 J/m3). But a magnet stands around it, so it isn't "a drop with nothing around it", and phase A at zero pressure without field is at best not the lowest state. [O/R, 82%]
- Left-over (metastable) A at zero pressure and no field: the argument would hold on paper; Volovik uses just this case, calling A "metastable" and B "stable" [Q]. I know of no experiment that shows it. [70%]
- So the two selling points don't sit together at rest: the phase with light-like and Weyl-like waves needs pressure, a field or walls, and the phase that makes a true free drop is B, whose fermions all have a gap. [R, 87%]

## 5. If the liquid grows, who pays?

[O and R, 88% unless marked]

| How it grows | What happens | Who pays |
|---|---|---|
| New atoms from a thin cold gas | density stays, volume grows | Nobody pays; 5.58e5 J per new cubic meter is given OFF and has to be carried away. The "purse" is the atoms' own potential energy |
| New atoms from a store at the same mu | density stays | Costs zero in epsilon - mu n. But the store must exist, 1.6e28 atoms per cubic meter |
| Same atoms, pulled apart | density falls, tension appears | Whoever pulls. Stiffness about 27 bar: 1% more volume costs 137 J/m3, 10% at most about 1.4e4 J/m3 (straight-line rule, it softens). Tears near -3 bar [M, 75%] |
| Against outside pressure P | | The drop's side pays P times the new volume to whatever presses |
| New skin | | sigma times new area: tiny for large drops |

- Left alone at absolute zero a free drop doesn't grow at all. It has a preferred density and a fixed number of atoms. [95%]
- With the drop at p = 0, a new cubic meter filled from a store costs zero. This looks like space growing with zero cosmological constant. But the atoms come from somewhere, and in the liquid that somewhere is outside. For space nobody has named such a store. [85%]
- For space with a constant energy density rho (measured about 5e-10 J/m3 [M]), each new cubic meter carries +rho. The books close locally because pressure is -rho: energy change = -p dV. There is no agreed total energy for the whole expanding universe, so "who pays" may have no answer there. In the liquid the question always has an answer, because an outside with a clock and an energy book exists. [88%]
- Volovik's later work with Klinkhamer replaces the atom density by a quantity q that doesn't thin out when space grows. That removes the need for new atoms, but then it is no longer helium-3; it is a proposal. [M, 78%]

Verdict: the liquid does not show space growing for free. It shows (a) growth fed from outside, or (b) stretching that somebody pays for and that ends in tearing.

## Measured, calculated, and "at best, in print"
- Measured: total energy, density, stiffness, surface tension, Tc, A/B borders. Measured with a model in between: motion of the atoms.
- Calculated: motion (10 to 13 K), attraction, all insider sums.
- At best, in print: epsilon - mu n as a cosmological constant that gravity listens to; light-like waves of phase A as a clean photon field; q instead of atoms.

## Weak spots
- 10.2 against 12 to 13 K for the motion is not settled by me.
- The insider sums depend on the cut-off to the fourth power: a factor 2 in the cut-off gives 16. Only the order of size counts. At the first scale where the A-phase cone bends across the axis, about 1 microkelvin, the sum would be some 1e-13 times smaller still.
- The 0.34 T, 34.4 bar, -3 bar, 0.15 K and surface tension values are from memory, not looked up here.
- The fetch tool summarizes; quotes are as it returned them.

## Sources
- arXiv 1703.07412 (kinetic energy of liquid helium-3, path integral, 2017)
- arXiv 1610.09397 (momentum distribution of liquid helium-3, neutrons, 2016)
- arXiv cond-mat/9906222 (molar volume at T = 0)
- arXiv gr-qc/0604062 (Volovik, Vacuum energy: myths and reality)
- arXiv gr-qc/0405012 (Volovik, Cosmological constant and vacuum energy)
- arXiv 2208.14981 (supercooling of the A phase)
- arXiv 2503.24288 (fetched for the critical field; no number found)
