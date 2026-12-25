# Can a voxel with four fixed ports that turns one notch each time a charge crosses a contact make charges exclude each other, with no rule about order or twist put in? Definitions and tests

**Date:** 2026-12-25, 03:47Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Nine lines, Q453 to Q461. **None is worked by script at this commit; section 5 says what is known or expected by head, which is a good deal.** Paper only: turns multiplied out, exact levels of small fixed blocks, sums over the levels of fixed nets, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* charges that hop from voxel to voxel, and the way each voxel sits. *Where:* the rule is local, at each contact. What is read off belongs to one voxel (Q453, Q454), to closed blocks (Q455, Q456, Q458 to Q460) or to the endless net (Q457, Q461). *How fast:* at rest. *How strong:* large signal: whole charges and whole notches. *Depends on our net:* yes. It is made for four ports at fixed places. Q454 asks whether any other voxel could do it.
**Inputs, named as Grant's ruling asks.** Planck's constant: it makes turning come in whole and half units, and it turns strengths into rates. Light's speed, Newton's constant and a spacing of $5\times10^{-28}$ m, in Q461 only.
**Put in by hand:** the notch; half a unit of turning on each voxel's seat; how strongly a charge hops; in one part of Q455 half a unit of turning on the charge itself; in the last part of Q457 the medium of section 9CD.
**Not put in:** any rule about order, swaps, exclusion or twist.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

On paper the chain now runs like this. New voxels that keep starting in the gaps make lines break on one side of the voxels' surface (section 9CF of the living document). That leaves one light electron (9CD). Light then runs only if one full twist in a line counts minus (9CE). The same rule gives half spin and exclusion (9CA). One link has no maker. No medium of this branch has been shown to count a full twist as minus by itself (question 120).

At a single voxel the rule reads: two hops through different ports of one voxel count opposite by their order (section 9AK). That was put in by hand.

**So the question is whether there is a plain voxel that does this by itself, and what it has to be like.**

*Grant* has not chosen this step. I told Grant that it comes next, and Grant can redirect it. Two things that *Grant* has said lead to it. Of the ports, at 04:03Z on 2026-12-24: "Fixed makes sense." And of new voxels, at 19:13Z that day: "if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?" Neither is a ruling on what follows.

## 2. Words, defined

- **The voxel** has four ports at fixed places, toward the corners of a tetrahedron. Nothing is said about its inside.
- **Its seat** is the way it sits. Fixed ports leave twelve seats (section 9T). If it turns about one of its contacts, only three steps put ports back on places of ports: no turn, a third of a turn to the right, a third to the left.
- **A notch** is that third of a turn about a contact.
- **Open and shut.** A voxel is *open* while it holds an odd number of charges, and *shut* while it holds an even number.
- **The rule of the notch.** When a charge crosses a contact, both voxels at it turn one notch about that contact: to the right if the crossing opens the voxel, to the left if it shuts it. Right and left are as seen from the voxel's middle, looking out through the port. So a charge that comes in and goes out by the same port leaves the voxel as it was. I call such a voxel a **turnstile**.
- **Half a unit on the seat:** a voxel that has been turned once all the way round comes back with the opposite sign. With a whole unit it comes back as it was.
- **Plain parts.** Something done at one voxel and something done at another give the same result in either order. No sign is put on orders, swaps, lines or twists.
- **The plain medium** is the same without the notch. In both, every hop gains, with strength $t$, and at most one charge stands on a voxel unless a line says otherwise.
- **The excluding medium** has the same contacts. Its charges exclude each other and count minus when they trade places, as electrons do. Each contact has a sign, plus or minus, that stays as it is. A ring of contacts with an odd number of minus signs has *half a turn* through it. With an even number it is *at rest*.
- **An odd-even string** is the edge of a sheet of contacts with minus signs. A charge carried once round it comes back with the opposite sign.
- **A swap by way of a voxel.** Two charges stand on two neighbors of an empty voxel, and a third neighbor is empty too. The first goes through the voxel to the third neighbor, the second through it to the first one's old place, and the first through it to the second one's old place.

In signs, with $x_A$ taking a charge off voxel $A$, $N_A(c)$ the notch of $A$ about contact $c$, and both plain:

$$H=-t\sum_{c=(A,B)}\Big(x_A^\dagger\,x_B\;N_A(c)^{\pm1}\,N_B(c)^{\pm1}+\text{the same backward}\Big),\qquad N(c)=\tfrac12\big(1-i\sqrt3\;\hat c\cdot\vec\sigma\big),$$

