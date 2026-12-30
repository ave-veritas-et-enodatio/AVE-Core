# Blind note, written before opening flow.py, criterion.md or the page

## 1. "Runs", exactly. Two meanings, not one
Medium: parts with positions q, speeds q', state X=(q,q'). Film backward: K(q,q')=(q,-q').
R1 (odd): F(KX) = -F(X).
R2 (gone at rest): F(q,0) = 0 for all q.
- R1 gives R2: a state at rest is its own backward film, so F = -F = 0. This needs every q to be even itself.
- R2 does not give R1: F = q'^2 (gas pressure, Bernoulli pull, the stiffness of a spinning top) is gone at rest and even.
  So sound in a gas: pressure even, stream odd, BOTH gone at rest. "The other is a strain" is then false; "a strain would do" is still true.
- R1 without R2: a state variable that is odd by itself and stands: spin on a lattice site, phase of a superfluid,
  the charge on the second capacitor behind a gyrator. Odd under the backward operation that keeps the law, yet there with nothing moving.
So R1 and R2 agree only for fields linear in q,q' in a medium of plain positions, no gyroscopic (first order) term.

## 2. Proof (what I can prove)
Maxwell without charges: d/dt F = c curl J F, F=(E,cB), J=[[0,1],[-1,0]].
Assume (a) an operation Th with Th o flow(t) o Th = flow(-t); (b) E,B after Th are told by E,B before it, at the same place (closure + locality).
Then N(F) solves the backward law: DN must anticommute with J, for all gradients: DN = [[a,b],[b,-a]] x 1. Constant (integrability), so N is linear for free.
Th^2=1 gives a^2+b^2=1: a mirror in the (E,cB) plane with ONE free angle.
Charges: div F = rho (1,0). N must send this to the same form: b=0, so a=+1 (T: charge kept, B odd) or a=-1 (CT: charge turned, E odd).
With R1 => R2: at rest, one of the two is nought everywhere, the same one everywhere.
Free of any choice of axis: E x B and E.B are odd under EVERY such mirror. So whatever is called strain: a state with a charge's field and a magnet's field
at one place (E x B not nought: energy goes round) can never be a state at rest. This is the naming-free core.

## 3. What it needs
1 law alike backward; for the law of the charges too, not only of light (a one-pole magnet IMPOSSIBLE, not just "not seen").
2 a state alike backward / vacuum alike backward. 3 Th acts at each place, without a left-right mirror.
  With a mirror (x to -x): DN must COMMUTE with J, square one: +1 or -1. Both even or both odd! No pair rule from PT or CPT.
4 closure: our light goes into our light, i.e. only ONE light. (Hidden assumption. See counter-case 0.)
5 all positions of the parts even: no gyrator, no spin, no first order term. 6 "at rest" exists (not so with zero-point motion).
7 one time, the medium's own frame. 8 Th^2=1 only fixes the size (energy does that as well); Kramers Th^2=-1 on spin 1/2 doesn't matter for E,B.

## 4. Hunt
0. TWO LIGHTS (my best counter-case). Copy a: E_a strain, B_a flow. Copy b: E_b flow, B_b strain. Same pace. Electrons pull on E=(E_a+E_b)/sqrt2, B likewise.
   Law alike backward, nothing built in, no one-pole magnet, visible light is Maxwell. Freeze everything: half of E AND half of B stay.
   Film backward sends our light to the other sum (a-b), dark for our electrons, and an electron to a dark electron.
   So "in ANY medium" falls unless "only one light, or the film sends our light to our light" is said. Price: unseen second light. Check by matrices.
1. TURNED 45 deg: medium law of light alike backward, film is a mirror on the turned axes. A lone charge reversed: div E'=rho cos2a, div cB' = -rho sin2a.
   At 45 deg the backward electron IS a one-pole magnet, same mass, same strength e. So a pole is hidden in the law. Not seeing one is not enough classically;
   but same-mass pole of strength e would be pair-made like electrons, and Dirac's condition sin(2a)*alpha = n/2 leaves only 0 or 90 degrees. Borrowed (quantum).
   At rest: only the strain axis left, which is E and B alike mixed: neither E nor B is gone by itself. Two waves yes, charge yes, ring yes.
