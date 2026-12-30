# Audit: does half a unit at a line's end require that ends exclude each other? (9PJ sections 1, 3 to 8; 9CU; 9PJ in the living document)

Own answer was written first (own_verdict.md). Own code in own/, copies of saved scripts in rerun/.

## In one paragraph
The seam calculation is right for the hardware that the notes put in, and it is the known statement that a ring with an odd number of odd units is odd when turned over.
It is not true that a row ending in half a unit closes round three voxels "only if its ends exclude each other". One change of hardware reverses it: let the wall that carries a line carry a whole
unit of its own, tied to the units of both voxels. Then a ring of three has six units and not three, the row still ends in half a unit, walls and rule look the same from both sides, a film run backward and
all mirrors leave the vacuum as it is, and ends that SHARE places close every seam, while ends that exclude cancel three against three. Nothing in sections 1, 3 or 4 names "a wall holds nothing itself" as a condition.

## What I ran (own code)
1. orders.py, run1.py, run2.py: all orders round rings of 3, 4, 5 (S=1,2,3 on three; S=1,2 on four; S=1 on five; S=3 on four not done), bare, projected on the row's lowest states, and relaxed.
   Three voxels, even contacts, regular: S=1 six shares +-0.2126, plain 0, port all; S=2 plain all, port 0; S=3 like S=1. Lopsided with uneven strengths: plain leaves 0.0039 to 0.0083 (S=1).
   Grown together, S=1 and S=3: each order below 1e-15 with either rule. Rings of four: neither rule cancels (0.10 to 1.00). Ring of five S=1: plain 0, port 0.997.
2. parity.py, the whole point in one line: lowest state of a ring of three turned over: units on voxels only -1.0000 (gap 1.00); a unit on the walls too +1.0000 (gap 0.72). Four voxels: +1 both.
3. wallunit.py: one fixed local move, same for every wall, difference to itself read from the other side 0.0, film backwards ratio +1. Six orders: with the wall's unit all -2.6058, one sign.
   Without it, with the singlet's arrow along light's line: all six alike in each sense of light's line and opposite between the senses (the "arrow turned round with the charge" of the test note, section 8).
4. k4.py: vacuum over all even patterns on four voxels that all touch: with the wall's unit unchanged to 1e-31 under all 24 trades and under film backwards; without it the average over the 24 trades wipes out all four triangles and leaves the three squares.
5. star2.py: exchange on a star, plain moves: joint spin 0 comes back with minus, joint spin 1 with plus = sharing, with and without the wall's unit (signs clean, sizes not: my local move mixes the bound half in).
6. light28.py: such ends on Kelvin's net: price E, plain step 1, plain pair 1: level squared = E^2 - 2 E g(k), g at most 14. The vacuum holds down to E = 28 and there electron and positron, two states each, are light and alike, speed the same in all directions.
   So neither "the vacuum holds" nor "two states alike" nor "a matching positron" asks for exclusion. What such an end lacks is the measured magnet g = 2, and the measured exclusion itself.
7. kelvinpsg.py: arrows on walls on Kelvin's net (54 and 128 voxels), linear algebra over 0/1: a pattern exists which every shift, turn and mirror returns, up to one common reversal of all seams; none without that reversal. The common reversal equals a minus for every whole unit.
8. arg3.py: see (e). commute.py: see F6. ringsigns.py, corners.py: see (d). allseams.py: see F7.
sm_rings.py rerun: same output to the last character.

