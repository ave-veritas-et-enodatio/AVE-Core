# Own verdict, written before any saved script, output, result note or living document was opened (2026-12-26, 06:16Z)

## Main question
Two alike wires, no swap, one shared part X. Can X by itself tie the wires so that one light electron with the measured parity is left?

**Short answer.** For ONE class of shared part a clean theorem says no. For the rest there is no theorem; there I find counter-examples to the step "the first tie is always the one in quadrature / always turned round by the film", but no natural neutral part that gives the right parity by itself. So "none of the parts tried does it" is right; "nothing that two alike wires share can" is not proven.

## Theorem (own proof)
Theta = plus/minus traded AND film run backwards (antiunitary, takes wire 1 to wire 2). Assume
1. for every state x of X the Hamiltonian is H1(x) + Theta H1(x) Theta^-1 (same x, same sign, same strength for both wires);
2. every history x(t) of X alone has weight >= 0 (no gyrator, flux or rotor sense of its own; no coupling through X's momentum);
3. nothing carries an end from wire 1 to wire 2 (no swap, no part that is itself charged under both);
4. the wires touch each other only through X. A push that asks for no sign (limited room), or common light felt by both kinds of end, is not of this form;
5. finite system, tie sum Y_ab psi1_a^+ psi2~_b with Y unitary ("same strength at each place").
Then exp(-bH) = sum over histories of (weight) U[x] (x) Theta U[x] Theta^-1; Cauchy-Schwarz on the two factors gives E(Y) >= E(1): the own-image tie lowers the energy most. Equivalently the ground state as a table W between states of wire 1 and images of wire 2 can be chosen W >= 0, so M_ab = Tr(W psi_a^+ W psi_b) is positive.
NOT needed: that X is instantaneous, on one voxel, or acts on numbers: X may open and shut a wall for steps or cuts, be retarded, reach far. NOT said: that a tie comes at all, that it is the ONLY strongest one (with nothing shared a whole family is equally strong), or that no other tie comes beside it.
Exact check: free levels +-sqrt(E^2+F^2) for uniform F. Any tie whose own-image part is positive leaves NO level at nought: from h u + Y w = 0, Y^+ u = h w follows u^+Yu + w^+Yw = 0. So inside the theorem no light electron, at any strength.

## Four classes of a neutral shared part (own)
X even or odd under C (plus/minus traded) and T (film). Coupling to an operator A of wire 1 and its film image with sign t; A is C-even or C-odd with X (c). In terms of the own image: A + (t c) Theta A Theta^-1.
- (C+,T+) one core, soft wall, breathing voxel: theorem with Theta, and equally with T (pairs of like ends).
- (C-,T-) common current: theorem with Theta.
- (C-,T+) polarisable part: theorem with T instead: pairs of like ends win, q1+q2 is lost (q1-q2 is kept, and is odd under the film).
- (C+,T-) a part with its own sense: rotor, gyrator that can turn over, a wall that opens for one wire as it shuts for the other: NO theorem. Acts between the wires as a push, like limited room.
Fields fixed by a constraint (Coulomb) carry the opposite sign: common electric field: foursomes pulled; common MAGNETIC field: foursomes pushed, since an end and its own image have the SAME m.

## Numbers from own code (Kelvin, 64 waves, price 6.5 steps; geometry rebuilt; walking 4.56, change of wires 3.39, cut 2.81 agree with pg.md)
- pull, one voxel shared: least pull 8.81, single, odd under the film, own-image like; best film-even one 9.66, threefold (points). At price 2.5: 4.14 / 5.28.
- shared part of class (C+,T-) at a wall, acting on cuts (opens for one wire as it shuts for the other): first tie is EVEN under the film, single, points nowhere: 2.88 against 3.71 for the best odd one. So the chain "first tie = in quadrature = turned round by the film" fails here. But (i) its form is the plain foursome with the wrong parity, (ii) it does not close the gap at 6.5 steps (lowest 1.22 at dial 7.6), (iii) a one-sided vacuum (cuts live in one wire only) comes far earlier, 0.18 to 0.35.
- exact, two places: pull 2 on numbers AND push 2 on cuts: film-even tie strongest in 3 of 3 vacua (0.0829/0.0816, 0.4096/0.4047, 0.3795/0.3786). With retarded T-odd gate plus pull: 0.235 / 0.211. With pull only, any kind of coupling, retarded or not: never.
- rotor with fixed sense (flux 0.5, 1.6), alike for both wires: assumption 2 broken, own-image still won in the 2 cases tried.
- room, one voxel: unscreened answer 0.031 per step (least push 32) for ties; but the one-sided vacuum (all ends in one wire) needs only 1.7 without knocks. Nobody can call "limited room" harmless without looking at that.
- turning along: the voxel's own turn orders by itself (points one way) at 10.2 steps (1.9 at price 4) - direct channel, not a tie.
- a shared part that is itself charged under both (carries an end over, a quantum of the swap): its vertex fixes the tie. With the change of wires that goes with a step, C-sign +: film-even, the fourfold level at rest falls 3.09 -> 0 near dial 1.0: that IS the light electron with the right sign. The other C-sign gains more energy (2.86 against 1.58 per dial^2). So right sign possible, but the sign sits in the vertex: by hand.
## (b)
Own-image tie, uneven as it comes out on a foam without order (8 voxels): levels at rest 3.068, 3.096, 3.122, 3.141: pairs parted by 1 per cent; film-even tie: exact pairs. With exactly the same F everywhere: exact pairs too. So "parts up from down" needs "uneven strength", which holds for the tie that comes by itself.
"Turned into its opposite by the film" holds with film^2 = -1 on an end. With the wires' numbers separately kept, F and -F differ only by a relative phase, so nothing measurable is turned round; what is lost is Kramers' pair (a film combined with that phase survives and squares to +1).
## (c) No shared part: energies add, exact. One light for both: ends (q,m) of wire 1 and image (-q,m) of wire 2: -a1 + a2, a2 = 1/(4 a1): with a1 = 1/137 a push of 34 against a pull of 0.007. The pull is then between like electric ends (2,0): the vacuum becomes a superconductor for charge. So common light is NOT covered by the theorem and works against foursomes unless a1 > 1/2.
## (e) a swap gives terms psi1^+ psi2 that are not positive in the own-image table: assumption 3 fails, no theorem. The film-even tie is there from the start; ring of three places being run.
## (f) A title "nothing that two alike wires share gives the right sign" is wider than the proof. Proven: neutral part, alike, no sense of its own, no push. By model sums only: room, turning.

## Addendum 06:31Z (after reading scripts and result note; own run combo.py finished only now)
Bare sums, Kelvin, price 6.5: room (push 1) TOGETHER with a soft core that gives way sideways (pull 0.3 to 1 times cos of the angle between the pointers, even under film and plus/minus, alike for both wires): the first answer is the single, direction-free, film-even tie of the light-electron form (0.0297 against 0.0272 at 0.6). So with two neutral shared parts at once the right sign does come first in the notes' own kind of sum. Ladder and direct channel still to be looked at.
