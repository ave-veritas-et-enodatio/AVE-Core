# Can exclusion keep two voxels apart? Whole voxels, their own charges, or the filled waves in the wall; how many states neighbors need; and where it gives way. Definitions and tests

**Date:** 2026-12-25, 22:33Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Fourteen lines, Q1960 to Q1973. **None is worked by a script at this commit;** section 6 says what I have by hand. Paper only: energies of fixed walls and boxes, levels of small matrices, sums over fixed foams. No engine, nothing stepped in time, no file on `main` edited, no claim minted.
**Comes after:** the gap and the preference for opposite neighbors (Q1948 to Q1959, section 9YE). That step ended with question 242: what holds the gap must not tell plus from minus.

**Tags.** *Kind:* what holds two faces of voxels at a distance. *Where:* Q1961 to Q1966 and Q1968 are rules of one wall or one voxel, Q1967 of seams and corners, Q1960, Q1969 to Q1973 of the bulk. *How fast:* at rest, but for light. *How strong:* large signal; light itself is small signal. *Depends on our net:* every number names its foam or its box.
**Inputs, named as Grant's ruling asks.** **Planck's constant and light's speed,** in every energy here. 1/137, for how strongly charges inside a voxel answer light. The spacing $d=7.0\times10^{-32}$ m where a number needs a scale (an example, borrowed from version 1; no size is agreed). How many kinds of charge a voxel has, how high the wall is for them, how deep the electron's wave gets into a voxel: all three free.
**Put in by hand:** foam (*Grant's* lean); no field inside a voxel (*Grant's* picture, 18:56Z); that a voxel has charges of its own and something that holds them in; exclusion itself (no two alike charges in one state), which is put in and not derived; walls that store as plates (question 210, *Grant* has not ruled).
**Working assumption** (*Grant*, 2026-12-25: no voxel has a state of its own, only the whole vacuum has one). Shells that are full voxel by voxel, and a sign or a direction on each voxel, go against it. Both are taken on purpose, as estimates.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*: worked without a script. *Known beforehand*: could hardly fail.

---

## 1. What is asked, and by whom

*Grant*, project chat, typed 2026-12-25, 22:03Z, as the first of three answers: "1. spin/minus/plus?" The question answered was what keeps two voxels apart.

**How to read that is the coordinator's, not Grant's:** "I read it as exclusion, since plus and minus already failed, and it's the push known to give way when a star becomes a black hole. Please test it on paper. What would have to exclude what, voxels themselves or something in the wall? Does it hold a gap open against the pull and all known noise, at what size, without slowing light or the electron? Does the filled sea already do this, with the wrong sign? And is there a level where it gives way? Say what pays for the push."

**A second question of the coordinator's,** 22:27Z, after section 9UC: the filled levels of a row of waves at each voxel push voxels out of place. "Please look at whether that push and your exclusion push are the same thing. Does it press neighbors apart, which could hold walls open, or only shift voxels sideways, which would be one more thing to hold? If the two balance somewhere, say at what gap."

**My own reading beside it,** marked as such: spin and sign are also *labels*. Exclusion in an atom says that two electrons share one place only if they differ in spin. So I also ask how many different states touching voxels would need (Q1966 to Q1968).

## 2. Words

- **Exclusion:** no two alike charges in one state (*standard*, Pauli). What it does to an energy: charges that find the low states taken have to go into higher ones.
- **A voxel's own charges:** the movable charges that keep its inside at one potential. They stay in their voxel. They are not the electrons we know, which run through all voxels.
- **Kind:** charges that are told apart by something other than spin. Each state holds two of a kind, spin up and spin down.
- **Shell:** a set of levels of one voxel. **Full:** every state of it taken, by all kinds and both spins, and a step up to the next level that is wider than the spread by crossing to neighbors. Helium is a full shell.
- **Height of the wall:** what a charge would need to stand in the gap. **Tail:** what leaks into the gap all the same. **Reach** $\ell$: the push falls by $e$ over $\ell$. A tail that falls as $e^{-\kappa z}$ gives a push of reach $1/2\kappa$.
- **Fast charges:** energy is $\hbar c$ times the wave number. **Slow charges:** energy goes as its square. Fast ones push hardest, so they are the best case.
- **Open channel:** one way of crossing a wall with certainty. A wall's crossings add up to so and so many.
- **Light's pull:** $-\pi^2\hbar c/720\,t^3$ per area for perfect faces (*standard*, Casimir). It is less for faces that let the field in.
- **Filled waves:** the known particles' waves of negative energy, all taken. **Phase of a voxel:** the angle $\theta$ of the term $M(\cos\theta+i\gamma_5\sin\theta)$ that turns such a wave back. Plus is 0, minus is 180 degrees. **Depth** $1/M$: how far the wave gets into a voxel.
- **Beat:** $\hbar c/d$, as an energy. 4.52e5 J at the example spacing.

## 3. What would count as what

