# Own verdict, written before opening the notes (only QUESTION.md read, own code in own/)

Main question: does a half unit at a line's end REQUIRE exclusion on a net with odd rings? **No, not in general.**
It is asked for only by one narrow set of rules. Named: 
 A1 a voxel on a line holds an odd number of whole units, a voxel without a line none;
 A2 the line carries NOTHING on the wall itself;
 A3 the move is the same for all ends and the same read from both sides of the wall;
 A4 the ring has one lowest state;
 A5 laying the ring left or right leaves the same state of everything else (so: the end carries no light's line, or light's flux through the seam is nought);
 A6 the two orders weigh the same (a ring with a two-fold axis, or strengths dropping out).
Then turning the ring over multiplies its state by (-1)^(L S) (S units a voxel, L walls); plain orders 3 plus 3 minus for L S odd.

Numbers (own/orders.py, run1.txt, run2.txt): S=1 even contacts regular triangle: six amplitudes +-0.2126, plain sum 0, port sum all; S=2: plain all, port 0; S=3 as 1.
Lopsided triangle S=1: plain leaves 0.4 to 0.8 % of the total (the shape itself picks a sense), port 100 %.
"Grown together" (L1.L2), S=1 and 3: EVERY order gives 1e-16, also with the port rule: port rule helps nothing there.
Ring of 4, S=1 even contacts, regular: all add in both rules; lopsided 0.84/0.85; grown together 0.10. Ring of 5 S=1: plain 0, port 0.997.

Dropping assumptions
 A2: put a whole unit on the wall too (2L units in a ring, always even; end still has half a unit). own/wallunit.py, k4.py: one fixed local move, identical from both sides (difference 0.0), unchanged by film backwards (M_T/M=1), free of any direction in space (so mirrors intact): all six orders +-2.61 with one sign; the vacuum on four mutually touching voxels unchanged (1e-31) under all 24 trades and under film backwards. With the port rule the same ring CANCELS 3:3. So the wall's content decides, not nature. 
 Price: with neutral ends of one kind the bare pair move on one symmetrical wall is then odd (must vanish); with an end and an OPPOSITE end (charge) it is allowed.
 A5: ends with light's charge, no wall unit, plain rule, move identical from both sides: six orders leave light's line left (-1.732 each) AND right (+1.732 each): nothing cancels among the six; only if light's flux is nought do left and right cancel (2i sin flux).
 A3: arrows on the walls (published: Sachdev; Wang & Vishwanath; hyperkagome Lawler et al. for a net in space).
Published vacua: loose halves are bosons there = allowed to share. Seam argument: a singlet over a bond is odd when the bond is turned, so every triangle has a sense, exactly the 'left or right'; but the arrows are real, so film backwards leaves the state unchanged, and a mirror is undone by a factor i a boson (= a minus a whole unit).
Kelvin's foam (own/kelvinpsg.py, 54 and 128 voxels): an arrow pattern exists which all shifts, turns and mirrors return, up to one common reversal of all seams (minus for every unit). Without that common reversal: none.

(c) 'every seam picks left or right': true for sharing ends without anything on the wall, if odd rings are laid at all. 'The vacuum then changes under film backwards': FALSE in general (arrows real). A vacuum with only even loops on a net of triangles is a superposition of the pattern and its reverse (a global parity), not a third local vacuum - unless lines avoid a set of walls so that what is left is bipartite.
(d) every ring sign plus for EXCLUDING ends: exists on every net: sum over even line patterns of products of pairs of fermion halves, pair symmetric under turning the wall, all hops +1. For sharing ends 'plus' has no meaning (a sense, not a sign).
(e) expectation: rules that are nonzero numbers told locally about own walls can always be extended to patterns with ends, so moves commute = sharing. Fails when labels are summed over (tensor nets with more than the line on a wall; local checks): the vacuum of excluding ends has local commuting checks, so is a tensor net told locally, too.
(f) 'the row asks for exclusion' only fair with A1, A2, A3, A5 named; it is about this hardware. 
