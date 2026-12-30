# Blind part, reader F (written before opening the page or the programs)

Setup, from memory. The 1928 equation in one direction: two amplitudes, one running right (R), one running left (L).
i dR/dt = -i c dR/dx + W L,   i dL/dt = +i c dL/dx + W* R,   W = (m c^2/hbar) e^(i phase).
On a line that is a pair of forward and backward waves with a uniform coupling, as in a Bragg grating or a line with series L and shunt C
detuned from each other. w^2 = |W|^2 + c^2 k^2.

What was PUT IN
1. The size of the weight: |W| = m c^2/hbar is one number typed in per particle. Nothing in the equation gives it.
2. The speed c in both amplitudes, linearity, two (in one direction) or four (in three directions) amplitudes, hbar as the converter from energy to frequency.
3. That the weight sits off the diagonal (couples R and L). That is the choice of the equation, not an outcome of a calculation.
4. That the coupling is uniform in space and the same at all signal levels.
5. A sign or phase of W: a uniform phase can be turned away by a change of reference; only differences of phase between places count.

What COMES OUT
1. A cutoff: no propagation below |W|; stored field decays with length c/|W| = hbar/(m c) = 386 fm at zero frequency for an electron.
2. The curve w^2 = W^2 + c^2k^2 (moving weight, group velocity).
3. Half the energy (norm) in each of R and L at rest. By symmetry, so not evidence of anything.
4. Opposite frequency branch (antiparticle). Spin and g = 2 only in three directions with the magnetic field put in by the usual rule. In a one direction line there is no spin and no g.
5. A state bound at the place where W changes sign (Jackiw and Rebbi 1976), at zero frequency, whatever the profile. Needs a sign change, which is an assumption.
6. Reflection |r| = tanh(|W| d/c) at midband for a coupled slab of thickness d between two uncoupled lines.
   Half power back: tanh^2 = 1/2, W d/c = atanh(0.7071) = 0.8814, d = 340 fm. Half amplitude back: atanh(0.5) = 0.549, d = 212 fm.
   At d = 386 fm: |r| = 0.762, 58 percent of the power back. So I would check any statement of the form "386 fm sends half back" with care.

What a page could HONESTLY tell an engineer who asks "which component is weight"
- In the standard equation, a weight is not an R, and not one single L or C. It is a coupling, rate m c^2/hbar, between two counter running waves (or two phases) of the same line; equally a series C with a shunt L (cutoff line) in another drawing. Same dispersion, different drawing. So "which component" depends on the drawing chosen: a uniform shunt inductor to ground gives the same w^2 = W^2 + c^2k^2 (plasma line, waveguide below cutoff).
- It is lossless and reactive: energy goes in, is stored and handed back.
- The value of the component is not explained. It is one measured number per particle.
- "Polyphase mismatch" is right in the sense "coupling between two sequences", wrong if it means "unbalanced load that costs power".
- "Complex phase space with more than one vector" is right: a two or four component complex vector is the standard content.
- "Nonlinear": the standard equation is linear. For electrons there is no measured nonlinearity of the weight itself; the Higgs field gives a self-consistent value but the coupling stays a typed number.
- Quaternions: the scalar part does not vanish in history in a way that explains weight; Pauli matrices are quaternions times i. Weight couples two quaternion halves; that is an identity in notation.

What I EXPECT to be OVERSOLD
1. A dictionary read as an explanation ("weight IS a coupling").
2. "Four times yes" to the engineer's guesses, where yes means "known physics can be phrased so".
3. "Only", "nothing else fits": other circuits with the same dispersion exist (shunt L line; waveguide).
4. Precision numbers that are the equation's own symmetry (50.000 percent) presented as evidence.
5. A formula for three weights (Koide) presented as "saves a number" with its look-elsewhere cost not carried. My prior: for one fixed target number, fit 1e-5 relative; the count of formulas tried matters: chance per formula about 1e-5 to 1e-4 times width factor; a thousand formulas gives per cent to tens of per cent.
6. A nonlinear mechanism that yields "a" ratio that was chosen.
7. Conditions lost: one direction, one frequency, small signal, no radiation, first order.
