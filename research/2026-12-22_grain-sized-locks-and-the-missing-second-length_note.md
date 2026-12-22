# What every lock on this branch has in common: one grain wide, at full scale — a check of the answer to Grant's question on what is being overlooked

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** hypothesis note. Reasoning and arithmetic from numbers already on this branch.
No engine code, no simulation, no KB or manuscript edit, no claim minted, no matrix row, no
status changed.

**What this is.** *Grant* asked a question about the blockers of this program and was given an
answer in the project's main discussion. This note records the question, the answer, and my
check of it against the results on this branch, the corpus and standard physics. The
suggestions in it are mine. None is a ruling of his.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 0. One screen

1. **The answer holds.** Every lock built on this branch is one grain wide, and it is a
   full-scale event of the medium. The electron is neither. Its rest energy is
   $1.3\times10^{-15}$ of the grain's own energy $\hbar c/d$ at the grain the measurements
   allow, and its length is at least $7.7\times10^{14}$ grains.
2. **The four blockers are that one mismatch.** A pattern one grain wide is held by the grain
   (it cannot move), carries the whole field energy of a point charge (too heavy), has no
   room inside (no spin, no heavier state), and sits in a medium that does not bend below
   its full scale (no 7 to 4).
3. **A pattern many grains wide would lose three of them at once.** The step that holds it
   falls away. It moves as a body whose top speed is the medium's own wave speed, with
   contraction and with inertia equal to its energy over $c^2$. Its field holds under one
   per cent of its energy.
4. **What that needs, the medium does not have.** It has one length, $d$. Both of its counts
   are whole numbers per cell or per sphere, so a unit of count is one grain wide by
   construction. And it is exactly linear at the electron's level, so by itself it holds
   nothing together there.
5. **A hard limit from measurement.** The electron's charge is sharp in scattering below
   about $10^{-18}$ m. So "wide" cannot mean a smeared charge. The charge has to stay a
   point while the energy is spread or cancelled.
6. **The step now under way is grain-sized too.** Its sums bear this out; the result note
   follows. It is still worth finishing, because it shows cleanly what a moving charge of
   one grain does.
7. **A suggestion on order (mine).** In standard physics it is spin one-half that lets a
   point charge be light: the field then adds about 12 per cent to the mass at this grain,
   not $5\times10^{12}$ times. So item 6 of the program may have to come before the mass.

## 1. The question and the answer

*Grant* (2026-12-22): "Critically think through the blockers from engineering first
principles. What’s something blatantly obvious you’re overlooking"

The answer he was given, in short. The lock and the charge are being built one cell or one
sphere wide, at the grain, while his ruling of 2026-12-21 says the electron's length is not
the grain; so the pattern should span about $10^{15}$ grains. Three consequences were named:
the mass blocker is the classical self-energy problem; the step that holds the lock is a
Peierls barrier, which falls quickly with the width of the pattern, and a wide pattern also
gives contraction and inertia; the medium has one stiffness and one inertia, so $d$ is its
only length, and a second length needs a second restoring term. One caveat was given:
scattering keeps the charge point-like below about $10^{-18}$ m.

## 2. The check, point by point

| Point | Check | Verdict |
|---|---|---|
| The locks are one grain wide | Lock result: one unit in one cell, a third of a turn on each of its own three rings. Whole-turns result: one unit on one sphere. | right |
| The electron is not | $\hbar c/d = 3.9\times10^{11}$ GeV at $d = 5\times10^{-28}$ m. The electron's 0.511 MeV is $1.3\times10^{-15}$ of that. $\hbar/m_ec = 3.86\times10^{-13}$ m is $7.7\times10^{14}\,d$, and more if $d$ is smaller. | right |
| Mass is the classical self-energy | The unit weighs one electron at $d = 2.448$ fm, which is 0.8688 of the classical electron radius, 2.818 fm. A charge on a shell weighs one electron at half that radius, 1.41 fm. Same problem, same size. | right |
| The step is a Peierls barrier | The lock's step is $\pi^2\kappa/6$, 10.65 per cent of its energy: the cost of moving a one-cell pattern over to the next cell. *Standard, from memory:* for a pattern $w$ grains wide the barrier falls as an exponential in $w$. | right |
| A wide pattern contracts and has inertia | *Standard, from memory:* the kink in a chain of coupled pendulums moves with the chain's wave speed as its limit, shortens with speed, and has energy $\gamma$ times its rest energy. | right, and it also gives one top speed for matter and light with no added condition |
| One length only | The medium has $\kappa$, $\rho$ and $d$. With $\hbar$ they make $c$, one pure number ($\alpha$) and one length. | right |
| Charge is sharp below $10^{-18}$ m | *Measured, from memory, not retrieved today.* | right, and it is the main limit (§4) |

