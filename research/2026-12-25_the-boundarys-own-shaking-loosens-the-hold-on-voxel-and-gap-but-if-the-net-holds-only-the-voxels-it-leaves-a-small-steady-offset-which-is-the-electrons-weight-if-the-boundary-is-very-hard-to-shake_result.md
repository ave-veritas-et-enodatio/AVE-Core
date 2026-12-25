# The boundary's own shaking loosens the hold on voxel and gap. If the net holds only the voxels, it also leaves a small steady offset, which would be the electron's weight if the boundary is very hard to shake

**Date:** 2026-12-25, 00:40Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited. Paper only: shapes of least energy, the rates of small ripples, sums of half quanta, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_the-boundary-has-to-tremble-does-its-own-shaking-hold-voxel-and-gap-level-does-it-leave-a-small-offset-and-which-pushes-fade-or-grow-on-the-way-out-definitions-and-tests_prereg.md`
Prereg-commit: `035b1542`

**Tags.** *Kind:* the boundary between voxels and gaps in its state of rest, which with Planck's constant is not a state of standing still. *Where:* local, ripples from next neighbors down to a fraction of a voxel; the offset is an average over the bulk. *How fast:* the ripples' own rates, of which the slowest is 1.5 $\sqrt{\kappa/\sigma}/R^2$; the offset is steady. *How strong:* small signal, to first order in Planck's constant. *Depends on our net:* the numbers do. Two things do not: sides alike in every respect leave nought, and a hold on one side only leaves something.
**Inputs, named as Grant's ruling asks.** **Planck's constant, which causes all the shaking.** Also light's speed, the unit of charge, the electron's weight, the published strengths of the known pushes, and the electron's top speed set equal to light's.
**Put in by hand:** a boundary with a stiffness $\kappa$ and a mass $\sigma$ for each piece of surface; the two-part wave with spin tied to motion, exclusion's sign, a half-full sea; *and a net that holds the voxels in place and not the gaps.* The last one was in the test note too. It matters more than I had seen (section 4).
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Added after*: not in the test note.

*Grant*, by a tap at 23:29Z on 2026-12-24: "Let the boundary tremble". That chooses the step and is not a ruling. *Grant*, typed in the project chat at 23:29Z: "Are we dancing around the concept of screening?" Section 7 answers.

"Voxel" and "gap" are the names of the two sides of the boundary. Nothing here is claimed about what is inside either.

## 1. In short

- **The shaking does not hold voxel and gap level. It loosens the hold.** I had told Grant at 23:07Z that it might hold them, as a vibrating hand holds up an upside-down pendulum. That was wrong.
- **So the boundary has to be hard to shake.** One number says how hard, the *stillness* $S=\sqrt{\kappa\sigma}\,R^2/\hbar$: the boundary's own action against Planck's constant. With 20 ripples for each voxel there is no level state left below a stillness of about 1, with 40 below about 3.
- **Between sides that are alike in every respect the shaking leaves no offset.** That stands.
- **But there is something in between, and I had missed it** (*added after*). Voxel and gap can be alike at rest and still differ in how they move. If the net holds the voxels and not the gaps, the shaking pushes the voxels to swell a little, all the time. A small steady bend is left over, and in this lane a steady bend is the electron's weight:

$$\text{electron's weight, as an energy}=C\,\frac{\hbar v}{R\,S}=C\,\frac{\hbar^2 v}{\sqrt{\kappa\sigma}\,R^3},\qquad C=0.09\text{ to }0.27\text{ for 10 to 40 ripples a voxel.}$$

- **It is close to Grant's first picture,** a steady pressure from new voxels that are always about to form. A trembling boundary is full of starts that never finish. Between like sides they cancel. With only the voxels held they do not.
- **The size is one calibrated number.** At a spacing of $5\times10^{-28}$ m the stillness has to be $2\times10^{14}$ to $6\times10^{14}$. Nothing has to be trimmed against anything else.
- **What speaks against it** (*by head*, section 6). Such a boundary would weigh 2 to 5 kg for each voxel. The same shaking would slow the electron against light by 1,200 to 2,500 times what measurement allows, unless the two top speeds are set equal with the shaking included, or neighbors lie closer than $2\times10^{-31}$ to $4\times10^{-31}$ m. And something has to make the two sides exactly alike at rest.
- **Are we dancing around screening?** For the pushes, yes: charge fades by 16 per cent from the grain to the electron, and color grows 34-fold until it takes hold at the size of a proton. For the boundary, no. Screening creeps on through waves without weight, and the boundary has none.
- **Four of the seven fixed lines hold and three fail as worded.**

In standard words: this is the one-loop, zero-point part of a membrane's bending modulus, with the number of modes held fixed; the offset is a zero-point shift between two sublattices with equal force constants and unequal pinning, a cousin of the isotope effect; and a growing push is asymptotic freedom.

![What the shaking does to the valley, and which pushes fade and grow](2026-12-23_spherical-voxel-working-scripts/tremble/trembling_boundary.png)

## 2. The fixed lines and what became of them

- Frozen (Q537): "the valley: on the four-port boundary that resists bending, a share x off level costs 47 x^2, to 3 per cent, plus between 110 and 170 times x^4, in units of the stiffness, for x up to 0.1; and at the tension that flattens the valley the x^4 term is still positive, between 50 and 110, so that a lean could only start from nought" **Holds.** $47.2\,x^2+150\,x^4$ on the finest covering. At the tension that flattens the valley $90\,x^4$ is left.
- Frozen (Q538): "the shaking loosens: with a fixed number N of ripples for each voxel, voxels held, and the change of surface taken out, the ripples' half quanta change the valley by -3 to -6.5 times N x^2, in units of Planck's constant over 2 pi times the root of stiffness over mass, over R^2, for N of 20, 30 and 40" **Fails as worded, because of 20 ripples.** Off by 0.05 and 0.1 the change over $N$ is $+1.8$ and $-2.0$ with 20; $-3.2$ and $-3.8$ with 30; $-6.3$ and $-3.5$ with 40.
- Frozen (Q539): "light and the sea do not hold it either: counted in the same way, light held on the boundary and the electron's sea each change the valley by less than 20 x^2, in units of Planck's constant over 2 pi times their surface speed over R, for 20 and for 30 waves a voxel, and the electron's sea makes it shallower" **Holds.** Light $-3.6$ to $-0.4$ and the sea $-14.8$ to $-5.2$ times $x^2$.
- Frozen (Q540): "how still it has to be: with 40 ripples for each voxel the necks stay open only if the stillness S is above a value between 1 and 10, and at that value 20 ripples for each voxel take less than the whole of the valley away" **Fails in both halves.** The swing of a neck is $0.185\,R/\sqrt S$. The necks stay open above a stillness of 0.61, which is under 1. The valley is worth $29\,x^2$ there, and 20 ripples take $40\,x^2$ at $x=0.1$, or $50\,x^2$ without an edge. (Counted sharply at $x=0.05$ they add.)
- Frozen (Q541): "no offset: on 60 shapes drawn from the shaking at S = 10 the electron's level is the average bend, to 5 per cent of its spread, its mean is within three standard errors of nought, and its spread is between 0.02 and 0.1 v/R, at least 1e13 times the electron's own weight at a spacing of 5e-28 m" **Fails in its first part.** The level differs from the average bend by 10 and 12 per cent of its spread on the two coverings, not 5. The rest holds: the mean is $0.0076\pm0.0063$, the spread 0.049 $v/R$, $9.8\times10^{13}$ times the electron's weight.
- Frozen (Q542): "the drag: for each further ripple counted between 10 and 40 a voxel the shaking slows the electron's wave by 0.010 to 0.022 over S, and light, in the reading that gives two waves, by less than a third of that" **Holds.** The electron is slowed by $0.0152/S$ for each further ripple, light by 0.0001 to $0.0002/S$. The surface grows by $0.0323/S$; by head it was 0.0325.
- Frozen (Q543): "fade or grow: from 5e-28 m out to the electron's own length the push of charge fades by 10 to 25 per cent; the push of color grows more than tenfold and takes hold between 0.05 and 1 GeV; the weak push, if its carriers had no weight, would take hold only below 1e-12 GeV" **Holds.** Charge fades by 16.4 per cent. Color grows 34-fold and takes hold at 0.10 GeV. The weak push would take hold at $5\times10^{-24}$ GeV.

Four hold and three fail as worded. *Could have gone otherwise:* Q538, both halves of Q540, the 5 per cent in Q541 and the sizes in Q542. Q537 I had nearly by hand, half of Q539 was known from section 9DA, and Q543 is arithmetic on published figures.

## 3. The shaking loosens the hold

Voxel and gap sit in a valley of $47.4\,S\,x^2$, with $x$ the voxels' share of space less one half and energies in units of $\hbar\sqrt{\kappa/\sigma}/R^2$ for each voxel. The half quanta of the ripples change it by this much, over $x^2$, voxels held:

| Ripples a voxel | 10 | 20 | 30 | 40 |
|---|---|---|---|---|
| Counted sharply, off by 0.05 | $+23$ | $+35$ | $-95$ | $-253$ |
| off by 0.1 | $0$ | $-40$ | $-113$ | $-138$ |
| Without an edge, off by 0.05 | $-14$ | $-50$ | $-105$ | $-167$ |
| off by 0.1 | $-12$ | $-50$ | $-99$ | $-153$ |
| Stillness below which no level state is left, without an edge | 0.3 | 1.0 to 1.1 | 2.1 to 2.2 | 3.2 to 3.5 |

- **Why Q538 fails.** Counted sharply, the slowest $N$ ripples are in and the next one is out. The sum then jumps with $N$, by a beat of about 12 ripples near $N=30$. That is the beat of ripples that run once round the waist of a neck and close on themselves (*by head*), as closed shells make some nuclei steadier than others. At 20 ripples a voxel the loss is reversed at one size of $x$ and too small at the other. The jumps are real: a finer set of phases and another covering show them too.
- **Without an edge,** with each ripple fading out of the count, the trend is plain (*added after*): $-4.7$ for each ripple at $x=0.1$ and $-5.3$ at 0.05. *By head* it was $-4.6$. With the gaps held as well the loss is larger, $-6.9$ for each ripple at $x=0.1$, and with neither held smaller, $-3.9$.
- **Light and the electron's sea do not hold it either** (Q539). Between the counts asked for, the sea's part changes its sign: it is $+24$ $x^2$ at 25 waves a voxel, off by 0.05.
- **The level goes before the necks do** (Q540). At a stillness of 0.6 the necks are just open, and by then 20 ripples a voxel take as much as the valley holds, or more.

## 4. An offset after all, if only the voxels are held (*added after*)

In the test note I had written: between like sides the average offset is nought, however hard the boundary shakes. True, but the set-up of that same note was not like. The net held the voxels and left the gaps free. The shapes drawn for Q541 showed it: a shape and its opposite average to $-0.0054\pm0.0011$ $v/R$ at $S=10$, on both coverings, and not to nought.

**Where it comes from.** The half quanta of the ripples cost 6.3 to 7.0 $\hbar\sqrt{\kappa/\sigma}/R^2$ less for each unit by which the voxels' share grows, at 20 ripples a voxel. So the boundary gains by letting the voxels swell, and the stiffness stops it a little way out. *In circuit words:* an AC signal through a part that is not the same both ways leaves a DC level. Here it is the hold that is not the same both ways.

| Ripples a voxel | 10 | 20 | 30 | 40 |
|---|---|---|---|---|
| $C$, coverings of 14, 20 and 28 steps, without an edge | 0.097, 0.086, 0.094 | 0.177, 0.148, 0.175 | 0.247, 0.217, 0.237 | 0.302, 0.261, 0.274 |
| the same, counted sharply | 0.120, 0.109, 0.117 | 0.209, 0.174, 0.198 | 0.242, 0.214, 0.236 | 0.293, 0.262, 0.278 |

- **Nought if both sides are held, and if neither is,** to less than $10^{-7}$ of the figure for one side.
- **A hold or a heavy core, it comes to the same** (*by head*). If every voxel had a heavy core and no gap had one, nothing would change at rest, and the ripples would find the voxels as good as held. That is "alike at rest, unlike in motion" to the letter. It is an assumption about the inside.
- **Two ways agree** to 4 per cent (section 10). One takes the energy the ripples lose along films of constant bend. The other adds what each ripple does to the average bend and what the swelling adds.
- **The electron's own level** is 0.006 to 0.018 over $S$ smaller than the average bend. I leave that out. *Corrected 2026-12-25 (section 9DF of the living document):* 0.037 to 0.047, with the ripples' own rates counted.
- **Nature does this** (*standard*). Hydrogen with one heavy nucleus, HD, has the same springs as plain hydrogen and carries the same charge at both ends, and yet its shaking leaves it a small steady dipole. Diamond of carbon-13 is smaller than diamond of carbon-12 by 1.5 parts in 10,000. In both cases things that are alike at rest and move differently end up with a steady difference.
- **So section 9DD's open question gets a candidate.** There the two sides are exactly alike and what makes the small difference was open. A rule that makes them alike *at rest*, and a hold that makes them differ *in motion*, would give a weight of nought for a boundary that stands still and $C/S$ for one that trembles. The weight is then an effect of second order in Planck's constant: once for the electron's wave and once for the shaking.
- **It helps only a medium whose sides are alike at rest** (*Spec B* of section 9AY of the living document). With unlike sides (*Spec A*) the weight is a trim, and what the shaking leaves is one more part to be trimmed out.

## 5. What it asks of the boundary

*By head,* at a spacing of $5\times10^{-28}$ m, which is $R=2.9\times10^{-28}$ m. The electron's weight is then $5.0\times10^{-16}$ $v/R$.

| Ripples a voxel | 10 | 20 | 30 | 40 |
|---|---|---|---|---|
| Stillness $S$ | $1.9\times10^{14}$ | $3.5\times10^{14}$ | $4.7\times10^{14}$ | $5.5\times10^{14}$ |
| Least weight of the boundary for each voxel, kg | 1.8 | 3.3 | 4.4 | 5.2 |
| Electron slowed against light, over what is allowed | 1,200 | 1,700 | 2,100 | 2,500 |
| Neighbors closer than, for that to pass | $4.2\times10^{-31}$ m | $3.0\times10^{-31}$ m | $2.4\times10^{-31}$ m | $2.0\times10^{-31}$ m |

- **At finer spacings the stillness goes up as one over the spacing,** to $3\times10^{15}$ to $8\times10^{15}$ at $3.5\times10^{-29}$ m.
- **The number is not odd for a material thing.** A sponge made of the skin of a cell has this stillness when its bubbles are 0.2 to 0.3 mm in radius (stiffness and mass *from memory*). With bubbles of a hundred millionth of a meter it has 670,000. Large things are that still. It is odd only for something so small.
- **In its favor:** at such a stillness a neck trembles by $10^{-8}$ of $R$. Then every step of this lane that took the boundary as standing still was right to do so. At a stillness near 1 none of them would be, and the level state itself would be gone.
- **Also in its favor:** the one-sided push of section 9DB was $5\times10^{14}$ to $2\times10^{19}$ times too strong at a natural stiffness. If the boundary is as stiff as light's speed lets it be, that comes down to between 1 and 110,000 times.

## 6. What speaks against it (*by head*)

- **Its weight.** If its ripples are not to outrun light, the boundary weighs at least 2 to 5 kg for each voxel. That is 9 to 27 times what a black hole of that size weighs. So the medium's own weight must not count as weight. This is an old trouble of the effort (sections 9DA and 9EB), and here it is at its worst.
- **The two top speeds.** The shaking slows the electron and hardly slows light (Q542). The electron falls behind by 1 to 2 times its own weight in units of $v/R$, *whatever the stillness*, because both go as one over $S$. At $5\times10^{-28}$ m that is $5\times10^{-16}$ to $10^{-15}$ of light's speed, where measurement leaves room for about $4\times10^{-19}$. So either the two speeds are set equal with the shaking included, or neighbors lie closer than in the last row above. This is also where the idea could be caught: light would be a little faster than any electron, and the most energetic light of the sky would fall apart into pairs. *Corrected 2026-12-25 (section 9DF):* with the ripples' own rates counted the electron falls behind 1.6 to 1.75 times as far, and light of 3.7 PeV has made the limit eleven times sharper.
- **Alike at rest, by a rule.** A boundary that prefers a bend of its own by $5\times10^{-16}/R$ would do the same with no shaking. Something has to forbid that and still let the two sides move differently. In a crystal of two isotopes it is the electrons, which make the springs and do not feel the nuclei's weight. What plays that part here is open. The half step of section 9DD would do for the rest, and it needs a partner.
- **It never makes a voxel.** The chance that so small a shaking carries the boundary all the way to a new voxel falls roughly as $e^{-S}$. So the pressure is always there and nothing ever comes of it. The growth of the universe needs another way.
- **It goes with a crystal and not with a vacuum that flows.** So stiff a boundary has a yield point. A medium that runs into black holes asks for a stuff that gives way to every slow push (sections 9ED and 9EE). The two do not go together as they stand. *Corrected 2026-12-25 (section 9DF):* a boundary with stiffness alone gives way to every small slow strain at no load, and has no shape left at 5.4 per cent along a port (section 9EF). Links between the voxels would give the medium a real yield point.
- **It is not the only way.** Any difference in how the two sides move does the same. The hold is one, a difference in inertia would be another.
- **The count of ripples** changes $C$ threefold between 10 and 40, and nobody knows it.
- **A number I set aside.** At this spacing $S$ is 0.6 to 1.7 times $(R/\text{Planck's length})^2$, which is the stillness gravity gives to empty space of that size. The two are equal only at a spacing of $4\times10^{-28}$ to $6\times10^{-28}$ m, and air showers rule that out on the four-port net (section 9Z: under $3.5\times10^{-29}$ m). So I make nothing of it.

## 7. Are we dancing around screening?

*Grant's* question of 23:29Z. **For the pushes, yes.** *Standard:* screening is what the shaking of the waves at rest does to a push on its way out. Waves that carry charge shield a charge. Waves that carry a push *and* feel it themselves line up as small magnets, and then the push grows.

| | Strength at the grain, $5\times10^{-28}$ m | Further out |
|---|---|---|
| Charge | 1/114.5 | 1/137.0 at the electron: fades by 16 per cent |
| The weak push | 1/40.5 | grows to about 1/29 at $2.5\times10^{-18}$ m, where its carriers' own weight cuts it off |
| The color push | 1/33.7 | grows 34-fold and takes hold at $1.9\times10^{-15}$ m, the size of a proton |

- **For the boundary, no.** With the voxels held, its slowest ripple runs at 1.5 $\sqrt{\kappa/\sigma}/R^2$. It has no waves without weight, so its shaking acts once, at the grain, and is then used up. The offset of section 4 is such a one-time push. It cannot creep with distance.
- **Could a growing push give the electron its weight?** It is the best-known way to a tiny energy with nothing trimmed, and it is how the proton gets most of its weight. It would need a strength at the grain of 0.017 to 0.058. That is ordinary: charge has 0.0087, the weak push 0.025, color 0.030. One per cent in that strength moves the weight by 41 per cent.
- **What stands in the way** (*by head*). Color cannot do it: a neutral pion would then turn into an electron and a positron some $10^8$ times too often. And a push that the electron feels, and that takes hold at the electron's own energy, would make the electron as large as its own length, $4\times10^{-13}$ m. Struck electrons show no size down to about $10^{-19}$ m (*from memory*). So such a push would have to take hold far higher up and hand the electron only a small share.
- **A lead, not looked at yet** (*by head*). Turns about different axes do not commute. If voxels hand turns to one another, and the handing-on itself carries a turn, that push feels itself, and it grows with distance.

## 8. Where I was wrong, and what to hold against this note

- **My guess of 23:07Z was wrong.** A vibrating hand holds up a pendulum because it shakes fast against a slow fall. The boundary's own ripples get *slower* when it bends, so they pay it to bend.
- **The test note said "no offset" too broadly.** It holds for sides that are alike in every respect, and the set-up there was not.
- **The offset was not a fixed line.** I found it while checking Q541. Its two ways are worked on the same coverings by the same hand.
- **It moves the small number and does not explain it.** Before, it was the push over the stiffness (section 9DA). Now it is Planck's constant over the boundary's own action. That is one dial, with a plain meaning, and it is still calibrated.
- **"Voxels held, gaps free" is put in.** It is the plain reading of a net whose voxels are tied to one another at their ports. But on this boundary the gaps form the same net, so nothing forces it. With both held or neither there is no offset.
- **The range of Q540, 1 to 10, came from a guess** of the swing of a neck that was too large.

## 9. What it cannot show

What makes the boundary stiff or heavy, or so still. How many ripples a voxel's boundary has. What makes two sides alike at rest and unlike in motion. Whether a partner of section 9DD can live with such a hold. What a voxel is.

## 10. Checks

- **A ball with stiffness alone:** the ripples' levels come out at 0.01, 0.02, 24.0, 119.3, 356.2, where the textbook has 0, 0, 24, 120 and 360, and the energy at 0.999 of $8\pi\kappa$.
- **A tube held by tension:** the slowest 14 at three phases agree with the published formula to 2.5 per cent on 1,152 points.
- **On the level film** the ripples' operator is the square of the one of section 9DA, to a part in $10^{11}$.
- **Warm in place of Planck:** the same rates summed as heat would sum them give a loss of stiffness of 5.1 to 5.6 off by 0.05 and 0.1, and 6.7 and 5.1 off by 0.025, for each factor of $e$ in the number of ripples, where the published law for flat films gives 5.66.
- **Coverings and phases:** 14, 20 and 28 steps to the cell, which stay within 11 per cent of their average in the table of section 4; 256 and 864 phases, whose sums over $x^2$ differ by at most 5, where the sums run up to 321.
- **The offset worked two ways** for ripples alike in every repeat, 20 to 40 a voxel: 0.295 and 0.286 at 20, 0.486 and 0.477 at 40.
- **Ripples laid on at half the size** change what they do to surface, bend and speeds by at most 2.6 per cent.
- **Run again from nothing** with the final scripts: ten of the runs, two of them in part, gave the same figures to the last digit.

All of these are my own checks on my own work.

## 11. Sources

From the branch:

- `research/2026-12-24_with-a-partner-voxel-and-gap-can-be-exactly-alike-and-the-electrons-weight-is-the-small-difference-between-them-the-partner-nature-offers-is-the-up-and-down-quark-together-and-the-price-is-a-proton-that-may-decay_result.md`:135: "It might also do a job that I did by hand."
- `research/2026-12-24_with-a-partner-voxel-and-gap-can-be-exactly-alike-and-the-electrons-weight-is-the-small-difference-between-them-the-partner-nature-offers-is-the-up-and-down-quark-together-and-the-price-is-a-proton-that-may-decay_result.md`:27: "What makes the small difference is still open,"
- `research/2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form-if-the-voxels-surface-resists-bending-tension-alone-cannot-hold-voxel-and-gap-alike-and-that-push-is-neither-the-expansions-nor-a-rate-of-forming_result.md`:19: "the state in which voxel and gap are alike sits on a hilltop"
- `research/2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form-if-the-voxels-surface-resists-bending-tension-alone-cannot-hold-voxel-and-gap-alike-and-that-push-is-neither-the-expansions-nor-a-rate-of-forming_result.md`:121: "Nothing here says what would make the surface stiff."
- `research/2026-12-24_one-electron-on-the-voxels-surface-means-voxel-and-gap-are-two-unlike-states-of-one-medium-a-one-sided-push-then-comes-by-itself-but-likeness-can-no-longer-be-why-they-are-nearly-equal-and-light-cannot-tell-which-is-which_result.md`:69: "it is $5\times10^{14}$ times the push that the electron asks for if there is one grain to a voxel radius, and $2\times10^{19}$ times if there are fourteen."
- `research/2026-12-24_nothing-in-the-matched-surface-ties-the-electrons-top-speed-to-lights-of-six-reasons-only-an-electron-made-of-lights-own-wave-passes-and-that-wave-brings-no-charge-half-spin-or-sharpness_result.md`:123: "light of 1.1 PeV arriving at all allows about $4\times10^{-19}$"
- `research/2026-12-24_nothing-in-the-medium-sets-the-voxels-size-the-old-figure-is-a-right-ceiling-air-showers-lower-it-energy-is-the-better-handle-and-the-four-port-electron-needs-one-more-hop_result.md`:26: "$3.5\times10^{-29}$ on the four-port net"
- `research/2026-12-24_the-boundary-has-to-tremble-does-its-own-shaking-hold-voxel-and-gap-level-does-it-leave-a-small-offset-and-which-pushes-fade-or-grow-on-the-way-out-definitions-and-tests_prereg.md`:57: "The average offset is nought, however hard the boundary shakes."

Scripts and the numbers behind this note: `research/2026-12-23_spherical-voxel-working-scripts/tremble/`. The raw rates, five megabytes, are not kept; the head of `tm_sums.py` lists every run that makes them. This note is written by `tm_mknote.py` there, which stops if a verdict does not follow from the saved numbers.

Published, besides the list in the test note:

- Ripples of a tube of membrane, equation 37: <https://arxiv.org/abs/2007.06924>
- The steady dipole of HD, which comes from its two unlike nuclear masses: <https://arxiv.org/abs/0809.3736>
- Diamond of carbon-13 against carbon-12, Holloway and others, 1991: <https://scilit.com/publications/b7ff8767230b761026539463baf3f46a>
- Warm films: <https://arxiv.org/abs/cond-mat/9501076>. Films at rest: <https://arxiv.org/abs/cond-mat/9905241>
- Strengths of the pushes: <https://arxiv.org/abs/1307.3536>

*Standard, from memory:* half a quantum for each wave at rest; the pion's coupling to an electron, if both took their weight from one source; the slope of an energy with a dial is the average of what the dial acts on (Hellmann, Feynman); that the isotopes' springs are alike because the electrons make them; the proton's weight from the color push; the stiffness and mass of a cell's skin.