## The assumptions behind the seam's sign, and what each does when dropped
- A1 odd number of whole units on a voxel with a line, none without: with two or four units the result turns over (in the notes).
- A2 THE WALL HOLDS NOTHING OF ITS OWN: not named. Dropped: result turns over, items 2 to 4. (The wall's unit must be tied to its two neighbors. If it is handed over as an arrow across the wall, it has a head again and the six cancel, run2.txt.)
  Limit: with nothing but one kind of neutral end, a pair can then not be made on one single wall that is alike on both sides (two sharing halves that add to nought are odd when they trade). For an end and an opposite end it can. The electron and positron, or a neutrino with a distinct antineutrino, are fine; a neutrino that is its own opposite is not.
- A3 wall treats its sides alike, one move for all: named. Dropped: arrows; the published vacua.
- A4 one lowest state of the ring: true for the notes' rings (gap 0.81 to 1.0).
- A5 light's line round the ring does not matter: needs light's flux through the seam nought. Known to the authors (sections 4 and 7).
- A6 the two orders weigh alike: exact only for rows of 1987; else up to 2.4 in 100 is left and the seam's own shape picks a sense. Stated in 9CU, and in 9PJ through Q2090.

## Published vacua with half a unit
Triangular and kagome nets with resonating pairs: Wang and Vishwanath (cond-mat/0608129) call the loose halves bosonic, draw the pair as an oriented bond because it is antisymmetric, say the states preserve all symmetries and, for the triangular net,
"Because the two ansatz are both real, they directly respect T-symmetry". A mirror there comes with a factor i on each boson. So each triangle has a sense, the seam argument has nothing left to cancel, and a film run backward shows the same vacuum.
Closest of all is a paper that the result note cites itself: Li and others (arXiv 1312.3922), loops of WHOLE units on the kagome net (full of triangles), "Terminations of the loops always carry spin-1/2", gapped, Z2 order. That is a row vacuum of the notes' own kind on a net with odd rings.
Its state is told site by site, so by the note's own argument 6.3 its loose halves share (my inference; the page as I read it does not state the statistics). The note lists it as "close to the rest" and does not say that it is a case against "only if".
I read these through a page reader, not in full. Table 1 of 1505.03520: could not open; the abstract page has none.

## (c) Left or right
For the notes' own bare move (real, same strength on and off) a row without exclusion moves freely only if a step counts +i or -i; run backward i becomes -i, and no change of signs on voxels undoes that on a triangle. So "another vacuum" is right there (by hand).
It is not right for every vacuum in which a seam has a sense: with arrows on the pairs and real steps (their way 2, the published one) film backwards changes nothing.
Only the even loops settled (not treated in the note): with sides alike the odd rings then have a free common sign. Such a state is an even mixture of a pattern and its complete reversal, so not a third vacuum, unless the lines keep to walls without odd rings (by hand).

## (d) Every ring sign plus
Exists on every foam, for ends that exclude. Proof: describe the ends as fermions with two states and let a wall make the pair c+_i (n.sigma i sigma_y) c+_j. Trading i and j flips n, the table is symmetric, the fermions trade with minus: together unchanged. So no wall needs a side and every wall can have the number +1; the product round every seam is then plus.
Check: 18 corners of foams without order plus two regular ones, port rule with units in full rows: ring signs are of one piece for all eight closed patterns, and the four seams of a corner multiply to plus in all.
For ends that share (no unit on the wall) "plus" has no meaning: a seam has a sense there, not a sign.

## (e) The third argument of section 6, restated
"Let the vacuum be a sum over even patterns of lines, with an ordinary number (or a table of the halves, contracted with ordinary numbers) at each voxel that depends only on which of its own walls carry a line and on the halves there. Let an end be a change of the table at its own voxel only, let the state with two far ends not vanish,
and let a hop of one end carry a factor that does not depend on where the other is. Then the three hops of Levin and Wen in the two orders give the same labelled state with the same three factors. So the sign is plus."
That is a proof with those conditions; the note leaves out three: not vanishing, ordinary (not anticommuting) numbers, the end changes only its own voxel. It extends to tables that read any walls within a fixed distance.
Brute force agrees: on closed nets of 5 and 6 voxels the port-rule vacuum (64 and 1,024 even patterns) can NOT be written as a product of numbers at voxels that read their own walls, with any phases whatever.
But the closing sentence "A minus asks for a vacuum whose signs can not be told voxel by voxel" is wrong as it stands: give each seam a yes/no label that its three voxels can read, and sum over the labels. Then the same vacuum's sign is a product over pairs of seams that share a voxel (3,000 random words each on 5 and 6 voxels, no exception). 
That is the general case: any vacuum fixed by local checks that commute can be written as such a table (tensor network) with extra labels. So the argument covers "own walls and the halves on them" and nothing with labels on seams or corners. It closes one way and not the near ways in general.

## Faults
F1 high. Section 1 table "can close round three voxels only if its ends exclude each other"; 9CU heading "At every seam yes ... only if". False without "and walls hold nothing of their own, and have no head". Section 4 itself says "so this is no proof that it must be so".
F2 high. Section 6 end: "And it can not be left out (standard). Half a unit and a vacuum that holds ask for exclusion: Pauli 1940"; section 10 "an electron whose two states are alike asks for it". Pauli's theorem takes relativity as given; a foam at rest is not covered. Published vacua, item 6, and the authors' own output (plain and "heads" vacua hold for all patterns from 20 steps up: vacuum.txt, heads.txt) say otherwise.
F3 medium. Section 6.3 closing sentence, see (e). Section 10 "section 6 closes the nearest ways" leans on it.
F4 medium. Section 3's list of what is put in lacks "a wall holds nothing of its own". It decides the sign.
F5 medium. "What ends in half a turn excludes ... is nature's own rule" next to the table: true of nature, but the table shows it for this hardware only. With a unit on the walls the same table turns over.
F6 medium. Section 6.1 "all moves of lines commute" is not so: two moves over walls of one empty voxel in the two orders overlap by the cosine of the angle between the walls: 0.50, 0.00, -0.33, -1.00 at 60, 90, 109, 180 degrees. Section 5 uses just this cosine. The conclusion (three hops of ends compare with plus) stands, its reason does not.
F7 low. The table's "100 seams" were chosen with no angle over 85 degrees; the result note does not say so; 26 in 100 seams of foams without order are over. "Add" means only "are not bound to cancel": over all angles the share left goes down to 0.05 (two units), 0.03 (three), 0.01 (four, under a half on 58 in 100). For one unit it is never under 0.62, so the main line is safe.
F8 medium. Section 4 "The two ways out" is not the full list (wall units), and way 2 is told only as a bulge from pressure. It is the published standard vacuum, needs no bulge (the vacuum takes up the arrows itself), keeps film backwards, and on Kelvin's foam can keep all mirrors.

## Verified directly / only inferred / not checked: see the structured answer.
