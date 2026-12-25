# Does a boundary with three ports give the electron its left and its right half? A side test. Definitions and tests

**Date:** 2026-12-25, 07:58Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Nine lines, Q587 to Q595 (this lane keeps the Q500s). **None is worked by script at this commit;** section 7 says what is known or expected by head. Paper only: waves on fixed surfaces and nets. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the electron's wave at rest and in slow motion on the boundary between voxels and gaps. *Where:* on one sheet of it, alike at every voxel. *How fast:* at rest, and slowly moving. *How strong:* small signal. *Depends on our net:* yes, that is the question. It compares three ports with four.
**Inputs, named as Grant's ruling asks.** **Planck's constant, which ties a wave's level to its beat.** Also a wave of spin one half whose spin is tied to the surface it runs on, with one speed $v$ along it; that nothing in the medium has a direction of time; and the electron's weight and the level of 174 GeV, for the last line only.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

**An electron is a left half and a right half, two weightless waves that the vacuum turns into each other (section 9HA). The last results (sections 9DI and 9DJ) put the left half on the voxels' side of the boundary and the right half on the gaps' side. What tells left from right there I put in by hand. A boundary with three ports has a left-wound side and a right-wound side by itself. Does that do the job?**

**This is a side test.** It was my own lead, looked ahead at in section 9DJ. The project's coordinator picked it at 07:37Z. *Grant* has not chosen it and can redirect it. **Four open ports stay the working assumption** (question 42), whatever comes out.

*Grant's* own words that bear on it, 2026-12-23, 18:49Z: "Is the chirality just the direction the first voxel chose as energy started moving through it to the surface?" On a net with three ports that is a fair description. The next voxel is turned by 70.5 degrees, one way or the other, and every later one has to follow. With four ports there is no such choice to make.

**Why it was worth a step.** *Published:* a medium that ripples by itself holds the net with three ports and not the one with four (section 9DJ). Liquids made of plain molecules, none of which has a hand, form this very boundary, and in it the molecules wind left in one net and right in the other (Dressel and others, 2014). And in a crystal with a hand every level at rest of a wave with spin one half moves off as a wave of one hand (Chang and others, 2018).

## 2. Words

- **Left half, right half.** A wave whose spin points against the way it runs, and one whose spin points along it.
- **Hand.** Left or right, for a wave, a net or a stuff. A mirror trades the two.
- **Plain stuff.** Stuff without a hand of its own, and with no way to tell a left-handed wave from a right-handed one if the boundary were flat.
- **Matched boundary.** The one on which voxels and gaps are alike, with equal shares of space.
- **Sheet.** A copy of the matched boundary, moved everywhere by the same depth $s$ toward the middles of the voxels. The two faces of a layer are such sheets, one on each side.
- **$R$.** Half the way from one voxel to the next, as in section 9DJ.
- **Lean, $f$.** How far the wave on a sheet is left more than right. An even mix has $f=0$, a pure half $f=1$ or $-1$. Left's share is then $(1+f)/2$ or $(1-f)/2$, by which way round the net is wound.
- **How the lean is read.** *By head:* on a sheet the lowest level at rest holds two waves. If the wave starts to move with a small wave number $k$ they part as $E_0\pm f\,\tfrac23 v\,k$. A pure half would part with the full $\tfrac23 v$, the speed of the light electron on the matched boundary (section 9AQ). An even mix does not part at first.
- **Strand, store, through step:** as in section 9DI. The strand's **hand** is a part of the step from sheet to sheet, 0.5 hop, that turns the wave's spin about the way it goes, as sugar water turns the direction of polarized light.

## 3. What the lean has to be

The weak force grips the left half only. *Published:* of all muons that decay fewer than 0.00082 are right-handed (TWIST, 2011, 90 per cent confidence). If the weak force sits on the voxels' side, the wave there has to be a left half to that degree. That asks for a lean of 0.998 or more.

## 4. The picture, by head

- **Symmetry allows it on three ports only.** With four ports a voxel's side of the boundary has mirrors, and a mirror trades left for right. So both halves sit there alike. With three ports there is no mirror, and nothing forbids a lean.
- **But a thin layer hardly sees how its net is wound.** Near any point the boundary is a saddle, and a saddle has mirrors. Its hand only shows on the way round the windings.
- **At rest the wave sees even less.** Where tension and an even push hold the boundary, it is bent alike everywhere. Then a spin that points the same way all over the net is a state of rest, exactly. The boundary faces every way as much as the opposite way, so moving off does not favor either half at first. The lean is nought, on any net, wound or not.
- **So the lean has to come from the bend being uneven.** It then goes as the square of the depth and is small.
- **A twist from voxel to voxel does not do it either.** Suppose the wave's spin turned at every contact as the next voxel does. Then left and right get different levels, but stepping in is still like stepping out. A stack of sheets like that cannot part the halves by depth without losing its gap somewhere (*standard*, for a medium without a direction of time). What parts them has to tell inward from outward and left from right at once.

## 5. When it stands and when it drops out

Fixed beforehand.

- **The boundary with three ports gives the electron its halves** if the lean is 0.998 or more on some sheet down to $0.4\,R$, or on a face of the layer that the published medium makes.
- **It leads that way** if the lean is at least 0.5 there.
- **Otherwise it is out as what makes the halves.** The hand then has to be in the stuff itself, and that can sit on four ports as well as on three.

## 6. How it is calculated

