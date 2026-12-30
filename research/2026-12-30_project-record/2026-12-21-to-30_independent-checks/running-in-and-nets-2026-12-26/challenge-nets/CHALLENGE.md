# Challenge of the check of "nets" (Q970, Q971, Q972, Q979, Q980)

Own scripts and their purpose, in own/: shells.py (130 stars), wilson.py, wilson2.py, mirror.py, mirror2.py (electron's halves on wires, sign of each level's weight, two ways), posture.py (the 1.96), five.py (four ports + own beat), fifth.py (another five-wire net), other.py (light on 12 wires, sizes, long ties), spins.py, lightfoam.py, proofcheck.py. Copies and reruns in rerun/. nl_groups, nl_five, nl_forward come out letter for letter. Nothing stepped in time.

## ANSWER: upheld
- Proof redone. (1)+(2): the symmetry that carries the own wire to wire e carries "every cell has +t and -t" to "every cell has +e and -e". So all cells have one star; connected and locally finite, so one plain lattice. (4): r_f e = e - c f lies in the lattice, c = 2 cos(angle). c f in the lattice makes c rational, a rational c with a finite mirror group is 0, +-1, +-2. So a root system with one length, equal parts, rank 4: 8, 12, 20, 24. (5) drops 12.
- Sharper test than the checker's six stars: all orbits of wires on the six lattices, 130 stars. 24 have their own mirror (8, 12, 20, 24 wires only), growth 0 to 1e-16. 106 have none, and every one of the 106 has growth at kb = 0.3 and 0.6 (smallest 1.6e-7 and 5.2e-6, 288 wires).
- Enough for plain waves and light: the mirror through a layer meets only own wires, each mirrored on itself, and triangles (own wire + a point of the layer), each mirrored on itself. So the mirror test passes for both. Levels real and weights over nought by numbers too.
- Demand (2) carries more than it seems. The note's own four-port net does not meet it (each cell has its last OR its next beat). Weaker demand "one of the two, and the mirror through the middle of each wire": then any two wires of a cell must have inner product <= 0 (else a mirror passes through the cell and gives it both). At most 8 such directions fit in four directions, so 10 (of 20) and 12 (of 24) are impossible; 4 gives a finite cube; 6 gives honeycomb times honeycomb, with two numbers for light. So the list stays. Chains of just three beats not worked.
- No demand at all on the own beat: see NEW-2.
- To be added: mixing wires do not save the electron on 20 and 24 either (F1).

## F1: partly
- There in those words. But "How fast: slow waves, unless said" is in the tags, and section 4 says "its books close for the simplest electron only up to 1.96 beats of a layer" and "for light, yes". So the note does own to trouble with the electron.
- Bare wires: 72 zeros = 28 even + 32 at 2:1 + 12 at 3:1, by hand and by numbers. Half of all levels complex. Upheld.
- "Wires that mix the halves cure that": REFUTED. With mixing r = 1 all levels are real, but one level of EVERY wave has weight under nought: from 2.58 a beat (24 wires), 2.69 (20 wires). Second way, mirror test by direct sums: 300 of 300 waves fail on 24 and on 20, 0 of 300 on 8. Eight other or equal values of r from 0.3 to 4: all fail on 20 and 24. The checker looked only at whether levels are real.
- The top speed itself needs no setting under either law (symmetry). Weight nought does, and the living document says so (question 254, "whose lightness then has to be set by hand").

## F2: partly
- The sentence with all three nets and the size is a paraphrase. The note says slow waves (tags; section 6), gives 5.4e-30 and 1.3e-32 m for 24 wires, and calls the size open.
- Missing: that its own input size breaks that limit (by 6.5 and 2,700 times), and any size for 8 and 20.
- kb = 0.0532. Half against plain wave: 6.9e-4 (8), 1.9e-4 (20), 4.9e-8 (24). Published: differences of top speeds bounded at the 1e-21 level (Gagnon and Moore, abstract read).

## F3: partly
- Section 2's table row: any wire yes, mirror yes, light 2. With all smallest loops alike a/b = 1/6 and light splits into 0.41 and 2.45. So "can not tell -> one top speed" is false, and "only on Z4, A4, D4 among the irreducible" is false (A2+A2 has both).
- Disclosed: test note section 6 defines it with one number for light; section 2 calls a set number "by hand" and says light needs a setting there; 9DT says "or give light a second number".

## F4: upheld, low
- Misses of light at k = 1e-4: 2.9e-3, 7.0e-4, 1.3e-4, 1.2e-4. nl_verdicts tests 4e-3. The table prints 0.4985 but no word on the line's 1e-4.
- Cause: in foam 1 another wave nearly stands still (phase 9.3e-5, as slow as the probe). Ten times slower: 8.2e-5, a hundred times: 7.6e-6. The shares are right.

## F5: partly, low
- Whole net: law is 25 = f(p) f(-p), even, first uneven power 4. At one voxel alone (120 turns of the five ports) a cube stays the same, so 3 is right there. For waves it is 4.

## F6: upheld, low
- Cube lines: 0.667, 0.577, 0.608 and 0.816, 0.577, 0.707. On strewn foams of 24: spin 3/2 0.594 to 0.607, spin 2 0.654 to 0.680; of 200: 0.599 to 0.602, 0.665 to 0.671. Spin 1/2 and 1 exact on each.

## F7: partly, low
- Table head says "nearest wires", section 11 says the six kinds are taken from print. Also a net with two kinds of places and the 120 directions were looked at, so "only six plain lattices" is not quite so. Not flagged: other shells, other nets with several cells.

## F8: upheld, low
- Bare law: nearest, face, body ties 0, first is two steps, -0.1375 (as a number, not as a share of a neighbor's).

## NE-C1: upheld. NE-C2: partly
- NE-C2: growth is real and the direction matters, both already in the note. Roots at +k: +-0.09995 + 2.69e-5 i, at -k: +-0.09995 - 2.69e-5 i. A real wave is made of +k and -k, so half of it grows whichever way it runs along the port. "One the other way fades" holds for a one-sided wave only.
- Light on that net: field on a six-ring = A ^ u ^ 1, so its law is exactly 25 - f(p) f(-p), three times, as for a plain wave (checked at complex p). Same growth, exactly.

## NEXT: partly
1 right. 2 right. 3: mixing wires fail as well; and Q973 is not on wires at all (NEW-3). 4 right for that net, now exact; "every choice that keeps an own wire" is five equal choices. 5 right.

## New
- NEW-1 (low): 1.96 beats a layer belongs to time laid along a cube axis, where NO voxel has an own wire. The note uses it for the net with own beats. There, same electron: 1.71 a layer (2.41 a cube edge). Every wave has a faulty level in both.
- NEW-2 (low): corners and edges of the filling by omnitruncated 5-cells: 5 wires a cell, all alike, mirror square to each, light one number, nothing grows (1e-15 up to kb = 0.6), speeds alike for slow waves. It passes every column of the note's table. What keeps it out: at any one time direction 60 of 120 cells have no own wire. So the demand has to be said.
- NEW-3 (medium): Q973's halves run in smooth space. beats.py: g = i G_t + s sigma.G with G = 2 pi H, straight in the wave number, pattern as 313 waves. "All halves at one pace to 1e-15" is then symmetry of the pattern. On 24 wires no law tried keeps the electron's books. So "pays two debts of three" is shown for light and plain waves on the net, and for halves only off it.

Not checked: Q974 to Q978, Q981, Q982, cosmic-ray sizes of 9PD, Dade's list. Celmaster and Krausz: abstract only, through a summary; it agrees with F1's bare case.
