"""Q666 and Q667: the ordered sheets with four, six and three ports, their box stretched or squeezed at fixed space.

Along a cube's side and along the cube's long diagonal. The sheet is taken to rest in each box (Newton's rule, from the shape at
rest in the box next to it): what bend is left, how light's store along and across differ, and how the area goes.
Writes ordered.json. Under a minute on one core.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

import up_common as up

SIDE, LONG = np.array([0, 0, 1.0]), np.ones(3) / np.sqrt(3)


def stretched(A, d, by):
    """The box's rows after a stretch by the factor `by` along d, the space kept."""
    F = by * np.outer(d, d) + (np.eye(3) - np.outer(d, d)) / np.sqrt(by)
    return A @ F


def follow(s, t, A0, d, bys, R):
    """At rest in each box, starting from the unstretched one and going outward."""
    rows = {}
    for sign in (1, -1):
        x = s
        for by in sorted((b for b in bys if (b - 1) * sign > 0), key=lambda b: abs(b - 1)):
            A = stretched(A0, d, by)
            y, left = up.to_rest(x, t, A, rounds=8, slide=0)
            bend, M = up.bends(y, t, A)
            fc = up.faces(y, t, A)
            M3, raw, _, _ = up.stores(y, t, A, fc) if abs(A0 - np.diag(np.diag(A0))).max() < 1e-9 else (None, up.pull(y, t, A, fc), None, None)
            P = M3 if M3 is not None else raw
            along = d @ P @ d
            across = (np.trace(P) - along) / 2
            ok = np.sqrt((M * bend ** 2).sum() / M.sum()) * R
            rows[by] = dict(by=by, bend=float(ok), area=float(fc[2].sum()), along_less_across=float((along - across) / (np.trace(P) / 3)),
                            store=P, through_itself=up.runs_through_itself(y, t))
            if ok < .02:
                x = y
    return rows


if __name__ == "__main__":
    out = dict(stretch=[], area=[])
    # Q666: four ports, eight voxels in the cube's own box
    f = up.cube_of_four(1).moved((.0123, .0271, .0377))
    s, t = up.mesh_of(f.on_grid(32))
    s = f.onto(s)
    V = abs(np.linalg.det(f.A))
    R = .5 * (V / f.voxels) ** (1 / 3)
    t = up.turn_edges(s, t, f.A)
    s, left = up.to_rest(s, t, f.A)
    for name, d in (("side", SIDE), ("port", LONG)):
        for by, r in sorted(follow(s, t, f.A, d, (.96, .98, 1.02, 1.04), R).items()):
            r["direction"] = name
            out["stretch"].append(r)
            print("four ports, stretched along the", name, "by %.2f: bend %.1e /R, store along less across %.4f, over the stretch %.3f" % (
                by, r["bend"], r["along_less_across"], r["along_less_across"] / (by - 1)), "through itself", r["through_itself"], flush=True)
    # Q667: how the area at rest goes with the stretch
    small = {("six", "side"): (.992, .996, 1.004, 1.008)}
    for kind, m in (("four", 30), ("six", 36), ("three", 34)):
        f = up.ordered_film(kind).moved((.0123, .0271, .0377))
        s, t = up.mesh_of(f.on_grid(m))
        s = f.onto(s)
        V = abs(np.linalg.det(f.A))
        R = .5 * (V / f.voxels) ** (1 / 3)
        t = up.turn_edges(s, t, f.A)
        s, left = up.to_rest(s, t, f.A)
        S0 = up.faces(s, t, f.A)[2].sum()
        for name, d in (("side", SIDE), ("diagonal", LONG)):
            bys = small.get((kind, name), (.98, .99, 1.01, 1.02))
            r = follow(s, t, f.A, d, bys, R)
            x = np.log(np.array([1.0] + list(r)))
            y = np.array([S0] + [q["area"] for q in r.values()]) / S0
            p = np.polyfit(x, y, 3)
            out["area"].append(dict(kind=kind, direction=name, by=list(np.exp(x)), area=y, first=float(p[2]), second=float(2 * p[1]),
                                    bend=max(q["bend"] for q in r.values())))
            print(kind, "ports, along the", name, ": area's first change %.4f, second %.3f; most bend %.1e" % (p[2], 2 * p[1], out["area"][-1]["bend"]),
                  np.round((y - 1) * 1e4, 3), flush=True)
    # added after: how far the four-port sheet can be stretched along a port before there is no shape at rest
    f = up.cube_of_four(1).moved((.0123, .0271, .0377))
    for m in (32, 44):
        s, t = up.mesh_of(f.on_grid(m))
        s = f.onto(s)
        R = .5 * (abs(np.linalg.det(f.A)) / f.voxels) ** (1 / 3)
        t = up.turn_edges(s, t, f.A)
        s, _ = up.to_rest(s, t, f.A)
        r = follow(s, t, f.A, LONG, (1.02, 1.035, 1.045, 1.05, 1.052, 1.0535, 1.055, 1.057, 1.06), R)
        end = [dict(by=b, bend=q["bend"], along_less_across=q["along_less_across"], area=q["area"]) for b, q in sorted(r.items())]
        out.setdefault("end", []).append(dict(grid=m, rows=end))
        print("mesh", m, "stretched along a port:", [(q["by"], float("%.1e" % q["bend"]), round(q["along_less_across"], 3)) for q in end], flush=True)
    up.save("ordered.json", out)
