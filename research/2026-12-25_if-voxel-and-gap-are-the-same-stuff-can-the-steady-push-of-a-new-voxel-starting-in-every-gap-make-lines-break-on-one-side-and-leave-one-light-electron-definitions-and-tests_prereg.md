# If voxel and gap are the same stuff, can the steady push of a new voxel starting in every gap make lines break on one side and leave one light electron? Definitions and tests

**Date:** 2026-12-25, 01:46Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, Q445 to Q452. **None is worked by script at this commit; section 5 says what is expected by head.** Paper only: stresses at rest in an elastic stuff, levels of fixed media, counts, algebra. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* stress in the stuff of the medium, and the end of a two-wire line that feels it (section 9CD of the living document). *Where:* bulk, alike at every voxel; in Q449 each gap pushes by an amount of its own. *How fast:* at rest. *How strong:* small signal for the stuff, which answers in proportion; large signal for the ends, which fill places one at a time. *Depends on our net:* the numbers do. That push and pull balance does not.
**Inputs, named as Grant's ruling asks.** Planck's constant: it turns strengths into rates, and it is the unit of all turning here.
**Put in by hand:** the medium of section 9CD and its strengths, now the same on both sides of the surface; that new voxels start in gaps only, in all of them and all the time, and are held back; that the stuff resists changes of shape, at rest and for good; that an end of a line makes some room; that without a push an end costs just nothing.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

Section 9CD leaves exactly one light electron if the end of a line costs something on one side of the voxels' surface and less than nothing on the other. Section 9CE found that light then needs the rule that a full twist counts minus, and that rule brings half spin and exclusion. So free light, half spin, exclusion and the single electron all lean on one thing that is put in by hand: lines break by themselves on one side (question 79).

*Grant* has named a candidate for it. At 19:13Z on 2026-12-24: "So even if a new voxel doesn't appear right away, that pressure of another one starting to form could always be there." At 19:14Z: "Feels like this should map pretty cleanly to cavitation." And at 19:13Z, in the message that opened this line of work: "if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?" At 22:01Z *Grant* asked of the voxels whether they differ at all, "and it's just the boundary conditions that differ?" These are ideas and questions, not rulings. *Grant* has not chosen this step. It takes up Grant's own idea, and Grant can redirect it.

The step puts the two together. **Let voxel and gap be one and the same stuff. The only difference is that in every gap a new voxel is forever starting, and pushes. Do lines then break on one side only, and is one light electron left?**

## 2. Words, defined

- **The stuff** is an elastic solid down to the grain. It resists a change of size with a stiffness $B$ and a change of shape with a stiffness $G$. Unless a line says otherwise both are alike in all directions, and alike in voxels and gaps.
- **A start.** A gap in which a new voxel starts would like to be larger by the same fraction $e$ in every direction. The stuff around it holds it back. The start does not finish, and nothing moves.
- **No outside load:** nothing pushes or pulls on the medium from outside.
- **The pull** at a grain is the mean of the stresses along three directions at right angles, plus if it pulls and minus if it pushes.
- **The ends, their moves and strengths** are those of section 9CD: a cubic grain of spacing $a$; 24 ways to stand; turning on the spot $T=6$; sliding and stepping $L=W=1$; making a pair $D=3$; a shared flow with half a unit of turning of its own. Energies are in units of $\hbar v/a$, with $v$ the electron's top speed there.
- **The cost** $K$ of an end is counted without pair-making, as in section 9CD. It is *just nothing* where a lightest end at rest, pair-making included, costs nought. That is the threshold at which lines begin to break by themselves.
- **Room.** An end makes room $V$. A pull $s$ at a grain then lowers the cost of an end there by $Vs$, and a push raises it. If an end takes less room than the whole line did, $V$ is less than nought, and voxel and gap change places in all that follows.
- **The size of the push,** $q$, is $V$ times the mean pull in the voxels. At equal shares it is also $V$ times the mean push in the gaps.
- **The voxels' surface** is the balanced four-port surface of section 9DB, and $R$ is the voxel's radius. All that changes at the surface changes evenly over one grain. Levels are given in $\hbar v/R$, written $v/R$.
- **One light electron:** exactly four levels near nought at the middle, two up and two down, and the next ones well away.

## 3. What is worked on what

