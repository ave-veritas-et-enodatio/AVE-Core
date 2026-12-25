# Are light's field lines the pointer? Whole lines on a voxel's four ports, what holds them, and whether a voxel settles on the minus by itself. Definitions and tests

**Date:** 2026-12-25, 18:10Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, Q1800 to Q1807. **None is worked at this commit; section 5 says what is known by hand, by a small script or by head.** Paper only: signs in whole numbers, and lowest levels of small fixed pieces. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* charges that hop from voxel to voxel, and field lines on the contacts. An electron is the end of a line. *Where:* the rules are local, on a voxel and at a contact; the lines belong to the contacts and are shared by the two voxels at their ends. *How fast:* at rest. *How strong:* large signal. *Depends on our net:* yes. It uses four ports at fixed places, and rings of six voxels.
**Inputs, named as Grant's ruling asks.** Planck's constant: it makes lines come in whole numbers, and it turns strengths into rates. The speed of light, and 1/137.
**Working choices of *Grant* that it rests on, all of 2026-12-25:** an electron is the end of a field line (16:59Z); a port has several lanes with room for one line each (16:28Z); no voxel has a state of its own, only the whole vacuum has one (15:55Z, a working assumption).
**Put in by hand:** four alike ports; charges, and that no two share a place; two patterns, and half a unit of turning on each charge; that two charges on one voxel count minus if they change places there; the store at its balance of 4, the hop, and the swap of 1.5 hops. **New here:** that the sign with which a crossing counts may depend on the lines at the voxel. **Not put in any more:** a pointer, what holds it still between crossings, and what lets it slip.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*, *by head*: worked without a script, on paper or roughly. Energies are counted in plain hops. If the electron's top speed is that of light, one hop is $\hbar c/2d$, with $d$ the length of a contact.

---

## 1. What was asked

The coordinator, another Claude, picked this step at 17:24Z on 2026-12-25. It was the option I had recommended: "Ask if field lines are the pointer". It is not *Grant's* choice, and *Grant* can redirect it. It follows from what *Grant* chose at 16:59Z the same day: an electron is "The end of a field line".

In section 9CJ of the living document each voxel has a pointer that stands at one of its four ports and clicks when a charge crosses. That makes electrons exclude each other. In section 9CK the pointer needed three more things: something that holds it still between crossings, something that lets it slip a little, and a grip between two pointers at the same contact. All of that is put in by hand. And half of every pointer is left over.

But if an electron is the end of a line, something at a voxel's ports changes at every crossing anyway: the electron drags its line along. **So the question is whether the lines can do the pointer's job.** Then nothing would have to be added to a voxel, and what holds the lines, and lets them go, would be light.

## 2. The picture

- **Lines.** On every contact runs a whole number of field lines, one way or the other. What *Kirchhoff* said of currents holds for them: as many lines begin at a voxel as it has charge, counted from the balance. So the number on a contact can change in two ways only. A charge crosses it. Or a closed ring of lines comes or goes, and that is what light's own ring currents do.
- **The rule for the sign.** Put the four ports of a voxel in any order. A crossing counts minus if the lines at the ports that come before it are odd in number, all together. Then two crossings by two different ports count opposite in the two orders. If two electrons change places by way of a voxel, their lines are left as they were, and the whole counts minus. *This is published* (section 8). It is the rule of section 9CA, "one full twist in a line counts minus", laid flat on a voxel with four ports.
- **What would take the place of what.** The pointer: which of the lines are odd in number. What holds it still: *Kirchhoff's* law. What lets it slip: light's ring currents. The grip: light's magnetic energy.

## 3. How strongly light holds the lines (*by hand*)

- With $n$ lines on it a contact costs $\frac{U}{2} n^2$. A ring of six voxels through which the phase $\varphi$ is linked costs $K(1 - \cos\varphi)$. On four ports both follow from the speed of light $c$ and from $e^2 = 4\pi/137$: $U = 0.433\, e^2\, \hbar c/d$ and $K = 0.433\, (\hbar c/d) / e^2$.
- That is $U = 0.079$ hop and $K = 9.4$ hops. Half a turn through a ring of six costs $2K$, some 19 hops.
- So the two dials of section 9CK, grip and drift, are no dials here. Both are 1/137. Drift over grip had to stay below 0.078 there. The nearest thing here is $U/K = e^4 = 0.0084$ (*mine*, a likeness and not the same quantity). Light on this very net is known to run freely at more than ten times 1/137 as well (*published*, section 8).