with plus where the hop opens a voxel and minus where it shuts one, $\hat c$ the way out through the port, and $\vec\sigma$ the three directions of a seat with half a unit.

## 3. What is worked on what

- **Closed blocks** repeat in all directions, so that every port is mated. The block of 4 voxels has 8 contacts, that of 6 has 12. The block of 8 is the usual cube of the four-port net, with 16 contacts, one between every voxel of one kind and every voxel of the other. It is small: some of its ways round have only four contacts, where the endless net's shortest ring has six.
- **Q455** compares all levels, not only the lowest. On the ring with a branch some ports stay empty, and every level comes 16 times. Light's lines are kept there to at most one on a contact, with a cost of $0.3\,t$ for a line and $0.2\,t$ for closing the ring. A charge's own half unit is turned by 50 degrees about the contact at each hop.
- **Q456, Q458, Q459 and Q460** take the lowest level of the block of 8. In Q458 and Q459 I ask how much of the lowest state lies in the lowest states of the exact notch: all of it at 120 degrees with nothing added.
- **Q457** takes charges without a half unit of their own, one for every two voxels, on blocks of up to several thousand voxels, and the four lowest ways to stand in the medium of section 9CD.

## 4. What would count

- **For the turnstile:** charges on it behave in every respect like charges that exclude each other (Q455, Q456). Its rings come to rest by themselves (Q457). The notch needs no fine setting (Q458). And a voxel of the right kind is the cheapest to add (Q460).
- **Against it:** any level that differs, rings that would rather have half a turn through them, or a notch that has to be trimmed.
- **Outside this note, and as weighty:** whether a voxel turns at all when a charge crosses, and whether its seat carries half a unit.

## 5. Known or expected by head before this note was fixed

- **A swap is one full turn.** A charge that comes in by one port and goes out by another leaves the voxel turned by half a turn about a cube axis. That is what two thirds of a turn about two different ports come to, one to the right and one to the left. A swap makes three such half turns about three axes at right angles, one after the other. Together they are one full turn. So Q453 could hardly fail.
- **Why four.** Turns that count twice round as once are points on a sphere in four dimensions; they are the quaternions of length one. A swap is exactly one full turn only if the turns that belong to any two ports stand at right angles there. In four dimensions there is room for four. The notches of a tetrahedron are such a set, $\tfrac12(1\pm i\pm j\pm k)$ with an even number of minus signs. So at most four ports can be served by turning alone, and Q454 is a check by counting.
- **The algebra is known.** Ryu wrote down a medium of plain parts on this same net in 2008, with two two-valued parts on each voxel and nothing but couplings between touching voxels, and solved it exactly. Its levels are those of particles that exclude, with a sign on each contact that stays as it is. After a change of names it is the medium above for charges without a half unit of their own. The kind goes back to Levin and Wen (2003) and to Kitaev (2006). So most of Q455 is known, and it tests my reading and the script. *Mine* is the reading as a voxel with fixed ports that turns a notch, and what is asked from Q457 on.
- **Half units are needed.** For Kitaev's kind of medium it is published that what runs in it excludes if each part has a half-odd unit, and does not if each has a whole one.
- **Two choices of three.** A crossing may turn a voxel by nothing, by a notch to the right or by a notch to the left. Two of the three give the minus.
- **Numbers by hand for the block of 8.** With the notch, two charges have at best $-\sqrt{32}\,t$ and four have $-8t$. Without it the block is two large spins, and one, two and four charges have $-4t$, $-6.93t$ and $-9.38t$. Plain charges always lie lower, as section 9CA says.
- **Ends come in pairs.** On the endless net a lone charge notices no difference. On a closed block it does. There the seats tie the number of charges, odd or even, to the signs of all the contacts taken together. On the block of 8 the rings can all rest only with an even number, and half filling is one. A lone charge there has $-\sqrt{8+\sqrt{28}}\,t=-3.65\,t$ and not $-4t$.
- **Rings at rest.** For charges that exclude on a half-filled net with six-rings a theorem of Lieb says that rest is best, and Ryu uses it. It says nothing about the medium of section 9CD, whose rings are squares and whose ends carry spin. There the plain theorem would even ask for half a turn. So the last part of Q457 can fail.
- **Another angle.** In the simplest estimate the excluding state loses as $\cos^2(\varphi/2-60^\circ)$ when the turn is $\varphi$ in place of 120 degrees. A state in which all charges share one wave gains as $\varphi$ falls. The two meet near 75 degrees, and once more a little under 180.
- **Held seats.** If neighbors hold each other's seats alike, the seats cannot turn, and the notch is lost. By the energies of the two extremes on the block of 8 that happens near $0.2\,t$, and near $0.14\,t$ if they hold them opposite.
- **A stranger** is a voxel that does not turn, among turnstiles. Hops through it do not count opposite by their order. So a charge that steps on it upsets every ring through that contact, and it cannot pass. The stranger acts almost like a hole. Cutting a voxel out of the block of 8 costs $2t$.
- **New voxels one at a time.** *By head, not a line.* A new voxel that comes alone and out of nothing can bring no half unit over. If it comes neutral, its seat and its charges together have a whole unit. If it holds an odd number of charges with half a unit each, its seat has to have half a unit too, and that is what makes the notch count minus. If its charges had whole units, so would its seat, and they would not exclude. In such a medium half spin and exclusion go together, because voxels come one at a time. In the medium of section 9CD a grain at rest holds an even number of charges. There the argument would ask for grains that come in pairs.
- **Bookkeeping, or nearly:** Q453, Q454, Q461 and most of Q455 and Q456. **Could go either way:** the last part of Q457, and Q458, Q459 and Q460.

