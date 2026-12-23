# Settling, the far boundary and four circuit basics: a review of today's steps, what stands and what is redone

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. A record of three remarks by
Grant, a check of what he was answered, and a review of today's steps against them.
Nothing is computed here. Worked by head; the parts that can be tested go into the next
test note. Hypothesis level. Nothing here is a ruling.

**Tags.** Kind: a review and a restatement, with bookkeeping. Where: bulk, far from any
pattern. How fast: static for the review; section 2 is about how the static state is
reached. How strong: small signal throughout (gravity is at most two parts in a million
in the solar system). Depends on our net: section 3.3 depends only on the net being
regular; the rest does not depend on the net.

**Labels.** *Grant*: his words. *Standard*: textbook, from memory and not retrieved
today unless a source is given. *Corpus*: read today at the line given. *Mine*: my
argument, by head, unaudited.

## 0. In plain words

**Nothing needs a restart, every tested result from today stands, and one thing is
redone.** The thing redone is how "the spacing closes near a mass" was written this
morning: as spheres sitting closer together in a flat space. Counting sections shows that
shifting the spheres of a regular net cannot do what gravity is measured to do to light
(section 3.3). The step now open, why the spacing closes near a mass, is restated as a
count of sections before it is worked.

**Four circuit basics do most of the sorting** (section 3): bias against small signal;
a contact as a lossless two-port; counting the sections of a line; and Gauss's law on a
network.

**On settling** (section 2): a lossless medium settles only by sending waves away, so
what the far boundary does matters. Balance does not explain a fixed pull, because
springs balance too. What balance does say is that no local rule can set the level of
the pull.

## 1. His words

*Grant*, 2026-12-23. The first two were spoken (machine-transcribed; may be misheard);
the third was typed.

- 16:50:40Z: "Are we missing the dynamics of our action of equalization or minimization
  of energy? Which would be wave reflection, minimization, or impedance mismatch and
  impedance matching?"
- 16:51:29Z: "Wolf versus macroscopic effects again in the Machian boundary. Let's have
  all of this fed back into the current thread that's actively running and see if it
  wants to redo anything or restart." (The first word is read here as "Local".)
- 16:56:42Z: "Any fundamental analysis we’re missing here, like large or small signal,
  any fundamentals of electrical engineering that could just make sense of this in
  shortcut the exploratory side"

At 16:47:14Z he had chosen "Why spacing closes near a mass" as the next paper step. None
of the three remarks is a ruling, and none is a go-ahead for a run or for an edit to an
existing file.

## 2. Settling: what he was answered, checked

He was answered three things. Each is checked here against standard physics and the
branch.

1. *"Only statics has been done."* **Half right.** Light's motion on the contact pattern
   is worked and was tested again today across a step in the constants. What has no rule
   of motion is the spheres' side: nothing on the branch says how a spacing, a crowding
   or a level of pull changes in time.
2. *"A lossless medium cannot simply minimise; it settles by sending waves away, so
   settling is a matching question."* **Right** (*standard*). Three things follow.
   - It needs somewhere for the waves to go. A line that is lossless and mismatched at
     both ends rings for ever; it reaches its steady state only if the far end takes the
     steps in, which is what a matched load does. So the far boundary of the medium has
     to act as a matched load, or lie beyond reach. This is where his remark on the
     far boundary bites. What that boundary is belongs to the items he set aside on
     2026-12-21 and is not opened here.
   - What is left after settling is what cannot leave. That is a different rule from
     "lowest energy". It is his own remark of 2026-12-21 (Sources 11), and it is the
     making process that the pick-one step found missing (Sources 10).
   - Whatever carries the settling of gravity is measured (*standard*, from memory): its
     changes travel at light's speed to about one part in $10^{15}$ (the 2017 neutron-star
     merger), and they are sideways waves of two kinds, not a breathing wave. A single
     number for spacing or crowding, moving on its own, would send a breathing wave. So
     the rule of motion is far more tightly fixed by measurement than the static state.
3. *"Equalization could explain the fixed pull: contacts in a chain carry equal force at
   rest, with the level set by the bulk far away."* **Partly wrong.**
   - Balance does equalise, and on our net more strongly than on a chain (*mine*, exact):
     a sphere with three contacts in one plane at 120 degrees is in balance only if the
     three pulls are equal, and the net is connected, so at rest every contact of the
     regular net carries the same pull. This depends on our net: with more than four
     contacts to a sphere, balance leaves the pulls free.
   - But that is true for springs as well. Balance makes the pulls equal to one another
     at one moment. The delay result needs something else: that the pull on a contact
     stays the same when the spacing changes. That is a property of the link and balance
     cannot supply it.
   - Where contacts crowd, balance works against a fixed pull (*mine*, by head, in a flat
     chart). Balance of a net that is the same in all directions makes the pull across
     each unit of area the same everywhere. With more contacts crossing each unit of
     area, the pull on each must be smaller there, going as the spacing squared. A fixed
     pull on every contact and a crowding that varies from place to place are then not
     in balance by pulls alone; something has to push back. This is not resolved.
   - "The level is set far away" is **right**, and for a plain reason: a regular net
     pulled taut is in balance at any level of pull, so no local rule can fix the level.
     Only the far boundary or a count over the whole can. The corpus already lists the
     strength of gravity as an input set at that boundary (Sources 5).

