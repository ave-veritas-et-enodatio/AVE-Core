# Does a voxel with four ports force three partners for the electron, and so thirds? One line to a contact, lines that let go only all together, and a lone end that needs an empty port. Definitions and tests

**Date:** 2026-12-25, 15:17Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Seven lines, Q772 to Q778. **None is worked by script at this commit. Four of them, Q772 to Q775, are counting or formulas I have by head and could hardly fail. The risk is in Q776, Q777 and Q778.** Paper only: lists of what a voxel may do, averages on the endless net, and exact products of small layers. No engine, nothing stepped in time, no drawing by chance, no file on `main` edited, no claim minted.

**Tags.** *Kind:* lines on contacts, their ends, and what a voxel may do with them. *Where:* bulk, alike at every voxel; one voxel, and layers of up to four. *How fast:* at rest; pictures are counted, nothing moves. *How strong:* large signal; a contact is empty or full. *Depends on our net:* the counts hold on any net with that many ports; the layers are those of the four-port net, *Grant's* working assumption.
**Inputs, named as Grant's ruling asks.** Planck's constant, which makes a line whole. For section 7 also the measured strengths of the three forces, carried to the scale where they meet.
**Put in by hand:** the four rules of section 3 and one weight.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Counting*, *arithmetic*: could hardly fail.

---

## 1. Why this step, and by whose choice

It is the second half of the question *Grant* said yes to on 2026-12-24, 23:41Z: does anything force thirds? *How to go at it is my pick,* and Grant can redirect it.

Section 9GD of the living document says what an electron is in this picture: the loose end of one line on one of four strands, with the quarks on the other three. Then a quark has a third of the electron's charge. But the four was put in, and "Why four?" was left open. Section 9HB found that the electron needs at least three partners. It also says: "Five and seven would do as well." So nothing yet forces the three.

*Grant* has said three things that fit together here:

- typed 2026-12-25, 00:00Z: "If it’s perfectly collimated flux because that’s all that can fit…"
- typed 2026-12-24, 10:23Z: "3 ports map to 1? Like Kirchhoff current law"
- spoken 2026-12-24, 04:46Z, of a voxel at the center of a lock: "all four ports blocked", each by one of four neighbors, "or something along those lines"

**I read the first as: one line fills a port.** That is my reading and not Grant's ruling. This note asks what follows from it for the electron.

## 2. The idea, by head