## 6. The lines, fixed before any is worked by script

- Q453: "one swap, one full turn: with notches of a third of a turn, each of the 24 ways to swap two charges by way of a voxel and three of its four neighbors leaves that voxel turned once all the way round and the neighbors not at all, whichever hand the notch has and whether the voxel starts shut or open; so a swap counts minus if the seat has 1/2, 3/2 or 5/2 units of turning and plus if it has 0, 1 or 2; with a turn of 60, 90 or 180 degrees in place of 120 a swap with half a unit gives neither plus nor minus"
- Q454: "only four: of the regular voxels with 3 ports in a plane and with 4, 6, 8 and 12 ports, with every way of giving each port one of the turns about its contact that put ports back on places of ports, only the one with four ports has a choice for which every swap is exactly one full turn, and it has just two: a third to the right at every port, or a third to the left at every port"
- Q455: "the same levels: on closed blocks of 4 and of 6 turnstiles, for every number of charges, the levels are those of charges that exclude each other, gathered over half of all patterns of half turns through the rings, each level as often, to 1e-9 t; so too on the block of 4 if each charge has half a unit of its own that is turned at each hop, and on a ring of 4 voxels with a branch if light's whole lines run on the contacts"
- Q456: "filling up: on the closed block of 8 voxels the lowest level of one, two and four charges is -3.65, -5.66 and -8 t with the notch and -4, -6.93 and -9.38 t without it, all to 0.01 t; and with a whole unit in place of the half the notch changes none of the lowest levels of the plain medium"
- Q457: "at rest by themselves: on the four-port net with half of all levels filled the smallest odd-even string costs 0.2 to 0.5 t, a long straight one 0.02 to 0.2 t for each contact length, and 100 random patterns of signs on 1024 voxels, as well as half a turn through every six-ring, all lie higher than the rings at rest; in the medium of section 9CD, at costs half a unit above and half a unit below just nothing, each of the seven ways to put half a turn through all squares that face one, two or three directions lies higher than rest, and the smallest string costs at least 0.05 hbar v/a"
- Q458: "not a trim: if each crossing turns the voxels by another angle than 120 degrees, more than half of the lowest state of the block of 8 with four charges still lies in the lowest states of the exact notch for every angle from 90 to 150 degrees, and less than half at 60 degrees and below"
- Q459: "free in their seats: if touching voxels hold each other's seats with an energy of -J times the product of their two spins, counted in halves, that share stays above one half for J between -0.1 t and 0.1 t, and is below a tenth at J = 0.4 t and at J = -0.4 t"
- Q460: "a stranger costs: in the block of 8 with four charges one voxel that does not turn, among seven turnstiles, raises the lowest level by at least 0.5 t, and so does one with a whole unit in place of the half; one turnstile among seven voxels that do not turn raises it by at least 0.3 t"
- Q461: "a mark in the sky: with contacts 5e-28 m long and charges whose top speed is light's, a long string weighs between 1e-17 and 1e-15 in units of c^2/G; the published limit of 1e-10 for strings left over from a hot beginning is met at 1e-30 m and above and broken at 1e-31 m and below"

