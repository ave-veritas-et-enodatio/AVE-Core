"""Writes the test note of the step on linking the two hands.
Usage: link_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert len(h) >= 1, (f, exc); return h[0]
R = "research/"
HR = R + "2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md"
TW = R + "2026-12-23_the-ring-as-the-source-of-the-missing-partner-prograde-and-retrograde-sit-at-one-level-and-are-of-one-hand-no-count-keeping-link-gives-them-a-rest-rate_result.md"
RR = R + "2026-12-23_the-patterns-own-wave-and-its-rest-rate-a-spring-to-ground-or-a-link-between-two-partners-the-medium-lacks-the-partner-and-the-rate-is-put-in_result.md"
SP = R + "2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md"
SZ = R + "2026-12-23_which-nets-let-the-spheres-sizes-vary-six-contacts-or-fewer-can-follow-one-over-distance-every-net-carries-an-even-gradient-and-light-still-bends-by-half_result.md"
RG = R + "2026-12-23_the-pattern-as-a-spinning-superconducting-ring-magnetic-flux-too-large-and-too-magnetic-electric-flux-at-the-electrons-length-a-pierced-voxel-only-the-seat-pair-making-a-gap_result.md"
CPL = R + "2026-12-23_how-the-spheres-couple-to-what-light-travels-on-light-sees-a-delay-and-an-impedance-and-spacing-alone-gives-half_result.md"
COR = R + "2026-12-23_a-voxel-with-a-core-the-exchange-carries-the-level-only-as-an-input-the-voxel-can-have-no-size-of-its-own-and-a-hand-in-the-contact-is-hidden-or-fades_result.md"
GN = R + "2026-12-23_the-mediums-graph-and-the-graph-of-energy-transfer-how-the-older-work-used-srs-laves-and-k4-and-how-that-sits-against-the-branch_note.md"
groups = [
 [(HR, "H3 simple cubic with half a turn through every square (expected to hold; known beforehand, can hardly fail)"),
  (None, "H5 diamond with ring patterns (open): for at least one pattern of Rule 1 on the diamond net, at least one whole filling passes P1 to P4"),
  (None, "H2 the two mirror forms in one cell (expected to hold)"),
  (None, "(d) link of the electron's weight over that hop"),
  (None, "- **Two pairs, not one.** Every case that passes holds two two-part waves of each hand,")],
 [(TW, "K3 no rest rate from a link that keeps the count (expected to hold)"),
  (None, "6. **The sign after one lap is real and is the wave's own.** Any two-part wave carried")],
 [(RR, "between them.** The link's rate is the rest rate. The sum and difference modes, his"),
  (None, "4. **Our medium has the other way to a rest rate**, a spring to ground, and only for")],
 [(SP, "every direction, $v=\\sqrt{2/3}\\,t\\,d/\\hbar$, and a hand.")],
 [(SZ, "6. **On every net but the twelve-contact one, the spheres fall into two colours.** One")],
 [(GN, "- Each sphere has exactly two nearest places of the other net, at 1.2247 $d$, one on"),
  (None, "- *A fourth, by head, to be tested.* Our net and the net of cells are exchanged by"),
  (None, "| Light | Its rates on our contacts; its ring sums on the joins of the net of cells, one join through each ten-ring"),
  (None, "The four-way net splits into halves A and B. The older work gave the halves a meaning.")],
 [(CPL, "**Verdict: ON OUR NET LIGHT SEES A DELAY AND AN IMPEDANCE ON EACH CONTACT AND NOTHING ELSE;")],
 [(COR, "# A voxel with a core: the exchange can carry the level but only moves the input")],
 [(RG, "A RING HOLDING WHOLE UNITS OF MAGNETIC FLUX IS TOO LARGE AND TOO MAGNETIC TO BE THE ELECTRON")],
]
src = []
for n, g in enumerate(groups, 1):
    src.append("Sources %d:" % n); src.append(""); last = None
    for f, exc in g:
        q = exc.strip().replace("**", "").replace('"', '\\"')
        if f is None: f = last; src.append('- same file :%d: "%s"' % (find(f, exc), q))
        else: src.append('- `%s`:%d: "%s"' % (f, find(f, exc), q))
        last = f
    src.append("")
T = open(sys.argv[2], encoding="utf-8").read()
assert "<<SOURCES>>" in T; T = T.replace("<<SOURCES>>", "\n".join(src).rstrip()).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
open(sys.argv[1], "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines")