## 3. Four circuit basics (*standard* tools; the applications are *mine*)

### 3.1 Bias and small signal

Gravity is the bias and light is the small signal riding on it. The bias is tiny wherever
it is measured, so gravity itself sits in the linear range, where effects add. The large
signal belongs to the mass, the pattern that reflects and holds energy in, and to black
holes. The corpus uses the same words for its own medium (Sources 6).

### 3.2 A contact is a lossless two-port

A lossless two-port that treats both directions alike is fixed by two numbers, a delay
and an impedance. Today's coupling test showed that on our net light sees those two and
nothing else. Measurement says gravity changes the delay and leaves the impedance alone
(the fine-structure constant is the same at different heights). A single store filling
up changes both. So gravity cannot be one store filling; both stores have to change in
step by the same factor. The corpus has this as its symmetric case (Sources 9).

### 3.3 Count the sections

Take a *section* to be one contact with its share of a ring. Far from any pattern and for
long waves, write, all in the net's own terms:

- $\tau$: the delay on a section, in seconds kept by a far clock;
- $g$: the number of sections along one unit of far length, where far length is laid out
  by the far region's own regular count and carried inward as a chart;
- $E$: the rest energy of a pattern; clocks made of patterns tick in proportion to it;
- $N$: the number of sections spanned by a ruler made of patterns.

Light's slowness seen from far off is $\tau g$. Three measured facts (*standard*; the
figures are in today's delay result) near a mass, with $U = GM/(rc^2)$:

