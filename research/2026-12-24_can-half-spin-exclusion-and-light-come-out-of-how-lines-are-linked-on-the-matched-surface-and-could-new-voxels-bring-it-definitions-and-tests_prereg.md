# Can half spin, exclusion and light all come out of how lines are linked on the matched surface, and could new voxels arriving bring that about? Definitions and tests

**Date:** 2026-12-24, 20:14Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Fourteen lines, Q400 to Q413 (numbers up to Q399 are kept for the steps that run beside this one). **None is worked by script at this commit; section 5 says what is expected by head, which is most of them.** Paper only: signs of moves, linking numbers measured on a fixed surface, levels of small fixed blocks, counting, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* whole lines of flow on one smooth surface, and the sign each rearrangement counts with. *Where:* the rule is local, at each place where lines cross; what follows from it belongs to a whole line. *How fast:* at rest, except the two speeds in Q411. *How strong:* whole units; loops at rest. *Depends on our net:* the signs should not; the numbers in Q411 do.
**Inputs, named as Grant's ruling asks.** Planck's constant: it is what makes lines whole and sets the fluxoid. The unit of charge. Light's speed and the electron's weight, in Q411 and Q412 only. The measured rate of expansion, in Q412 only.
**Put in by hand:** that flow comes in whole lines; that the medium can add a closed loop of flow round a neck (this is what light is made of); and one yes-or-no rule, which this step is about.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

In the project chat Grant was told of a published kind of medium whose parts are plain and in which light and electron-like units appear together, and was offered a step on whether half spin, exclusion and light can come out of the way the whole network is linked, with none put in by hand.

*Grant*, typed at 19:13Z: "Yeah, let's line it up in parallel, actually, because I think this mimics our idea or conversation around the expansion of the universe. And if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?" A go-ahead for this step on paper, and an idea to be tested. Not a ruling.

Beside it, at 19:13Z: "Even if it's slow, that doesn't mean it's not continuous process, right? So even if a new voxel doesn't appear right away, that pressure of another one starting to form could always be there." What such a push does to the bend, and so to the electron's weight, is worked in another step (section 9DA of the living document). Here I ask only what it does to the signs.

**Where this starts.** In the step of 15:39Z spin and exclusion came down to two statements put in by hand: a contact passes a wave with half a unit of turning, and two hops through different ports of one voxel count opposite by their order. At the ports neither brought the other. This step asks whether they are one statement once lines ride a surface.

## 2. Words, defined

- **The surface.** The matched surface of section 9AQ: one smooth surface with voxels on one side and gaps on the other, alike. A **voxel neck** is the narrow place at a contact, where two voxels join. A **gap neck** is the narrow place where two gaps join; on the four-port net a ring of six voxels runs round each.
- **A line** is one unit of flow, drawn on the surface. Lines are whole. **An end** of a line is a charge of one unit. With no charge about, all lines are closed.
- **A loop move** adds one closed loop of flow round a neck. It is the medium's own rearrangement. A loop is **at rest** when adding it leaves the state as it is. Light is the ripple of the loops about rest, and it needs loops round both kinds of neck: its magnetic part passes through the voxels and through the gaps (question 53).
- **The count.** Each move multiplies the state by a number of size one. **Plain rule:** always plus one. **A rule by crossing:** each line that the new loop crosses turns the count by an angle θ one way, or the other way if it crosses from the other side,
$$W_\gamma\,|a\rangle=e^{i\theta\,(a\cdot\gamma)}\,|a+\gamma\rangle ,$$
with a the pattern of lines, γ the new loop, and $a\cdot\gamma$ the net number of crossings. The rule is the same on every patch of the surface, so it cannot tell a voxel's loop from a gap's. **Sign rule:** θ is half a turn, so each crossing counts minus.
- **The same rule in other words** (*by head*). As a fluxoid: beside each line runs half a fluxoid, $h/2e$, through the same neck. As a ribbon: see next.
- **A strip.** Thicken a line within the surface and it is a ribbon. Its number of **full twists** is how often its two edges are linked. Adding a loop round a neck through which a line runs puts one full twist in that line. So the sign rule reads: *one full twist in a line counts minus.*
- **Swap test.** Carry one unit out of a voxel through port 1, one in through port 3, one out through port 2; then the same with 1 and 2 exchanged. The two results are the same state with two ends exchanged, and their ratio is the sign of a swap.
- **Turn test.** Cut the surface at a neck, turn all that lies beyond once round, and join it again. Compare with the state before.
- **An arrival.** A new voxel cuts two contacts and joins the four loose ends to its own four ports. **A departure** is the reverse; the four ends may then be joined in pairs another way.

## 3. What would count

