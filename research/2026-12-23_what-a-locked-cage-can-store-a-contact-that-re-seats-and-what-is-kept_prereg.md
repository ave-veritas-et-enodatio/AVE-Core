# What a locked cage can store: a contact that re-seats, and what is kept

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Program step started on Grant's
spoken word (§0). This note is committed before its tests are run. The order of commits can
show only that order; what was worked or known beforehand is declared in §5, and it is a
great deal: the first three tests follow by head from counts already on this branch.
Hypothesis level. Nothing here is a ruling. Paper only: the rank and the null vectors of
fixed tables of numbers built from fixed arrangements of spheres, and static searches for
those arrangements (the path a search takes means nothing). Nothing is stepped in time and
no engine code is used.

**Tags.** Kind: a count of the strain patterns a defined object can keep, and the sizes
that go with them. Where: one cage of seven to thirteen spheres (local, three grains).
How fast: static. How strong: small signal, first order in the step over the diameter.
Depends on our net: not on the net. The srs net contains no trapped sphere, and its closed
chains have ten members.

**Labels.** *Grant*: his words. *Standard*: textbook. *Exact*: algebra or a count. *Mine*:
my argument, unaudited.

## 0. What was asked

The step was offered on a card with the rolling-contact result: "What a locked cage can
store. I work out the wound-in strain a locked cage can hold if a contact re-seats by whole
steps, and the energy ratios between its states. The step rule would be an assumption of
mine." It was not the option I recommended.

*Grant* (spoken, machine-transcribed, may be misheard; 2026-12-23 13:18Z): "Okay, let's go
ahead and kick that off in parallel then." He had just been answered that the lossless
kind of memory is a whole number wound into a closed loop, as flux is trapped in a
superconducting ring, and that this pointed to the step above. "That" is read as this
step. Spoken a few minutes earlier, recorded as said and not as a request: "I think what
we're trying to do here is determine the memristor type action of how an electron forms.
Or rather, a before and an after some transitory step." and "We're also missing the
stability criterion, right?"

His word covers this paper step. It is not a ruling that touching voxels roll, that a
contact re-seats, or that the cage is the electron.

## 1. Assumptions, frozen

- **K1. The cages.** Equal spheres, $d = 1$. Seven round one and eight round one as in
  the rolling-contact test: the stored arrangement of seven, the zigzag of eight, and 200
  more of each found by the same search. Six round one in two triangles (antiprism). For
  the report W8: seven round one bent, by a static search, until two spheres that are not
  neighbours in the chain also touch; and the shell of twelve round one.
- **K2. A contact is a spring between two seats.** The contact law is the first medium's
  (Sources): slide is the part of $\Delta = u_j - u_i - \tfrac d2(\theta_i+\theta_j)\times n$
  across $n$. Each contact resists slide with stiffness $k_t$, measured from where its two
  seats face each other. Twist and roll cost nothing unless a test says twist is gripped.
  With centres free a contact also resists push with stiffness $k_n$. This is the rolling
  rule of the last test made stiff instead of absolute; the counts of that test are its
  limit.
- **K3. A re-seat (mine, assumed).** A contact may let go and take hold again with its
  seats moved by a vector $s$ across the contact. Afterwards its spring is slack when the
  two surfaces have slid by $s$. A **whole step** is a re-seat of one fixed length $p$,
  small beside $d$. **$p$ is not derived and is a new length.** Every energy below is in
  units of $\tfrac12 k_t p^2$, the energy of one step with every sphere clamped.
- **K4. What is kept.** After a re-seat the spheres settle to the least energy. The
  **kept fraction** of a step is the energy then left, over $\tfrac12 k_t p^2$. A **kept
  state** is a pattern of re-seats whose energy no motion of the spheres can remove. The
  number of independent kept states is conditions less rank of the table of conditions
  (*exact*; it is the number of spare conditions of the last test).
- **K5. The let-go rule (mine, assumed, for W4 and the last figure of W5 only).** A
  contact lets go when its spring is stretched by more than $p/2$, half-way to the next
  seat. So a pattern of whole steps stays where it is put if, after settling, every
  contact is stretched by less than $p/2$. A different let-go point moves the pass mark
  of W4 in proportion.
- **K6. Two settings**, as before. *Centres held*: three turning freedoms a sphere; what
  holds the centres is not modelled, and the net force of the contacts on each centre is
  what it must supply. *Alone*: centres free, six freedoms a sphere, the six motions of
  the whole cage as one body not counted.
- **K7. Rank.** A singular value below $10^{-9}$ of the largest is taken as zero.

## 2. The tests, frozen

W1, W2 and W3 can fail only if my reasoning of §5 is wrong or some arrangement is special.
W4 can fail and I do not know its answer. W5 to W9 are reports with no pass mark.