Two additions of mine.

**The same mismatch seen as signal level.** One unit in one cell is a full-scale event: a
ring sum at a third of a turn, with half a turn the end of the range. In the bookkeeping of
the whole-turns result, full scale is a magnetic flux of $h/2e$ through one ring, more than
$10^{39}$ tesla at $d = 5\times10^{-28}$ m. The measured vacuum starts to respond out of
proportion at a scale near $4.4\times10^{9}$ tesla, or $1.3\times10^{18}$ V/m (*Standard, from
memory*). That is 29 orders lower. The corpus places its own large-signal scale there too:
$1.3\times10^{18}$ V/m is its rupture voltage, 511 kV, across one electron length, and its
yield point is lower by the factor $\sqrt\alpha$.

- `manuscript/ave-kb/CLAUDE.md`:73: "Axiom 4: **Universal Saturation Kernel**"
- `manuscript/ave-kb/common/appendix-derived-numerology.md`:19: "$m_e c^2/e \approx 510{,}999$ V"
- `manuscript/ave-kb/common/appendix-derived-numerology.md`:20: "$\sqrt{\alpha} \cdot V_{snap} \approx 43{,}653$ V"
- `manuscript/ave-kb/CLAUDE.md`:75: "$E_{yield} = V_{YIELD}/\ell_{node} \approx 1.13\times10^{17}$ V/m"

So neither medium built on this branch has anything at the level where the electron lives.
Both are exactly linear there.

**The same mismatch seen as a frequency.** The electron's rest energy is one quantum of the
medium's own light at the wavelength $\hbar/m_ec$. That is what the length ruled to be "the
electron's own length" says. Every lock on this branch has been a state at rest in one cell.
None has been a pattern whose size is a wavelength.

## 3. What a wide pattern needs, and what is missing

1. **A second scale.** A size of $10^{15}\,d$ cannot come from the geometry of the net, whose
   pure numbers are near one. It needs a second restoring term, or a response that changes
   far below full scale.
2. **A count that stays whole.** Both counts are whole numbers per cell or per sphere. A unit
   cannot be spread over many cells. So either the count stays in one place and the energy
   is what is spread, or the count needs a different carrier.
