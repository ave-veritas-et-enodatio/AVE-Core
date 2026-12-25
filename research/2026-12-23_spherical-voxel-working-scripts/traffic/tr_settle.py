"""Where does a line that has nothing of its own settle? Line Q1303.

Every contact of a block of 3 by 3 by 3 cells (54 voxels, 108 contacts) gets an angle of its own, and the pattern repeats from block to block through the
endless net. The filled levels' energy is worked for that pattern and brought down from random angles as far as it goes. The quiet line has no flux
through any ring. The row's waves are taken at four angles from place to place, and the blocks at four wave numbers.

With only four wave numbers of the block the energy still hangs a little on an angle that is the same on all contacts of one direction, which is no flux and costs nothing
in the endless net. So each end is weighed against the quiet line a second time with 64 wave numbers.

START STOP     the random starts from START to STOP, each written to out/settle_START_STOP.json
gather         puts them together in out/settle.json
held START     added after: works one start again and says how its flux lies, out/held.json"""
import glob, json, math, os, sys, time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np                                           # noqa: E402
from scipy.optimize import minimize                          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import tr_net as net                                         # noqa: E402

L = 3


def block(L):
    """For each contact: the voxel of the one kind it leaves, the one of the other kind it reaches, and over which edges of the block it goes."""
    cell = lambda n: np.ravel_multi_index(tuple(x % L for x in n), (L,) * 3)
    out = []
    for n in np.ndindex(L, L, L):
        for b in range(4):
            # the neighbor along E[b] sits in the cell n + step, since E[0] - E[b] is an edge of the cell
            step = np.zeros(3, int)
            if b:
                step[b - 1] = -1
            m = np.array(n) + step
            out.append((cell(n), cell(m), b, m // L))
    return out


CONTACTS = block(L)
A = np.array([c[0] for c in CONTACTS])
B = np.array([c[1] for c in CONTACTS])
PORT = np.array([c[2] for c in CONTACTS])
OVER = np.array([c[3] for c in CONTACTS])
N = L ** 3
SPOTS = 2 * math.pi * np.array([[1, 1, 1], [-1, -1, 1], [-1, 1, -1], [1, -1, -1]]) / 8       # four wave numbers of the block


def sea(theta, waves, spots=SPOTS):
    """The filled levels' energy for one cell, and how it changes with each angle."""
    e, slope = 0., np.zeros(len(theta))
    for wave, share in waves:
        for spot in spots:
            turn = np.exp(1j * (theta + OVER @ spot))
            up = np.zeros((N, N, 4, 4), complex)
            np.add.at(up, (A, B), turn[:, None, None] * wave.step[PORT])
            up = up.transpose(0, 2, 1, 3).reshape(4 * N, 4 * N)
            own = np.kron(np.eye(N), wave.own)
            H = np.block([[own, up], [up.conj().T, own]])
            lev, V = np.linalg.eigh(H)
            F = V[:, :4 * N]
            e += share / len(spots) * lev[:4 * N].sum() / N
            FA, FB = F[:4 * N].reshape(N, 4, -1), F[4 * N:].reshape(N, 4, -1)
            # one contact: the sum over filled of FA* turn step FB, with its conjugate
            P = np.einsum("iav,jbv->iajb", FA.conj(), FB, optimize=True)[A, :, B, :]
            slope += share / len(spots) / N * (-2 * np.imag(turn * np.einsum("cab,cab->c", P, wave.step[PORT])))
    return e, slope


def fluxes(theta):
    """The flux through every ring of six voxels, between -pi and pi."""
    where = {(a, p): i for i, (a, p) in enumerate(zip(A, PORT))}
    back = {(b, p): i for i, (b, p) in enumerate(zip(B, PORT))}
    out = []
    for a in range(N):
        for b, c, d in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)):
            at, f = a, 0.
            for go, come in ((b, c), (d, b), (c, d)):
                i = where[at, go]
                j = back[B[i], come]
                f += theta[i] - theta[j]
                at = A[j]
            assert at == a
            out.append(math.remainder(f, 2 * math.pi))
    return np.array(out)


