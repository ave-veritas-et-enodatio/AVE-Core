# The voxel as a black box: open to one mode and shorted to another at one frequency gives exactly one electron, whatever is inside; the two inside states are not needed; nothing at small signal holds the balance

**Date:** 2026-12-24, 15:21Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, un-audited. Paper only: symmetry counts, levels of fixed nets, static sums, arithmetic, comparison with published measurements. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_the-voxel-as-a-black-box-what-must-its-four-ports-do-for-one-electron-with-nothing-assumed-inside-definitions-and-tests_prereg.md`
Prereg-commit: `7b44def05273390d8704b08a3ac050375b458afb`

**Tags.** *Kind:* the response of one voxel at its ports, and the waves of the net made of such voxels. *Where:* bulk, the same at every voxel. *How fast:* near one operating frequency. *How strong:* small signal about a bias; section 5 asks when that is enough. *Depends on our net:* the factor 6 in the speed does; the two conditions and the count hardly do.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Put in, not derived:** that a port passes a wave of two parts (spin one-half), the exclusion sign, a sea that is half full.

*Grant*, spoken, machine-transcribed, 15:08Z and 15:09Z: "where did that creep in from? Because we don't know what's inside of the voxel", and "we should treat that as a Thevenin equivalent circuit, except we don't know what the nonlinear portions are, right?" Not a ruling.

## 1. In short

- **Symmetry leaves very little to know.** Four like ports with a spin can answer in only three ways: all alike (the common mode), and two kinds of difference (the half mode and the three-halves modes). The whole box is three curves of frequency.
- **The electron needs two of them pinned at one frequency.** The box has to look *open* to the common mode and *shorted* to the half mode, or the other way about. The three-halves modes only have to be neither.
- **Then there is exactly one electron, alike in every direction, whatever is inside.** Two hundred boxes drawn at random all gave one.
- **The two inside states of the last step were not needed.** They are one circuit that has the right ports. Another is four plain lengths of line meeting at a joint that stores nothing. What every such circuit does have is one store that works like a capacitor, seen by the common mode, and one that works like a coil, seen by the half mode. **The electron's four-part
  wave is the voltage and the current of a two-part wave at a contact.**
- **Its weight is how far the open and the short miss each other.** Where they meet exactly, there is no rest energy.
- **The unknown nonlinear part does not touch the electron itself,** which is far too small a signal. It matters for one thing: it sets the bias, and so whether the open and the short stay together. That is where the whole difficulty now sits.

## 2. The frozen lines

- Frozen (Q140): "symmetry: four like ports passing a two-part wave, on a voxel alike under every turn and mirror of its ports, leave exactly three real numbers at each frequency, four if the voxel has a hand; and if a port passes a single number instead, the levels where all voxels swing in step come in ones and threes, never in the pairs that a spin one-half needs" **Holds** (*bookkeeping*).
- Frozen (Q141): "what is required: of all pairings of an open or a short of one of the three modes with one of another at one frequency, exactly two give four parts with one speed in every direction, common open with half shorted and common shorted with half open" **Holds.** Two of twelve.
- Frozen (Q142): "count: for 200 boxes drawn at random, with one to four stores in each mode and the common open and the half shorted at one frequency, there are exactly four solutions at that frequency, all where the voxels swing in step, and none anywhere else in 1000 other places each" **Holds.** Four solutions in step in all 200, with $b$ between -13 and 11; elsewhere the misfit is never under 0.0026 times the distance from that place.
- Frozen (Q143): "the two inside states: the last step's medium at a swap of 1 is such a box, its levels coming out of the three port curves alone to 1e-9; and a box made of four plain lengths of line meeting at a joint that stores nothing gives the same electron, with speed d/(6 sqrt(alpha beta)) for both to one part in a thousand as the leftover goes to nought" **Holds.** Levels to $10^{-14}$; speeds within $4.7\times10^{-4}$.
- Frozen (Q144): "what the inside can show: three different insides with the same leftover, alpha, beta and b give levels, at a momentum equal to the rest energy over the speed, that differ by a share of the rest energy which falls at least threefold each time the leftover is halved, so the inside shows only at second order in grain over electron length" **Fails.** It falls by 2.00 to 2.03 at each halving, so by half and not by a third or less.
- Frozen (Q145): "the least mark: g/2-1 for the electron times the same for the positron is (m d/v)^2 to 5 per cent for each of five values of b from 0.2 to 5 at a small leftover, so no lossless inside hides in both, and at a grain of 5e-28 m the mark is under the best measurement by a factor of more than 10" **Holds,** within 0.5 per cent, and the mark at $5\times10^{-28}$ m is under the measurement by a factor of 100.
- Frozen (Q146): "holding the balance: of all port-by-port linear exchanges of voltage and current that are the same in every direction and consistent at a contact, only one family turns an open common mode into a shorted half mode, and no box without loss obeys it at any frequency, so nothing in the small-signal response can hold the balance" **Fails by its letter:** there are two families and not one, and a lossless box obeys the second at one frequency. For the first the line stands.
- Frozen (Q147): "the nonlinear part: for the electron itself it is invisible, moving positronium's lowest level by less than 1e-20 of what measurement allows at any strength up to a hop a unit; but the sea loads the common and the half mode unequally, by more than a tenth of a unit a voxel, in every box tried with b from 0.1 to 10 in size, so a law that answers to load moves the balance unless it is set against that" **Holds.** By $1.5\times10^{-24}$ of it, and by 1.1 to 1.7 units a voxel.

**Six hold and two fail as written.** Q140 is *bookkeeping*. Q142 I had proved by head, and the script confirms it.

- **Q144 fails.** Insides with the same slopes differ at first order and not second: the difference falls by 2.00 to 2.03 at each halving. I had left out how the slopes themselves change with frequency. *Added after:* for these three, all alike for charge and anticharge, that first-order part is only a change of speed. If each box is given its speed from its own electron, which is how we would calibrate it, the three agree to $1.2\times10^{-6}$ of the rest energy at a leftover of 0.005, and the difference then falls fourfold at each halving.
- **Q146 fails by its letter.** I wrote "at any frequency". There is a second exchange, one that turns the flow of energy round, and the last step's medium obeys it exactly at the middle of its gap. It is the mirror between charge and anticharge. It fixes the middle of the gap and leaves the gap's size free, so it does not hold the balance. For the exchange that would hold it, the line stands: no box without loss comes
  nearer than 100 per cent off.

## 3. What is asked of the ports, and what is not

| | What | Why |
|---|---|---|
| Asked | each port passes a wave of two parts | spin one-half; *put in* |
| Asked | which port a wave leaves by depends on its spin | without it the half and the three-halves modes are one set, and eight parts meet instead of four |
| Asked | common open and half shorted at one frequency, or the reverse | of twelve pairings only these two give four parts and one speed |
| Asked | three-halves modes neither open nor shorted there | otherwise more waves join |
| Asked | the two slopes multiply to $(d/6c)^2$ | the electron's top speed is then light's; *set by hand* |
| Asked | the box answers alike to charge and anticharge | otherwise one of the two outruns light at first order (*added after*, below) |
| Asked | the open and the short miss by twice the rest rate | *calibrated*: the electron's weight |
| Free | a left form and a right form inside; a depth; skin or core | many insides, the same ports |
| Free | how many stores beyond the first two; the ratio of the slopes | not seen at small signal |

**In electrical words.** A line that carries both a series resonance and a shunt resonance has a gap between the two, and the gap closes when they are tuned together. Engineers call that a balanced line (*from memory, not looked up*). The electron's rest rate is half that gap.

**One electron, and why.** One place that is alike in every direction has to be where all voxels swing in step; any other place comes in sets of three or more. There, an open mode gives a level that is even about each contact, a short gives an odd one, and only an even and an odd together make a wave that moves. This is the crystal's symmetry at work, and it uses nothing about atoms or electrons.

**Speed.** $v=d/(6\sqrt{\alpha\beta})$ from the two slopes, the law of a line with $\alpha$ as its capacitor and $\beta$ as its coil. The last step's medium and the plain lines both give 4/3 at $\alpha=\beta=1/8$, to $4.7\times10^{-4}$ at the smallest leftover.

**A mark against** (*added after, by head*, and borne out by the plain lines, which run at 4 where their electron runs at 4/3). If nothing along a contact goes faster than some speed, the electron's top speed is at most a third of that. So the contacts have to pass signals at three times light's speed or more. Light on the same net is slowed too, by how much depends on how it is carried. That the two come
out equal is set by hand here and not explained.

## 4. What the electron can tell us about the inside

- **Almost nothing, and there is a least mark.** The third curve shows in the magnet. With $b$ its value there, in the unit the two slopes set, $g/2-1$ is shifted by $b$ grains over electron lengths for the electron, and by $1/b$ of them for the positron. The two multiply to the same number for every inside. So no lossless inside hides in both. At a grain of $5\times10^{-28}$ m the mark is $1.3\times10^{-15}$. The magnet is measured to $1.3\times10^{-13}$, and theory agrees to
  $7\times10^{-13}$.
- **Charge and anticharge** (*added after*). If $b$ is not 1 or $-1$, a fast electron and a fast positron part from light's speed in opposite senses, by $(1/b-b)/6$ of the momentum in grain units. At a grain of $10^{-32}$ m, electrons of 2.3 PeV then ask that $b$ be 1 in size to $6\times10^{-10}$, if the electron is the faster of the two. So the box should answer alike to both by symmetry, as the last step's medium does.

## 5. The nonlinear part: his transistor

- **A linear equivalent about the bias is enough for the electron.** Let the unknown part be as strong as a whole hop for each unit of charge. It would move positronium's lowest level by $2\times10^{-32}$ eV, which is $2\times10^{-24}$ of what measurement could see.
- **The bias is another matter.** The open and the short have to stay together to $4\times10^{-16}$ of the range over which the ports' answer changes. The sea does not load the two alike: of the two units on each voxel it puts between 1.1 and 1.7 more in one store than in the other, in every box tried. So a law that answers to load pushes the two apart, even if it is the same law for both.
- **Nothing at small signal can hold them together,** for a lossless box whose ports each pass one two-part wave. What would do it by symmetry asks the three-halves modes to be perfectly absorbing. So whatever holds the balance is in the nonlinear part, or in ports that pass more than one wave side by side.
- **That is also what the dropped idea of depth comes to from outside:** several lanes through each contact. It can be asked as a question about ports, with nothing said about skins. *By head, not worked.*

## 6. What this does not show

- Why a port passes a two-part wave, why the sea is half full, or what sets the electron's weight. These are put in.
- That a voxel does look open and shorted at one frequency. This says what it must do, not that it does.
- Ports that pass more than one wave: the last step's medium at any swap but 1 is of that kind.
- Voxels with a hand, which have one more curve.
- *It is not special to our net.* The two conditions would do the same on others, with another number in place of 6.

**Next: defects,** the other half of his question about crystals: which kinds the net allows, what whole numbers they carry, what each costs, and whether any is light and free to move.

## 7. Sources

From the branch and from the older work:

- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:19: "It was built to do this"
- `research/2026-12-24_an-odd-port-forming-in-one-place-does-not-form-an-electron-it-makes-no-charge-and-holds-none-and-a-wide-one-holds-a-charge-only-in-a-medium-so-soft-that-atoms-would-show-it_result.md`:79: "Still open, and now the main debt: what holds the balance."
- `manuscript/ave-kb/common/translation-tables/translation-circuit.md`:194: "Network theorems (Thévenin / Norton, 2-port)"

Looked up on 2026-12-24, after the lines were fixed:

- The electron's magnet, 1.00115965218059(13), and theory's agreement to $0.7\times10^{-12}$: <https://arxiv.org/pdf/2209.13084>.
- Foster's theorem, for reactance and for its inverse: <https://en.wikipedia.org/wiki/Foster%27s_reactance_theorem>.
- The rule that one electron cannot sit on a net with an exact left-right symmetry (Nielsen and Ninomiya), which Q146 meets in port language, is *from memory*.