| Answer | if |
|---|---|
| **Exclusion can hold a gap, blind to plus and minus** | Q1962 and Q1964 hold |
| **It can, with nothing but the waves that are there anyway** | Q1968 fails on the good side: a push at the corner angle in voxels of one depth |
| **It holds the gap light needs** | Q1969 fails |
| **It gives way in a black hole** | Q1971 fails: a pressure or a level that is known to be reached there |
| **The row's push of section 9UC is the same push** | Q1973 fails in its sign |

## 4. The lines, fixed before any script

**Who could exclude whom**

- Q1960: "whole voxels that exclude each other, as the atoms of helium-3 or the neutrons of a star do, would set how many voxels fit into a room, at 1.8 to 2.9 beats a voxel, and not how wide a wall is. And they press only as long as their number is kept. Where voxels come and go, as new ones do, that push is nought at rest"
- Q1961: "the charges inside a voxel press its walls shut, at every gap and however far they leak across. 1,000 to 200,000 of them in a voxel press 19 to 22,000 times as hard as light pulls in a gap of a tenth of the voxel. So something has to hold them in, as a nucleus holds an atom's electrons; that is put in, and only what is left then can push"
- Q1962: "what pushes across a wall is that the charges' tails overlap. It is blind to plus and minus, and to spin, only where both shells are full, as in helium. With one charge on each side two alike spins push and two opposite ones pull, as in a hydrogen molecule. Full shells push for every filled level and every height of the wall, as soon as the gap is wider than about one reach. Charges that fill up to a level without a step above it pull, if they are slow and their level is under half the wall's height"

**Does it hold, and at what size**

- Q1963: "push and pull both go as hbar c over a length, so what holds, holds for voxels of every size, and the gap is a pure number of reaches, four or more. The push has to give at least 0.0088 hbar c over the cube of its reach against light's pull, 0.105 if W, Z and gluons pull as well"
- Q1964: "voxels with full shells can do that. Against light's pull between perfect faces, gaps of a third of the spacing take 10 to 100 kinds of charge in a voxel and gaps of a tenth more than 1,000, and the shells stay full there. A voxel that is also at one potential inside to a tenth takes some 500 to 5,000 kinds, so that is the stricter demand"
- Q1965: "if the shells are not full, the tails that push are the tails that let charge cross. Far out the push stores hbar c/4 pi t for each open channel, whatever the number of charges, their kinds and the height of the wall. Light stays free only up to about one open channel a wall. So the push then stores less than 0.08 hbar c/t in a wall, and with tails of a tenth to a hundredth of the spacing it holds no gap thinner than 0.1 to 0.25 of it"

**The filled waves that are there anyway**

- Q1966: "they push two voxels apart if their phases differ enough, and pull them together if not. The sign turns at 93.5 degrees for the waves by themselves, and with light's pull at 125 for one kind of electron, at 95 for all known matter, at 110 if W, Z and gluons pull as well. Plus and minus are the case of 180, two alike ones the case of 0. So the filled sea does hold walls open, but never between neighbors that are alike"
- Q1967: "three voxels meet along each seam and four at each corner, all of them touching. A sign gives two states that push each other, a phase three, 120 degrees apart, a direction in space four, 109.5 apart, four numbers as in a quaternion five, 104.5 apart. So plus and minus is one state short at a seam and two short at a corner, and a phase is one short at a corner. Kelvin's foam can be filled so that all touching voxels are 109.5 degrees apart. On foams without order 1 to 10 per cent of the walls stay pulled with a direction in space, and under 2 per cent with four numbers"
- Q1968: "in voxels with a depth the push at 109.5 degrees begins to win over light only in gaps of 0.7 to 1.2 depths (all known matter), and never if W, Z and gluons pull as well. A gap under 0.3 of the spacing then asks for voxels at least 2.5 to 4 depths across, where a clean electron allows about 1. And the waves would rather have all voxels alike, so what keeps the states is open"

**Light and the electron**

- Q1969: "every push that acts between two faces gives all walls one thickness and not one share of their spacing, whatever makes it. In Kelvin's foam that slows light by 0.15 to 0.2 per cent, the same in all directions. In a foam without order that stands still it fogs light unless voxels are under 0.13 to 0.23 of a Planck length"
- Q1970: "the full shells' push does not see plus and minus, so the electron keeps what it had. But the known matter's filled waves do see them: in voxels one depth across, at gaps of a quarter of the spacing, the walls between alikes are 10 to 30 per cent thinner than those between opposites, and light is slower by 0.5 to 2 per cent, the same in all directions"

**Giving way, and the ledger**

- Q1971: "the push does not give way at a level of its own. In a star it goes on, and gravity's pull grows just as fast, as one over the fourth power of the size, or the electrons vanish into protons at a level. A wall of full shells gives way at a ratio: squeezed to some 0.05 to 0.2 of the voxel its shells open, charge crosses, light stops being free, and then the voxels run into one. That takes 10 to 10,000 beats for each voxel's room, 1e100 to 1e103 Pa at 7e-32 m, which nothing known gives. A common slowing of all beats, as near a mass, changes neither push nor pull against the other, so it does not open or shut a wall"
- Q1972: "nobody pays for the push itself. Light's pull does, while two voxels come to rest next to each other, and what is left goes out as light, 0.1 to 10 beats a wall. Not paid by anything known: the charges' own energy inside, some 1e4 to 1e7 beats a voxel, and what holds them in. And one blob lies lower than separate voxels, by 1 to 2 beats for each charge, so the walls stand only behind a sill"

