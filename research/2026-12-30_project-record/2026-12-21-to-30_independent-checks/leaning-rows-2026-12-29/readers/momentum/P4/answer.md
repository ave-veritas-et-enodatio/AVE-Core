# P4 answer: momentum on a lattice

**How read.** arXiv was blocked from the shell (403), so I used WebFetch: a small model reads the page and quotes it. I did not see the pages myself. "(x2)" = the quotation came back on two separate openings. For 2012.00741 and 2612.15863 the text stops at 120,000 characters, so their ends were not read.

**1. 2012.00741 (Ranard, Walter, Witteveen): SAYS SO, with a condition dropped.**
Sec. 1.2: "there cannot exist a quasi-local "momentum density" that generates a lattice translation" (x2). The sentence goes on: "and also satisfies Lieb-Robinson bounds with o(1)-tails at all times."
Systems: "infinite one-dimensional lattice with finite local dimension (i.e. a spin chain)", with a "uniform upper bound on the dimensions". Open finite chains are a special case; for periodic ones it "cannot offer rigorous results".
Parts with infinitely many states: no mention found; the paper settles nothing about them.

**2. 0803.3121 (Kato, Sakamoto, So): SAYS SO.**
Theorem 3: "It is impossible to construct a lattice field theory of finite flavors in an infinite lattice volume" (x2) with "(i) translation invariance, (ii) locality and (iii) Leibniz rule" (x2).
Sec. 7: "A breakthrough to evade the no-go theorem is to consider an infinite number of flavors" (x2). That matrix model is "all local and translationally invariant with respect to lattice sites".
Conditions: infinite lattice, nontrivial product rule, "local" meaning exponential decay. The escape also needs "a nontrivial connection between lattice sites and flavors".

**3. 2303.07649 (Lewis, Kempf, Menicucci): three parts yes, one NOT FOUND.**
- Any distance: SAYS SO. Sec. IV.A: "one can take discrete fields on a lattice and continuously translate them by an arbitrary distance".
- One over distance squared: SAYS SO, for the couplings in the energy of the free 1+1-dimensional field. Fig. 2: "the coupling strength decays quadratically with distance". The derivative's weights fall only as 1/distance (App. B).
- Meetings: SAYS SO, more softly. Sec. IV: "higher powers of the field operators in a Hamiltonian will not generally commute with" P (x2); on-site q^4 terms "do not possess continuous translational invariance" (x2). Sampling a continuous interacting theory keeps the symmetry "at the cost of being nonlocal". Sec. V: "highly nonlocal". It does not say "everywhere", and says only that building one "may be possible".
- State of rest: NOT FOUND. Nearest: "Here we consider only a noncovariant momentum cutoff" (x2).

**4. 1709.09593 (Xiao, Qin, Shi, Liu, Zhang): SAYS SO in substance, not in those words.**
Abstract: the system admits "a discrete local energy-momentum conservation law corresponding to the discrete space-time symmetry". Momentum is Eq. 39 and energy Eq. 43, both written as equalities. It does not comment on exactness at every grid size; "stress tensor" was not found. Only the x direction is worked out; the others "can be obtained in a similar way".
Free light only: no source term; the constraint holds "when there is no charge in the space".
Dimensions: 3+1, "a 'cubic' lattice in space-time" (x2), time also in steps.
Still lattice: constant spacings in the formulas, but no statement that it is static.

**5. 2606.09984 (Yao): SAYS SO in substance; the quoted words differ.**
Not "lattice bounces" but "bounces off the lattice grid" (Sec. I, x2). Sec. IV: they break momentum conservation "down to the crystal momentum conservation, i.e., conservation modulo 2π/a" (x2 up to "modulo").
About: real-time lattice simulation of a 1+1D Ising field theory (sound, bulk viscosity). Its main point runs the other way: near the continuum limit these processes are suppressed (not zero).

**6. 2312.02726 (Boguslavski, Lappi, Peuron, Singh): SAYS SO, with conditions.**
Energy: "satisfies an exact energy conservation relation on the lattice" (Conclusion). The exact form is for continuous time; with time steps the abstract says "up to numerical errors", using symmetric time discretization (x2).
Momentum: accurate to O(a²) only. "we have not been able to achieve a description with an exact conservation law on a discrete lattice" (the two openings disagree on its section).
Classical pure-glue simulations. Not achieved, but not called impossible.

**7. 2612.15863 (Lucas): SAYS SOMETHING ELSE.**
"Faster/slower than any power" was not found. Abstract: the momentum relaxation rate "has a non-perturbatively small squared value in typical low-energy states" (x2).
Theorem 3.1 bounds the squared source by exp(−(a_mom/η) log(u_c/u)) + ε_ρ (Eq. 3.10), with n^{1/d} ≤ O(1)·η and u = interaction/bandwidth. That is a power of u whose exponent grows like 1/η as density falls. "Beyond any power of the density", at fixed u, is my inference.
Conditions: fermions, low number and energy density, bandwidth large against interaction and energy density, typical states, limited times. An upper bound only.

**8. cond-mat/9711123: SAYS SOMETHING ELSE. Not an overview.**
It is Hanon and Boon, "Diffusion and Correlations in Lattice Gas Automata", a research paper.
- Momentum at every node: said of its own seven-velocity FHP-3 model, not the 1986 six-direction one: collisions "redistribute mass and momentum among the channels of each node" (x2) "according to mass and momentum conservation".
- Same flow in every direction: NOT FOUND.
- Faults: only "the spurious invariants which have been known to plague lattice gas automata" (Sec. V, x2); its own model "is not free of this 'contamination'" (transverse momentum on even and odd lines). Galilean invariance: NOT FOUND. Viscosity appears as a quantity, not a fault.

The number is probably wrong. A search turned up comp-gas/9905001 as a possible overview; COULDN'T OPEN (budget).
