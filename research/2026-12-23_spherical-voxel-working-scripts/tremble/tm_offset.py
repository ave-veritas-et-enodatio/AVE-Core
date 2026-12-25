"""The offset that the shaking leaves, worked in two ways. Added after the seven lines were fixed.

First way. Switch on a tiny push on the average bend itself. With stiffness alone the boundary then takes a shape of constant
bend, exactly, and the energy of its ripples is the stiffness times the square of section 9DA's operator on that shape. How fast
the half quanta's energy changes with that push is the average bend at rest (Feynman and Hellmann). So

    average bend times R = - slope of the half quanta with the share / (4 x bend for each share x surface for each voxel),

over the stillness, with the slope taken along films of constant bend.

Second way. What each ripple at rest does to the average bend directly (tm_shapes.py modes), and the bend that goes with the share
to which the half quanta push the stiff film (tm_shake.py). Here for ripples that are alike in every repeat.

Usage: tm_offset.py bend  <grid> <m> <held> <want> [part of]      first way, on 4 m^3 phases; m = 0 is alike in every repeat
       tm_offset.py stiff <grid> <held>                           the slope on stiff films, alike in every repeat
Writes offset_<arguments>.json in the current folder."""
import json, sys
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from tm_shake import HELD, balanced_right, film, places, slowest
from tm_film import Ripples, carried


def rates(w, k, held, want):
    """The slowest ripples of a film of constant bend under the push that goes with it, in order."""
    f = w.f; r = Ripples(w, "four"); q = sp.diags(1 / r.root)
    L = q @ (w.flat(k) - sp.diags(4 * w.H0 ** 2 * f.mass - 2 * f.bend)) @ q
    Q = (L @ L).toarray(); Q = (Q + Q.conj().T) / 2
    C = r.holds(k, False, HELD[held]) if HELD[held] else np.zeros((f.n, 1))
    if not np.any(k):
        Q, C = Q.real, C.real
    if HELD[held]:
        C, size, _ = la.svd(C, full_matrices=False); C = C[:, size > 1e-7 * size[0]]
        QC = Q @ C
        Q = Q - QC @ C.conj().T - C @ QC.conj().T + C @ (C.conj().T @ QC + 1e9 / w.R ** 4 * np.identity(C.shape[1])) @ C.conj().T
    return np.sqrt(np.clip(la.eigvalsh(Q, subset_by_index=[0, want - 1]), 0, None)) * w.R ** 2


def bend(grid, m, held, want, part=0, of=1, share=.02):
    s = balanced_right(grid); out = {"grid": grid, "m": m, "held": held, "share": share, "surface": float(s.f.A.sum() / 2 / s.R ** 2)}
    points = places(m)[part::of] if m else [(np.zeros(3), 1)]
    out["times"] = [t for _, t in points]
    for sign in (1, -1):
        w = carried(s, s.share + sign * share)
        out["%+d" % sign] = {"bend": float(w.H0 * w.R), "rates": [rates(w, k, held, want).round(9).tolist() for k, _ in points]}
    return out


def stiff(grid, held, share=.02):
    out = {"grid": grid, "held": held, "share": share}
    for sign in (1, -1):
        b, push = film(grid, sign * share)
        out["%+d" % sign] = {"bend": float(b.M @ b.film.f.mass / b.film.area / 2 * b.film.R),
                             "rates": [np.sqrt(np.clip(slowest(b, push, np.zeros(3), 100, held), 0, None)).tolist()]}
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    values = [a if a.isalpha() else float(a) if "." in a else int(a) for a in args[1:]]
    result = {"bend": bend, "stiff": stiff}[args[0]](*values)
    json.dump(result, open("offset_" + "_".join(args) + ".json", "w"))
    print("offset", *args)
