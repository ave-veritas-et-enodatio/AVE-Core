# At how much charge do one voxel, a patch and all of them give way, do the wall laws hold until then, and does a shared offset move that limit? Definitions and tests

**Date:** 2026-12-27, 06:11Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Sixteen lines, Q2537 to Q2552. **No script of this step has run at this commit.** What I know already comes from section 9TC and from sums by hand (section 3). Levels of fixed nets, sums over them, and small foams that stand still; nothing is stepped in time. Not the AVE engine. No file on `main` edited, no claim minted.

**Whose choice.** *The coordinator's*, 05:55Z, in the order of the plan that *Grant* was told of at 05:20Z; *Grant* can redirect it. It is test 8 of the plan: "The knee, again and at a deeper offset. First a second look at the curve itself: one voxel pushed, then a patch of them, then all. After that an offset goes in, with each wall law that survives test 1. Sunk if the limit moves more than clocks allow, 4 parts in 100 million for each unit of offset." The cut into tests is mine.

**Tags.** *Kind:* the electric half of the nonlinear element, and the foam's shape under it. *Where:* one voxel, a patch, the bulk; each is named. *How fast:* steady. *How strong:* large signal in Q2537 to Q2546, any depth of offset in Q2547, small changes in Q2548 to Q2550. *Depends on our net:* that is asked in Q2543.
**Inputs, named as *Grant*'s ruling asks.** **Planck's constant.** Also: the weights and charges of the known particles, the measured strengths of the forces and of gravity, equal top speeds, and what clocks say about 1/137 near the Sun, $(c^2/\alpha)\,d\alpha/d\Phi=14(11)\times10^{-9}$.
**Working assumptions (*Grant*).** No voxel has a state of its own, only the whole vacuum has one (2026-12-25). New voxels can form, and gravity reads only changes from the vacuum's resting level (2026-12-27, 05:48Z). *Against the first, as an estimate:* a definite voltage and a definite charge on a voxel, held from outside. That is good for many waves.
**Put in by hand:** the hop and the row of section 9DL, 15 waves a side for each known kind, the tied part 1.39 (and 1 beside it) of section 9TA; the foam circuit of section 9YC; the wall laws of section 9LB with their numbers; one pace for all parts of a voxel (section 9WA).
**Labels.** *Grant*, *the coordinator*, *standard*, *published*, *mine*, *by head*, *arithmetic* (could hardly fail), as in the notes before.

---

## 1. What it rests on

- *Section 9TC.* One voxel of a line of loads takes 48 to 59 electron charges until the first pair forms, if every other voxel is neutral. That number was rough: the voltage of all far voxels was taken as one even level. With 34 neutral neighbors it is 70 to 86. With all voxels pushed up and down in turn there is no knee at all. A patch was not worked.
- *Section 9LB.* The laws that survived test 1: a favorite size, $N(-1+(v-1)/3+\kappa(v-1)^2/2)$ with $\kappa$ from 8/3 to 300; a liquid film with its vapor sealed in, film $aN$, with $a$ from 0.85 to 7; a springy wall with $k$ from 6.25 to 19. $N$ is light's noise, 11.65 beats a voxel.
- *Section 9WA.* An offset is one pace for all parts of a voxel. In the wall laws that is put in, for no change of a wall's shape does it.

## 2. Words, defined

- **Push:** outside charge held on a voxel. The loads on that voxel then give way until the voxel is neutral with it, for the line has no store of its own. **Neutral neighbors:** no outside charge on them; their voltages set themselves.
- **First pair, knee:** the least push at which a filled level comes up to nought. From there on it costs nothing to let one half go far away as a light particle. **Heavy loads:** the waves along the row, which make up the known mix. **Light wave:** one wave with no weight, which stands for the electron.
- **Patch:** a voxel and its nearest shells, 1, 5, 17 or 35 voxels on the four-port net. **Pushed alike:** the same charge on each voxel of the patch. **In turn:** plus on one kind of voxel, minus on the other.
- **Share of 1/137:** the charges at the first pair times light's strength at the voxel. The number of waves drops out of it, so two nets can be compared.
- **Offset** $u$: gravity's, $GM/rc^2$. Clocks at rest there run at $\sqrt{1-2u}$. **Pace:** the rate of all that happens on a voxel. **Beat:** $\hbar c/s$, 903 J at $s=3.5\times10^{-29}$ m and 35,500 J at $8.9\times10^{-31}$ m. **Hop:** 0.62 beats with the tied part 1.39.

## 3. By head, before any script

