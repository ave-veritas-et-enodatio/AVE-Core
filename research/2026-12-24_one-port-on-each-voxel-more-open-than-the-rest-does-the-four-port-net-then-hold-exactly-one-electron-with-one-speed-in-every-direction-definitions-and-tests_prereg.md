# One port on each voxel more open than the rest: does the four-port net then hold exactly one electron, with one speed in every direction? Definitions and tests

**Date:** 2026-12-24, 10:24Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Nine lines, numbered on from Q115. **None is worked at this commit.** Paper only: levels of a fixed net and their slopes and curvatures, second-order sums, a search over fixed patterns, arithmetic. No engine, nothing stepped in time, no file on `main`
edited, no claim minted.

**Tags.** *Kind:* one unit of charge as a wave in a steady background. *Where:* the bulk. *How fast:* at the electron's rest rate, and in motion. *How strong:* small signal. *Depends on our net:* yes, the four-port net, his working assumption.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the fine-structure constant, the electron's weight.
**Dials, all set by hand:** how open the odd port is; the strength of the steered hop; the exclusion sign; a sea half full.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *Bookkeeping*: could not have failed.

---

## 1. What was asked

He chose, by a tap at 10:21Z: "Test the one-odd-port medium". What the choice said: on paper, one port on each voxel is made more open than the rest, and the check is for exactly one electron, with the same speed in every direction. A go-ahead for this step on paper and not a ruling.

*Grant*, typed, 10:23Z, on this choice: "One odd makes sense, 3 ports map to 1? Like Kirchhoff current law". A question and a view, not a ruling.

Why: the medium of the last step holds four alike electrons where nature has one.

## 2. The medium

*Standard* in kind (Fu, Kane and Mele, looked up in the last step). The four-port net. The charge on a voxel has two states, its spin. It hops along a contact without turning, with strength 1 on three ports and $p$ on the odd one. It also hops to second neighbors, through the voxel between, and there its spin steers it: the
sign goes by which way the path bends, strength $s$, times the cross product of the two contacts' unit vectors. The sea is half full, one unit a voxel. No ripple, no twist, no further hop.

**First arrangement:** every voxel's odd port points the same way. **Second:** the odd ports point all four ways, shared alike, in a pattern that is cubic, so that no direction is special.

**One electron** means: at the balance the sea's top and the next level meet at one place only in the whole repeat, with four levels there; off the balance two are above and two below, for the two spins, and nothing else is near.

## 3. Known, or worked by head, before this note was fixed

- First arrangement: at the corner of the repeat that lies along the odd port, the hop adds to $p-3$. So the balance is $p=3$ and the rest energy is $|p-3|$ hops. At the other corners it does not vanish. Q116 and the first half of Q117 can hardly fail.
- **His three to one, in the wave's own node equation** (*by head*; a colleague pointed to the same sum unprompted). At a voxel, what comes in through each port is the port's strength times the wave next door, and the four together feed the voxel's own store. At the balance the three equal ports bring 3 in and the odd one takes 3
  out, and nothing is left for the store. Off the balance the leftover, $p-3$, is what feeds it, and that is the rest rate. Kirchhoff's law with the store counted holds at any $p$ (*bookkeeping*); what is special at 3 is that the ports alone sum to nought.
- The electron's speed along the odd port comes from the plain hop and is 4 hops times $d$. Across it, it comes only from the steered hop. So the two are alike at one value of $s$ and nothing picks that value (Q118, *by head*).
- Levels come in pairs, one up and one down by the same amount, so the electron and the positron are alike and no further hop is needed (*bookkeeping*).
- Second arrangement: a pattern of one odd port to a voxel is the same thing as one marked corner in every tetrahedron of the net of contacts, and from memory the smallest cubic one repeats every 8 voxels and has a hand. A hand lets the two spin senses along the motion have different speeds, which nature does not show.
  So I expect Q122 to hold.
- **Not known:** the size of the unevenness in Q120; **whether a cubic pattern with a center of inversion exists (Q123), and whether it holds one electron (Q124). Both are open.**

## 4. The lines, fixed before any is worked

- Q116: "all one way, the count: at an odd port three times as open as the others, for steered hops of 0.1, 0.3 and 1, the sea's top meets the next level at exactly one place in the whole repeat, with four levels there; so the net holds one electron"
- Q117: "all one way, rest and inertia: the rest energy is the odd port's distance from three, in hops, and rest energy over inertia times speed squared is 1 along the odd port and across it, with a departure under 2R and falling with R"
- Q118: "all one way, speed: the electron's speed along the odd port and across it are the same at one strength of the steered hop only, so evenness is set by hand, and to better than a part in 1e15"
- Q119: "all one way, the magnet: at that strength g = 2 for a field along the odd port and across it, with a departure under 2R and falling with R"
- Q120: "all one way, light: with the electron's speed made even, the filled sea still answers light unevenly, so that light crossing the odd port's axis has two speeds, one for each polarization, more than 1e-6 apart, where measurement allows far less than 1e-15"
- Q121: "shared four ways: the smallest cubic pattern repeats every 8 voxels, comes in two mirror forms and has no center of inversion"
- Q122: "on that pattern, for an odd port from 1 to 10 times the others and steered hops of 0.1, 0.3 and 1, there is no balance with one electron whose two spin senses along its motion have one speed to 1 per cent"
- Q123: "among all patterns that repeat within 64 voxels, a cube of two repeats a side, there is one that is cubic and has a center of inversion"
- Q124: "on such a pattern there is a strength of the odd port at which the net holds exactly one electron, with one speed in every direction to 1e-6 and nothing set for it"

**What each outcome would show.** Q116 to Q119 holding and Q120 holding: the count can be mended, and the price is an axis in space that light and the electron would both show; that arrangement is then ruled out as it stands. Q123 failing: this road has no even form within 64 voxels. **Q124 holding would be the first medium on
the branch with one electron,** the right magnet and one speed, with fewer things put in than before.

**What it cannot show.** Why a voxel would have one odd port, why the charge's spin would steer its hop, or what sets the distance from balance, which is the electron's weight and stays calibrated.

## 5. Sources

From the branch:

- `research/2026-12-24_with-the-ripple-put-in-one-medium-carries-the-form-of-the-whole-list-at-once-but-it-holds-four-electrons-where-nature-has-one-and-that-rules-it-out-as-it-stands_result.md`:18: "The medium holds four electrons, alike in every way, where nature has one."
- `research/2026-12-24_with-the-ripple-put-in-one-medium-carries-the-form-of-the-whole-list-at-once-but-it-holds-four-electrons-where-nature-has-one-and-that-rules-it-out-as-it-stands_result.md`:76: "Turn one port of each voxel up past three times the others and the material changes kind."
- `research/2026-12-24_our-net-is-the-four-port-net-with-one-port-shut-on-every-voxel-an-inside-alone-or-twisted-material-does-not-give-the-background-and-a-half-shut-port-sets-the-two-hands-apart_result.md`:25: "The two pictures are one structure: four ports, with one shut."

Published: Fu, Kane and Mele, <https://ar5iv.arxiv.org/html/cond-mat/0607699>.