- W1: "W1 the counts (bookkeeping): with twist free, the number of independent kept states equals conditions less rank and is 4 for seven round one with centres held and 0 for it alone, 6 and 1 for eight round one, 3 and 0 for six round one in two triangles, for the stored arrangements and for every one of 200 arrangements each of seven and of eight"
- W2: "W2 seven alone keeps nothing: with centres free and twist free, a unit re-seat at any of the 14 contacts of seven round one, in either of two directions across the contact, leaves a kept fraction below 1e-9 once the spheres settle, in all 201 arrangements, with push and slide equally stiff"
- W3: "W3 the hold carries it: with centres held, no mix of the four kept states of seven round one leaves the eight centres free of net force, and none can have that force taken up by pushes along the 14 contacts; pass if, over mixes of unit size, the least size of the force left after the best such pushes is above 1e-6 of the greatest, in all 201 arrangements"
- W4: "W4 one step holds: with centres held and twist free, the greatest kept fraction of a unit re-seat, over all 14 contacts and all directions across them, is under one half in all 201 arrangements of seven round one, so that by the let-go rule a single whole step stays where it is put"
- W5: "W5 report, where the store sits and how much one contact can take: for seven round one with centres held, the share of the store on the seven contacts to the trapped sphere, the number of storing directions at chain and at hub contacts, the least and greatest kept fraction, and the greatest number of whole steps one contact holds in one direction before some contact lets go"
- W6: "W6 report, what the hold feels: for kept states of seven round one of unit size, the net force and net turning moment of the forces on the eight centres, the size and the trace of their first moment, and the force on the trapped sphere's centre"
- W7: "W7 report, the one state eight keeps alone: for eight round one with centres free and twist free, which contacts carry its forces and the sizes of push against slide; and, with centres held, how many mixes of its six kept states can have their force on the centres taken up by pushes along the contacts"
- W8: "W8 report, more touches than a chain: counts of free motions and of kept states, alone and with twist free, for seven round one bent until two spheres that are not neighbours also touch (15 contacts) and for the shell of twelve round one (36 contacts)"
- W9: "W9 report, twist gripped: counts of kept states, alone and with centres held, for seven round one, eight round one and the two triangles"
- S1: "S1 verdict: if W1, W2 and W3 hold the verdict begins STORES NOTHING ALONE, STORES AGAINST A HOLD, meaning that a chain of seven round one with rolling contacts keeps no strain by itself and keeps four states only while something outside holds its centres and carries their force; it ends ONE STEP HOLDS if W4 holds and ONE STEP DOES NOT ALWAYS HOLD if it fails; if any of W1 to W3 fails the verdict is NOT AS COUNTED and the failure is reported first"

## 3. Method

- The tables of conditions are those of the rolling-contact test, built by the same code.
  Kept states are the null vectors of the table's transpose. With centres held and one
  stiffness, the energy kept by a pattern of re-seats $s$ is $\tfrac12 k_t\,|Ps|^2$, with
  $P$ the projection onto the kept states (*exact*, least squares).
- Kept fraction of a unit step at contact $c$ along the unit direction $t$:
  $t^{\mathsf T} G_c\, t$, where $G_c$ is the two-by-two block of $P$ at that contact. Its
  two eigenvalues are the least and greatest over directions. W4 takes the greatest.
- W3: the forces on the centres from a kept state are the sums of its contact forces; the
  part that pushes along the contacts cannot supply is what is left after a least-squares
  fit.
- W5, last figure: for $m$ steps at one contact along a principal direction, the greatest
  $m$ for which every contact's stretch stays under $p/2$.
- W6: first moment $M = \sum_i x_i F_i^{\mathsf T}$ over the eight centres.

## 4. What would change the picture

- If seven alone kept a state (W2 failing), a lock would carry its own strain and the
  hold would not be needed.
- If W4 fails, a single step at some contact falls back by itself and the store is
  smaller than the count says.
- If the step $p$ could be fixed by the geometry of the spheres, the energies would have
  a size. §5 item 8 says why I think it cannot.

## 5. Declared: worked or known before this note was committed

1. **The counts of W1** for seven and eight are in the rolling-contact result (Sources).
   For the two triangles they follow from its saved result by arithmetic: 12 contacts,
   21 turning freedoms, nothing turns, so 24 less 21 is 3 with centres held; alone, 36
   conditions against 36 freedoms beyond the six and nothing moves, so none.