2. FIRST ORDER PAIR: net of capacitors and GYRATORS only. Both fields are charge on capacitors. Two waves at one pace, static charge field and static ring field with
   no current anywhere. There is a backward operation (turn over the sign on one set of capacitors), so R1 holds and R2 FAILS. The gyrator is the
   thing with motion (or magnet, or supply) built in: literal film turns it into the opposite gyrator. So it's excluded only by "nothing built in".
   Vortex lattice, quantum Hall edge: the same; there the operation also mirrors space or needs the big field turned over.
3. LAW BROKEN SMALL, ALIKE IN LONG WAVES: the mirror is then only a property of the long-wave law; its axis need not be the medium's strain/flow axis. Rule silent.
   Nature itself is in this class (T broken a little), only film+mirror+charge flip (CPT) is thought exact, and that operation gives no pair rule (point 3).
4. RELATIONAL, four like directions: all six F are strains of a static net. Nothing moves, so "gone when all motion stops" is empty. Reflection of the time direction
   still turns one triple over (relative sign). There the rule is naming. (Also: no light in four alike directions without a sign or a continuation.)
5. BOTH STRAINS, light as hop: linear in amplitudes, E=Re(psi1), B=Im(psi2); conjugation keeps one, turns other. Each ALONE can stand (choose the phase);
   both at once can't. Both strains for real needs a gyrator term (2). Both currents: M=-1 commutes with J, impossible with law alike backward; by R2 possible
   (flow-squared stiffness, Kelvin's vortex sponge), and then motion is built in.
6. DRIVE AND LOSS: no operation, no state at rest, rule silent. NOTE: the sink itself (drain, friction) is in this class. The person's picture isn't covered by the proof.
7. BROKEN ORDER WITHOUT DRIVE: ferrite is what makes a real gyrator, so 2 becomes real with a T-alike law and no supply. Quantum spin ice (theory, candidates):
   E' = S_z on links: two waves, Coulomb charges, no order even; E' odd under the film but it's spins standing. R1 yes, R2 only if a spin counts as turning.
   So addition A isn't an addition: the rule leans on it in spin media.

## 5. Strongest true form, one sentence for a circuit builder
"Take a lossless net of coils and capacitors with no gyrator, no magnet and no supply inside, that carries only one light and in which a one-pole magnet
can't be made; stop every current and then either E or B reads nought everywhere, and it's always the same one."
Kind: theorem about (law of light + a backward operation) for "odd"; the step to "gone at rest" is a statement about a CLASS of media (plain positions, second order).
For first order or relational media it is naming; what stays there is that E x B is odd.
Which of both: naming inside electrodynamics (T and CT both keep it); for a real medium not naming, a fact that these three can't see.

## 6. Addition A
J is odd under any backward operation (it must commute with turns, and is antiunitary). Spin 1/2: Th^2=-1, no state is its own backward film (Kramers).
So "odd, always" is a theorem, for T and CT alike. "Gone when all motion stops" is not defined: there is no state of an electron with J^2=0 to compare.
"Runs" as going round of parts: only if the medium is of plain positions (then J=sum r x p, nought at rest). With a first order term (Wess-Zumino, spin sites,
charge next to pole: E x B) half-spin can be in the law. So: label for the electron, theorem for a mechanical medium.

## 7. Addition B
Electron left-handed. T: spin and going both turn: left-handed electron. CT: left-handed POSITRON, which the weak force hardly touches. So film=CT is broken fully,
film=T is broken by parts in a thousand. If E runs, film=CT. So lean is right as a price if the film ALONE must nearly keep the law.
But: (i) neither is exact, so the rule's own first condition fails for the whole law. (ii) film + left-right mirror: E runs as a plain stream, B a twist:
film+mirror=CPT, the exact one, for free. B runs as an axial flow, E a plain (polar) strain: film+mirror=PT, badly broken. B a plain stream, E a twist: CPT too, and
film=T, mirror=CP both nearly good. So exact CPT doesn't say WHO runs, it says the runner is a plain stream and the stander a twist.
(iii) texts fix T by q even as a convention; for a medium the film isn't a convention, so it's not only a label; it's a price in rates (order one against per mille).

(Correction, added after the author's text was read: in the gyrator net "no current anywhere" is wrong. Held fields drive currents through single gyrators, and these add to nought at each capacitor. "No coil and no energy in motion" is right.)