## 4. What is worked

- **One voxel** (Q1800, Q1807): all ways in which its lines can stand, as whole matrices.
- **The closed block of four voxels and eight contacts** (Q1801), lines counted odd or even.
- **A cage of ten voxels** (Q1802, Q1803): four rings of six, twelve contacts, and sixteen more that lead out. It is the smallest piece of our net in which a ring current can go round something. Here the lines are whole numbers, with their real strengths $U$ and $K$. The charges that balance the moving ones sit still on two of its voxels. The moving ones make plain hops only, at most one on a voxel.
- **One voxel with its four neighbors and ten charges** (Q1804 to Q1806), as in sections 9CH to 9CJ, at a store of 4 and a swap of 1.5. Each of the four contacts holds lines, and they say how many charges the neighbor has. A crossing may count with any phase, and there is one free phase for each port and each way in which the lines at the middle voxel can stand. Going downhill as in section 9CJ: the state settles, then each phase takes the value that is best for this state, and so on.

## 5. Known before this note was fixed

- **By hand:** that two crossings count opposite under the rule; Q1800, Q1801 and Q1807; that light alone cannot tell (first part of Q1803), also from section 9CA; that without the sign in light's ring currents a line end can cross freely by the first and the last port in the order only, which leaves it on short paths of three voxels in the cage, at $-\sqrt2$ in place of $-\sqrt6$ hops.
- **From section 9CJ:** the level of the star without a rule lies 0.754 hop above that of charges that exclude, and with a phase for each port and each number of charges 0.306. Q1804 asks for more than that and for less than a pointer: phases that know all four lines, but nothing that can point.
- **By a small script, today:** is there a rule that treats the four ports exactly alike, with no order among them? Each crossing would read the lines at the other three ports only. There is one, but only for a voxel that is a left hand or a right hand, and only for at most one charge more or less than the balance. For two charges more or less, which the voxel of section 9CH needs, there is none. So the rule has to be alike up to names: turn the voxel, and some ways in which the lines can stand get another sign, which nobody can see.
- **From sections 9FB and 9FD:** at 1/137 the number of lines on a contact of the endless net jitters by about three either way, and that asks for some 50 lanes.
- **By head:** the jitter on the cage, near 2.

## 6. The lines, fixed before any is worked

- Q1800: "the pointer is in the lines: counted odd or even, the sixteen ways in which lines can stand at the four ports of one voxel are, for names that can be given once and for all, the pointer of section 9CJ of a right-handed voxel and that of a left-handed one, each once, and a crossing by any port does to them what the click does, to 1e-12; this holds for every order of the ports"
- Q1801: "nothing is left over: on the closed block of 4 with lines counted odd or even, two charges with room for one on a voxel have all 192 levels of charges that exclude each other over the 32 patterns of half turns, each exactly once, to 1e-10 hop, and eight charges on the voxel of section 9CH have the lowest level -42.332021 to 1e-6 hop"
- Q1802: "sharp though the lines jitter: on the cage with light at its real strength the number of lines on a contact jitters by 1.5 to 2.5 either way, and yet two plain line ends under the rule have the lowest level of two charges that exclude each other beside the same light, to 1e-7 hop; and light changes the distance between this level and that of two plain ends without the rule by less than 15 per cent"
- Q1803: "light does not notice, but it has to take part: with the rule in its ring currents light alone has the same levels on the cage as without it, for 20 random loads of lines on the sixteen contacts that lead out, to 1e-9 hop; and if crossings have the rule and light's ring currents do not, a single line end lies 0.8 to 1.2 hop higher"
- Q1804: "by itself: on one voxel with its four neighbors and ten charges, if a crossing may count with any phase that depends on the lines at the voxel's four ports, none of 12 random starts that go downhill ends more than 1e-4 hop below the level of charges that exclude, and at least 3 end within 1e-3 hop of it; there two crossings by different ports count opposite in the two orders to 0.01, wherever the lines stand that way with a chance of more than 1e-4"
- Q1805: "odd or even is enough: the same if the phases may depend only on whether the number of lines at each of the four ports is odd or even"
- Q1806: "at the strength of real light too: with the lines' own energy at 1/137 the rule lowers the level of that voxel with its neighbors by 0.70 to 0.80 hop, and at ten times 1/137 still by more than 0.4"
- Q1807: "whole things only: all states of a voxel with its charges and its lines can have whole units under the twelve turns and in the mirror, and if a film is run backwards with charges exchanged, but not if the film is just run backwards; and if an odd number of lines on a contact has half a unit at each of its two ends, they are whole in that case as well"

