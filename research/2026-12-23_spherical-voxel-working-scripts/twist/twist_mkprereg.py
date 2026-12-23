"""Writes the test note of the step on the ring as the source of the missing partner.
Usage: twist_mkprereg.py <out note> <template> <repository root>"""
import os, sys
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
R = "research/"
RR = R + "2026-12-23_the-patterns-own-wave-and-its-rest-rate-a-spring-to-ground-or-a-link-between-two-partners-the-medium-lacks-the-partner-and-the-rate-is-put-in_result.md"
HR = R + "2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md"
SP = R + "2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md"
RG = R + "2026-12-23_the-pattern-as-a-spinning-superconducting-ring-magnetic-flux-too-large-and-too-magnetic-electric-flux-at-the-electrons-length-a-pierced-voxel-only-the-seat-pair-making-a-gap_result.md"
WD = R + "2026-12-23_what-holds-a-wide-pattern-open-nothing-in-the-medium-as-it-stands-the-pattern-is-a-small-signal-only-a-kept-action-braces-it-and-the-weight-fixes-one-number_result.md"
groups = [
 [(RR, "1. **A wave with a rest rate is two matched lines of opposite hand with a small link"), (None, "| 4. A wave linked to its time-reverse | the two same-hand crossings at one level | the link | the same; and the count is no longer sharp |")],
 [(HR, "eight at $-0.01452$ with turning number $+1$ and eight at $+0.01452$ with turning"), (None, "equal number, and sit at two different levels, 0.029 hops apart here.")],
 [(SP, "E2 both hands: two-part waves of opposite hand meet at one level and one wave vector"), (None, "W2 handed: the determinant of M is not zero")],
 [(RG, "magnetic. With the electric unit it is 2.47 of the electron's own lengths. The two"), (None, "His reading, that the minus one is only for the wave looking out, stands with one")],
 [(WD, "signal by thirty places.** Its amplitude is $3.65\\times10^{-31}$ of the medium's full scale at the"), (None, "4. **A second state cannot be the next rung.** A ladder of kept action would put between")],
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
assert "<<SOURCES>>" in T; T = T.replace("<<SOURCES>>", "\n".join(src).rstrip()); assert "<<" not in T
open(sys.argv[1], "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines")
