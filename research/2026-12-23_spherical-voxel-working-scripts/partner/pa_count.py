"""The count of a knot of field, for sets of electrons (charge -1), ups (2/3) and downs (-1/3), the quarks in three colors.
Fields run evenly through two pairs of directions, 1-2 and 3-4, of a box that closes on itself in four. Every wave has to see a whole number of units through each pair; a wave that sees A and B then holds A times B levels at nought, by hand.
Usage: pa_count.py          Writes count.json here."""
import itertools, json, os

HERE = os.path.dirname(os.path.abspath(__file__)); TOP = 3; W = range(-TOP, TOP + 1)
# what the three colors of a down quark see through one pair of directions: whole numbers. Without a field on the number of quarks their sum is minus the electric field in units of one charge.
down = {}
for d in itertools.product(W, repeat=3): down.setdefault(-sum(d), []).append(d)


def knots(quark_field):
    """(electron, up, down) counts for every knot."""
    out = set(); choices = [(n, d) for n in W for s, ds in down.items() for d in ds if (quark_field or s == n) and all(abs(x + n) <= TOP for x in d)]
    forms = {}
    for n, d in choices: forms.setdefault((n, d), None)
    keys = list(forms)
    for n1, d1 in keys:
        for n2, d2 in keys:
            out.add((n1 * n2 % 2, sum((a + n1) * (b + n2) for a, b in zip(d1, d2)) % 2, sum(a * b for a, b in zip(d1, d2)) % 2))
    return out, len(keys) ** 2


def full():
    """The law k, k + n, n, checked on the whole numbers and not only on odd and even."""
    seen = set(); keys = [(n, d) for n in W for d in down.get(n, []) if all(abs(x + n) <= TOP for x in d)]
    for n1, d1 in keys:
        for n2, d2 in keys:
            e, u, d = n1 * n2, sum((a + n1) * (b + n2) for a, b in zip(d1, d2)), sum(a * b for a, b in zip(d1, d2)); assert u == e + d; seen.add((e, u, d))
    return len(keys) ** 2, sorted(seen, key=lambda t: (sum(map(abs, t)), t))[:8]


def passing(kinds): return [s for s in itertools.product(range(4), repeat=3) if all((s[0] * e + s[1] * u + s[2] * d) % 2 == 0 for e, u, d in kinds)]


if __name__ == "__main__":
    plain, n1 = knots(False); more, n2 = knots(True); a, b = passing(plain), passing(more); law, few = full()
    out = {"knots tried": n1, "odd or even counts of electron, up, down that occur": sorted(plain), "sets of (electrons, ups, downs) even in every knot": a, "how many": len(a), "are they the all even and the all odd ones": a == [s for s in itertools.product(range(4), repeat=3) if len({x % 2 for x in s}) == 1],
           "smallest with one electron": min((s for s in a if s[0] == 1), key=sum), "nature's three of each passes": (3, 3, 3) in a, "up counts what electron and down count together, in knots": law, "first counts": few,
           "with a field on the number of quarks": {"knots tried": n2, "sets even in every knot": b, "any with an odd number of electrons": any(s[0] % 2 for s in b)}}
    json.dump(out, open(os.path.join(HERE, "count.json"), "w"), indent=1); print(json.dumps(out)[:2500])