One rule, stated once, has to give both signs at every voxel and contact with nothing else put in, and light must not notice. If two statements are still needed, linking has gained nothing over 15:39Z. For new voxels: an arrival has to *make* the sign, not only pass it on, for the answer to Grant's question to be a full yes.

## 4. What is known already

*Standard:* on a net, the ends of lines can exclude although no part of the net does, if the closing move of a ring counts with a sign by the lines at its corners (Levin and Wen). Any net whatever can carry such signs (Bravyi and Kitaev). For patterns in a continuous field, the number of times a pattern is linked with itself decides whether half spin is allowed: only if that number is odd (Krusch and Speight). So little here is new as mathematics. What is asked is whether it applies to *this* surface, and what it leaves to be put in.

## 5. Expected by head before this note was fixed

- **Only two choices (Q400).** A voxel's loop and a gap's loop that cross can both be at rest only if $e^{2i\theta}=1$. So θ is nought or half a turn. **Exclusion is then all or nothing, and the reason is that light's magnetic part has to pass through both voxels and gaps.** With loops on one side only, any angle would do.
- **Light does not notice (Q401).** Give each closed pattern of lines a sign, minus if its strips have an odd number of full twists in all. That turns one rule into the other. So the two media have the same levels, and a push of any size, on any part, keeps them the same. **An empty medium cannot tell which rule it has.**
- **The (2,3) (Q404).** A line that goes p times round one way of a handle and q times the other has p times q full twists. Once each way: one, minus. A (2,3): six, plus. So a (2,3) line lying on the surface is not where the minus comes from.
- **Swap and turn (Q405, Q407).** Take a belt and exchange its two ends without turning them: it now has one full twist. So on a ribbon a swap *is* a full turn, and one sign serves for both.
- **Which of these can fail.** Q400, Q401, Q404, Q407, Q409, Q410 and Q412 can hardly fail; I have worked them by head. Q402, Q403, Q405 and Q406 are known for a smooth surface in space; they test whether my reading of the rule is right on the real film, with nothing marked by hand. Q408 and Q411 I have worked by head once and could have wrong.
- **Q413 I expect to fail.** The neutron and the neutrinos have half spin and no charge.
- **Arrivals (Q409, Q410).** An arrival lets lines ride along; it hands the rule on to the new voxel and does not choose it. If every move gains, the lowest state has no minus in it anywhere (*standard*), and a swap counts plus. Neither the rate nor the push can change that: they are sizes, and the sign is a yes or no.
- **What I do not expect linking to give:** the tie between spin and motion, the half-full sea, the bend, and equal top speeds.

## 6. The lines, fixed before any is worked by script

- Q400: "two choices: on closed blocks of 8 and of 64 voxels, loops round voxel necks and loops round gap necks can all be at rest together only when the angle counted per line is nought or half a turn, while with loops of one kind only every angle passes"
- Q401: "light the same: under the sign rule every loop move on those blocks is the plain move with the signs of the line patterns relabelled, so that with no ends present all levels are those of the plain rule whatever the stores and the closing strengths are"
- Q402: "flat loops: on the four-port film with equal shares a loop round any neck, of either kind, lies flat, with no full twist, and the loop of a voxel neck and the loop of a gap neck cross exactly once, net, when that contact is one of the six in the ring round the gap neck, and not at all, net, otherwise"
- Q403: "the sign is the twist: for each of at least 500 closed lines drawn at random on that film, the sign that builds up loop by loop under the sign rule, in any order of the loops, is minus exactly when the strip that the line makes on the film has an odd number of full twists"
- Q404: "one and one, two and three: on that film a line that goes once each way round a handle has one full twist and counts minus, and a (2,3) line has six and counts plus"
- Q405: "swap and turn: read off that film alone, the sign rule makes a swap of two ends count minus at every voxel and through every three of its ports, and makes one full turn of all that lies beyond a neck count minus for every line through the neck, for necks of both kinds, while the plain rule gives plus for both"
- Q406: "the electron's own wave: the two-part wave of section 9AQ, carried once round any of at least 500 closed lines on that film that do not cross themselves and held at a fixed angle to the line, comes back with the opposite of the sign that the sign rule gives the line"
- Q407: "not to be parted: at a neck whose loop is at rest the swap and the turn carry the same sign, under either rule, and they differ only where half a fluxoid is parked in the neck"
- Q408: "not supplied: on a flat patch, with hops alike in every direction that read the same when time runs backward, the two lowest turning states of an end, half a unit each way round, are not joined by any hop of first order in the wavenumber, and they are joined once the line's direction at the end reverses with time"
- Q409: "handed on: an arrival adds one voxel, two contacts, one independent ring and no charge, and on blocks of 64 voxels grown by 128 arrivals at random places every old loop and every old swap keeps its sign, all loops can be at rest together, and a swap counts minus at every voxel, old or new"
- Q410: "not made: on a small net where arrivals, departures and hops all gain, the lowest state of two ends is even under their swap at every arrival strength from 0.01 to 10 times the cost of a voxel and at every steady push from nought to 0.99 of that cost"
- Q411: "speeds not tied: on the four-port net light's long-wave speed is the square root of 32/3 times store times closing strength and an end's top speed is 2.309 times its hop, both to 1 per cent and in contact lengths over Planck's constant over two pi, and if the hop alone closes the rings then at light's measured strength the end is more than 500 times as fast as light wherever making an end still costs energy"
- Q412: "slow but many: at the measured expansion one voxel sees an arrival once in four to five billion years, and a space of the electron's length cubed, with voxels 5e-28 m apart, sees more than a million in each of the electron's beats of 1.3e-21 s"
- Q413: "all particles: of the photon, the electron, the muon, the neutrinos, the W, the Z, the Higgs, the pions, the proton, the neutron and the nuclei of deuterium, helium-3 and helium-4, every one with an odd charge has half spin and every one with an even charge has whole spin"