- **The wave on a surface.** The solver of section 9AP: a wave with its spin tied to the surface, on a covering of small triangles, all over the endless net. It is checked there on a ball, where the levels are known. The lean is read from how fast the level's two waves part, worked straight from the waves at rest.
- **Surfaces.** The matched boundary with three ports and the one with four, both of least area. Sheets below them, moved along the normal. Boundaries held by tension and an even push at voxel shares of 0.40 and 0.45. The faces $\varphi=\pm0.571$ of the published medium's layer (section 9DJ).
- **The strand** of section 9DJ on the net with three ports, as an endless stack of like sheets, with its hand taken out; then with a turn of the spin by 70.5 degrees at each contact.
- **A second way.** Coverings of two finenesses. And the lean from the split of the two levels at a small wave number, without the shortcut.

## 7. Known or expected by head before this note was fixed

- **Q587** is known crystallography. **Q588** and **Q592** are exact by head and test my scripts.
- **Q589:** the power follows from the mirror that trades the two sides. The size is a guess.
- **Q590** and **Q591** are guesses.
- **Q593** follows in kind from the published theorem; its size is a guess.
- **Q594:** the first half is exact by head. The second follows from a known rule for media without a direction of time.
- **Q595** is *arithmetic* with the strand's formula.

**So the risk lies in Q589, Q590, Q591 and Q593.**

## 8. The lines, fixed before any is worked by script

- Q587: "of the three nets whose boundary has two like sides only the one with three ports has sides without a mirror: of all turns and mirrors that keep the voxels' side of it none is a mirror, against half of them with four ports and with six"
- Q588: "where tension and an even push hold a boundary with three ports, the voxels' side holds an even mix at rest: at voxel shares of 0.40 and 0.45 the lean is below 0.001"
- Q589: "on sheets at one depth below the matched boundary with three ports the lean grows as the square of the depth, with a power between 1.7 and 2.3 from 0.05 R to 0.2 R, and it is below 0.01 at 0.08 R, where the faces of the layer of section 9DJ lie"
- Q590: "down to 0.4 R, or to where such a sheet stops being smooth, the lean stays below 0.25"
- Q591: "on each of the two faces of the layer that the published medium makes on three ports, at g0 = 3 and f0 = 0, the lean is below 0.05, and the two faces lean opposite ways"
- Q592: "with four ports the lean is below 0.001 on every sheet tried"
- Q593: "shorter waves do feel how the net is wound: on the matched boundary with three ports at least one twofold level at rest below 3 v/R leans by more than 0.15, and with four ports none by more than 0.001"
- Q594: "without the hand that I put in, a stack of like sheets on the net with three ports has no gap at rest, less than 1e-9 hop, against 0.6 hop with it; and it has none anywhere to hold the halves apart, less than 0.01 hop, if the spin turns at each contact as far as the next voxel does"
- Q595: "with a hundredth of the hand that was put in, the layer that gives the electron its weight would leave it heavier than 100 GeV, and it would have to be 80 to 95 times as thick to make up for that"

**What each outcome would show.** Q588 or Q592 failing: my scripts are wrong. Q589 failing in size, upward: a thin layer sees more of the net than I think, and the lead lives. Q590 or Q591 failing: a thick layer could do it. Q593 failing: this wave does not feel a net's hand at all, and the published theorem does not apply to it as I think. Q594 failing in its second half: a twist from voxel to voxel would be enough, and three ports would give the hand.

**To be reported and not tested:** how a strand fares if voxel and gap are the left-wound and the right-wound form of one stuff. Then the stuff would give the hand, and a mirror would keep the two sides equal, with four ports as with three.

## 9. What it cannot show

What hides the twins (section 9HC), or that a strand is what the medium has. What kind of stuff has a hand of its own. Whether voxels have three ports or four: this step only asks whether the electron's halves need three.

## 10. Sources

From the branch:

- `research/2026-12-25_a-layer-between-voxel-and-gap-in-which-the-medium-is-neither-can-set-how-light-the-electron-is-and-the-medium-gives-it-its-thickness-but-a-medium-that-ripples-by-itself-holds-a-net-with-three-ports-not-four_result.md`:165: "does the wave feel the hand of its own net, and how strongly must it for the layer to hold the two halves? If that takes a number put in for each voxel again, nothing is gained over four ports."
- `research/2026-12-25_a-layer-between-voxel-and-gap-in-which-the-medium-is-neither-can-set-how-light-the-electron-is-and-the-medium-gives-it-its-thickness-but-a-medium-that-ripples-by-itself-holds-a-net-with-three-ports-not-four_result.md`:104: "The step that takes a strand's wave through a sheet decides which half is left-handed."
- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:82: "The electron's top speed is two thirds of the surface speed."
- `research/2026-12-24_one-electron-on-the-voxels-surface-means-voxel-and-gap-are-two-unlike-states-of-one-medium-a-one-sided-push-then-comes-by-itself-but-likeness-can-no-longer-be-why-they-are-nearly-equal-and-light-cannot-tell-which-is-which_result.md`:90: "To first order in the offset the hand rests on a sum that is alike under exchange of two of its three directions. The turns of a cube allow no such thing."

Published, looked up before this note was fixed, through a page reader that works from stored copies:

- Plain molecules in the boundary with three ports: "the two networks in the Ia3d phase have opposite chirality", and the twist from junction to junction is "±70.5°": Dressel and others, 2014, <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4501316/>
- Waves of one hand in crystals with a hand, "a universal topological electronic property of all nonmagnetic chiral crystals with spin-orbit coupling": Chang and others, 2018, <https://arxiv.org/abs/1611.07925v3>
- Right-handed muons, fewer than 0.00082 at 90 per cent confidence: TWIST, 2011, <https://arxiv.org/pdf/1112.3606>

*Standard, from memory:* that a stack of like sheets without a direction of time, and with stepping in like stepping out, has no gap where its levels trade places.
