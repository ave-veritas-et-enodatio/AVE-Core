"""What light's and the other forces' jitter leaves of the loss on one and the same row, by the sort of row. Line Q938.

The draws are those of ../openlanes/ol_draws.py: one side of a row on a closed net of 54 voxels, one angle for all depths at each port, drawn by chance
from the zero-point jitter of a plain net of the strength that a half feels, standing still. Only the row is another: see br_loads.py, `inside`.
Strengths of all known forces together at the voxel's level, from ../openlanes: left quark 0.0935, right up 0.0815, right down 0.0757, left electron 0.0353,
right electron 0.0175.

br_jitter.py MORE S R TIED N COUNT [STRENGTH ...]      Writes out/jitter_MORE_R_N.json, one entry for each strength. With an odd number of waves
a still row has no joint at all between its two halves, so its loss is taken as the mean of its two neighbors'. COUNT nought writes only that."""
import json, math, os, sys, time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "openlanes")]
import ol_draws                                              # noqa: E402
from br_loads import inside                                  # noqa: E402

HALVES = {"left quark": .0935, "right up": .0815, "right down": .0757, "left electron": .0353, "right electron": .0175}

if __name__ == "__main__":
    more, s, r, tied, N, count, start = sys.argv[1], *map(float, sys.argv[2:5]), int(sys.argv[5]), int(sys.argv[6]), time.time()
    only = [float(x) for x in sys.argv[7:]]
    ol_draws.ROW = {k: x for k, x in inside(s, r, tied, more).items() if k != "j"}
    _, heavy, _ = ol_draws.rest(3, N)
    still = sum(-math.log(max(ol_draws.one((2, n, 0., 0))["joint between the halves"])) for n in (N - N % 2, N + N % 2)) / 2
    path = os.path.join(HERE, "out", f"jitter_{more}_{sys.argv[3]}_{N}.json")
    out = json.load(open(path)) if os.path.exists(path) else {}
    out |= {"row": inside(s, r, tied, more), "steepness": r, "places": N, "loss, still": still, "least level of the heavy waves at rest": heavy}
    with Pool(4) as pool:
        for name, a in HALVES.items():
            if not count or only and a not in only:
                continue
            rows = pool.map(ol_draws.one, [(3, N, a, x) for x in range(1, count + 1)], chunksize=1)
            loss = [-math.log(max(x["joint between the halves"])) for x in rows]
            light = [sum(abs(e) < heavy / 2 and w > .5 for e, w in zip(x["levels nearest nought"], x["their share in the outer half"])) for x in rows]
            out[name] = {"strength": a, "loss left": loss, "mean loss left": sum(loss) / count, "light levels at the outer end": light}
            print(more, s, round(r, 3), N, name, a, "still", round(still, 2), "left", round(sum(loss) / count, 2), "from", round(min(loss), 2), "to", round(max(loss), 2), "light", light, round(time.time() - start), flush=True)
    json.dump(out, open(path, "w"), indent=1)