- **The limit should belong to the patch and not to the voxel.** A wave feels the voltage over its own length. For a ball of charge the voltage in the middle is one and a half times charge over radius, so more voxels take more charge in all, but far less than so many times as much. Heavy loads weigh about one hop. On a wide patch they need a voltage of about one hop, and then the total grows with the patch's width.
- **The electron does not.** For a wave without weight only the total counts: in a smooth space it gives way when charge times strength is one, however small the spot. That is the 137 of the books (*standard*), 111 to 114 at a voxel's scale. So from some patch on the electron has to go first. On one voxel the net itself bounds how fast a wave can run round the charge, so there it gives way earlier.
- **The electron's weight adds a little,** through the logarithm of its wave over the spot: some 7 charges at a voxel, some 35 at a nucleus (*standard:* 173 there).
- **Up and down in turn,** one voxel's filled level and its neighbor's empty one come toward each other and repel. Nothing has to leave.
- **The push of the field on the walls.** At 59 charges the field holds some 72 beats, six times light's noise of a voxel. More than half of it sits in the voxel's own walls, and a larger voxel holds it at less cost. That is a force of about $2N$ for each unit of room. A favorite size of $10N$ gives by a fifth, one of $3N$ by a half, and a film as weak as light's noise by a factor of two or more.
- **An offset that slows everything alike can not move a number of charges** (*arithmetic*). So the test is what happens when the wall law does not slow along. Then the voxel settles at another width. An even change of width leaves the count as it is. But the electron's wave is then longer or shorter in voxels, so 1/137 far away moves, by $0.58/137$ of the relative change of width (known loads; *standard* running above the Z). And on a pushed voxel the balance of field and law moves, and the count with it.
- **A charge makes an offset of its own.** At the first pair it is some 150 times (Planck length over $s$) squared.

## 4. The lines, fixed now

*The curve itself, on the four-port net*

- Q2537: "with every other voxel of the endless net neutral, the first pair on one voxel comes at 48 and 59 electron charges again, to 8 per cent, for the tied parts 1 and 1.39; a program written anew also gives the cage of section 9TC, 70 and 86, to 1 per cent"
- Q2538: "pushed alike, 5 voxels take 75 to 110 charges in all until the first pair of the heavy loads, 17 take 100 to 160 and 35 take 120 to 200 (tied part 1.39); so the total grows far more slowly than the number of voxels, and a voxel's own share falls from about 59 to under 7"
- Q2539: "the light wave gives way at 62 to 85 charges on one voxel, after the heavy loads; on patches of 17 voxels or more it goes first, and the total then stays between 105 and 135 charges"
- Q2540: "in known physics, with 1/137 running as measured, the electron alone sets 114 to 126 charges for a spot 3.5e-29 m wide, 130 to 155 for one of 1e-18 to 1e-15 m, and 165 to 176 for a nucleus; so over 15 powers of ten in size the total grows by less than a half"
- Q2541: "two neighbors pushed by the same amount, one up and one down, never send a half of a pair away: no level comes to nought up to 200 charges on each; so a knee needs a net charge on the patch"
- Q2542: "all voxels: pushed up and down in turn there is no knee, as in 9TC, and the store grows 4 to 5 times before it falls; pushed the same way no push is safe on a large enough patch, for the total that a patch takes grows no faster than its width"
- Q2543: "on Kelvin's foam, where a voxel has 14 walls and the loads hop by area, the first pair on one voxel comes at a share of 1/137 between 0.3 and 0.75, against 0.43 and 0.53 on the four-port net; so the count hangs on our net by less than a factor of two"

*The walls, on Kelvin's foam, voxels 3.5e-29 m wide*

- Q2544: "the pushed voxel swells: at 60 charges it has 1.3 to 1.7 times its room with a favorite size of 3 N, 1.1 to 1.3 with 10 N, under 1.02 with 300 N, 1.8 to 3.5 with a sealed film of a = 1, 1.2 to 1.7 with a = 5, and 1.1 to 1.6 with a springy wall of k = 10"
- Q2545: "none of the laws that survived lets go before the first pair: pushed to 60 charges and let go again the foam comes back along the same line, no voxel runs off and none is squeezed to nothing"
- Q2546: "with walls free the first pair comes at the same number of charges as with walls held, to 15 per cent for a favorite size of 10 N or more and to 40 per cent for every law"

*The offset*

