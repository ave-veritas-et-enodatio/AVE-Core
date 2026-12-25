# Is there still exactly one light electron when every contact holds several lines? Definitions and tests

**Date:** 2026-12-25, 01:15Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Six lines, Q266 to Q271. **None is worked by script at this commit;** section 6 says what is known or expected by head. Paper only: levels of fixed media, sums over waves, one small block worked exactly. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the end of a line among other lines on the same contacts. *Where:* bulk of the grain for Q266 to Q270; the voxels' surface for Q271. *How fast:* at rest; light's own jitter is kept. *How strong:* small signal. *Depends on our net:* Q271 is for the four-port net, Grant's working assumption; Q268 is worked for three nets; the rest is for the cubic grain of section 9CD.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight, and the electron's top speed set equal to light's.
**Labels.** *Grant*: Grant's own words. *Mine*: un-audited. *By head*: worked without a script. *Standard*: textbook or published. *Bookkeeping*: could not have failed.

---

## 1. What is asked, and by whom

Two results of today sit badly together. The count of exactly one light electron (section 9CD of the living document) was made for the end of one line, with no other line beside it. And 1/137 asks, in a plain medium, for contacts on which the number of lines jitters by about three either way (section 9FB). The data sheet puts this first among its risks. **If other lines on a contact change the count, the medium falls.**

*Grant has not chosen this step.* It was offered on a card and is worked while Grant is away.

## 2. Words, defined

- **The medium** is that of the data sheet, with energies in $v\hbar/a$. Turning $T=6$, sliding and stepping $L=W=1$, a strip one step long $D=3$. An end costs $-\frac12$ in voxels and $+\frac12$ in gaps, counted from the balance.
- **The lines on a contact,** $n$: those that run one way less those that run the other.
- **Light at 1/137.** Store and stiffness as seen by long waves, with light's speed equal to the electron's top speed of 0.733: $U=0.0672$ and $J=7.99$. Then $\sqrt{J/U}=10.9$, and $n$ jitters by 2.9.
- **What an end does to a contact:** a move from grain to grain adds a line to that contact or takes one off. Turning on the spot does neither.
- **A plain contact** takes a further line as readily whatever $n$ is.
- **A contact with lanes** has $2S$ places side by side, each with a line one way or the other. A further line then goes on with the strength $\sqrt{(S-n)(S+n+1)/S(S+1)}$ of its full value. *Standard:* that is how $2S$ alike two-state things act together.
- **The window:** an end's cost may shift by less than $\frac12$ on both sides together before one of the sides changes its kind.

## 3. What other lines could do, by head

1. **The half spin and the minus stay.** An odd number of ends has states in pairs, whatever else is there (*standard,* from time run backward counting minus twice over). And which line goes on in which lane does not matter: where two strips lie side by side and are cut and rejoined, no crossing is made or lost, so the number of full twists stays odd or stays even.
2. **On a plain contact nothing changes to first order.** A further line goes on with the same strength at any $n$. That is what section 9CD assumed without saying so. What is left is light's own jitter, which weakens moves a little, and the pull of the charge.
3. **On a contact with lanes a further line goes on less readily the fuller it is.** Moves weaken, so an end gains less and costs more, on both sides alike. That is a shift of the coarse dial. If moves got very weak, other waves would come close to the first one.
4. **Lanes also limit 1/137.** With $2S$ lanes the jitter cannot be large. Weakening of the ring moves alone acts as a store $U=zJ/S^2$, with $z$ the number of smallest rings at a contact: 4, 6 and 10 on the cubic, the four-port and the three-port net. So $1/\alpha\le4\pi S/\sqrt z$, unless a further part takes some of the store away.
5. **A hazard that is not worked here:** if two strips on one contact could change lanes as easily as they stay in them, the two ways would count opposite and cancel. A second line could then not go on at all. So lanes have to keep their lines apart. For an ease $r$ of changing lanes a further line goes on with the strength $(1-(-r)^{n+1})/(1+r)$, which is nought for odd $n$ at $r=1$ and tends to $1/(1+r)$ otherwise.

## 4. What would count

- **For the medium:** one light electron in every case that belongs to 1/137, with a shift well inside the window.
- **Against it:** a second wave that comes to nought; a shift that leaves no electron; or an effect that differs between voxels and gaps.

## 5. What is worked

- **Q266, Q269.** *A block worked exactly:* one ring of four grains and four contacts, with the four lowest ways to stand. The medium splits into two halves that are mirror images, and one is kept. All states of ends, up to eight at once, together with all numbers of lines, up to eight round the ring. Lines follow the ends exactly. The state of least energy is found for each cost. Where it changes into one of another kind, the overlap of neighboring states drops to nought. That is where a light wave passes nought.
- **Q267.** The endless medium with all of light's waves, to second order: the pull of the charge with the filled sea counted, the weakening of moves by the jitter, and the giving out and taking back of light.
- **Q268.** The least number of lanes for 1/137, by point 4, with the sea's 9 of 137 taken off. The formula is checked against one ring worked exactly.
- **Q270.** All 24 ways to stand, with every move between grains weaker by a common factor $f$, and the turning on the spot as it was. The cost is counted anew from the balance. *The margin* is the further fall in cost at which the next wave comes.
- **Q271.** *Harsher than nature:* on the voxels' surface, 5 grains to a voxel radius and equal shares, the lines and light's angles are frozen in one chance pattern with the spread and the spectrum of light's own jitter. In nature the jitter is fast and averages out.