**What each outcome would show.** Q1800 and Q1801 holding: the lines contain the pointer, and no half is left over on a voxel; what is left over is light. Q1802 failing in its last part: light at 1/137 is too restless for this, and the electrons' exclusion would be blurred by it. Q1803 holding: the minus is no private matter of the electrons, light's ring currents have to carry it too, or an electron cannot run in all directions. Q1804 failing toward a lower level: the vacuum would rather have something else than exclusion, as soon as a crossing can read the lines. Q1804 failing because no start gets there: phases are not enough, and it takes something that points. Q1806 failing: the lines' own energy takes away what the vacuum gains.

**What it cannot show.** Why a voxel should read its lines at all. Whether the endless vacuum settles on the rule: one voxel among four neighbors has no ring in it, so light's ring currents are not in Q1804 to Q1806. And if light's line is nothing but what loads it, as section 9TA has it, there are no lines at a port to be read.

## 7. To be said by head, whatever comes out

- **Energy in, stored and out.** Everything here is at rest. Nothing flows in or out. What is stored: $\frac{U}{2}n^2$ on a contact and $K(1-\cos\varphi)$ in a ring. Both are light's own field energy. They take the place of the pointer's grip and drift, and are not counted beside them.
- **A new voxel** (*Grant's* idea of 2026-12-24, 19:13Z). It comes in with no lines on its contacts. That is a sharp number, and a sharp number of lines means that nothing is known of the phases round its rings. So it comes in with an energy of about $K$ for each of its twelve rings, unless its contacts grip slowly. But it is not stuck there, as with a pointer that cannot slip: what is too much runs off as light.

## 8. Sources

From the branch:

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4401: "**Against it.** The pointer, its click-stop and the grip are put in, and what makes them is not known."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4346: "**Yes, for the voxel.** Half a unit of turning need not be put in."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4010: "one rule gives both: *one full twist in a line counts minus.*"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4012: "**Light does not notice.** An empty medium has the same levels with the rule and without it."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:5732: "The latch is the whole number of lines that leave a closed surface round the electron. No move inside changes it"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:5186: "1/137 means that the number of lines on any contact jitters by about three"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:5188: "If light's line is nothing but its loads, a contact holds no lines"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:37: "What does standard physics say that we aren’t looking at through a physical vacuum lens?"

*Looked up on 2026-12-25, as summarized to me and not read in full, unless quoted:*

- Signs read from the lines in place of charges that exclude, in any number of dimensions: Zohar and Cirac, 2018, <https://arxiv.org/abs/1805.05347>, "Eliminating fermionic matter fields in lattice gauge theories". There the sign goes into light's ring term as well, "will still be local, but will break the 90-degree rotational invariance of the Hamiltonian".
- Ends of strings that exclude each other, made of plain parts: Levin and Wen, 2003, <https://arxiv.org/abs/cond-mat/0302460>. The same with light: Wen, 2003, <https://arxiv.org/abs/hep-th/0302201>; Levin and Wen, 2005, <https://arxiv.org/abs/hep-th/0507118>.
- Light on this very net, in crystals called quantum spin ice, with a strength more than ten times 1/137: Pace, Morampudi, Moessner and Laumann, 2020, <https://arxiv.org/abs/2009.04499>, "The Emergent Fine Structure Constant of Quantum Spin Ice Is Large".
- Vacuums with light that can be made of whole parts, and are alike if a film is run backwards: seven families, in one of which the charge excludes its like and counts minus when the film is run backwards twice: Wang and Senthil, 2015, <https://arxiv.org/abs/1505.03520>, "We find a total of 7 families of such spin liquids."

*Standard, from memory:* light on a net with whole lines; that a number and its phase cannot both be sharp.