- **M1.** $E$ is lower by $U$ (clocks slow by $U$; this is also a body's weight).
- **M2.** $\tau g$ is higher by $2U$, the same in every direction.
- **M3.** The impedance does not change.

Light's speed measured on the spot with local rulers and clocks is the same everywhere,
so $\tau N E$ is constant and $N$ follows from the other two.

**A. A regular net with one scale on each section.** One scale means every rate at a
place is a fixed multiple of $1/\tau$, so $E$ goes as $1/\tau$. Regular means the number
of sections between two far points is fixed, however the spheres are shifted, because a
shift changes no count. Then $g$ is fixed, $\tau$ is up by $U$ and no more, and light is
slow by $U$: **half of M2, for every law of the contact and for any shifting of the
spheres.** This is flat space with slowed clocks, which gives half the measured bending
of light (*standard*: Einstein's value of 1911).

**B. A crowded net.** $g$ is up by $U$ and $\tau$ is up by $U$, with $N$ fixed. This
meets all three facts with one scale. But the count itself is then curved: there are
more sections inside a far circle than its circumference allows on a regular net. A net
that is regular everywhere cannot do that. It needs places where the rings are not rings
of ten, or a packing with no fixed neighbours at all.

**C. A regular net with a second scale.** $g$ is fixed, $\tau$ is up by $2U$, and $E$
goes as the square root of $1/\tau$. Atoms then span fewer sections near a mass ($N$
down by $U$). It needs something in a pattern that does not follow the section's one
scale, such as an inertia that stays put while the stiffness changes. The corpus prints
two speeds of exactly this kind, light's and a rest-mass speed that goes as the square
root of the same factor (Sources 7 and 8); the signs as printed there are the subject of
his ruling of 2026-12-21 and are not re-read here. His tuning-fork remark (Sources 12) is
of this kind too: a fork's rate goes as the square root of its stiffness.

Any mixture of B and C does as well ($g$ up by $wU$, $\tau$ up by $(2-w)U$). Long waves
cannot tell them apart.

**Lumped against distributed.** Crowding slows light only if a section's delay does not
shrink with its size. A line cut into finer pieces is the same line. That is why two of
today's eight readings of the contact gave exactly no slowing.

**What this does to this morning's definition.** The coupling was written with "lab
lengths follow the spacing" (Sources 1) and "a pattern's size is a fixed count of
grains" (Sources 2). Those two together are case B. The table's entry for light seen
from far off, and the one reading that passed the delay table (Sources 4), hold for a
real crowding only. On a regular net the same reading gives 0, 1 and one half in place
of 0, 1 and 1. The coupling result had already noted that a squeeze of an elastic
packing does not supply the closing (Sources 3); this is the sharper form of that note.

### 3.4 Gauss's law on a network

Anything conserved that spreads from a point through a network in three dimensions thins
as one over distance squared, and its potential falls as one over distance. So the
one-over-distance law is not something to search a lattice for; it is what any network
gives once there is a variable whose energy only opposes differences between neighbours.
Written out for a variable $s$ (the crowding, or whatever plays its part), with energy
$\tfrac12 F\,|\nabla s|^2$ per volume and patterns whose rest energy falls as $s$ rises:

$$F\,\nabla^2 s = -(\text{rest energy per volume}), \qquad s = \frac{E}{4\pi F\,r} .$$

Rest energy plays the charge, $s$ plays the potential, and $F$ plays the permittivity. $F$
is a force. Matching Newton's law fixes it at $c^4/(4\pi G) = 9.6\times10^{42}$ newtons.
The delay result also needed a fixed force on each contact. If the two are one force up
to a pure number, the grain is of the order of the Planck length. That is counting
dimensions and is not a result. On this reading the strength of gravity is not derived;
it is the level of the pull, an input set at the far boundary (section 2).

What it is that is conserved and flows is not known. That is the open half.

## 4. Today's steps against the whole picture

| Step | Stands? | What the review changes |
|---|---|---|
| The electron's object and the cage steps (seven round one, rolling contact, what a locked cage stores, the trapped wave, roll and agree, what picks one) | Stand as recorded | Not about gravity. The rule to try for what picks a pattern is "what cannot leak" in place of "lightest" (section 2). |
| Which packing gives bulk twice shear, on five nets | The arithmetic stands | Its target does not survive, in my view: twice the Newtonian bending is M1 and M2 together, not a ratio of two stiffnesses. His to rule. |
| Bulk twice shear in uneven packings (reading note) | Stands | Gains a second reason to matter: case B needs a net that is not regular. |
| Do the spheres move | Stands | Sharper now: shifting alone cannot give the second half of M2, on any regular net. |
| The push-pull wave and its turn | Stands | Untouched. |
| How the spheres couple to what light travels on | The tested part stands (a delay and an impedance, nothing else) | The definition's first statement is case B only. Restated as a count in the next test note. |
| A law for the contact's delay | The arithmetic stands | The one pass holds for a real crowding. On a regular net it gives half. |
| Why the spacing closes near a mass (chosen 16:47Z, not yet worked) | Not started | Restated: how can the count of sections, or a second scale, change near a mass. |

## 5. What I would do (*mine*; his to rule)

1. No restart.
2. Redo one thing, inside the step he chose: write the coupling as a count (section 3.3)
   and work the fixed-pull net and Gauss's law on our net as tests.
3. Retire bulk twice shear as the way to derive the lattice, and put M1, M2, M3 and the
   two facts about gravity's waves in its place as the observed properties the net has
   to meet. Case A already says something of that kind: a regular net with one scale is
   ruled out by the bending of light.

## 6. For Grant

1. May the net near a mass hold extra sections (case B, a net that is not regular), or is
   the net to stay regular with a second scale (case C)?
2. Is the level of the pull the same input as the strength of gravity?
3. Is "what cannot leak" the rule to use for what picks a pattern?

## 7. Limits

- All of section 3.3 is by head. It rests on long waves, on clocks and rulers being made
  of patterns, and on every pattern's rest energy shifting alike.
- Section 3.4 puts in the variable and its energy by hand. It derives nothing about why
  such a variable exists.
- The balance argument in section 2 is in a flat chart. Whether it carries over when the
  count itself is curved is not worked.
- Outside facts are from memory except where a source is given.
- Formation and what the far boundary is stay set aside, as he asked on 2026-12-21.
- No figure is aimed at. The muon's ratio is not touched.

## Sources

- `research/2026-12-23_how-the-spheres-couple-to-what-light-travels-on-a-definition-of-the-coupling-and-its-tests_prereg.md`:75: "1. how lab lengths follow the spacing (no free number: a row of $N$ contacts is"
- same file :83: "**Two assumptions about patterns** (*mine*, his to overrule): a pattern's size is a fixed"
- `research/2026-12-23_how-the-spheres-couple-to-what-light-travels-on-light-sees-a-delay-and-an-impedance-and-spacing-alone-gives-half_result.md`:126: "- **Why the spacing should close near a mass, and as one over distance.** An elastic"
- `research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md`:78: "| 5 | Link carrying a fixed force, fixed action | an action; a force | 1 | -1 | 1 | 0 | 1 | 1 | **Passes** (by construction) |"
- `src/ave/core/constants.py`:187: "# Input 3: The Machian boundary"
- `manuscript/ave-kb/CLAUDE.md`:75: "**Operating-point state and small-signal modulation:** beyond the 6 spatial DOFs per node (Ax 1), each LC tank carries a"
- same file :79: "- $c_{EM}(A_0) = 1/\sqrt{\mu_{eff}\,\varepsilon_{eff}} = c_0/S(A_0)$ — **Maxwell phase velocity**"
- same file :80: "- $c_{shear}(A_0) = c_0\sqrt{S(A_0)}$ — **substrate mechanical / group / rest-mass velocity**"
- same file :84: "**Under SYM-class scaling (gravity-class realization)** — $\mu(r)$ and $\varepsilon(r)$ scale together by the same factor so $Z_0$ stays invariant"
- `research/2026-12-23_what-picks-one-pattern-on-the-cage-the-sign-and-least-weight-pick-one-on-an-incomplete-list_result.md`:255: "2. May \"lightest\" be used as a rule? It needs a making process that no step has supplied."
- `research/2026-12-21_spoken-discussion-after-the-turning-lock-run_note.md`:333: "some sort of escape conditions met in order to exchange. So there must be some sort of"
- `research/2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_prereg.md`:21: "calibration.\" and \"Would it be analogous to the resonance frequency of a tuning fork?\""
