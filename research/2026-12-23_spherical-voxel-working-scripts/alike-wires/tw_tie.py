"""Q1834 and the first half of Q1836: an end in two wires at every corner of ten foams without order.

In wire 1 the line's end has the four voxels of the corner, beside a partner's end. In wire 2 it has the same four voxels, and
the partner's end is turned the other way, so all phases have the other sign. A tie V[v, w] takes it from voxel w in wire 2
to voxel v in wire 1. Odd: V[w, v] = -V[v, w]. Even: V[w, v] = V[v, w].
Usage: tw_tie.py. Writes out/tie.json."""
import numpy as np

import tw_common as tw

TIES = (0., .01, .1, 1., 10.)                                   # hops; the lines are about the last four


def both_wires(H1, H2, V):
    top = np.concatenate([H1, V], 2)
    low = np.concatenate([V.conj().transpose(0, 2, 1), H2], 2)
    return np.concatenate([top, low], 1)


def ties(v, g, rng):
    """Three kinds of tie at every corner: odd between the lower state of one wire and the upper of the other, odd by chance,
    and even on the spot with the phases that bind the two lower states most."""
    a, b = v[:, :, 0], v[:, :, 1]
    plain = g * (a[:, :, None] * b[:, None, :] - b[:, :, None] * a[:, None, :])
    x = rng.normal(size=(len(v), 4, 4)) + 1j * rng.normal(size=(len(v), 4, 4))
    x = x - x.transpose(0, 2, 1)
    chance = g * x / np.linalg.svd(x, compute_uv=False)[:, :1, None]
    spot = np.zeros_like(chance)
    spot[:, range(4), range(4)] = g * np.exp(2j * np.angle(a))
    return {"odd": plain, "odd, by chance": chance, "even, on the spot": spot}


def lean(foam, u):
    """How differently two states lean: the largest difference of the levels of the charge's place, over three directions."""
    place = np.einsum("cva,cvx,cvb->cxab", u.conj(), np.concatenate([foam.around, foam.around], 1) if u.shape[1] == 8 else foam.around, u)
    e = np.linalg.eigvalsh(place)
    return np.linalg.norm(e[:, :, 1] - e[:, :, 0], axis=1)


if __name__ == "__main__":
    rows = {k: {"one wire: split": [], "one wire: the two states lean apart by": [], "lowest level": []} for k in tw.KINDS}
    for k in rows.values():
        for g in TIES:
            for name in ("odd", "odd, by chance", "even, on the spot"):
                k[name, g] = {"two lowest apart": [], "all, two by two, apart": [], "third above the lowest": [], "lean apart": [], "wire 2 one part in 100 stronger: apart": []}
    corners = 0
    for f in tw.FOAMS:
        foam = tw.foam(f)
        corners += foam.nc
        turn, _ = tw.te.shares(foam)
        for kind, by_area in tw.KINDS.items():
            H, e, v = tw.te.corner_levels(foam, turn, foam.crossing(by_area))
            r = rows[kind]
            r["one wire: split"].append(e[:, 1] - e[:, 0])
            r["one wire: the two states lean apart by"].append(lean(foam, v[:, :, :2]))
            r["lowest level"].append(e[:, 0])
            rng = np.random.default_rng([11, int(f), by_area])
            for g in TIES:
                for name, V in ties(v, g, rng).items():
                    E, u = np.linalg.eigh(both_wires(H, H.conj(), V))
                    s = r[name, g]
                    s["two lowest apart"].append(E[:, 1] - E[:, 0])
                    s["all, two by two, apart"].append(np.abs(E[:, 1::2] - E[:, ::2]).max(1))
                    s["third above the lowest"].append(E[:, 2] - E[:, 0])
                    s["lean apart"].append(lean(foam, u[:, :, :2]))
                    E = np.linalg.eigvalsh(both_wires(H, 1.01 * H.conj(), V))
                    s["wire 2 one part in 100 stronger: apart"].append(E[:, 1] - E[:, 0])
    def span(x):
        x = np.concatenate(x)
        return dict(zip(("least", "tenth", "middle", "ninth tenth", "most"), map(float, np.quantile(x, (0, .1, .5, .9, 1)))), **{"root of the mean square": float(np.sqrt((x ** 2).mean()))})

    data = {"foams": len(tw.FOAMS), "corners": corners}
    for kind, r in rows.items():
        out = data[kind] = {k: span(x) for k, x in r.items() if isinstance(k, str)}
        # for the picture: how many corners part the two lowest states by so much, in steps of a tenth of a hop
        out["corners by split, from 0 in steps of 0.1 hop"] = {n: np.histogram(np.concatenate(x), np.arange(0, 5.05, .1))[0].tolist() for n, x in (("one wire", r["one wire: split"]), ("even tie of one hop", r["even, on the spot", 1.]["two lowest apart"]))}
        for (name, g), s in ((k, x) for k, x in r.items() if isinstance(k, tuple)):
            out.setdefault(name, {})["tie of %g hops" % g] = {a: span(x) for a, x in s.items()}
    tw.save("tie.json", data)
    print("corners", corners)
    for kind in tw.KINDS:
        d = data[kind]
        print(kind, "| one wire: split", {k: round(x, 3) for k, x in d["one wire: split"].items()}, "lean", {k: round(x, 3) for k, x in d["one wire: the two states lean apart by"].items()}, "lowest %.3f" % d["lowest level"]["middle"])
        for name in ("odd", "odd, by chance", "even, on the spot"):
            for g, s in d[name].items():
                print("   ", name, g, "| two lowest: middle %.3g most %.3g least %.3g | all pairs most %.3g | third, middle %.3g least %.3g | lean most %.3g middle %.3g | one part in 100: %.4f (%.4f to %.4f)" % (s["two lowest apart"]["middle"], s["two lowest apart"]["most"], s["two lowest apart"]["least"],
                      s["all, two by two, apart"]["most"], s["third above the lowest"]["middle"], s["third above the lowest"]["least"], s["lean apart"]["most"], s["lean apart"]["middle"], *[s["wire 2 one part in 100 stronger: apart"][k] for k in ("middle", "least", "most")]))