## 6. Expected by head before this note was fixed

- **Q266.** On this small ring the lines jitter by 1.6. The shift should be some hundredths.
- **Q267.** The pull is known, 0.006. The jitter of the angle is about 0.12, which weakens moves by 0.7 per cent and costs about 0.04. Giving out and taking back light works the other way, by about as much. I do not know which wins.
- **Q268.** 41, 50 and 64 lanes. *Arithmetic,* but for the check of the formula.
- **Q269.** With 40 lanes some hundredths more. With two lanes the shift may be of the order of the window.
- **Q270.** By the formula of the four lowest ways the margin is $4f-0.72f^2$, or 3.3 at $f=1$. Section 9CD found 2.1 below the cheap side, so 2.6, with all 24 ways. I scale by that: one half is reached near $f=0.17$.
- **Q271.** Moves are weaker by 1.1 per cent on average and by 1.6 per cent at random. The electron's weight at equal shares is 0.24 $v/R$ without lines. It should shift by about a tenth.
- **Could hardly fail:** Q268. **Could go either way:** the figures in all the others.

## 7. The lines, fixed before any is worked

- Q266: "the block worked exactly, plain contacts: with store and stiffness at 1/137 the lines on a contact jitter by 1.3 to 2.2, the state of least energy changes its kind exactly once as the cost falls from one half above to one half below the place where it does without light, and the place shifts by less than 0.1"
- Q267: "the endless medium: light's jitter and the charge's pull together shift the cost of an end at rest by less than 0.1 in voxels and in gaps, and by the same in both to 0.03; and at the three other places that turning inside out leaves alone no level comes nearer than 1 to nought on either side"
- Q268: "lanes for 1/137: on one ring with 40 lanes the jitter of the number of lines agrees with the formula to 5 per cent; and 1/137 then needs between 35 and 70 lanes on each of the three nets"
- Q269: "the block with lanes: with 40 lanes the state of least energy changes its kind exactly once in the same range and the place shifts by less than 0.15 from where it is without light; and with two lanes it still changes exactly once between 1.5 above and 1.5 below that place"
- Q270: "weaker moves: with all 24 ways to stand the first weightless wave is a single one at rest for every f from 0.3 to 1, with a margin of at least one half, and the margin falls below one half at some f between 0.08 and 0.3"
- Q271: "frozen lines on the voxels' surface: with 40 lanes and for each of ten chance patterns there are exactly two levels up and two down within 0.6 v/R of nought, and the next is more than 1.2 v/R away"

**What each outcome would show.** Q266 or Q267 failing in the count: light at 1/137 and one light electron do not go together, and the medium falls. Failing in a figure only: the coarse dial has to be set anew. Q268 failing: my formula for lanes is wrong. Q269 failing: contacts with lanes are no home for this electron. Q270 failing: the count rests on strong moves more than I think. Q271 failing: uneven contacts can hide or double the electron.

## 8. What it cannot show

What keeps lines apart in their lanes. Whether the flow in one strip disturbs the spin at the end of another. Strong pushing between ends. The block is small and the sums for the endless medium are of second order; neither is a proof for the whole.

## 9. Sources

From the branch:

- `research/2026-12-25_data-sheet-of-the-working-medium-its-parts-what-each-one-carries-the-limits-it-works-within-what-would-break-it-and-the-open-risks_note.md`:87: "The count of exactly one electron (9CD) was made for one end at a time"
- `research/2026-12-25_equal-top-speeds-do-not-fix-one-over-137-they-make-it-lights-stiffness-in-the-electrons-own-moves-lights-parts-never-move-a-lines-end-and-moving-ends-give-light-too-little_result.md`:22: "at 1/137 the number of lines on any contact jitters by about three either way"
- `research/2026-12-25_an-end-that-reaches-into-voxel-and-gap-leaves-exactly-one-light-electron-if-what-runs-along-its-two-wires-is-the-same-for-electron-and-positron-as-power-is-and-none-with-an-electric-current_result.md`:116: "The pull between them through light, and any pull between strips, is left out."
- `research/2026-12-25_an-end-that-reaches-into-voxel-and-gap-leaves-exactly-one-light-electron-if-what-runs-along-its-two-wires-is-the-same-for-electron-and-positron-as-power-is-and-none-with-an-electric-current_result.md`:83: "three more waves come only where an end costs −2.6."
- `research/2026-12-25_one-supply-for-every-part-keeps-the-electrons-weight-still-and-leaves-one-dial-for-each-of-the-three-values-set-by-hand-but-the-charges-own-field-cannot-pay-for-a-lines-end_result.md`:81: "What the same field adds to the end's cost once the filled sea is counted"
- `research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`:77: "The sign is settled at each crossing on the spot"
