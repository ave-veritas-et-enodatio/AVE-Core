# Can the preference that makes neighbors opposite also hold a wall's gap open? One coupling for the pattern and the gap, and whether gaps held so would slow light. Definitions and tests

**Date:** 2026-12-25, committed 21:27Z *(corrected 21:48Z: this line first said 21:33Z, a time read ahead of the clock; the commit's own time is right)* · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Twelve lines, Q1948 to Q1959. **None is worked by a script at this commit;** section 6 says what I have by hand. Paper only: energies of fixed walls, waves of fixed foams, small matrices. No engine, nothing stepped in time, no file on `main` edited, no claim minted.
**Comes after:** version 2 of the circuit (Q1929 to Q1939) and its control view (Q1940 to Q1947). Both end with the same open point: nothing known holds a wall's gap.

**Tags.** *Kind:* what holds two faces of voxels at a distance. *Where:* Q1948 to Q1951 are rules of one wall, Q1952 to Q1954 of the foam, Q1955 to Q1958 of the bulk. *How fast:* at rest, but for light. *How strong:* the pattern of plus and minus is **large signal,** light is small signal. *Depends on our net:* every number names its foam.
**Inputs, named as Grant's ruling asks.** **Planck's constant and light's speed,** in every sum over a noise. The spacing $d=7.0\times10^{-32}$ m where a number needs a scale (borrowed from version 1). The strength and the reach of the coupling, both free here. How deep an electron's wave gets into a voxel, free here.
**Put in by hand:** foam (*Grant's* lean); one potential throughout a voxel, at every beat (*Grant's* picture, 18:56Z); a sign on each voxel that stays (the balanced mix of the foam-wall step); that neighbors prefer to be opposite (*Grant's* lead, below; no reason for it is known); walls that store as plates (question 210, *Grant* has not ruled); one kind of electron.
**Working assumption** (*Grant*, 2026-12-25: no voxel has a state of its own, only the whole vacuum has one). A sign on each voxel goes against it. It is taken over from the foam-wall step, on purpose.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*: worked without a script.

---

## 1. What is asked, and by whom

*Grant*, project chat, typed 2026-12-25, 21:03Z: "Is it the mismatch we are looking for between the minus voxel and it's positive voxel neighbors? and the antiferromagnet view could drive this no? And if you zoom out, the mismatch could be a bulk property on average? meaning it would look slightly different at a single voxel view view how many voxels and electron would actually encompass?" And 21:04Z: "let's review the top speed. Was that relative or absolute?"

**The step itself is the coordinator's pick, not Grant's:** "One thing to try first, from Grant's lead that neighbors prefer to be opposite, as in an antiferromagnet: could that same preference hold a wall open, so one coupling pays for both the pattern and the gap?" And: "please say if a wall held open that way would slow light too."

How strong the coupling has to be for the pattern itself, and whether a port can supply it, is with "Test foam walls for a light electron".

## 2. Words

- **Opposite, alike:** a wall between a plus and a minus voxel, a wall between two of one sign. **Checkerboard:** on Kelvin's foam all 4 large walls that a voxel owns are opposite and all 3 small ones alike.
- **Coupling** $J(t)$: energy per area of a wall with gap $t$, $-J$ if opposite and $+J$ if alike. **Reach** $\ell$: for $J=J_0e^{-t/\ell}$.
- **Depth** $1/M$: how far an electron's weightless wave gets into a voxel. A voxel of $n$ depths across has $n=Md$. This is the foam-wall step's word. In the gap itself the wave runs free. **Hard faces:** gaps of many depths.
- **Light's pull:** two faces that conduct are drawn together by light's noise between them, $-\pi^2\hbar c/720\,t^3$ per area (*standard*, Casimir).
- **Filled waves:** the electron's waves of negative energy, all taken. Their energy per area is $-\frac{\hbar c}{\pi^2}\int q^2\ln\!\big(1\mp\rho^2e^{-2qt}\big)dq$, minus for opposite and plus for alike, with $\rho=M/(q+\sqrt{q^2+M^2})$. *By hand.*
- **A gap rests** if its energy has a lowest place there against all small changes of all walls' gaps. **Shut:** $t=0$. **Sill:** the highest place on the way from rest to shut.
- **Beat:** $\hbar c/d$, as an energy.

## 3. What would count as what

| Answer | if |
|---|---|
| **One coupling holds pattern and gap by itself** | Q1948 fails |
| **It does so with the noise that is there anyway** | Q1950 and Q1953 hold, and Q1953's voxels are ones an electron can live on |
| **It could, but not together with a pure electron** | Q1956 holds |
| **Such a gap leaves light's speed alone** | Q1951 or Q1955 fails |

## 4. The lines, fixed before any script

**One wall**

- Q1948: "a preference for opposite that only fades with the gap holds nothing open: it pulls opposite faces together and pushes alike ones apart, so it shuts just the walls it likes. Where it has a peak of its own it holds the walls between opposites there, and at that same gap the walls between alikes run away"
- Q1949: "the electron's filled waves push opposite faces apart and pull alike ones together. Light's noise pulls both, so the push wins only if the gap is wider than 3 to 7 depths. Far out the two together push opposite faces with pi^2/720 and pull alike ones with 11 pi^2/2880 of hbar c over the cube of the gap. A second way, level by level on a ring, gives the same difference between alike and opposite to 1 per cent"
- Q1950: "with that push and pull one coupling of reach l can hold both kinds of wall at once and without a supply: opposite ones at less than 4 l, alike ones at more, that is where its force falls slower and faster than the fourth power of the gap. It takes a strength of at least 0.024 hbar c/l^3 with hard faces, and a reach of at least 2 to 4 depths. A coupling that falls as one power of the gap holds at most one kind"
- Q1951: "the two kinds never rest at one and the same gap. With hard faces, light and one electron, the alike gap is at least 2.2 times the opposite one. Only a holder that is blind to plus and minus could keep all gaps alike"

**The foam**

- Q1952: "at every seam at least one of the three walls lies between alikes: 3 of 7 walls on Kelvin's checkerboard, 33 to 45 per cent of the walls on foams without order, in the pattern with the most area between opposites. With the coupling alone, at its own peak, as many ways run away as there are alike walls. Stiff voxels that only move as a whole do not help: Kelvin's checkerboard then gives way to a stretch along an axis, however small the alike walls' push is"
- Q1953: "in the whole of Kelvin's checkerboard, light's long waves included, both kinds rest only if a voxel is at least 12 to 25 depths across and the coupling gives at least 8 to 30 beats a voxel. The gaps are then 0.1 to 0.3 of d between opposites and 0.25 to 0.7 of d between alikes"
- Q1954: "if the alike walls shut, light is gone: plus voxels join into one net and minus voxels into another, and of all waves only one starts at 0 Hz, without a direction of swing. If the opposite walls shut, none does. The same on Kelvin's foam and on foams without order. So as long as there is light, alike walls stand open too"

**Light and the electron**

- Q1955: "thin gaps that are all one share of the spacing do not slow light, whatever the share. Gaps that differ between the two kinds do: on Kelvin's checkerboard, at the least ratio of Q1951, by 2 to 4.5 per cent, the same in all directions. So a wall held open in this way does slow light"
- Q1956: "the electron follows another law. Where this balance holds, the mix has so many depths that the electron runs at about two thirds of its speed (foam-wall step), and light at 0.95 to 0.98 of its own. In a faint mix, which is all that the electron's purity allows (a depth at most, Q1658), the balance does not hold at all. So a gap held in this way and a pure light electron shut each other out"
- Q1957: "all walls of one kind get one thickness and not one share of their spacing. On foams without order light then fogs: for 3.3 PeV from 8 kpc voxels would have to be closer than 0.3 of Planck's length. So such a gap asks for a foam in good order"
- Q1958: "light moves a gap held so only in second order: the strongest field that the vacuum carries, 1.3e18 V/m, by less than 1e-70 of the gap. The wall stays a capacitor and a coil, unlike the one on a bearing (Q1934)"

**Energy**

- Q1959: "nothing has to be paid in to keep such gaps. At rest the walls lie lower than far apart, by 1 to 30 beats a voxel. That went out while they settled, and only light can carry it away. The shut wall lies lower still, behind a sill. And since held walls lie below nought, more wall is always cheaper, so this balance does not keep a voxel's size"

## 5. How each is worked

- **Q1948, Q1950, Q1951:** by hand; then a search for all resting gaps over strength, reach and depth that does not use the hand results.
- **Q1949:** the integral of section 2. Second way: the levels of the wave equation on a ring with two gaps between two voxels of 12 depths, once alike and once opposite; the filled levels are added up with a smooth end, summed over all directions along the wall, and the end is then taken away.
- **Q1952:** the pattern with the most area between opposites by going through all patterns of 20 voxels, for foams without order; second derivatives for walls that go each by itself, and for voxels that only move as a whole.
- **Q1953:** energy of all seven walls that a voxel owns: coupling, light's pull, filled waves, and the noise of light's long waves from the net of lumps (the sum of Q1936, at unlike gaps). First derivatives nought and all second derivatives up, on one voxel and again on a box of 8 or more.
- **Q1954:** the net of lumps without the shut walls; the beats at two small wave numbers.
- **Q1955, Q1957:** the two steady fields in the walls themselves (section 9YB's library), beside the net of lumps. For fog the boxes and the formula of Q1919.
- **Q1956:** the foam-wall step's stored speeds, laid beside Q1953 and Q1955.
- **Q1958, Q1959:** arithmetic with the results above.

## 6. What I have by hand, and where it could fail

- **By hand:** Q1948. The two ends of Q1949, $\pi^2/360-\pi^2/720$ and $-7\pi^2/2880-\pi^2/720$; in one dimension the same signs are published, with the push twice the pull. A coarse sum for the crossing gives about 5 depths. The hard-face part of Q1950 and Q1951: rest asks for $x^4e^{-x}=3b\,\ell^3/J_0$ with $x=t/\ell$, whose left side is greatest at $x=4$; with $b$ in the ratio 4 to 11 the gaps are 1.79 and 4 reaches at the least strength. In Q1952 the 3 of 7, and the stretch: eight neighbors at the corners of a cube do not resist it. For Q1955 on the net of lumps $n^2=0.625+0.1875\,(r+1/r)$, with $r$ the ratio of the shares. Q1958.
- **Why Q1951 has to hold if one coupling does the work:** at one common gap the two conditions add up to nought for the part that is blind to signs, and that part alone would then have to be a holder. Light's pull is blind, and it is none.
- **Could fail:** the crossing and the second way in Q1949, the reach in Q1950, the count in Q1952, all of Q1953, the foams without order in Q1954, the size in Q1955 (the walls themselves may slow light less than the lumps say), Q1957, the size in Q1959.
- **A way out that is not a line here, by hand:** a coupling that swings between "opposite" and "alike" as the gap grows. Then opposite walls rest at a peak and alike ones at the next trough, and no noise is needed. Magnetic layers with a metal between them do that (*published*). It takes a wave of fixed length in the gap, and an empty gap has none that is known.

## 7. Energy ledger, as far as it can be written now

*In:* the coupling's energy, when neighbors fall into the pattern. Where the coupling comes from is not known. *Stored:* in walls at rest, against the push of the filled waves and the pull of light's noise. Both are the zero-point noise that is there anyway and that nothing pays for. *Out:* what the walls give off while they settle. *At rest:* nothing in, nothing out.

## 8. Sources

- The rule of one wall, seen in a real antiferromagnet: in manganese oxide opposite neighbors move closer below the ordering temperature and alike ones apart, <https://arxiv.org/abs/cond-mat/0012340>.
- A coupling that swings with the gap: <https://arxiv.org/abs/cond-mat/9907426>.
- Filled waves in one dimension: alike scatterers attract with $\pi/24d^2$, opposite ones repel with $\pi/12d^2$, <https://arxiv.org/abs/0812.1990>. In three dimensions between alike faces $-7\pi^2/2880$, after Johnson 1975, as given in <https://arxiv.org/abs/2208.05150>.
- Light's noise between bodies that are mirror images always pulls: <https://arxiv.org/abs/quant-ph/0601011>.
- Two joined nets leave one wave from 0 Hz without a direction: <https://arxiv.org/abs/physics/0703053>.
- A film held at a finite thickness by a push and a pull of unlike reach, the soap film: <https://arxiv.org/abs/cond-mat/0202124>.
- The balanced mix, its walls' push and its speeds: results of the foam-wall step, commits `ef7c69c` and `174ffdb`; its lines Q1656 to Q1667, commit `6e3f39d`.

## 9. What this can not show

That voxels exist. Why neighbors would prefer to be opposite. What sets the reach. What a gap is made of. Whether the sign on a voxel can stay.

**Nothing here is a ruling.**