**The row of section 9UC**

- Q1973: "the filled levels of waves that hop from voxel to voxel have the same root as this push and the opposite sign: a wall that lets the hop through lies lower, so they pull it shut. If hop and tie fade with the gap as e^(-kt), their pull is k times their sea, 3,000 to 3,400 beats a voxel for 24 kinds with 28 places, where light's pull has 5 to 75 stored. Full shells push as the square of the hop and can stand against that, at a gap of ln(2P/S)/k, with P and S the push and the sea carried on to a shut wall. Voxels that keep their shape are then held in place as well, if the hop fades within about half the spacing. Soft ones are not"

## 5. How each is worked

- **Q1960:** by hand (*standard*, a filled sea of fast things: $\frac34(6\pi^2/s)^{1/3}$ beats each, $s$ states to a place).
- **Q1961, Q1965:** two half-spaces of free charges, level $\mu$, with a gap in which they would need more than $\mu$. Fast charges with two halves each, turned back by a term $M$: the phase of the wave that crosses is $\arctan[(\varepsilon/\kappa)\tanh\kappa t]$, so energy and crossing come from one integral each. Slow charges at a wall of even height likewise. Slope of the energy with the gap at fixed distance of the middles; ratio of push to open channels.
- **Q1962:** a chain of wells: the mean of each band, at many heights and gaps, against the level of a single well. Two charges in two wells by hand.
- **Q1963:** by hand from the balance of $e^{-t/\ell}$ against $1/t^3$ (as Q1950).
- **Q1964, Q1971, Q1972:** cubes of side $a$ with gaps $t$ on a cubic grid. The wave equation with an extra term $\kappa_0^2$ in the gaps, for each direction by itself (edges count twice, corners three times). Fast charges: $\hbar c$ times the root of the summed squares. Filled sets of 1, 4, 7, ... levels. Push from the mean over each filled band; "full" if the top of the last filled band lies under the bottom of the next for all wave numbers. The number of kinds is light's pull over the push of one kind, slope against slope. The answer of the inside to a field from the same levels.
- **Q1966, Q1968:** $-\frac{1}{2\pi^2}\int q^2\ln\!\big(1+2\rho^2\cos\Delta\,e^{-2qt}+\rho^4e^{-4qt}\big)dq$ for two faces whose phases differ by $\Delta$, with $\rho=M/(q+\sqrt{q^2+M^2})$. Second way: filled levels on a ring with two voxels of unlike phase.
- **Q1967:** the least angle that $n$ directions can keep in 1, 2, 3 and 4 numbers (*standard*); then the best filling of Kelvin's, of Weaire and Phelan's and of foams without order, searched downhill from many starts.
- **Q1969:** from the stored outputs of Q1955 and Q1957, at one thickness for all walls.
- **Q1970:** push of a given reach against light's pull and the filled waves of all known matter at one depth; then light's speed on Kelvin's foam from the table of Q1955.
- **Q1973:** the sea is linear in hop and tie together, so its slope with a common fade is itself (*identity*); checked on a small cubic net. The numbers 4.5 and 5.1 beats, 6.2 and 11.7 beats over $s^2$ for each place are section 9UC's.

## 6. What I have by hand already

- The angles of Q1966 and Q1967, the 0.0088 and 0.105 of Q1963, the 19 and 22,000 of Q1961 and the $1/4\pi t$ of Q1965 are worked by hand. A script can only confirm or refute the algebra.
- Q1969 is *known beforehand* from the last step.
- Guesses: the kinds of Q1964, the shares of Q1967 without order, the depths of Q1968, all of Q1970 to Q1972 but the arithmetic.
- **What would surprise me most:** full shells that pull at some height of the wall, or that open before the push has beaten light's pull.

## 7. Energy, as Grant's standing rule asks

Each result will state for one voxel: what went in (packing the charges, bringing voxels together), what is stored (charges, tails, light's noise), what goes out (light, while the walls settle), and who pays. Known already: nothing found so far pays for the charges' own energy.

## 8. Sources read for this note

Charge between metal grains stays put if the crossings are few, $g_c=\frac1{2\pi d}\ln(E_c/\delta)$ for one spin (*published*): <https://arxiv.org/abs/cond-mat/0603522>. Bodies that are mirror images attract (*published*): <https://arxiv.org/abs/quant-ph/0601011>. Filled waves between two faces of one and the same phase attract by $7\pi^2/2880$, whatever the phase (*published*): <https://arxiv.org/abs/2208.05150>. I found no print of the formula for two unlike phases. Electron capture in stars: <https://arxiv.org/abs/2110.11038>. Full shells that open under pressure, xenon and helium: <https://www.osti.gov/biblio/7164481>, <https://arxiv.org/abs/1311.1005>. Section 9UC of the living document, commit `a475dbe`.

**Nothing here is a ruling.**
