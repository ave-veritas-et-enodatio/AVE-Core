# Sheet F, answers

FD = frame-dragging-impedance-convolution.md, GM = gravitomagnetism-frame-dragging.md. Other paths are under ave-kb/. Sums: checks.py, checks.out. u = Gm/(c^2 r).

**F1. Mechanism.** The turning mass is called a current that couples to the vacuum by mutual inductance:
- GM:15 "its circulating current ($I_{mass}$) couples to the adjacent spatial metric layer via **macroscopic mutual inductance** ($M_{12}$)".
- FD:10 "The angular momentum convolutes the static $Z_{local}$ impedance gradient into a non-reciprocal topological bias."
- GM:19 "**nothing literally advects.**"

The vacuum is passive: GM:13 "operates dynamically as an LC network"; vol4/falsification/ch11-experimental-bench-falsification/horsemen-of-falsification.md:28 "**perfect, lossless, linear transmission line**". The only driver named is the mass (FD:24 "macroscopic topological impeller"). Sure.

**F2. Size and sign: taken over from Einstein's law.**
- FD:10 to 15 "In a Kerr spacetime ...", then omega = 2Mar/(r^2+a^2)^2, with no lattice step.
- GM:17 "**"reproduces the standard result via metric refraction, not an independent novel prediction."**"
- vol3/claim-quality.md:203 "Does NOT claim derivation of the Kerr radial structure from first principles".

The sign is only stated: FD:24 "rays on the prograde side propagate through a mechanically relaxed tensor". In the Sagnac circuit it is typed in: vol4/simulation/ch16-sagnac-inductive-drag/spice-netlist.md:15 and 25, "S_DRAG=0.05", "IF( I(V_SENSE) > 0, L0*(1 - S_DRAG), L0*(1 + S_DRAG) )". That sorts by the current's sign, not by the way the wave runs, so an alternating wave gets no net drag. Sure.

**F3. The circuit.** p1 = L1 v1 + M v2, p2 = M v1 + L2 v2.
- Given current v1, second part free and without flux at the start (p2 = 0 stays): v2 = -(M/L2) v1.
- Given flux p1: v2 = -M p1/(L1 L2 - M^2). Same direction, since L1 L2 > M^2.
- Stored energy is multiplied by (1-k^2) at given current, by 1/(1-k^2) at given flux, k^2 = M^2/(L1 L2). Only the bookkeeping differs.
- With any loss, v2 goes to zero: no steady carrying.

So for M > 0 (coils on one axis) the free part goes AGAINST the mass. That is Lenz's law, which the books themselves cite (vol4/falsification/ch12-falsifiable-predictions/active-sagnac-impedance-drag.md:25).

Generally, free parts x with positive stiffness K, tied to momentum P by P.g.x, settle at x = -K^-1 g^T P. The lean w = g x then has w.P = -P.g K^-1 g^T.P, never positive. Summed over the momentum, the lean is always against (2000 random networks agree); a single neighbor may go either way.

M does not fix the sign: energy only demands M^2 < L1 L2, so either sign is allowed (coils side by side have M < 0). Gravity's own two-body law has M12 = -(3.5 to 4) G m1 m2/(c^2 r): negative, hence along.

For waves there is a second gap. Coils, capacitors and mutual coils alone are the same both ways, whatever their pattern n(r, theta). (Ring of 50: there and back agree to 1e-14.) A lean needs energy with node momentum times strain. Parts that each bend on their own give none; one shared softening strain gives against; a shared stiffening one gives along.

To know the sign, add one of:
(a) the sign of the momentum-times-momentum energy: raising means along, lowering means against;
(b) an attractive static pull plus the same laws at every steady speed: the index pattern n = 1+2u carried with the mass gives +4u;
(c) a momentum account (F4).

The pages fix it nowhere: no minus, no winding sense for M12. Handedness could not help: along stays along in a mirror.

**F4. Momentum account: no.** Near misses:
- vol1/dynamics/ch3-quantum-signal-dynamics/dielectric-lagrangian.md:40: A is "isomorphic to the continuous **Mass Flow Rate** (linear momentum density)". By units only.
- vol1/axioms-and-lattice/ch1-fundamental-axioms/kirchhoff-network-method.md:43: "discrete Gauss-generator conservation". That is charge.
- vol3/gravity/ch03-macroscopic-relativity/gordon-optical-metric.md:25: the source is only M c^2. vol3/gravity/ch02-general-relativity/einstein-field-equation.md:34 turns T into energy density alone.
- "Dark wake" carries recoil, but common/dark-wake-bemf-foc-synthesis.md:122: "NOT yet derived from first principles".

If each part took in momentum as capacitors take charge (div flux = P, energy flux^2/2 positive), then lean = +dE/dP: ALONG. Same size as the coil answer, opposite sign (checked on a grid).

**F5. The voxel rule.** Constraint: on each "now", d_j(Lw)_ij = -16 pi G P_i/c^2 (Lw = traceless shear of the flow w). No time, no work; it says which flows are allowed. Solution: w = (G/2c^2 r)(7P + n(n.P)), 3.5u at the side, 4u ahead, along. For infall, inward flow = G sum(r p_in)/(c^2 r^2) (weak field). In empty space it allows any strength, in or out, so a drain with nobody inside is set by history and gravity's other laws.

The sign is PUT IN: the 16 pi G and its sign are Einstein's. By themselves:
- "In equals out", plus the extra room 3u around a mass, gives a moving mass a curl-free flow 1.5u(V - n(n.V)): along, 0 to 1.5u.
- A turning mass gets nothing. The whirl, the measured part, comes wholly from the put-in law: a recovery, not a test.

Account plus positive strain energy would give the sign; size still needs G.

**Sure:** quotes, algebra, checks. **Likely:** "nowhere" (word searches, not every page read). **Guess:** what "counts round a loop" means.
**Would change it:** a page I missed that derives M12 < 0 or a momentum account.
**Badly put:** F3 must say what the second part holds fixed. "Maximal slicing" is only the first Kirchhoff law; if "counts" were flow, the second would forbid the whirl (loop sum 4 pi GJ/(c^2 r)).
(I knew the textbook drag.)