2. **By head, a chain round one is exactly balanced.** A closed chain of $k$ round one
   has $N = k+1$ spheres and $2k = 2N - 2$ contacts. Alone, with twist free, that is
   $6N - 6$ conditions against $6N - 6$ freedoms beyond the six, so kept states and free
   motions are equal in number: none of either when $k$ is odd, one of each when $k$ is
   even. The two triangles have the same count. With centres held, kept states less free
   motions is $k - 3$. (*Standard*, from memory and not looked up for this note: this is
   the counting rule of Maxwell for frames.)
3. **W2 by head.** With no spare condition the table has full rank, so any re-seat can be
   met exactly by a motion of the spheres, and to first order nothing is kept. The exact
   conditions then have a solution near by (*standard*: the implicit function theorem).
4. **W3 by head.** A kept state of the held cage whose forces on the centres vanished, or
   could be taken up by pushes along the contacts, would be a kept state of the cage
   alone. There is none.
5. **By head, from the saved "which contact matters" figures** (Sources). Opening a chain
   contact leaves three kept states and opening a hub contact leaves two, so a chain
   contact stores along one direction only and a hub contact along both. The storing
   direction at a chain contact is square to the slide that the freed motion makes there.
6. **By head.** The forces on the hold add to nothing, have no net turning moment, and
   their first moment has no trace, because every contact force is across its contact.
   So the hold feels no squeeze, only a shear-like pair. W6 should show these as zeros.
7. **By head.** The kept fractions lie between 0 and 1 and add, over all contacts and
   both directions, to the number of kept states. For seven held that is 4 over 21
   storing directions, a mean of 0.19. Steps at one place in one direction keep energy as
   the square of their number. The let-go rule was tried by head on the two simplest
   cases: both spheres clamped (fraction 1, the contact falls back, nothing kept) and
   everything free (fraction 0, the step stays and keeps nothing).
8. **By head: smooth spheres have no whole step of their own.** Turn one sphere a whole
   turn about any axis and every seat on it is back where it was; nothing is kept. So
   $p$ has to be a new length, such as the pitch of teeth, which this model does not have.
9. **By head, counts for W8 and W9.** Each touch beyond a chain's adds three conditions
   alone, so seven round one with one more touch should keep three states with nothing
   free; the shell of twelve, 108 less 72, should keep 36 if nothing moves. Twist
   gripped, if nothing moves: seven alone 56 less 42 is 14, held 42 less 24 is 18; the
   two triangles alone 48 less 36 is 12.
10. **The picture put to him before he spoke**: trapped flux in a superconducting ring,
   which changes only by whole steps. And from the Volume 9 review of this morning
   (branch note of today): the corpus's ratified split between what persists, which is
   lossless, and what crosses (Sources). This step takes the crossing to be one re-seat
   and what persists to be the kept state.
11. Nothing was computed for this note before it was committed. The answer to W4 and the
   figures of W5 to W7 are not known to me. No published result was looked up for it.

## 6. Expected

W1, W2, W3 hold. W4: I expect it to hold, from the mean of 0.19, without knowing the
spread. W5: more than half the store on the hub contacts; one direction at chain
contacts, two at hub contacts. W6: zeros as in §5 item 6 and a first moment that is not
zero. W7: one mix of the six. W8: nothing free and three kept; nothing free and 36 kept.
W9: as in §5 item 9; eight not known. Verdict expected: STORES NOTHING ALONE, STORES
AGAINST A HOLD, ONE STEP HOLDS.

## 7. Not attempted here

No figure is aimed at, and the muon's ratio is not tested here. Not attempted: how a
re-seat comes about, and where the energy it frees goes; what holds the centres; a whole
step of twist; the motion of a cage that carries a kept state; any link to a (2,3).

## Sources

- `research/2026-12-21_derivation-01-small-signal-wave-equation_prereg.md`:45: "\Delta = u_j - u_i - \tfrac{d}{2}\,(\theta_i + \theta_j)\times n"
- same file :53: "Four stiffnesses: push ($k_n$), slide ($k_t$), twist ($k_w$), roll ($k_r$)."
- `research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md`:143: "| Seven round one | centres held | 24 | 28 | 24 | 4 | 0 |"
- same file :144: "| Seven round one | centres free | 42 beyond the six | 42 | 42 | 0 | 0 beyond the six |"
- same file :145: "| Eight round one | centres held | 27 | 32 | 26 | 6 | 1 |"
- same file :146: "| Eight round one | centres free | 48 beyond the six | 48 | 47 | 1 | 1 beyond the six |"
- same file :169: "sphere: one free motion comes back, whichever contact it is. Open instead one"
- same file :195: "So this smaller cage pins the place, stops all turning and is rigid when taken alone."
- `manuscript/ave-kb/common/retention-transition-split.md`:15: "Does a state survive with the **drive off**?"
- same file :16: "An arrow here is **licensed only from counting**"
