# Circulating current as the (2,3) lock: a voxel's four ports do make his tetrahedron, turns are held only round open ports, and nothing yet picks two and three; the medium's own twist gives one and two

**Date:** 2026-12-24, 04:41Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level. Paper only: counts on fixed nets, stationary points of a fixed energy, levels of a ring of six, one zone sum, static sums.
No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_circulating-current-as-the-2-3-lock-four-ys-as-a-tetrahedron-of-ports-a-ring-of-voxels-and-three-docked-voxels-definitions-and-tests_prereg.md`
Prereg-commit: `887bbbee37e9aebce0e6d9bf0172f8744280fde6`

**Tags.** *Kind:* whole turns of a phase, and whole charges. *Where:* one voxel, a ring of six, four voxels. *How fast:* at rest.
*How strong:* full scale. *Depends on our net:* the tetrahedron needs four open ports; with three it is a triangle.
**Inputs, named as his ruling asks.** Planck's constant (it makes the turns whole and sets $h/e$), light's speed, the unit of charge, the electron's weight, the grain bound
$d<5\times10^{-28}$ m. **Dials:** the size of a port, a voxel's own cost of holding charge.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited. *Bookkeeping*: could not have failed.

---

## 1. The answers, in his order

| his question | answer |
|---|---|
| Can the ports form triangles where the voxels do not? | **Yes, he is right.** With four open ports, each voxel's four ports are the corners of a tetrahedron, joined across that voxel's own surface, and each corner is shared with one neighbor |
| Does a circulating current on it lock? | Only if each port is a hole in a lossless skin. Then whole turns round the ports are kept, and they add to nought. If the joins between ports can slip, nothing is held |
| Is that the (2,3)? | It may hold a two and a three, at seven times the cost of the cheapest set. Nothing found picks them |
| Does a phase imbalance start a current that stays? | **Yes, on a ring of six with the medium's half turn through it.** The offset picks the direction and the current stays when the offset goes. It is half a turn in all, not two and three |
| Can three uneven voxels dock through a fourth and balance? | They cancel to nothing, or come down to one unit. That is balancing, and it does not lock |

## 2. The lines

- Frozen (Q54): "the port net: with contacts as points, joined when they are on one voxel, the four-port net gives one tetrahedron to each voxel, each port in two of them, with no other loop shorter than six; our three-port net gives triangles that share corners; so his four Ys have a place, on the surface of one voxel with four open ports" **Holds** (bookkeeping). Four-port net: 512 voxels, 1024 ports, each port on two voxels; the first loops over several voxels have six. Our net: triangles, then ten.
- Frozen (Q55): "turns without holes: on four ports joined by six alike links of the sine law the whole turns round the four faces add to nought; the one held arrangement has all ports alike and no turn on any face; if a link likes its ends opposite instead, the least energy belongs to a family that runs on without a step, and nothing is held there either" **Holds** (bookkeeping). 20,000 settings of the ports add to nought to $5.7\times10^{-16}$; 400 searches for a least value all end at all alike, or, with opposite links, at one level.
- Frozen (Q56): "turns with holes: a voxel's four holes carry whole numbers that add to nought, three of them free; a two and a three can be among them, but with alike holes they cost seven times the cheapest set at the least, and nothing in the count prefers them; one trapped turn at one voxel weighs more than 10^14 electrons" **Holds**, the weight only for a lossless skin.
- Frozen (Q57): "a ring: a toroidal and a poloidal number together need a closed ring, and the shortest has six voxels; one voxel with its ports not joined to each other has no such pair; on the ring ten pairs of smaller numbers cost less than (2,3) whatever the two inductances are" **Holds** (bookkeeping), for two stores that share nothing. See section 5 for shared ones.
- Frozen (Q58): "circulation from the background: with half a turn through it, a ring of six closed off from the net has a lowest level that comes as a pair, one turning each way with half a turn in all, at minus root three hops; a phase offset across one port picks one of the two, and when the offset is taken away that circulation stays; a whole number of turns such as two or three is not among the allowed ones for a charge that rides this background" **Holds.** Levels to 1e-12; the current left after the offset is one sixth of a hop at every contact, one way or the other.
- Frozen (Q59): "three docked voxels: with whole charges up to three in size on three neighbors of a voxel and on the voxel itself, every set that adds to nought costs more than none, and every set that adds to one costs more than a single unit alone; so balancing binds them only in the sense that they come down to nothing or to one unit, and it does not lock" **Holds; its second half was open.** With a voxel's own cost at nought a single unit costs 0.224 and the least other set that adds to one 0.391, in $e^2/C$; the least that adds to nought 0.250.

Five of the six are bookkeeping or textbook once seen, as the test note said. The open half of Q59 held.

## 3. The corrected circuit

Drawing: `research/2026-12-23_spherical-voxel-working-scripts/turns/circuit.svg`. The first drawing he was shown
had a capacitor beside a saturating contact on each of the six links. That does not match this medium, and my own wording in the test note was not
right either. There are three drawings of the one voxel, and they answer different questions.

1. **For charge, a Y with four arms.** The voxel is the neutral point. Each arm is one port: a capacitor beside a contact that levels off. On the four-port net the capacitor is
   $(4/\sqrt3)\,\varepsilon_0 d$ = $1.02\times10^{-38}$ F and the ring of six threads $(4/\sqrt3)\,\mu_0 d$ = $1.45\times10^{-33}$ H, which gives 376.73 ohms.
2. **Seen from its ports, the same voxel is his tetrahedron.** *Standard:* the star-to-mesh change of power engineering. A Y of four alike arms with no charge held at its neutral is, for small
   signals, exactly a tetrahedron of six links, each with a quarter of one arm's capacitor: $2.56\times10^{-39}$ F. For three arms it is the usual Y to delta, with a third. So "a delta made
   of Ys" and "a Y" are two drawings of one thing. The one thing the tetrahedron leaves out is the neutral, and the neutral is the charge.
3. **For trapped turns, six strips of skin with four windows.** The windows are the ports. This adds something the model does not have: a lossless skin across each voxel. So far a voxel is one
   point. The strip's value, about $7.9\times10^{-35}$ H for a port a quarter of a diameter in radius, is an estimate.

## 4. What was found

**The place (Q54).** On the four-port net a port joins six others, three on each side. Every loop of ports shorter than six lies on one voxel; the next are the six-rings of the net. On our
three-port net each voxel gives one triangle, and the next loops have ten. *Standard:* corner-sharing tetrahedra, the arrangement of pyrochlore magnets.

**Turns without holes are not held (Q55).** With links of the sine law the energy of four ports is less a constant the square of the sum of four arrows. The one low point is all alike. If the links like their ends
opposite, which is what half a turn through every face does, there is a whole family of least states and one runs into the next at no cost.

**Turns with holes (Q56).** Four whole numbers that add to nought. The cost goes as the sum of their squares, for four alike ports.

| set, in any order and sign | relative cost |
|---|---|
| 1, 1, 0, 0 | 2 |
| 1, 1, 1, 1 | 4 |
| 2, 1, 1, 0 | 6 |
| 3, 2, 1, 0: the least with a two and a three | 14 |

With the unit $h/e$ in a lossless skin, the cheapest weighs $3.3\times10^{17}$ to $1.7\times10^{18}$ electrons for ports from half to a tenth of a diameter in radius. If the skin gives way first, the turn slips and is not kept.
Nothing in the count singles out one voxel: any voxel would do.

**A ring (Q57).** Both ways round exist only on a closed ring of voxels. With two separate stores, ten smaller pairs always cost less than (2,3).

**A current that stays (Q58).** Half a turn through the ring makes standing still impossible: the lowest level is a pair, half a turn one way or the other, at $-\sqrt3$ hops. An offset of 0.3 radian across one port splits
the pair by 0.10 hop and picks one. When it is taken away that current remains, the same at every contact. This is the first circulation on this branch that the medium itself asks for.
Its limits, *added after*:
- It is a grain-sized current: its moment is one third of $ecd$, $8.6\times10^{-16}$ of a Bohr magneton. It is not the electron's magnetism.
- It is kept only on an even ring. One voxel's level out by 0.1 hop splits the pair by 0.032 hop, and the current then swaps back and forth. The level ripple between alternate voxels does not
  split it.
- It is a ring cut off from the net.

**Docking (Q59).** 2,401 sets of whole charges were compared, with a voxel's own cost put at nought, at one and at a hundred units. Two opposite charges on touching voxels do attract, by 0.198 $e^2/C$, but the
cheapest thing they can do is cancel. *Added after,* the balanced case he may have in mind: three voxels a third of a turn apart in phase send no current into the fourth, as in a balanced Y. Nothing holds them there,
because a star has no loop; it is not a low point (stiffness -1/2, -1/2 and +1).

## 5. What would pick two and three (added after; *mine*)

These were not fixed beforehand. They say what a reason would have to look like.

- **Mutual coupling.** Treat the long way and the short way round a ring as two windings. If they share flux, the cheapest pair can be (2,3) after all. It needs a coupling of at least
  $\sqrt{27/28}$ = 0.9820, with a store for the short way 3/7 of the long way's. Below that a smaller pair always wins. The sign of the coupling is a hand. On the
  four-port net a plain ring of six is its own mirror image, so its coupling is nought. Only the twist at the contacts has a hand.
- **The medium's own twist asks for one and two.** A line laid on the surface of a ring of six, turned by the twist at each contact and going straight across each voxel, closes after one trip the long way and
  goes round the tube exactly 2 times. A quarter turn at each contact would close after two trips with exactly 3 turns, which is a (2,3). But the rings of the background close at a third of a
  turn, not a quarter, and a quarter turn is not a step that four fixed ports allow. So the form comes out as (1,2). This is a pitch, not a lock.
- **A knotted line.** A (2,3) line is the simplest true knot, and a line with a one in its pair slips into a plain loop. That is a real reason against the smaller pairs, but for a *line* that cannot
  pass through itself. For whole numbers kept on a skin it does no work: (1,1) is kept just as well as (2,3). And a line with a pull along it tightens to the grain.

## 6. A lead for the last result

The last result left a voxel with four locked ports, which catches a charge, and nothing that keeps the ports locked. *Standard:* a contact between two skins passes no net current when the phase
makes a different whole number of turns on its two sides, because the push averages out round the rim. If that applies here, trapped turns at all four ports, at the least one each way at two and two, would keep
all four shut, and the turns are whole and add to nought. That would join his trapped current to the lock. It is **not worked**: whether the turns differ on the two sides, what it costs, and whether
the charge stays caught are open. The weight would still be the grain's.

## 7. What is not shown

A lossless skin on a voxel. Whether the ring's current survives inside the open net. Any reason for two and three.

## 8. Sources

- `research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md`:72: "| contact cost $J(1-\cos b)$ | Josephson element across the contact, in parallel with its capacitor"
- `research/2026-12-24_a-twist-at-every-contact-makes-the-background-on-diamond-and-the-closing-of-the-rings-holds-it-with-no-feed-a-one-way-turning-cannot-be-paid-for-by-the-expansion-not-on-our-net_result.md`:63: "| diamond | 6 | 120° | reversed | 44.5° to 191.3° |"
- `research/2026-12-24_with-four-fixed-ports-the-voxels-lock-in-step-and-a-two-and-a-three-come-out-of-the-steps-but-no-finite-pattern-of-seats-is-held_result.md`:26: "- A two and a three do come out. A whole turn made of equal steps is two half turns or three third turns"
- `research/2026-12-24_one-port-locked-to-one-neighbor-holds-no-charge-and-is-not-the-electron-a-voxel-with-all-four-ports-locked-does-catch-one_result.md`:26: "| What conserves it? | nothing: it can be opened by degrees and no level crosses | nothing found |"

