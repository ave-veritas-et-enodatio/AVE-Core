# What takes the rest of an electron's own field away when its count sits on one voxel, and is what is left the same wherever it sits? Definitions and tests

**Date:** 2026-12-27, 07:54Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Eleven lines, Q2736 to Q2746. **No script of this step has run at this commit.** What I know already comes from algebra by hand and from earlier sections, and section 6 says which lines that leaves open. Paper only: sums over the waves of nets at rest, and small boxes of voxels at rest. Nothing is stepped in time. Not the AVE engine. No file on `main` edited, no claim minted.

**Whose choice.** It is test 9 of the plan. The plan's words: "The lock's own field. Held on one of the widest voxels it has 130 trillion electron weights (test 6). Known physics leaves 13 percent of one. Sunk if nothing takes the rest away, or if what's left depends on where the lock sits." *It goes back to Grant's picture,* typed 2026-12-27, 04:35Z: "Yes absolutely, the voxel is just the lock". That it comes next is the coordinator's pick (another Claude), in the plan's order. The cut into lines is mine.

**Tags.** *Kind:* the energy of an electron's own light field. *Where:* the own voxel is *local*; what is left is spread over all distances from one voxel out to the electron's own length, $3.9\times10^{-13}$ m, and so is *bulk*. *How fast:* a voxel's count flickers within a beat, some $10^{-37}$ s at the widest voxel; the field at a distance $r$ follows within $r/c$; the electron's own wave at rest turns once in $8\times10^{-21}$ s. *How strong:* small signal, first order in 1/137. *At rest:* the voxels do not move. *Depends on our net:* that the own voxel drops out does not, the numbers do.
**Inputs, named as *Grant's* ruling asks.** **Planck's constant, in every line.** Light's strength 1/137, light's speed, the electron's weight, the Crab nebula's electrons of 2.3 PeV in 112 microgauss. The voxel's width of $3.5\times10^{-29}$ m is the branch's ceiling and no measurement.
**Put in by hand:** the electron as two halves that step across each wall by its area; rule 2's tie between the halves by area over gap (section 9UB); light by area over gap (question 210, not answered by *Grant*); **the row of stages that keeps the halves apart** (section 9UC, a trial on which *Grant* has not ruled); one top speed; that voxels lie as they fell and stand still, where a line says so.
**Working assumption (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.** This step hangs on it, and Q2745 says how.
**Labels.** *Grant*, *the coordinator*, *standard*, *published*, *mine*, *by hand*, *by head*, *arithmetic* or *identity* (could hardly fail), as in the notes before.

---

## 1. What is known so far

- *Section 9QA (test 6):* one count held on one voxel stores 0.0116 beats in its field on cubes and 0.0122 to 0.0123 on bubbles, 10.5 and 11.1 J at $3.5\times10^{-29}$ m, two thirds of it in its own walls. With rule 2's tie the field pushes the electron's weight by 31 J on cubes and 43 to 45 J on bubbles, and unevenly. Nothing pays for that.
- *Section 9HG:* on an even net with a stand-in that keeps the halves apart, the own field is 13.5 per cent of the electron's weight down to $5\times10^{-28}$ m.
- *Section 9UC:* a row of 28 stages keeps the halves 125 to 139 dB apart on nets with order and without, and an electron at rest does not notice how the voxels lie. The electron's own field was left out there.
- *Published:* Weisskopf found in 1939 that with pairs coming and going, and exclusion, a point electron's own field grows only as a logarithm, to every order, while that of a charge that does not exclude its like grows with the square (*the abstract,* <https://www.doi.org/10.1103/PHYSREV.56.72>).
- *Published:* on a row of stages the weight that light's field adds by itself falls exponentially with the stages if the field is weak (Kikukawa, Neuberger and Yamada 1997, <https://arxiv.org/abs/hep-lat/9712022>); where a net's own links tie the halves, light's field adds a weight as large as the net's step times 1/137, which has to be set off (Portelli and others 2010, <https://arxiv.org/abs/1011.4189>).

What nobody on this branch has asked: where the 10.5 J of the own voxel go, and what the row does with the own field on voxels as they fell.

## 2. Words, defined

- **Count:** the electron's one charge. **Lock:** the count on one voxel. **Held:** the count is on this voxel for sure, and the vacuum round it is quiet. **Bill:** the energy of the own field.
- **Flicker:** pairs that come and go in the vacuum, so that a voxel's count is no fixed number. **Definiteness** of a voxel, $c$ between 0 and 1: how far its count is a fixed number in the vacuum's state. With $c=1$ it does not flicker.
- **Halves:** the electron's left and right half. **Tie:** what turns one half into the other. **Apart:** no tie at any voxel. **Row:** $N$ stages at each voxel, the left half at the first and the right half at the last; steps along the row go one way (*published:* Kaplan 1992, Shamir 1993). $N=1$ is rule 2's tie alone.
- **Push on the weight:** a tie that the own field makes by itself. **Push on the level:** the own field lifts one half and lowers the other. **Unevenness a voxel:** the scatter from box to box times the root of the number of voxels, for a push without memory.
- **Beat:** $\hbar c$ over the side $s$ of a cube with a voxel's room, 903 J at $3.5\times10^{-29}$ m. The electron's weight is $9.1\times10^{-17}$ beats there. **Electron weight,** as an energy: $8.2\times10^{-14}$ J. **dB:** $20\log_{10}$ of a push over another.

**The problem space:** one electron and its own field, to first order in 1/137, on a net at rest, with the vacuum's pairs. **The solution space:** a rule for the halves, with no number set by hand to fit, for which all but some 13 per cent of the electron's weight drops out of the bill, at every voxel alike.

## 3. The answer by hand, before any script

**(a) The steady bill.** Let $P$ be the filled levels of the vacuum (one kind, four waves at each voxel: two halves, two half units) and $u$ the wave an electron is put into. With $V_{ij}$ the voltage at voxel $i$ from a count at $j$, first order gives

$$\Delta E=\tfrac12\sum_i V_{ii}|u_i|^2-\sum_{ij}V_{ij}\,\mathrm{Re}\,u_i^\dagger P_{ij}u_j=\tfrac12\sum_{ij}V_{ij}\,u_i^\dagger(1-2P)_{ij}\,u_j .$$

The first term is the held count's bill, 10.5 J. The second is what exclusion takes off, since the vacuum's own counts may not be where the electron is.

**(b) The own voxel.** There the two terms leave $\tfrac12V_{ii}\,u_i^\dagger(1-2P_{ii})u_i$. If the halves are apart, running time backward leaves $1-2P_{ii}$ no part that turns the spin, and only one number, $a_i$ for the left half and $-a_i$ for the right. It is nought on a voxel whose surroundings are their own mirror image. An electron at rest has both halves alike, so **its own voxel drops out, exactly, on any net, whatever the voxel's size.**

**(c) Why.** Each of the four waves at a voxel is full or empty. Counted from the middle that is $+\tfrac12$ or $-\tfrac12$, and its square is $\tfrac14$ either way. *For an electrical engineer:* a node that always sits on one of two rails, half a charge above ground or half a charge below, stores the same on both. An electron that passes only changes the duty cycle. A held count is a node that sat quietly at ground and is pulled to a rail, and that costs 10.5 J.

**(d) With a tie.** Then $1-2P_{ii}$ has a part $c_i$ between the halves. The voxel's flicker falls to $1-c_i^2-a_i^2$, and an electron at rest keeps the share $c_i$ of the own voxel's bill. So the tie makes the voxel definite, and definiteness brings the bill back.

**(e) The other voxels.** For a wave number $q$ of the field the steady bill keeps the share $m/\sqrt{m^2+q^2}$, $m$ the weight. Summed up that is $\frac{\alpha}{\pi}m$ for each factor of 2.718 in distance, and the moving field adds half as much: $\frac{3\alpha}{2\pi}=0.348$ per cent of the weight in all. From $3.9\times10^{-13}$ m down to $3.5\times10^{-29}$ m there are 36.9 such factors, 12.9 per cent. The net adds a few factors at its own end (4.5 on section 9HG's net).

**(f) Without exclusion.** A charge that does not exclude its like has the share $(E_q^2+m^2)/(2E_qm)$, which is over 1. On cubes its weight would then be $m^2=3e^2\int\frac{d^3q}{(2\pi)^3}\frac{1}{2|\hat q|}$, 0.25 beats.

**(g) The row on cubes.** The electron's two halves are exactly at the two ends of the row. For the field to tie them it has to reach through all stages. With $b=\sum_j(1-\cos q_j)$, $D=\omega^2+\sum_j\sin^2q_j$ and $\cosh\kappa=(1+b^2+D)/2b$ the way through the row is

$$x_N=\frac{\sinh\kappa}{\sinh(N+1)\kappa-\sinh(N\kappa)/b},\qquad t_N=\frac{x_N}{b},\qquad y_N=-\frac{D\,x_N}{b^2}\ (N\ge2),\qquad y_1=x_1 ,$$

and the push on the weight is, with $c_j=\cos\frac{q_j}{2}$, $d_j=-\sin\frac{q_j}{2}$, $s_j=-\sin q_j$, $\hat q_j=2\sin\frac{q_j}{2}$, $P_{jk}=\delta_{jk}-\hat q_j\hat q_k/\hat q^2$,

$$\frac{\delta m}{e^2}=\int\!\frac{d^3q}{(2\pi)^3}\int\!\frac{d\omega}{2\pi}\Big\{\frac{x_N}{\hat q^2}-\frac{1}{\omega^2+\hat q^2}\sum_{jk}P_{jk}\big[2c_js_jd_k\,t_N+d_jd_k\,y_N-\delta_{jk}c_j^2\,x_N\big]\Big\},$$

plus two lines of light on one link for $N=1$ only. The slowest way through is at the middles of the zone's faces, $b=2$, $D=0$, where each stage halves it. So a long row takes 6.02 dB a stage, and by the usual saddle $\delta m\approx0.013\cdot2^{-N}/N^2$ beats. That is under the electron's weight from about 37 stages.

**(h) To every order.** If no voxel and no wall ties the halves, the number of left halves less that of right halves is fixed, with light's field or without it, and a weight would change it. So a push on the weight can not come back at a higher order (*standard;* what winds light's field can change it, and that is no weight).

**(i) Uneven foam.** The bare halves at the ends of the row are at nought on any net, since a voxel's surface is closed. The push on the weight still has to go through the row. But the numbers $a_i$ and their like for the other voxels are not nought on uneven voxels, and they lie on one half alone, so no row takes them away. That is a push on the level. It has to come with a scatter from place to place, and with a zero mean over a foam that is as often left as right.

**(j) A foam that does not stand still.** If the voxels' places too are no fixed facts, but the vacuum is one state of all of them that is the same everywhere (*Grant's* working assumption, carried over to places), then what is left can not depend on where the lock sits. That is by symmetry, *by head,* and no line tests it.

## 4. The lines, fixed now

*What takes the rest away*

- Q2736: "with its two halves kept apart an electron at rest adds nothing to the mean square of its voxel's count: on every voxel of at least 20 uneven foams the own voxel's part of its bill, 10 to 12 J for a held count, is nought to 1e-12 of itself, whatever the voxel's size or shape, and so the few per cent by which that part differs from voxel to voxel drop out with it"
- Q2737: "that is because the voxel flickers already: in the vacuum alone its count has a mean square of 1 for each kind, exactly in good order and 0.98 to 1 on the mean on bubbles, with an electron there or not, and the field of that flicker stores 6 to 9.5 J a voxel for each kind on cubes at 3.5e-29 m"
- Q2738: "exclusion is what does it: a charge that does not exclude its like would keep more than a held count's bill, and its own field alone would give it a weight of 0.2 to 0.3 beats, 180 to 270 J, 2 to 4e15 electron weights"
- Q2739: "with our tie the halves touch, the voxel is nearly definite and keeps its bill: its definiteness is 0.85 to 0.96 at strength 1 and 0.6 to 0.85 at a half, on cubes and on bubbles, the same share of the own voxel's bill stays, and the whole push on the weight is test 6's 31 J and 43 to 45 J, unpaid"
- Q2740: "a row of stages takes it away: one stage gives back test 6's 0.0343 beats to 1 part in 10,000; from 4 to 12 stages each stage takes off 7 to 10.5 dB on cubes and in no longer row less than 6.02; 34 to 40 stages bring the push under the electron's weight at 3.5e-29 m"

*What is left*

- Q2741: "what is left then is what known physics leaves: 13 to 16 per cent of the electron's weight at 3.5e-29 m, 0.348 for each factor of 2.718 in distance out to 3.9e-13 m, 0.60 to 0.72 of it from the steady field and the rest from the moving one, and under 1 per cent of the weight on the own voxel; in good order it is the same wherever the count sits"
- Q2742: "on bubbles that stand still the push on the weight goes away with the stages too, by 5 to 12 dB each from 2 to 8 stages, and its unevenness with it"
- Q2743: "but there the own field also pushes the level of one half against the other, and no number of stages takes that away: 1e-6 to 1e-4 beats a voxel, the same at 5 and at 8 stages to a fifth, turned round in the mirror, nought in good order"
- Q2744: "so on a foam that stands still what is left depends on where the count sits: electrons of 2.3 PeV fly less than a centimeter at 3.5e-29 m where 7e14 m are seen, and no voxel size above a Planck length is left, with the halves apart or not"

*What it hangs on, and energy*

- Q2745: "it hangs on the working assumption: a count with a state of its own on its voxel, in a vacuum that does not flicker, keeps all of its 10 to 12 J, 1.2 to 1.5e14 electron weights, uneven by 3 to 4 per cent from voxel to voxel; so the test can be passed only if nothing holds the count where it is"
- Q2746: "energy, at 3.5e-29 m: a count that is held, 10.5 J in, 10.5 J stored, 10.5 J out when it is let go; an electron with its halves apart, nothing in, 1.1 to 1.3e-14 J of own field stored inside its 8.2e-14 J, nothing out, no gap; with our tie 31 to 45 J that nobody pays; the flicker's own field belongs to the resting level, and nobody pays for that either"

## 5. How each is worked

- **Q2736, Q2737, Q2739.** Boxes of voxels that repeat: at least 20 foams of 64 bubbles as they fell, cubes, and Kelvin's foam. All levels of the electron's net, filled up to nought but for the four even waves. Halves apart in two ways: the plain hop with no tie at all, and the row. The plain hop has more than one light wave in good order (section 9UB), which is why the row is needed, but for the own voxel both say the same. The flicker of Q2737 is that of the plain hop. $1-2P_{ii}$ voxel by voxel. The flicker's field: $\frac12\sum_jV_{ij}\langle n_in_j\rangle$. Test 6's program for light's field and voltages, unchanged.
- **Q2738.** The formula in 3(f), summed over the zone of a cubic net without end.
- **Q2740.** The formula in 3(g), summed over the zone and over $\omega$. *Checks:* $N=1$ against test 6; a box of cubes with the levels of the whole row, stage by stage, against the same formula summed over that box's waves only.
- **Q2741.** The row without end on cubes with a weight set between its ends, for several small weights, and the share read off as $\frac{3\alpha}{2\pi}(\ln\frac1m+\text{const})$.
- **Q2742, Q2743.** Boxes of 64 and 125 bubbles with 1 to 8 stages at every voxel, at least 20 drawings: the push between the ends of the row, and the push on each end. Scatter from box to box times the root of the number of voxels. The same box in the mirror.
- **Q2744.** The golden rule, as in section 9QA. Boxes with a fixed number of voxels leave out what a changing number adds, so it is an upper bound for how far they fly.
- **Q2745, Q2746:** arithmetic, and test 6.

## 6. What could fail, and how the answer is decided

- **By hand or arithmetic, could hardly fail:** Q2736, the first number of Q2737, Q2738 but for its figure, the last clause of Q2739, the first clause of Q2740, the last clause of Q2741, Q2745, Q2746. They still can show a slip of mine.
- **Could fail:** the flicker's joules in Q2737, the definiteness in Q2739, **the dB and the number of stages in Q2740,** the net's own share in Q2741, **all of Q2742 to Q2744.**
- **Something takes the rest away** if Q2736 holds and a finite number of stages, with nothing set by hand to fit, brings the push under the electron's weight (Q2740). Then the first of the plan's two dangers is gone, for an electron whose halves are kept apart. For rule 2's tie by itself the test is **sunk,** as in test 6.
- **What is left depends on where the lock sits** if the own field throws the Crab's electrons off within less than their $7\times10^{14}$ m. If so, that net is **sunk.** I expect that for a foam that stands still, and not for one in good order.

**What it cannot show.** That the vacuum has voxels, or a row: a smooth vacuum gives the same 13 per cent with neither. What builds the row or pays for its filled levels (sections 9UC, 9ZE, 9ZF). What the weak force's label does to it (section 9CT). The own field of an electron on a foam that trembles or flows: 3(j) is by head. Higher orders in number, though not in kind (3(h)). How the electron gets the weight of which this is a share.

## 7. Energy ledger, as the result will have to state it

In, stored and out for four cases: a held count; an electron at rest with its halves apart; the same with rule 2's tie; the vacuum with nobody there. Who pays for the push on the weight, and for the field of the flicker.

## 8. Sources

Branch sections 9CT, 9HG, 9QA, 9UB, 9UC, 9ZE, 9ZF and the plan's tab of the framings document. *Published:* Weisskopf 1939, *On the self-energy and the electromagnetic field of the electron*, Physical Review 56, 72; Kaplan 1992, <https://arxiv.org/abs/hep-lat/9206013>; Shamir 1993, <https://arxiv.org/abs/hep-lat/9303005>; Kikukawa, Neuberger and Yamada 1997, <https://arxiv.org/abs/hep-lat/9712022>; Portelli and others 2010, <https://arxiv.org/abs/1011.4189>; Blum and others 2007, on light's field and the leftover weight of a finite row, <https://arxiv.org/abs/0708.0484>.