- **Stresses** are worked on a block of eight voxels and eight gaps that repeats, with $B=\frac53G$. Q445 and Q446 have 10 grains to a voxel radius. What is said of the voxels' grains is counted over those that the surface does not cut. Where gaps push by unequal amounts, eight numbers are drawn evenly between nought and a greatest one and then scaled to the wanted mean.
- **Q447 and Q448** keep all 24 ways to stand, with 5 grains to a voxel radius. **Q449** keeps the four lowest ways, with 5 grains, on the block of eight. **Q451** keeps the four lowest ways, with 7 grains. **Q450** needs no surface.
- **With no push an end costs just nothing** at every grain, unless a line says otherwise.

## 4. What would count

- **For the picture:** one stuff and a push leave exactly one light electron (Q447), however an end feels the pull (Q448), with no need for like stiffness (Q446), for gaps that push alike (Q449) or for a trimmed push (Q450).
- **Against it:** no light electron or more than one, or a pull so patchy that voxels are pushed as well.
- **Outside this note, and as weighty:** whether the vacuum resists changes of shape at all. Section 9EE needs a vacuum that does not, so that it can run into black holes. The two cannot both be had, unless the grain resists and the voxels still change places.

## 5. Expected by head before this note was fixed

- **Push and pull balance.** In a body at rest with no outside load the stresses add up to nought over its whole space, whatever it is made of (*standard*). So if the gaps are pushed, the voxels between them are pulled. Frost in the pores of a rock does this: the ice pushes, and it is the rock that is torn. At equal shares the pull in the voxels is as strong as the push in the gaps.
- **The pull is the same at every grain of every voxel,** if the stuff has one stiffness, alike in all directions. That is an old theorem (Bitter 1931, Crum), here in the form

$$\text{pull}(x)=\frac{12BG}{3B+4G}\,\big(\overline e-e(x)\big),$$

  with $\overline e$ the mean of $e$ over all space. In a voxel $e=0$. So its pull knows only the mean of all starts. The shape of the surface drops out, and so does how the starts are spread over the gaps. One gap that pushes alone in a wide medium pulls no voxel. All of them have to push.
- **A stuff that does not resist changes of shape,** $G=0$, has neither push nor pull. A liquid evens its pressure out. So there no push of new voxels, however strong, makes the two sides unlike.
- **Which side does not matter.** Push and pull have opposite signs, so an end always gets cheaper on one side and dearer on the other, whichever sign $V$ has.
- **An end feels only the mean pull, to first order.** The part of a stress that has a direction has no effect within states of spin one half (*standard*). So it should make little difference if an end feels the pull along its own line only.
- **Why there should be one light electron.** The cost of an end is $K_0-q$ in the voxels and $K_0+q$ in the gaps. That is the medium of section 9CD, with both costs now made by one push. With the four lowest ways further waves come where the cost is 3.3 below just nothing. With all 24 ways, by section 9CD, it is a little more. So the push has room up to about there.
- **The least push.** Any push makes lines break on the pulled side, if it is worth more than an end costs at rest. For the electron's wave to sit on the surface and not all over the medium, $q$ has to be about $v/R$ or more.
- **To first order the push adds nothing to the electron's weight.** For a weak push the weight is the mean of the cost over all space, counted from just nothing. Push and pull add up to nought, wherever and however the new voxels start. So the mean is the cost at rest. What is left comes from the square of the push: for a mean push of 0.1 at 5 grains about 0.03 $v/R$ if all gaps push alike, and about 0.05 $v/R$ if they push unequally as in Q449.
- **A strong push hides the cost at rest.** An extra cost at every grain only shifts the place where the wave sits. On the balanced four-port surface it then adds to the weight about $1.64\,(v/qR)^2$ of itself. For a push of less than a grain's own strength that is an estimate; beyond it the grain cuts the figure to about half.
- **Cavitation,** which *Grant* named, fits as a picture. The pulled voxels stand like water under a pull, short of the point where it opens. What opens here is not a hole but a pair of ends, and with the minus each place takes one end only, so the opening stops by itself.
- **What the push does to the surface.** The energy stored goes with the product of the two shares, for any shape (the same theorem). At equal shares that is a hilltop, but for one move only: all gaps swelling at once. By section 9DA's formula a surface that resists bending holds against it if its stiffness is more than about $1.5\,e\,(R/a)^2\,\hbar v/a$, for a push of $3\,v/R$ and an end that makes one grain of room.
- **What broken lines do back.** Each end makes room, so breaking lines relieves the pull. It cannot take it away: with the minus there are only about 0.1 ends to a grain more on the pulled side than on the other.
- **Two ends on one grain push each other apart through the stuff,** and further off they do not feel each other (the same theorem). So the stuff does not supply the pull between ends that would stop light in section 9CE.
- **Bookkeeping, or nearly:** Q445, which tests my algebra and the script; Q452, which is arithmetic; and most of Q447, which follows from section 9CD. **Could go either way:** Q446, Q448, Q449, Q450 and Q451.

