# Published results for media of this kind: six questions, fixed before the search — PREREG

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** survey of published work, hypothesis level. Reading and arithmetic only. No
engine code, nothing stepped in time, no KB or manuscript edit, no claim minted, no matrix
row, no status changed.

**What this is.** The frozen part of the second of two ways of extending the work on paper
that Grant agreed to. The questions, what counts as an answer, and what I expect are
committed before any search is made, so that the survey cannot keep only what suits. The
result goes in a separate note in a later commit.

**Grant's words.** *Grant* (2026-12-22, 15:52Z): "Yes I agree, 1 and 2 first". The second of
the ways put to him read: "Borrowing published results. This medium is a textbook lattice
model, so much of what a big run would tell us already exists in the literature."

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. What "media of this kind" means here (frozen)

The medium on this branch is, in the literature's terms:

- an angle on every link of a net, with a ring energy that repeats every whole turn and the
  quantum rule on the angle: lattice electrodynamics with a closed (compact) angle, in three
  space dimensions, at zero temperature;
- with one angle on each site, of fixed size, coupled to the link angles with unit charge: a
  charged field of fixed length (a rotor), also the model of an array of Josephson
  junctions with loop inductance;
- on the srs net, which the literature also names the K4 crystal, the (10,3)-a net and the
  hyperoctagon lattice.

A published result is *for this kind of medium* if it is for these three together or says
it does not depend on the differences. It is *for a neighbour* if the lattice differs (most
work is on the cubic lattice), or the matter differs (a field free to change its size; pairs
of charge two), or the angle is not closed. The difference is to be stated each time.

## 2. Rules (frozen)

1. A statement is taken from a source only if the source was retrieved during the survey and
   the statement is quoted or given with its place. Anything else is marked "from memory".
2. No published number is carried over to the srs net unless the source says it does not
   depend on the lattice.
3. Each question ends in one of three outcomes: **ANSWERED** (for this kind of medium),
   **ANSWERED FOR A NEIGHBOUR** (with the difference stated), or **NOT FOUND** (in the
   searches made, which are listed).
4. Where a source contradicts something already written on this branch, the branch's note is
   named and the contradiction recorded. Earlier notes are not edited.

## 3. The six questions (frozen)

- S1: "S1 the states of the medium: which distinct states does lattice electrodynamics with a closed angle and unit-charge matter of fixed size have in three space dimensions, and is there one with free light"
- S2: "S2 the edge: is the change from the free-light state to the in-step state continuous, or one at which the two states can sit side by side at one coupling"
- S3: "S3 a light unit: what does it take, in a medium of this kind, for a charged unit to be far lighter than the grain's scale, and is there a known limit on how light it can be at a fixed strength of charge"
- S4: "S4 exclusion and two-part waves: which media of this kind have units that obey exclusion and move as two-part waves, what had to be added to get them, and is there published work on the srs net itself"
- S5: "S5 a lump held by its own charge: does a medium with matter of fixed size allow one, and what is the least charge it needs"
- S6: "S6 slips of a winding: what is the published rate at which a ring of junctions slips a winding, in terms of this branch's J and U"

## 4. What I expect, written before searching (mine, from memory)

- S1. Three regions: free light at weak charge and weak coupling; an in-step region; a
  confined region at strong charge. For unit charge the last two are joined with no edge
  between them (Fradkin and Shenker 1979). The free-light state is separate from both.
- S2. Not known to me. In four dimensions a charged field coupled to light is said to make
  the change weakly discontinuous by the light's own fluctuations (Coleman and E. Weinberg
  1973). For matter of fixed size on a lattice I do not remember the result.
- S3. Closeness to a continuous edge, to about $(m/M)^2$, with nothing to protect it for a
  whole-number unit; and a charged scalar's coupling is driven to zero as the grain is taken
  away (the theory is "trivial"), which bounds how light the unit can be at fixed charge.
- S4. Levin and Wen's rotor models: fermions after a sign is added to the ring term, Dirac
  waves after half a turn of phase per doubled plaquette; on the cubic lattice. On the srs
  net I expect published band structures with threefold points at the zone centre and at H
  and twofold points at P (the K4 crystal), and spin models on the hyperoctagon lattice.
- S5. Such lumps need a matter field free to change its size and a suitable energy, and a
  least charge well above one. For matter of fixed size I expect none.
- S6. The amplitude falls as $\exp(-\sqrt{8E_J/E_C})$ per junction, with $E_C$ the charging
  energy of one pair on the junction's capacitance. The small-cluster result's failed test
  used this with $E_C$ taken as $U$. If $E_C$ is $U/8$ in this branch's terms the exponent
  is $8\sqrt{J/U}$ and the failed expectation was a slip of mine in the conversion. To be
  checked against the source.

## 5. What the survey will not do

- Derive anything new, or run anything.
- Claim that a result for the cubic lattice holds on the srs net.
- Start the sign that gives exclusion. That is the first option of the choice now with
  Grant.
