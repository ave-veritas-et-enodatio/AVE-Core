"""Added after the lines were run. When the prestrain is softer than 1/gap, what is it that runs away: neighbors, long stretches, or the ohms as a whole? All ways to change walls and seams of a foam 16 voxel layers deep, and which of them lower hum and prestrain together."""
from lr_build import *
from concurrent.futures import ProcessPoolExecutor

F = Foam(1, 1, 8); T = [F.turn(q) for q in F.grid((3, 3, 1))]; N = F.nw + F.ns


def row(i, h=1e-3):
    """How the hum's pushes on all walls and seams change with the size of one of them (all on a log scale)."""
    d = np.zeros(N); d[i] = h; a, b = (np.concatenate(F.hum(s * d[:F.nw], s * d[F.nw:], T, True)[1:]) for s in (1, -1)); return -(a - b) / (2 * h)


def shape(u, z, L):
    """The ripple of the ohms along the depth that a pattern is nearest to: waves over the depth, and its share of the pattern."""
    share = []
    for m in range(5):
        q = np.linalg.qr(np.stack([np.cos(2 * np.pi * m * z / L), np.sin(2 * np.pi * m * z / L)] if m else [np.ones(N)], 1))[0]; share.append(float(np.sum((q.T @ u) ** 2)))
    return [int(np.argmax(share)), max(share)]


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: H = np.array(list(ex.map(row, range(N), chunksize=19)))
    H = (H + H.T) / 2; P = np.concatenate(F.hum(np.zeros(F.nw), np.zeros(F.ns), T, True)[1:]); sign = np.r_[-np.ones(F.nw), np.ones(F.ns)]; res = {}
    for k in (0., -.05, -.1, -.25, -.5, -.75, -1.):
        w, U = np.linalg.eigh(H + np.diag(k * P)); u = U[:, 0] * sign; down = w < -1e-6
        rough = [float(np.sum(U[:, i] * (H @ U[:, i]))) for i in np.where(down)[0]]                                  # what the hum alone charges for each falling way: next to nothing for long stretches
        res["k = %+.2f" % k] = {"ways that lower the energy, of %d" % N: int(down.sum()), "steepest": float(w[0]), "steepest is the ohms as a whole (all walls one way, all seams the other)": bool((u > 0).all() or (u < 0).all()), "most that the hum charges for a falling way, over its charge for the roughest": float(max(rough) / np.linalg.eigvalsh(H)[-1]) if rough else None}
        if k == -.1: res["k = %+.2f" % k]["the falling ways, steepest first: waves of the ohms over the depth, share of the pattern"] = [shape(U[:, i] * sign, np.concatenate([F.wall_at[:, 2], F.seam_at[:, 2]]), F.box[2]) for i in np.where(down)[0]]
    save("soft", res)