3. **Something that holds it.** *Standard, from memory.* A pattern at rest made of a field
   with only a gradient energy and a local energy always gains by shrinking (Derrick 1964).
   Charge by itself flies apart (Earnshaw; Poincaré's added stress of 1906). A pattern can
   be held when one energy rises as it shrinks and another as it grows, or when it turns.
4. **The medium as it stands holds nothing at that level.** It is exactly linear below half
   a turn.

**Two routes the corpus has already closed,** as recorded in
`research/2026-12-21_boundary-backreaction-and-whole-turns_note.md` (§0, §1.3, §1.4): a wave
held against a wall of its own making, tested on the corpus's engine and closed negative;
and the saturation law used on static fields to cap the core, excluded by the corpus's own
test against measured atoms. This note does not reopen either.

**A corpus point (not edited).** The corpus names the barrier and holds that the electron
does not meet it:

- `manuscript/ave-kb/vol2/appendices/app-b-paradoxes/peierls-nabarro-paradox.md`:10: "it must overcome the periodic atomic potential known as the **Peierls-Nabarro (PN) Stress**"

On the medium of this branch the barrier is there and has a value, 10.65 per cent of the
lock's energy, because the lock is one cell wide. The two agree only if the electron is
many grains wide.

## 4. The limit that measurement sets

*Measured, from memory, not retrieved today.* Electrons scatter as points down to about
$10^{-18}$ m or below. A charge smeared over $10^{-13}$ m is excluded by five orders.

*Standard, from memory, not retrieved today.* The standard theory keeps the charge a point
and does not take the mass from the field. For a charge with spin one-half the field's part
of the mass grows only as the logarithm of the smallest length, $(3\alpha/2\pi)\ln(\lambda/d)$
with $\lambda = \hbar/m_ec$ (Weisskopf 1939). At $d = 5\times10^{-28}$ m that is 0.119: the
field adds about 12 per cent. For a charge with no spin the field's part grows as a power
of $1/d$; on this branch, as $1/d$ itself. Pairs that come and go within $\lambda$ of the charge do the
spreading. The size $\lambda$ is there, but as the range of that coming and going, not as
the size of a smeared charge.

*Mine.* So in the one theory that passes this limit, three things said to be separate items
of the program are one: the electron's length, its lightness, and its spin one-half.

## 5. How the step now under way fits

The frozen step, one angle on each sphere
(`research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_prereg.md`), gives the
charge a way to move, but the charge is still one sphere wide. Its frozen expectations
already say what that costs: a rest energy above the field's $0.869\,\alpha\hbar c/d$, an
inertia that does not know the rest energy, and a band of energies that ends. The sums are
done and bear this out; they are reported in that step's result note, not here.

The step adds one thing that bears on §3: a second restoring term, and with it the first
length on this branch that is not $d$. It appears only in the state where the spheres' angles
are in step, and in that state light is not free.

## 6. A precedent to hold in view

*Standard, retrieved 2026-12-22 (stored copy of an encyclopaedia page; the paper itself not
read).* P. A. M. Dirac, "An Extensible Model of the Electron", Proc. Roy. Soc. A 268, 57
(1962): a charged membrane whose tension balances the outward push of its own field, with
the muon proposed as its first excited state. The estimate for that state came to about a
quarter of the measured muon mass. It is the nearest published thing to a charged spherical
surface held in balance with the muon as its harmonic, and it failed on the number that this
program has set as its measure of success.

## 7. What this suggests (mine; nothing here is decided)

1. Finish the step under way and report it as what a one-grain moving charge does.
2. Before another lock is built, put the question of the second scale to *Grant*: what, in a
   medium of spheres, could set a length $10^{15}$ times the grain, or let the energy spread
   while the count stays sharp.
3. Consider taking item 6, spin one-half, before items 5 and 8, for the reason in §4.

## 8. Arithmetic and sources

$\hbar c = 1.97327\times10^{-16}$ GeV m. $\hbar/m_ec = 3.8616\times10^{-13}$ m. Classical
electron radius $2.8179\times10^{-15}$ m. $h/2e = 2.0678\times10^{-15}$ Wb; a ring of ten
contacts spans at most $7.96\,d^2$. $m_ec^2/e$ over $\hbar/m_ec$ is $1.323\times10^{18}$ V/m,
which over $c$ is $4.41\times10^{9}$ T. $3\alpha/2\pi = 0.003484$; $\ln(7.7\times10^{14}) =
34.28$.

On this branch: the lock result, the whole-turns result, the stock-take, the note on the
boundary's back-reaction, and the frozen note of the step under way. From memory, not
retrieved today: the items so marked above, including Derrick's theorem (J. Math. Phys. 5,
1252, 1964) and Weisskopf's result (Phys. Rev. 56, 72, 1939).

## 9. Addition of 2026-12-22: Grant's reply

*Grant* (2026-12-22, after the answer and this check): "That was my intuition as well, let’s
keep pushing forward"

Read as his view that the electron is a wide pattern and not one grain wide, and as his word
to carry on with the paper step under way. It is not a ruling on what sets a second length,
nor on taking spin before the mass.