## 6. The lines, fixed before any is worked by script

- Q445: "balance: in a stuff with one stiffness and gaps that all push alike, the pull is the same at every grain of the voxels, and as strong as the push in the gaps, to one part in a hundred; if the eight gaps of the block push by amounts drawn at random between nought and twice their mean, the pull is still the same at every grain of the voxels to one part in a hundred; and with a thousandth of the stiffness against changes of shape there is less than a hundredth of the pull"
- Q446: "unlike stuff: at least 90 of 100 of the voxels' grains are pulled, and the pull varies over them by less than half of its mean (root mean square), in each of these cases: gaps 10 times softer than the voxels; gaps 10 times stiffer; gaps that push but have a thousandth of the voxels' stiffness against changes of shape; one stuff whose two stiffnesses against changes of shape, as in a cubic crystal, stand as 0.4 to 1 and as 2.5 to 1; and hollow voxels, with an empty core that takes one fifth of all space"
- Q447: "one light electron: with the same stuff on both sides and pushes of 0.2, 0.6, 1.2, 2.4 and 3.0, exactly four levels lie within 0.5 v/R of nought at the middle, and the next lies at least 1 v/R away; at a push of 4.5 more than four lie within 1 v/R"
- Q448: "other ways to feel the pull: at a push of 0.6 exactly four levels lie within 0.6 v/R of nought, and the next at least 1 v/R away, also if an end feels only the pull along the way its line leaves; if a pull changes no cost but makes every move stronger by 2 parts in 100, and a push makes it weaker by as much; and if the pull is as uneven as in the most uneven case with whole voxels of Q446"
- Q449: "unequal gaps: in the block of eight voxels and eight gaps, with pushes drawn at random between nought and twice their mean, in each of three drawings: at a mean push of 0.1 the electron's weight stays under 0.1 v/R; and at a mean push of 0.6 there is one cost at rest, the same at every grain, at which exactly four levels lie within 0.02 v/R of nought and the next at least 0.8 v/R away"
- Q450: "room: of the 300 plain media drawn at random in section 9CD, take those in which a single wave at rest comes first; in at least 85 of 100 of them the push can grow to at least four times v/R, for a voxel radius of 5 grains, before other waves come"
- Q451: "what the push takes off the weight: at 7 grains to a voxel radius a small extra cost at every grain, counted as what it adds to a lightest end at rest, adds to the electron's weight at least 0.6 of itself at a push of 1 v/R, between 0.02 and 0.09 of itself at 5 v/R, and less than 0.03 of itself at 10 v/R"
- Q452: "how strong: for an end that makes one grain of room, 5 grains to a voxel radius and neighbors 5e-28 m apart, a push of 1 v/R is a pressure of 1e86 to 1e88 Pa; the push of the measured expansion is short of it by more than 1e95 times; and the pressure in the heaviest stars, 1e35 Pa, which weighs on both sides alike, changes the electron's weight by less than 1e-35 of itself"

**What each outcome would show.** Q445 failing: my algebra or the script is wrong. Q446 failing: the pull is patchy unless voxel and gap have one stiffness, alike in all directions, and that would be one more thing to put in. Q447 failing in its first half: the push does not leave one light electron, and the idea falls in this form; in its second half: there is more room than I think. Q448 failing: it matters how an end feels the pull, and that would have to be put in. Q449 failing: all gaps have to push alike, so a medium in which new voxels start here and there has no light electron. Q450 failing: the push itself would have to be trimmed. Q451 failing: however hard the push, the electron's weight shows in full what an end costs at rest. Q452 failing: a slip in my arithmetic.

