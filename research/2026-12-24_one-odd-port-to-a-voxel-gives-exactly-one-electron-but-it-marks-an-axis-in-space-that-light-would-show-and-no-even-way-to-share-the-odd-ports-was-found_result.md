# One odd port to a voxel gives exactly one electron, but it marks an axis in space that light would show, and no even way to share the odd ports was found

**Date:** 2026-12-24, 10:32Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, un-audited. Paper only: levels of a fixed net and their slopes and curvatures, second-order static sums, a search over fixed patterns, comparison with published measurements. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_one-port-on-each-voxel-more-open-than-the-rest-does-the-four-port-net-then-hold-exactly-one-electron-with-one-speed-in-every-direction-definitions-and-tests_prereg.md`
Prereg-commit: `0fc921ddafdda081fb5930aa11c507003fdc6d1a`

**Tags.** *Kind:* one unit of charge as a wave in a steady background. *Where:* the bulk. *How fast:* at the electron's rest rate, and in motion; light's answer is taken slow. *How strong:* small signal. *Depends on our net:* yes, the four-port net, his working assumption.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the fine-structure constant, the electron's weight.
**Dials, all set by hand:** how open the odd port is; the strength of the steered hop; the exclusion sign; a sea half full.

*Grant*, by a tap at 10:21Z: "Test the one-odd-port medium". A go-ahead for this step on paper, not a ruling.

## 1. In short

- **The count is mended.** With one port of every voxel three times as open as the others, and all of them pointing the same way, the medium holds exactly one electron and not four. Its rest energy is how far the odd port is from three. Rest energy is tied to inertia by the speed squared, and $g=2$. It needs no ripple, no twist and no further hop.
- **The price is an axis in space.** The electron has one speed in every direction only if the steered hop is set by hand to one value. Even then the sea answers light unevenly: light crossing the axis would have two speeds, one for each polarization, about $1.7\times10^{-3}$ apart. Measurement allows about $10^{-37}$.
- **Sharing the odd ports among the four directions does not help.** The smallest cubic pattern has a hand, and it never holds one electron, for a reason that is exact (section 4). A cubic pattern without a hand was looked for and none was found.
- **So this medium is ruled out as it stands,** on evenness and not on count. It shows what the count asks for: the balance has to sit at the one place in the repeat that no direction can claim.

## 2. His three to one, and Kirchhoff

*Grant*, typed, 10:23Z: "One odd makes sense, 3 ports map to 1? Like Kirchhoff current law". A view and a question, not a ruling.

**Yes, with one thing added.** At a voxel, what comes in through each port is the port's strength times the wave next door. At the balance the three equal ports bring 3 in and the odd port takes 3 out, so nothing is left over. Kirchhoff's law at a voxel also counts what the voxel stores, and with the store counted it holds at any
port size (*bookkeeping*). What is special at three is that the ports alone sum to nought. Off the balance the leftover feeds the store, and that is the rest rate. *Now worked:* the rest energy is the leftover, $|p-3|$ hops, to the last digit kept.

*Grant*, typed, 10:24Z: "Would the mismatch just be 1/2Pialpha?" A question.

**No, not in this medium** (*by head*, from the tie above). The mismatch is four times the grain over the electron's own length, $4d/\bar\lambda$, so it goes with the grain and is not a fixed number. At a grain of $5\times10^{-28}$ m it is $5.2\times10^{-15}$. Read as $1/(2\pi\alpha)$, 22, the grain would be longer than the electron.
Read as $\alpha/2\pi$, 0.00116, the grain would be $1.1\times10^{-16}$ m, some $2\times10^{11}$ times over that ceiling. The second number is a real one in physics: it is the first part of the electron's magnetic excess, which is light's doing and not the grain's.

## 3. The frozen lines

- Frozen (Q116): "all one way, the count: at an odd port three times as open as the others, for steered hops of 0.1, 0.3 and 1, the sea's top meets the next level at exactly one place in the whole repeat, with four levels there; so the net holds one electron" **Holds.** All 80 searches at 0.1 and at 0.3, and 52 of 80 at 1, end at the one place; the other 28 rest where the gap is 2 or 4.
- Frozen (Q117): "all one way, rest and inertia: the rest energy is the odd port's distance from three, in hops, and rest energy over inertia times speed squared is 1 along the odd port and across it, with a departure under 2R and falling with R" **Holds.** The rest energy is the distance itself, to twelve places.
- Frozen (Q118): "all one way, speed: the electron's speed along the odd port and across it are the same at one strength of the steered hop only, so evenness is set by hand, and to better than a part in 1e15" **Holds.** At three quarters exactly, of either sign. Measured, the electron's speed is even to about $10^{-20}$, so the match would have to be that good.
- Frozen (Q119): "all one way, the magnet: at that strength g = 2 for a field along the odd port and across it, with a departure under 2R and falling with R" **Holds.**
- Frozen (Q120): "all one way, light: with the electron's speed made even, the filled sea still answers light unevenly, so that light crossing the odd port's axis has two speeds, one for each polarization, more than 1e-6 apart, where measurement allows far less than 1e-15" **Holds.** $1.7\times10^{-3}$ apart at a distance of 0.05 from the balance, and levelling off near $1.6\times10^{-3}$.
- Frozen (Q121): "shared four ways: the smallest cubic pattern repeats every 8 voxels, comes in two mirror forms and has no center of inversion" **Holds.** All 24 turns, no mirror, 4 places for each of the two forms.
- Frozen (Q122): "on that pattern, for an odd port from 1 to 10 times the others and steered hops of 0.1, 0.3 and 1, there is no balance with one electron whose two spin senses along its motion have one speed to 1 per cent" **Holds,** and for an exact reason: see section 4.
- Frozen (Q123): "among all patterns that repeat within 64 voxels, a cube of two repeats a side, there is one that is cubic and has a center of inversion" **Fails.** None was found among 32,768 candidates, nor in a second way.
- Frozen (Q124): "on such a pattern there is a strength of the odd port at which the net holds exactly one electron, with one speed in every direction to 1e-6 and nothing set for it" **Not met.** There is no such pattern to test it on.

Seven hold, one fails, and one had nothing to be tested on. Q116 and the first half of Q117 could hardly fail. **Q123 and Q124 were the open ones, and both went against the medium.**

## 4. The figures

**All one way, with the steered hop at three quarters:**

| Odd port's distance from three, in hops | 0.2 | 0.1 | 0.05 |
|---|---|---|---|
| rest energy over inertia times speed squared, along | 1.0667 | 1.0333 | 1.0167 |
| the same, across | 1.0167 | 1.0083 | 1.0042 |
| half of $g$, field along | 0.9836 | 0.9917 | 0.9959 |
| half of $g$, field across | 1.0083 | 1.0042 | 1.0021 |

The positron gives the same figures. The speed is 4 hops times $d$ along the odd port and 5.3333 times the steered hop across it, so the two agree at three quarters and nowhere else.

**Light, in that medium:**

| Distance from three | 0.4 | 0.2 | 0.1 | 0.05 |
|---|---|---|---|---|
| the sea's added electric answer, along | 0.0168 | 0.0182 | 0.0194 | 0.0205 |
| across | 0.0079 | 0.0096 | 0.0111 | 0.0124 |
| its added magnetic answer, along | 0.0063 | 0.0078 | 0.0091 | 0.0103 |
| across | 0.0113 | 0.0126 | 0.0139 | 0.0150 |
| the two polarizations' speeds apart, light crossing the axis | 0.00202 | 0.00187 | 0.00177 | 0.00171 |

- **It does not go away as the electron gets lighter.** The last row levels off near $1.6\times10^{-3}$. The answers themselves grow by about 0.0011 at each halving, alike in all directions to within a fifth, which is the known screening by electron pairs, $2\alpha/3\pi$ times the logarithm, 0.00107. What is uneven comes from the whole sea.
- *Checks added after:* a steady even contact angle does nothing, to $4\times10^{-7}$ or better at the last three distances with the finer sums; two ways of putting a field across give one answer to a part in a million; finer sums move the last row by less than 1 per cent.
- *Assumed:* the steered hop feels the two contacts it goes through, and nothing else.
- **It could be hidden by hand.** The odd contact's own capacitor and inductor could be set off from the others so as to cancel this. That is a second and a third dial for evenness, one of them to a part in $10^{34}$. I do not count it as a way out.

**Shared four ways, on the smallest cubic pattern of 8 voxels:**

- The pattern keeps all 24 turns of a cube and none of its mirrors, so it comes left-handed and right-handed. The published pattern of the same kind has 4 upright tetrahedra to a repeat and a space group with a hand, which agrees.
- **Why it never holds one electron.** A single meeting has to sit at a place in the repeat that all 24 turns leave alone. There are two such places, the middle and the corner. At the middle the nearest levels are at plus and minus $(p-1)$, and at the corner at plus and minus $\sqrt{p^2+3}$, the same at all three steered hops. Neither
  closes for any $p$ above 1. At $p=1$ all ports are alike and there are three electrons, as published. The gap does close elsewhere, up to $p$ of about 1.6, 2.6 and 5.5 for steered hops of 0.1, 0.3 and 1, but there it always comes in sets.
- **Without a mirror the two spin senses part.** Right beside the middle the levels of the two spins move off at different rates, 0.74 to 2.01 hops times $d$ at a steered hop of 0.3.

**Looking for an even one:** within a cube of two repeats a side, 32,768 candidate sets of turns with a center of inversion were tried, and every one ties all the contacts together, so none can pick one contact to a voxel. A second way, all 272 patterns of the 16-voxel repeat, gives none. *Added after:* a cube of three repeats a
side, 216 voxels, gives none either. Larger repeats were not looked at.

## 5. What it teaches

- **One port against three picks a direction at every voxel,** because the odd port points somewhere. Sharing the directions out evenly was the way round that, and the patterns found that do it have a hand.
- **The plain way to an even balance is to set all four ports, alike, against something that has no direction.** At a voxel that is the voxel's own store. So in his Kirchhoff picture the balance to look for next is four ports against the store, and not three ports against one.
- **A lead** (*standard* in kind, Wilson's way of putting one electron on a net, from memory, not looked up; on four ports *by head*, not worked): a voxel that can hold the charge in two ways of opposite kind, one of which changes sign in a mirror, with all four ports alike. The charge hops plainly while it keeps its way, and a hop
  that swaps the two ways is steered by its spin. When the difference between the two ways, inside the voxel, equals what the four ports bring in together, the levels should meet at the middle of the repeat, which has no direction. That would give one electron with one speed, and light even, by the net's own symmetry. **What it would
  cost:** a voxel with two inside states, which is a new thing to put in; and the balance would still be set by hand, since it is the electron's weight. *Not known:* whether other meetings turn up elsewhere.

## 6. What this does not show

- That a voxel has an odd port, or that the charge's spin steers its hop. Both were put in.
- That no even pattern exists at larger repeats.
- Light and charge acting on each other beyond the first step.

## 7. Sources

From the branch:

- `research/2026-12-24_with-the-ripple-put-in-one-medium-carries-the-form-of-the-whole-list-at-once-but-it-holds-four-electrons-where-nature-has-one-and-that-rules-it-out-as-it-stands_result.md`:18: "The medium holds four electrons, alike in every way, where nature has one."
- `research/2026-12-24_with-the-ripple-put-in-one-medium-carries-the-form-of-the-whole-list-at-once-but-it-holds-four-electrons-where-nature-has-one-and-that-rules-it-out-as-it-stands_result.md`:76: "Turn one port of each voxel up past three times the others and the material changes kind."
- `research/2026-12-24_one-port-on-each-voxel-more-open-than-the-rest-does-the-four-port-net-then-hold-exactly-one-electron-with-one-speed-in-every-direction-definitions-and-tests_prereg.md`:35: "what is special at 3 is that the ports alone sum to nought."

Looked up on 2026-12-24, after the lines were fixed:

- The electron's speed even with direction, set against light's: limits in the range of $10^{-21}$, for example $-6.9\pm8.0\times10^{-21}$: Sanner and others, Nature 2019, <https://ar5iv.arxiv.org/html/1809.10742>.
- Light's two polarizations at one speed, "at the level of 10−37" from gamma-ray bursts: Kostelecky and Mewes, <https://ar5iv.arxiv.org/html/hep-ph/0607084>.
- The pattern of one marked corner to a tetrahedron, space group $P4_332$, 16 corners to a repeat: Bergman and others, <https://web3.arxiv.org/pdf/cond-mat/0605467>.
- The four-port net with a spin-steered second hop: Fu, Kane and Mele, <https://ar5iv.arxiv.org/html/cond-mat/0607699> (carried from the test note).

