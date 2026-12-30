# Geometric Langlands proof: small checks behind the review (2026-12-30)

The review itself is the doc "Geometric Langlands proof: what this project can use":
https://claude.ai/artifact/61L9QNP1vs4oDrhuRyds3B

Paper and small scripts only. Nothing in AVE-Core was read into them or changed. No engine run, no try spent.
Written and run by one Claude thread, checked by nobody else yet.

| Script | What it checks | Output |
| --- | --- | --- |
| `srsnet.py` | Builds the one-handed three-contact net: contacts, rings, and the whole-number table M between them | none, the others import it |
| `swapcheck.py` | Contacts and rings trade places under a point mirror, M(e',e) = -M(e,e'), so light's two hands run alike. Also writes `M.pkl`, which the next ones read | `swapcheck.out` |
| `matched.py` | What splits the two hands when the ring side and the contact side store differently | `matched.out` |
| `loads.py`, `loads2.py` | Charges hopping between touching spheres only: how much of the net's hand they pass on to light | `loads.out`, `loads2_*.out`, `loads_conv.out` |
| `control.py` | The same with separate code, on a cubic net, a four-port net and our net | `control.out` |
| `line1d.py` | Electrons in one lane against a coil-and-capacitor line, state by state | `line1d.out` |
| `sheet.py` | Random mix of two conductances, as a flat sheet and as a block | `sheet.out` |
| `bend.py` | Which bend at large signal keeps the swap | `bend.out` |
| `fluxcharge.py` | Charge picture and flux picture of a superconducting circuit, there and back | `fluxcharge.out` |
| `flat.py` | How far out each net can still be drawn flat, and a non-flat circuit's dual with ideal transformers | `flat.out` |
| `ledger_and_counts.py` | Joules, ohms, own-dual points, whole-turn steps round a pole | `ledger_and_counts.out` |

To run: `python3 swapcheck.py` first, from inside the scripts folder (it writes `M.pkl` there), then any of the others.
Needs numpy, scipy, sympy, networkx. Each takes seconds, `loads.py` about a minute.
`loads2.py` takes half the gap in hops (0.25, 0.5, 1, 2) and an optional word `mirror`.

By hand or borrowed: the net, one angle per contact, equal stores on both sides, and the hopping pattern are picks.
Planck's constant, exclusion, the strength 1/137, the loads' law down to 1e-31 m, and the electron's own bend (4 to 7) are borrowed from known physics.