**What it cannot show.** Why new voxels start in gaps and not in voxels as well; if they started in both alike, push and pull would be gone. How strong the push is. Whether the vacuum's stuff resists changes of shape. A stuff that does also carries sound, three waves more, and that is not worked here. Why an end costs so nearly nothing at rest, which is the electron's weight. Why a full twist counts minus, and what flows along the two wires. The pull between ends through light's own field is left out. *Grant* has said of the voxel, "we don't know what's inside of the voxel". An elastic stuff on both sides is an assumption about the inside; the hollow voxels in Q446 ask how much hangs on it.

## 7. Sources

From the branch:

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3445: "that pressure of another one starting to form could always be there."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3258: "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3135: "the vacuum. What if they don't, and it's just the boundary conditions that differ?"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:1009: "What makes an end of a line cost less than nothing on one side of the surface?"
- `research/2026-12-25_an-end-that-reaches-into-voxel-and-gap-leaves-exactly-one-light-electron-if-what-runs-along-its-two-wires-is-the-same-for-electron-and-positron-as-power-is-and-none-with-an-electric-current_result.md`:123: "What new voxels could do is tip the cost."
- `research/2026-12-25_an-end-that-reaches-into-voxel-and-gap-leaves-exactly-one-light-electron-if-what-runs-along-its-two-wires-is-the-same-for-electron-and-positron-as-power-is-and-none-with-an-electric-current_result.md`:83: "three more waves come only where an end costs −2.6"
- `research/2026-12-25_where-lines-break-by-themselves-free-light-needs-the-rule-that-a-full-twist-counts-minus-without-it-their-ends-run-in-step-as-in-a-superconductor-and-light-stops_result.md`:80: "The breaking is put in."
- `research/2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form-if-the-voxels-surface-resists-bending-tension-alone-cannot-hold-voxel-and-gap-alike-and-that-push-is-neither-the-expansions-nor-a-rate-of-forming_result.md`:119: "Nothing tells a voxel from a gap."
- `research/2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form-if-the-voxels-surface-resists-bending-tension-alone-cannot-hold-voxel-and-gap-alike-and-that-push-is-neither-the-expansions-nor-a-rate-of-forming_result.md`:75: "A voxel that keeps trying to form *in a gap* pushes on one side"
- `research/2026-12-24_a-pot-at-the-boil-holds-the-push-but-not-the-electrons-weight-which-is-the-amount-of-steam-and-for-one-electron-voxel-and-gap-can-be-held-or-be-exactly-alike-but-not-both_result.md`:23: "every new voxel has to arrive with its own gap"
- `research/2026-12-25_a-vacuum-that-flows-can-still-carry-light-and-gravitys-waves-on-paper-if-lines-never-end-and-no-angle-is-missing-where-there-is-no-mass-its-contacts-cannot-be-identical-parts-and-such-a-stuff-has-no-yield-point_result.md`:22: "It resists no flow anywhere"

Looked up on 2026-12-25 (as summarized to me, not the full papers, unless quoted):

- The theorem of Bitter and Crum, in Fratzl, Penrose and Lebowitz, <https://arxiv.org/pdf/math-ph/9811019>, section 2.1.4, theorem 2: with a stiffness and a misfit alike in all directions "the elastic energy W depends only on the total volume of the inclusions". Unlike stiffness and stiffness that depends on direction both break it.
- Crystals that grow in pores and press on their walls, and why one pore alone cannot tear a body: Scherer, <https://collaborate.princeton.edu/en/publications/crystallization-in-pores/>: "Even when the crystallization pressure is large, the stress existing in a single pore cannot cause failure."
- Stretch and squeeze decide where a crystal's weightless surface waves stand: Liu and others, 2014, on Bi₂Se₃, <https://www.nature.com/articles/nphys2898>. The group's own summary: "Dirac states are enhanced under tensile strain, and destroyed under compressive strain", <https://lilab.faculty.wvu.edu/highlights/tuning-a-topological-insulator-by-strain>
- The cost of a flaw in a crystal goes with the pressure through the room it makes: Centoni and others on silicon, <https://arxiv.org/pdf/cond-mat/0508329>

*Standard, from memory:* that stresses in a body with no load on it add up to nought; that a stress's directed part has no effect within states of spin one half; the theorem of Gauss and Bonnet, used for the figure 1.64.
