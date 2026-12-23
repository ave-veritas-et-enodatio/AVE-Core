import os, sys
root = sys.argv[3]   # usage: <out path> <template> <repository root>
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
R = "research/"
SP = R + "2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md"
SG = R + "2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md"
RS = R + "2026-12-22_contact-pattern-medium-ring-signs-other-than-rest_result.md"
SS = R + "2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_result.md"
NH = R + "2026-12-21_derivation-01-attempt-2-non-handed-nets_result.md"
RR = R + "2026-12-23_the-patterns-own-wave-and-its-rest-rate-a-spring-to-ground-or-a-link-between-two-partners-the-medium-lacks-the-partner-and-the-rate-is-put-in_result.md"
WN = R + "2026-12-23_which-nets-let-the-spheres-sizes-vary-from-place-to-place-with-every-contact-kept_prereg.md"
WC = R + "2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md"
groups = [
 [(SP, "W1 two parts, one speed: at the zone corner P"), (None, "W2 handed: the determinant of M is not zero"), (None, "E2 both hands: two-part waves of opposite hand meet at one level and one wave vector")],
 [(SG, "Y2 a sea filled to the two-part level"), (None, "Y1 lone unit: with every ring variable at rest")],
 [(RS, "F1 a sea with points only at its top: for at least one pattern on the list and one filling"), (None, "| D | 4 | yes | one half | $-2.7913\\,t$ | 4 | a surface |"), (None, "| F | 3 | yes | two thirds | $-2.7979\\,t$ | 2 | lines |"),
  (None, "L3 every pattern is a pattern of hop signs")],
 [(SS, "B5 a sea with points only at its top: for at least one turning angle on the list"), (None, "threefold axes, the cube's body diagonals: eight at level $+0.01452$, at $0.3287$ of"),
  (None, "empty one by $2\\epsilon$, between $0.0006$ and $0.114$ at the 28 angles.")],
 [(NH, "all sideways, all at $v^2 = 1/16$ at"), (None, "at 120°, like srs, and it is not handed. It gives four travelling waves in almost every")],
 [(RR, "Our net has one hand at each level (*carried*, Sources"), (None, "- Whether any net or sign rule the branch allows has both hands at one level as its")],
 [(WN, "every sphere of a kind. Five nets: face-centred (fcc, 12 contacts a sphere),")],
 [(WC, "medium carries exactly two waves at every wavelength and nothing else. Both are sideways,")],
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
