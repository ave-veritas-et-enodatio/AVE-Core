# P4 answer

How read: WebFetch only (10 page fetches, all used; 1 web search). A direct arXiv download was refused by this machine's network settings, so I never saw the raw PDF. WebFetch goes through a small model that cuts long quotes: "..." is what it gave as exact, [para] its paraphrase. Of 2207.09465 I got characters 0-100,000 of 120,000; the last 20,000 were NOT read.

## 1. arXiv 2207.09465 (Slagle, Preskill)

**(a) Letters. SAYS SO, with one wording limit.**
- n: "Given a local Hamiltonian H acting on n qubits, we define a local classical model..." (abstract). For the world: "certainly larger than Avogadro's number: n > 10^23" (Sec. I). VI A: "the number of qubits needed to describe just a mesoscopic region of space, e.g. Avogadro's number". So n is all qubits of the region described, not the lab's few. "Every place at the edge": not found.
- n-tilde: "the number of highly entangled qubits that are measured with high fidelity" (VI A).
- S: "we posit a large extra spatial dimension of length S" (II D).
- N: "N=2^n", "number of bit strings for n bits" (II C, Table I).

**(b) Condition. Two different ones; the second is printed with a sign that looks reversed.**
- The model as built: "the dynamics of Psi are only local to the extent that Sn >> N"; "when Sn < N, the noise in the randomness of W leads to nonlocal dynamics" (IV D). "our model exhibits nonlocal EmQM dynamics unless Sn >> 2^n" (VI A). Here n is ALL qubits, not n-tilde. Error: eps_S(t) ~ sqrt(N/S) t (Eq. 70).
- A hoped-for changed model: "For example, perhaps deviations from quantum mechanics might only be detectable if Sn >> 2^n-tilde, where..." (VI A). Same sign in three readings by the same tool.
- Sense of the sign: as printed, it says misses show when the stack is DEEP. That contradicts IV D, Eq. 70 and the paper's own example (S ~ 10^100, n ~ 350: 2^350 ~ 10^105 is bigger than Sn ~ 10^102.5, and a large deviation follows). Sensible reading, MINE: agreement for Sn >> 2^n-tilde, a miss once Sn falls below about 2^n-tilde. Check the printed page by eye before calling it a slip.
- It is speculation ("perhaps", "might"), not a result for the model they built.

**(c) Numbers put in (my arithmetic), n = 1e58, n-tilde = 120.**
- Changed model: 2^120 = 1.33e36, so S >> 1.33e36/1e58 = 1.3e-22. Less than one layer: the formula asks nothing of the depth.
- But IV D also says that for S << n the model is a poor approximation to quantum mechanics [para]. So a tiny S isn't really allowed.
- Intro's rule without the n: "only n-tilde ~ log_2 S highly entangled qubits would be needed"; this gives S ~ 1.3e36.
- Model as built: S >> 2^(1e58)/1e58, i.e. log10 S ~ 3.0e57.

**(d) Kind of state.**
- Only "highly entangled" qubits, not defined further. Tests: "by executing deep quantum circuits using quantum computers".
- Cat states, stabilizer states: NOT FOUND in characters 0-100,000.
- Experiments: "This hypothesis has not yet been tested experimentally beyond very modest values of" n-tilde. No qubit number for past experiments and no random-circuit experiment found.
- "only n ~ 350 or 3500 qubits would be needed to obtain a large deviation", for "S ~ 10^100 or 10^1000".

**(e) "Implausible" (VI A).**
- "Therefore, it seems implausible that the particular EmQM model studied in this work accurately describes a possible EmQM for our universe." Joined from two pieces; one reading added a reason (large deviation unless S is far beyond 2^(10^23)) [para], perhaps part of this sentence.
- Next: "However, we speculate that modifications to our model, such as those discussed in Sec. VII A, could alleviate the" ... Sn >> 2^n requirement for local dynamics [end is para].

## 2. arXiv 0708.2254 (Bedaque, Buchoff, Walker-Loud)

"Effective Field Theory for the Anisotropic Wilson Lattice Action": lattice QCD (quarks) with unequal time and space steps.
- Trim needed when steps differ: SAYS SO. "nu is a parameter which must be tuned to correct the 'speed of light.'" (Sec. II).
- No trim needed with equal steps, by symmetry: NOT FOUND as a statement. Nearest: isotropic actions keep an accidental O(4) symmetry near the continuum [para, Sec. II].

## 3. Light from two-state parts

- **0801.4163: WRONG NUMBER.** It is "Empirical analysis on a keyword-based semantic system" (Zhang and others), on keywords in PNAS.
- **cond-mat/0305401** (Hermele, Fisher, Balents, "Pyrochlore Photons"): SAYS SO for two-state parts, NOT for "shown on a computer" plainly. "We study the S=1/2 Heisenberg antiferromagnet on the pyrochlore lattice in the limit of strong easy-axis exchange anisotropy." It has "a gapless 'photon,' which in spin language is a gapless, linearly dispersing S^z = 0 collective mode." Method: "degenerate perturbation theory", then an added interaction with a soluble point; "confirmed by our numerical analysis of the soluble point wavefunction." So the computer checked that special point, not the plain magnet.
- **cond-mat/0702029** (Banerjee, Isakov, Damle, Kim, PRL 100, 047208), found by search, maybe the one meant: "hard-core bosons with unfrustrated hopping (t) and nearest-neighbor repulsion (V)" on the pyrochlore lattice; "mapping to electric field correlators in the Coulomb phase of a U(1) lattice gauge theory." Neither "photon" nor a computer method reported in the abstract; full paper not opened.