**What each outcome would show.** Q453, Q454 or Q455 failing: my algebra or the script is wrong. Q456 failing: a slip by hand. Q457 failing in its first part: the turnstile alone does not count minus, and something else has to hold its rings at rest; in its last part: the medium of section 9CD needs such a hold. Q458 failing: the notch is one more thing that has to be trimmed. Q459 failing on the low side: voxels must be freer in their seats than I think. Q460 failing: new voxels of any kind would do, and the medium would not keep its rule as it grows. Q461 failing: a slip in arithmetic.

**What it cannot show.** Why a crossing should turn a voxel. Why a seat has half a unit. Whether voxels are free to turn: in section 9T, with a twist at every contact, they lock in step. The electron's own half unit, which is put in here too. What ties spin to motion. The one light electron of section 9CD stands on grains with six neighbors, which turning alone cannot serve; it is not worked again on four. Light's own field enters only on a small ring.

## 7. Other makers I know of, by head

| What the part or line is like | Does a swap count minus? | What it leaves open |
|---|---|---|
| Parts that only hand charges on, every move gaining | No (section 9CA) | |
| Three ports, each gripping its own one of three axes at right angles, half a unit on the voxel (Kitaev's kind; worked for the sign alone on our three-port net on 2026-12-22) | Yes | The axes are put in. They are not what fixed flat ports would give |
| Four fixed ports and a notch, half a unit on the seat (this note) | Yes, by head | Why it turns |
| A line of flow with a whole fluxoid beside it. The crossed fields hold half a unit (Thomson, 1904) | Yes, from whole parts only | The electron would carry a magnetic pole, unless pairs of such lines run free. Not worked |

## 8. Sources

From the branch:

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3630: "make the minus by itself (question 120)."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2987: "Two hops through two of its ports, made in one order and then in the other,"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2450: "Fixed ports are the working model from here."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:3426: "around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could"
- `research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half-a-unit-of-turning-at-each-contact-and-a-sign-by-order-at-each-voxel-neither-brings-the-other-but-the-electron-needs-both_result.md`:70: "Two hops through different ports of one voxel count opposite by their order."
- `research/2026-12-24_with-four-fixed-ports-the-voxels-lock-in-step-and-a-two-and-a-three-come-out-of-the-steps-but-no-finite-pattern-of-seats-is-held_result.md`:24: "About a contact they allow no turn, a third one way and a third the other way, all at the same cost."
- `research/2026-12-24_with-four-fixed-ports-the-voxels-lock-in-step-and-a-two-and-a-three-come-out-of-the-steps-but-no-finite-pattern-of-seats-is-held_result.md`:22: "All voxels lock in step."
- `research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_result.md`:39: "spin's three axes, gives exactly the sign rule"
- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:22: "Where every step of growth gains energy, the lowest state has no minus in it at all."
- `research/2026-12-25_where-lines-break-by-themselves-free-light-needs-the-rule-that-a-full-twist-counts-minus-without-it-their-ends-run-in-step-as-in-a-superconductor-and-light-stops_result.md`:24: "It says that one which counts plus has no light in it."

Looked up on 2026-12-25 (as summarized to me, not the full papers, unless quoted):

- The same algebra on the same net: Ryu, <https://arxiv.org/abs/0811.2036>: "An interacting bosonic model of Kitaev type is proposed on the three-dimensional diamond lattice." Its contacts couple as $\sigma^\mu_j\sigma^\mu_k(\tau^x_j\tau^x_k+\tau^z_j\tau^z_k)$, with $\mu$ the four ports.
- What excludes comes in pairs, at the ends of strings, from plain parts: Levin and Wen, <https://arxiv.org/abs/cond-mat/0302460>: "fermions always come in pairs".
- Half-odd units give what excludes and whole ones do not: Baskaran, Sen and Shankar, <https://arxiv.org/abs/0806.1588>; Ma, <https://arxiv.org/abs/2212.00053>.
- A line that tells only odd from even, for the neutron and the neutrinos too, and new strings in the sky: Wen, <https://arxiv.org/abs/hep-th/0302201>: "all fermions must carry certain gauge charges"; <https://arxiv.org/abs/1709.03824>: "Those extra discrete gauge theories will lead to new cosmic strings which will appear in very early universe."
- Limits on strings: a tension below about $10^{-10}$, quoted by Kume and Hindmarsh, <https://arxiv.org/abs/2404.02705>; what the space antenna LISA should reach, $10^{-17}$: Auclair and others, <https://arxiv.org/abs/1909.00819>.

*Standard, from memory:* quaternions and turns; Lieb's theorem of 1994 on the best flux; Kitaev 2006; Thomson 1904 on a charge beside a pole.