**What each outcome would show.** Q400 failing: exclusion could be partial, against the measured limit. Q401 failing: the rule costs light something, and linking is no free gift. Q402 or Q403 failing: my picture of strips on this surface is wrong. Q405 failing, or Q407: spin and exclusion are still two statements. Q406 failing: the end of a line is not the kind of unit the matched surface's electron is. Q408 *failing* would be good news: the tie of spin to motion would come from linking as well. Q410 *failing* would be the best news for Grant's idea: new voxels alone would make the sign. Q411 failing: the two speeds are tied after all. Q413 failing: the electric line cannot be what carries this sign for every particle.

**What it cannot show.** Why the rule is the sign rule and not the plain one. What a voxel does inside. Where the bend and the half-full sea come from. Whether flow does come in whole lines.

## 7. Sources

From the branch:

- `research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half-a-unit-of-turning-at-each-contact-and-a-sign-by-order-at-each-voxel-neither-brings-the-other-but-the-electron-needs-both_result.md`:69: "A contact passes a wave with half a unit of turning about its own axis, either way round."
- `research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half-a-unit-of-turning-at-each-contact-and-a-sign-by-order-at-each-voxel-neither-brings-the-other-but-the-electron-needs-both_result.md`:70: "Two hops through different ports of one voxel count opposite by their order."
- `research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half-a-unit-of-turning-at-each-contact-and-a-sign-by-order-at-each-voxel-neither-brings-the-other-but-the-electron-needs-both_result.md`:20: "At the ports neither sign brings the other."
- `research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half-a-unit-of-turning-at-each-contact-and-a-sign-by-order-at-each-voxel-neither-brings-the-other-but-the-electron-needs-both_result.md`:72: "one turn leaves the ties twisted and two do not"
- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:86: "Exclusion, the two-part wave and the sea are put in."
- `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md`:48: "It gives exclusion."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:795: "May light's magnetic part pass through voxels and gaps, while its electric part rides the surface?"

Looked up on 2026-12-24 (as summarized to me, not the full papers):

- Plain parts that give light and excluding ends, with the ring's sign by the lines at its corners; the two speeds are not tied there: Levin and Wen, <https://arxiv.org/abs/hep-th/0507118>, <https://arxiv.org/abs/cond-mat/0302460>
- In that kind of medium "all fermionic excitations must carry some gauge charges", and the neutron and the neutrinos then ask for a further field: Wen, <https://arxiv.org/pdf/1709.03824>
- Signs of this kind on any net, one two-state part on each contact: Setia, Bravyi, Mezzacapo and Whitfield, <https://arxiv.org/abs/1810.05274>
- "Hopf solitons can be quantized as fermions if their Hopf charge is odd": Krusch and Speight, <https://arxiv.org/abs/hep-th/0503067>
- Linking numbers, spin and exchange: Wilczek and Zee, 1983, <https://doi.org/10.1103/PhysRevLett.51.2250>
- The sign of a closed line on a surface as a rule of the form q(a+b) = q(a) + q(b) + a·b: Johnson, <https://math.mit.edu/~hrm/palestine/johnson-spin-structures.pdf>
- Moves that all gain put units without exclusion lowest: Nie, Katsura and Oshikawa, <https://arxiv.org/abs/1302.0013>
- Exclusion for electrons holds to better than two parts in $10^{43}$: VIP-2, <https://www.eurekalert.org/news-releases/1115304>
- The same minus in a circuit: half a fluxoid moved round an island with one odd charge: Pop and others, <https://arxiv.org/abs/1104.3999>