- Q2547: "if one pace slows everything on a voxel alike, the wall law too, the number of charges at the first pair, the swelling and the ohms stay as they are at any depth, to rounding; seen from far away the energy and the voltage there go down as the clocks do, to 0.81 at an offset of 0.17 and to nought at 0.5"
- Q2548: "if all slows but the wall law, the number of charges at the first pair moves by 0.003 to 0.3 of itself for each unit of offset, 1e5 to 1e7 times what the plan allows; so every wall law that survived is sunk unless it slows along"
- Q2549: "the same shows in 1/137 far away, which clocks do measure: it would move by 1e-6 to 1e-3 for each unit of offset, 40 to 25,000 times too much; so clocks already ask that a wall's law slows by the same share as light, to 1 part in 40 for the stiffest law and to 1 part in 20,000 for the softest"
- Q2550: "if one of the loads' own four numbers is moved alone, the count at the first pair moves by 0.2 to 5 times as much as 1/137 at the voxel does; so what clocks allow for 1/137 holds the count to 3 parts in 1e7 for each unit of offset, unless two shifts cancel in the one and not in the other"
- Q2551: "a pushed voxel makes an offset of its own, at its first pair 100 to 250 times (Planck length over width) squared: under 1e-7 for voxels of 8.9e-31 m; it reaches 0.5, so that the voxel goes dark before it makes a pair, only on voxels finer than 12 to 25 Planck lengths"

*Energy*

- Q2552: "at 3.5e-29 m the first pair on one voxel takes 50,000 to 80,000 J, all of it from whoever pushes; stored, the same, in the field and, with walls free, up to a quarter of it in the walls' law and light's noise; out, nothing before the pair; when the push is let go all comes back"

## 5. How each is worked

- **Q2537 to Q2539, Q2541.** A program written anew. The loads' answer to a voltage on a cluster of voxels is exact for the endless net, as in section 9TC (cold, summed over imaginary beats). New is the far part: each voxel's voltage is the sum over all charges of the net's own Coulomb law, which comes from the loads' small-signal answer at every wave number. Only what is bent is worked on the cluster. The heavy waves cross nought where one over the voltage equals the answer at rest. The light wave has a long reach, so its crossing is worked on a large block with the whole voltage, and carried on in the smooth equation.
- **Q2540.** The radial Dirac equation for a ball of charge, at the edge of the lower levels, with the strength running by the known particles.
- **Q2542.** The levels at every wave number for "in turn"; the smooth equation for "the same way".
- **Q2543.** The loads of section 9DU: hop by area, tie by area, the row's two steps of section 9UC.
- **Q2544 to Q2546, Q2548.** Kelvin's foam, boxes of 54 voxels, one of them pushed. The field sits in the walls as capacitors, area over spacing, with 1/137 at that scale, 1/114. Law, light's noise and field together slide downhill in places and sizes. Q2546: the loads on the swollen foam.
- **Q2547, Q2549, Q2551, Q2552.** Sums by formula, with the numbers found.
- **Q2550.** The first program with one number of the loads changed by 1 per cent.
- **A second way** for each main number: a closed block by its own levels, another cluster, another box, or a formula.

## 6. What could fail, and what each outcome would show

- **Could hardly fail:** Q2547, the kind of Q2549, Q2552.
- **Could fail:** Q2537 to Q2546, the numbers of Q2548 to Q2551.
- **The curve of section 9TC is wrong** if Q2537 fails by more than a quarter.
- **By the plan's own rule** the picture is sunk if the limit moves by more than 4e-8 for each unit of offset. With one pace for all it can not move, and that is put in. So what this test can sink are wall laws that do not slow along, and Q2548 and Q2549 say by how much.
- **A wall law is sunk outright** if its voxel lets go before the first pair forms (Q2545). Then the walls and not pairs would be the limit of displacement.

**What it cannot show.** That there are voxels, or that light's line is made of loads. Why 68 or 15. How the W and the Higgs behave on a spot smaller than their own waves: they are not among the loads. For waves without spin the rule is half of the electron's, and for the W the books are not settled (section 8). How fast a pair forms. Whether walls and loads follow each other when the push is quick. A deep offset with a steep slope, as next to a hole of a voxel's own size.

## 7. Energy ledger, as each result will have to state it

In: whoever holds the push. Stored: in the field, in the walls' law, in light's noise, each by itself. Out: nothing before the first pair; then one half leaves, and the voltage pays for it. A gap would be any difference between the push summed over the charge and what is stored.

## 8. Sources

Branch sections 9DL, 9DU, 9LB, 9TA to 9TC, 9UC, 9WA and 9YC.

*Published, looked at today:*

- Clocks: $(c^2/\alpha)\,d\alpha/d\Phi=14(11)\times10^{-9}$ (Lange and others 2021): <https://arxiv.org/abs/2010.06620>.
- A nucleus gives way at about 173 charges: <https://arxiv.org/pdf/0910.0974>.
- For a point of charge waves of spin one-half give way at charge times strength one, waves without spin at one half; for charged waves of spin one, as the W, the plain equation has them fall in at any charge, and only the vacuum's own answer stops that: <https://arxiv.org/html/2512.18691v1>, <https://arxiv.org/abs/hep-th/0512140>.