def held(start):
    """How the flux of one end lies: through each of the four kinds of ring, and through a whole layer of the block, which closes on itself."""
    waves = net.row(4)
    theta = np.random.default_rng(1300 + start).uniform(-math.pi, math.pi, len(A))
    r = minimize(sea, theta, args=(waves,), jac=True, method="L-BFGS-B", options=dict(maxiter=400, ftol=1e-15, gtol=1e-8))
    f = fluxes(r.x).reshape(N, 4)
    q = np.array([.1, .04, -.02])
    k, share = net.grid(12)
    soft = float(np.mean(net.light(*net.answer(waves, q, k, share), q)["ring"]))
    out = {"start": start, "flux through a ring, mean for each kind of ring": f.mean(0).tolist(), "spread": f.std(0).tolist(), "whole turns through a layer of the block": (f.sum(0) / L / (2 * math.pi)).tolist(),
           "ring stiffness for long light, these waves": soft, "cost of that flux by the small-signal rule, for one cell": soft / 2 * float((f.mean(0) ** 2).sum())}
    json.dump(out, open(os.path.join(HERE, "out", "held.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))


def main(*args):
    if args and args[0] == "gather":
        got = [x for f in sorted(glob.glob(os.path.join(HERE, "out", "settle_*_*.json"))) for x in json.load(open(f))["starts"]]
        quiet = json.load(open(sorted(glob.glob(os.path.join(HERE, "out", "settle_*_*.json")))[0]))["quiet line"]
        got.sort(key=lambda x: x["start"])
        fine = [x["against the quiet line, 64 wave numbers"] for x in got]
        still = [x for x in got if x["rings with flux"] == 0]
        out = {"quiet line": quiet, "starts": len(got), "different starts": len({x["start"] for x in got}), "end with no flux through any ring": len(still),
               "largest flux left in these": max(x["largest flux"] for x in still), "against the quiet line, 64 wave numbers, least": min(fine),
               "most, of those without flux": max(x["against the quiet line, 64 wave numbers"] for x in still),
               "held up with flux": [{k: x[k] for k in ("start", "against the quiet line, 64 wave numbers", "largest flux", "rings with flux", "push left")} for x in got if x["rings with flux"]],
               "random angles, over the quiet line, least and most": [min(x["random"] for x in got) - quiet, max(x["random"] for x in got) - quiet], "rings in the block": 4 * N}
        json.dump(out, open(os.path.join(HERE, "out", "settle.json"), "w"), indent=1)
        print(json.dumps(out, indent=1))
        return
    if args and args[0] == "held":
        held(int(args[1]))
        return
    first, last = int(args[0]), int(args[1])
    waves = net.row(4)
    quiet, slope = sea(np.zeros(len(A)), waves)
    fine = np.stack(np.meshgrid(*[2 * math.pi * (np.arange(4) + .5) / 4] * 3, indexing="ij"), -1).reshape(-1, 3)
    calm = sea(np.zeros(len(A)), waves, fine)[0]
    out = {"quiet line": quiet, "quiet line, 64 wave numbers": calm, "slope there": float(abs(slope).max()), "starts": []}
    for start in range(first, last):
        clock = time.time()
        theta = np.random.default_rng(1300 + start).uniform(-math.pi, math.pi, len(A))
        r = minimize(sea, theta, args=(waves,), jac=True, method="L-BFGS-B", options=dict(maxiter=400, ftol=1e-15, gtol=1e-8))
        f = fluxes(r.x)
        out["starts"].append({"start": start, "random": float(sea(theta, waves)[0]), "energy": float(r.fun), "push left": float(abs(r.jac).max()), "steps": int(r.nfev), "largest flux": float(abs(f).max()),
                              "rings with flux": int((abs(f) > .01).sum()), "against the quiet line, 64 wave numbers": float(sea(r.x, waves, fine)[0] - calm), "seconds": round(time.time() - clock)})
        x = out["starts"][-1]
        print(start, "%.7f %.1e %d rings, fine %.2e, push %.1e, %d steps, %d s" % (x["energy"] - quiet, x["largest flux"], x["rings with flux"], x["against the quiet line, 64 wave numbers"], x["push left"], r.nfev, x["seconds"]), flush=True)
        json.dump(out, open(os.path.join(HERE, "out", "settle_%d_%d.json" % (first, last)), "w"), indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:])