**From above.** One round of the weak push takes one left-handed wave from every strand at once (*standard*, 't Hooft 1976). Each of those waves is the end of a line. So the lines of all strands have to be able to end together and leave nothing. If that happens on one voxel, and a port has room for one line, there can be no more strands than ports.

**From below.** Section 9HB: the number of strands has to be even, or spin and label cannot add to nought; and it has to be four or more, or a plain term can take the electron's left half away and the electron is not light.

**With four ports the two bounds meet.** Four strands, three partners, thirds.

**What it would say of the electron.** An electron is the loose end of one of four lines that a single voxel can tie together. The other three are the lines of a proton's three quarks. That is *Grant's* three to one, by Kirchhoff's law. A second thing follows from the same rules. Where all four ports are taken, no lone electron can be: **its voxel always has an empty port.**

**The danger.** One line to a contact might leave no room for an electron at all. If lines are rare, an electron hangs on its own line and is tied to whatever sits at the other end. If every contact is taken, it hangs on a string of empty ports. Between the two there has to be a range where it runs free, with a field like Coulomb's. That has to be worked, on this net.

## 3. Definitions, and the four rules put in

- **Contact, port, line, strand:** as in section 9GD. A line carries one whole unit and has a direction. There are $N$ strands, and a voxel has $z$ ports.
- **Rule 1.** A contact holds nothing, or one line of one strand.
- **Rule 2.** A line passes through a voxel, or it ends there.
- **Rule 3.** An electron or a quark is the end of a line, with its spin and label on it, and nothing besides. So a voxel holds no more ends than it has ports, and an end always has its line.
- **Rule 4.** Lines end without leaving an electron or a quark behind only if one line of every strand ends on the same voxel, all coming in or all going out. That is a **node**. Four lines come in and none goes out.
- **Empty port:** a port whose contact holds no line.
- **Picture:** one way to lay lines on all contacts that every voxel allows.
- **Weight $x$:** each picture counts with one factor $x$ for every contact that is taken. So $x$ is how readily a contact takes a line, for each strand and direction, against staying empty. Counting pictures like this is exact for the lowest state of one special medium, in which every picture that a move can reach has its weighted share (*standard*, Rokhsar and Kivelson 1988). It can say whether an end is tied. It cannot give the strength of its push or light's speed.
- **Cost of a flow:** the net is cut into layers. Lead one line through all layers and nowhere back. The number of pictures falls by a factor $e^{-\tau}$ for each layer. If the line is a string with a tension, $\tau$ stays the same when the layer is made larger. If the line spreads out over the layer, as Coulomb's field does, $\tau$ falls as one over the number of voxels in the layer, and $\tau$ times that number stays the same.
- **Free, tied:** an end is free where $\tau$ times the number of voxels stays the same, and tied where $\tau$ does.

## 4. How each is worked

- **One voxel (Q772, Q773, Q774):** every way to fill its ports is written down and kept if the rules allow it. $z$ and $N$ run from 2 to 8.
- **Averages (Q775):** each contact is taken to feel only the average of the net beyond it, as on a net without rings. That gives closed formulas.
- **Layers (Q776, Q777, Q778):** the four-port net is cut along one of its three even directions, where each voxel has two ports down and two up. Layers have 1, 2 or 4 voxels and close on themselves sideways. With four voxels a cut crosses eight contacts and has $9^8$, 43 million, states. One layer after another is multiplied on until the factor per layer stands still. Flows that differ by one whole node, one line of every strand, count as the same flow. The product is checked on a small closed block against a full listing.

## 5. The lines, fixed before any is worked by script

- Q772: "one voxel listed with at most one line a contact: lines of all N strands can end together there and leave nothing behind just when N is no more than the number of ports z, for z and N from 2 to 8; with N above z no voxel changes the total number of lines, so every strand keeps a light of its own; four strands on four ports have 265 states, 48 of them nodes and 216 with every port taken"
- Q773: "with section 9HB's two rules for the electron, an even number of strands and at least four: two and three ports allow no number of strands, four and five ports allow four only, and six ports four or six; so on four ports the electron has exactly three partners, and if they are alike their charges are 2/3 and -1/3"
- Q774: "a voxel with one end on it has one or three empty ports in every one of its states, and a voxel with no end or with two ends has none, two or four; so with every contact taken no end can be alone on its voxel, while ends two by two can"
- Q775: "by averages on the endless four-port net a lone end runs free where a taken contact weighs between 1/3 and 8/9 of an empty one, for each strand and direction; 23, 58 and 85 per cent of the contacts are taken at 0.4, 0.6 and 0.8"
- Q776: "exactly, by layers of 2 and of 4 voxels: at the weights 0.5, 0.6 and 0.7 the cost of one line times the number of voxels agrees to 15 per cent, so a lone end's field spreads as Coulomb's; at 0.2 the same product grows by more than 1.5, so there its line ties it"
- Q777: "the edges by the usual rule, where cost times voxels grows by the root of two from 2 to 4 voxels: a lone end is let go at a weight between 0.30 and 0.42 and is tied again, by strings of empty ports, at one between 0.78 and 1.05; and at 1.5 two ends together still run free, their cost times voxels agreeing to 15 per cent"
- Q778: "thirds in the field itself: at the weight 0.6 and 4 voxels a layer one line costs 3/8 of what a line with another strand's line against it costs, to 5 per cent, so an end on another strand feels a third of the push, the other way; with nodes taken out of the list it is 1/2 to 5 per cent, and the other strand feels nothing"

## 6. What would count as what

- **If Q776 fails, the idea falls.** Then one line to a contact leaves an electron no place to run free on this net, and thirds cannot come from it.
- **If Q776 holds,** the four rules make a medium in which an electron can live, and in which four ports leave it exactly three partners. *That is a reason for thirds under four rules put in, and not a proof.*
- **If Q777 fails** and Q776 holds, only my edges are off.
- **If Q778 fails,** the thirds are not in the field as I think, and section 2 is wrong about what a node does.
- **To be reported and not tested:** how often the vacuum's own lines meet in a node, and how many contacts are empty.

## 7. Known before this note was fixed, and what speaks against the idea already

**Known by head:** Q772 to Q775. *Expected from published work:* with every contact taken and four different lines at every voxel, a net like this is in a free phase, "as we confirm via simulation" (section 8, 2012). My list has more in it: empty contacts and lines that pass.

**What speaks against it, before any of it is worked:**

- **The branch counts many lines on a contact, not one.** Section 9FD: light at 1/137 "asks for at least 41 lanes on a contact of the cubic net, 50 on the four-port net", unless a further part takes some of light's store away. With $k$ lines to a contact the bound is $4k$ strands, and with 50 there is none. So thirds by this road and 1/137 by that one pull against each other.
- **It pushes too hard as it comes.** A net of this make with one kind of line has a push of 1/10 between two ends (section 8, 2021). Four strands that meet the other forces at $5\times10^{13}$ GeV with the measured strength, 1/38.6 (section 9GE), need 0.0097 for the part that leaves the strands alone (*arithmetic*: 3/8 of it). That is ten times less. One dial can do it: "we can tune" it over the whole range, as that paper says. It is one more number set by hand.
- **A node can end a proton together with an electron.** Section 9HB: among the light waves it has to be $10^8$ times weaker than comes naturally, or voxels have to be closer than $5.4\times10^{-32}$ m.
- **Rule 3 can be doubted.** If an end may sit on a node without a line, more strands than ports are possible, with $N-z$ ends left sitting there.
- **The even count** is a rule for each family by itself only as long as the number of families is odd (*standard*; section 8, 1995). There are three.

**What it cannot show.** That a contact has room for one line only. Why there are strands, labels and half units of spin. Why the partners are alike. The electron's weight. What the medium's moves are, and so how strong anything is.

## 8. Sources

From the branch:

- `research/2026-12-25_can-the-boundary-between-voxel-and-gap-carry-thirds-as-a-twist-a-slip-a-corner-or-a-knot-and-does-anything-force-a-three-definitions-and-tests_prereg.md`:20: "If it’s perfectly collimated flux because that’s all that can fit…"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:447: "3 ports map to 1? Like Kirchhoff current law"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2844: "From having all four ports blocked, and that is from four neighbors"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4941: "Why four?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:5292: "Five and seven would do as well."
- `research/2026-12-25_the-weak-push-takes-hold-of-a-label-on-a-strand-and-not-of-a-hand-every-left-half-then-brings-a-twin-and-a-node-that-could-hide-the-twins-asks-for-quarks-beside-the-electron-three-strands-at-the-least_result.md`:92: "Label and spin can only add to nought among an even number of waves."
- `research/2026-12-25_the-weak-push-takes-hold-of-a-label-on-a-strand-and-not-of-a-hand-every-left-half-then-brings-a-twin-and-a-node-that-could-hide-the-twins-asks-for-quarks-beside-the-electron-three-strands-at-the-least_result.md`:93: "Then a small term may join the electron's left half to the proton's and take both away."
- `research/2026-12-25_several-lines-on-every-contact-leave-one-light-electron-one-over-137-asks-for-some-forty-to-sixty-lanes-and-with-only-two-a-second-electron-wave-comes-close_result.md`:21: "1/137 asks for at least 41 lanes on a contact of the cubic net, 50 on the four-port net and 64 on the three-port net"
- `research/2026-12-25_an-electrons-charge-is-a-voltage-above-the-vacuums-own-ground-and-that-ground-sets-an-electron-free-the-mediums-own-ends-hold-all-four-strands-equally-and-cannot-make-the-ground-by-themselves_result.md`:74: "The start is the strength where the strengths meet, 1/38.6 at"

Published, looked up for this note:

- Four kinds of line on a net with four ports, every contact taken, all four different at every voxel, 2012: "the long wavelength description now involves three independent gauge fields as we confirm via simulation": <https://arxiv.org/abs/1204.3646>
- The strength in a net with one line a contact and one kind of line, 2021; 1/10 as it comes, and "we can tune αQSI over the entire range of fine structure constants allowed by a deconfined QED": <https://arxiv.org/abs/2009.04499>
- Counting pictures as a lowest state, on the net of a four-port crystal, 2004: "an equal-weight superposition of all possible dimer coverings of the lattice": <https://arxiv.org/abs/cond-mat/0305401>
- Lines of N strands that end together, put on a contact with room for more than one line, 1997; without such an end "is also invariant under the extra U(1) gauge transformations", one light too many: <https://arxiv.org/abs/hep-th/9704106>
- Any odd number of colors passes the rules of the *standard* theory, 1995: "For odd $N_{gen.}$ , this implies that $N_c$ is odd": <https://arxiv.org/abs/hep-ph/9512430>

*Standard, from memory:* 't Hooft on what one round of the weak push takes, 1976; Witten on the even count, 1982; Rokhsar and Kivelson, 1988; the rule for edges from two sizes.
