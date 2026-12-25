"""Q1717 and Q1718: an electron at rest while the voxels move, and what a drift does to a long wave and to a bubble's walls.

Part 1. A row of still foams of 125 bubbles, each middle on its own straight way of half a spacing in 60 steps. At each step: how far an even
wave misses its level (the weight) with either rule, on the bubbles and on the four-port voxels of the same middles; which contacts went and
came; and whether the room that the walls sweep adds up to what each bubble gains.
Part 2. Foams of 1,000 bubbles. Turning of the walls in a slow shear and in a pure stretch; a long wave carried along by a drift that changes
from place to place.
Part 3. How many swaps a shear asks for: foams of 512 whose middles go along x by a wave in y, in small steps, with nothing else moving them; each
contact that goes or comes is one swap. Writes out/rest.json."""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mv_net as mv                                                                                           # noqa: E402
import numpy as np                                                                                            # noqa: E402
import cl_net as cl                                                                                           # noqa: E402

out = {}
t0 = time.time()

# ------------------------------------------------------------------ part 1
WEIGHT = 0.3
rng = np.random.default_rng(1)
pts, side = mv.throw(125, 1)
way = rng.standard_normal((125, 3))
way *= 0.5 / np.linalg.norm(way, axis=1)[:, None]
worst = {k: 0.0 for k in ("bubble, bare", "bubble, tied", "four ports, bare", "four ports, tied")}
gone = came = 0
corners, sweep_miss, old = [], 0.0, None
STEPS = 60
for k in range(STEPS + 1):
    p = pts + way * k / STEPS
    raw = mv.settle(p, side)
    corners.append(raw["nt"])
    for kind, word in (("foam", "bubble"), ("ports", "four ports")):
        net = mv.on(raw, kind)
        P, W, e = cl.bare(net), cl.tie(net, 1.0), cl.even(net)
        u = np.array([0.6, 0.8j])
        psi = np.kron(e, u)
        for rule, T in (("bare", 0 * W), ("tied", W)):
            # both halves alike: H (psi, psi) = weight (psi, psi)
            up = P @ psi + np.kron(T @ e, u) + WEIGHT * psi
            dn = np.kron(T @ e, u) + WEIGHT * psi - P @ psi
            worst[f"{word}, {rule}"] = max(worst[f"{word}, {rule}"], abs(up - WEIGHT * psi).max(), abs(dn - WEIGHT * psi).max())
    now = set(mv.names(raw, p))
    if old is not None:
        gone += len(old - now)
        came += len(now - old)
    old = now
out["row"] = dict(foams=STEPS + 1, bubbles=125, contacts_gone=gone, contacts_new=came, corners_least=min(corners), corners_most=max(corners),
                  worst_miss=worst)
print(out["row"], flush=True)

# the room swept by the walls against what the bubbles gain, on 10 foams of the row, by a small step both ways
miss, whole = [], []
for k in range(0, STEPS, 6):
    p = pts + way * k / STEPS
    h = 1e-6
    raw = mv.settle(p, side)
    A, c, _ = mv.walls(raw)
    a, b = raw["e_ends"].T
    g = raw["e_vec"]
    l2 = (g * g).sum(1)
    # the wall's own motion at its middle: mean of the two, plus what the turning of the line of middles adds
    off = c - g / 2
    push = ((way[a] + way[b]) / 2 * A).sum(1) + ((way[a] - way[b]) * off).sum(1) / l2 * (g * A).sum(1)
    gain = np.zeros(125)
    np.add.at(gain, a, push)
    np.add.at(gain, b, -push)
    r1 = mv.on(mv.settle(p + h * way, side), "foam")["room"]
    r0 = mv.on(mv.settle(p - h * way, side), "foam")["room"]
    miss.append(abs((r1 - r0) / (2 * h) - gain).max())
    room = mv.on(raw, "foam")["room"]
    T = np.zeros((125, 125))
    v = push / 2 / np.sqrt(room[a] * room[b])
    np.add.at(T, (a, b), v)
    np.add.at(T, (b, a), -v)
    # on amplitudes times the root of the room the rule is T alone: it only turns the state
    e = np.sqrt(room)
    de = (gain / 2) / np.sqrt(room)                                          # how the even wave's own amplitudes change with the rooms
    whole.append([abs(T + T.T).max(), abs(T @ e - de).max()])
out["swept"] = dict(foams=len(miss), swept_against_gained=max(miss), largest_gain=float(abs(gain).max()),
                    turns_only=max(w[0] for w in whole), even_stays_even=max(w[1] for w in whole))
print(out["swept"], f"{time.time()-t0:.0f} s", flush=True)

# ------------------------------------------------------------------ part 2
turn, carry = [], []
for seed in range(8):
    pts, side = mv.throw(1000, 100 + seed)
    raw = mv.settle(pts, side)
    A, c, _ = mv.walls(raw)
    a, b = raw["e_ends"].T
    g = raw["e_vec"]
    n = g / np.linalg.norm(g, axis=1)[:, None]
    size = np.linalg.norm(A, axis=1)
    room = mv.on(raw, "foam")["room"]
    row = {}
    for name, G in (("shear", np.array([[0, 1.0, 0], [0, 0, 0], [0, 0, 0]])), ("stretch", np.diag([1.0, -1.0, 0])),
                    ("slant stretch", np.array([[0, 0.5, 0], [0.5, 0, 0], [0, 0, 0]]))):
        dn = n @ G.T - n * ((n @ G.T) * n).sum(1)[:, None]                    # contacts' directions as the middles drift apart
        L = np.zeros((1000, 3, 3))
        r = np.zeros((1000, 3))
        pr = size[:, None, None] * (np.eye(3) - n[:, :, None] * n[:, None, :])
        tq = size[:, None] * np.cross(n, dn)
        for q in (a, b):
            np.add.at(L, q, pr)
            np.add.at(r, q, tq)
        w = np.linalg.solve(L, r[..., None])[..., 0]
        curl = np.array([G[2, 1] - G[1, 2], G[0, 2] - G[2, 0], G[1, 0] - G[0, 1]])
        mean = (w * room[:, None]).sum(0) / room.sum()
        row[name] = dict(mean=mean.tolist(), half_curl=(curl / 2).tolist(), spread=float(np.sqrt(((w - curl / 2) ** 2).mean())))
    turn.append(row)
    # a drift along y that goes as cos(q x); the wave goes along y, and is asked for in the wave that also goes along x
    q = 2 * np.pi / side
    drift = np.zeros((1000, 3))
    drift[:, 1] = np.cos(q * pts[:, 0])
    mid = pts[a] + c
    flux = (np.stack([0 * mid[:, 0], np.cos(q * mid[:, 0]), 0 * mid[:, 0]], 1) * A).sum(1)
    l2 = (g * g).sum(1)
    push = ((drift[a] + drift[b]) / 2 * A).sum(1) + ((drift[a] - drift[b]) * (c - g / 2)).sum(1) / l2 * (g * A).sum(1)
    gain = np.zeros(1000)
    np.add.at(gain, a, push)
    np.add.at(gain, b, -push)
    S = push - flux                                                          # room passed on beyond the drift
    k0, k1 = np.array([0, q, 0]), np.array([q, q, 0])
    f0, f1 = np.exp(1j * pts @ k0), np.exp(1j * pts @ k1)
    # phases of a and b must be taken at the same image: use the way between the middles
    dphi0 = np.exp(1j * g @ k0)
    d = np.zeros(1000, complex)
    np.add.at(d, a, 0.5 * S * (f0[a] * dphi0 - f0[a]))
    np.add.at(d, b, -0.5 * S * (f0[b] / dphi0 - f0[b]))
    rate = (np.conj(f1) * (gain * f0 + room * (-1j * (drift @ k1)) * f0 + d)).sum() / room.sum()
    carry.append([float((rate / (-0.5j * q)).real), float((rate / (-0.5j * q)).imag)])
m = {k: np.mean([t[k]["mean"] for t in turn], 0).tolist() for k in turn[0]}
sd = {k: float(np.max([np.abs(np.array(t[k]["mean"]) - t[k]["half_curl"]).max() for t in turn])) for k in turn[0]}
out["turning"] = dict(foams=8, bubbles=1000, mean=m, half_curl={k: turn[0][k]["half_curl"] for k in turn[0]}, worst_foam_off=sd,
                      spread_of_one_bubble={k: turn[0][k]["spread"] for k in turn[0]})
carry = np.array(carry)
out["carried"] = dict(share_of_drift=float(carry[:, 0].mean()), spread=float(carry[:, 0].std()), least=float(carry[:, 0].min()),
                      most=float(carry[:, 0].max()), out_of_step=float(abs(carry[:, 1]).max()), waves_ks=float(2 * np.pi / 10))
print(json.dumps(out["turning"], indent=1), out["carried"], f"{time.time()-t0:.0f} s")

# ------------------------------------------------------------------ part 3
got = []
for seed in range(2):
    pts, side = mv.throw(512, 40 + seed)
    k = 2 * np.pi / side
    last, count = None, 0
    for A in np.linspace(0, 1.5 / k, 121):                                   # the shear is A k cos(k y); its mean size is 2 A k/pi
        p = pts + np.stack([A * np.sin(k * pts[:, 1]), 0 * pts[:, 0], 0 * pts[:, 0]], 1)
        now = set(mv.names(mv.settle(p, side), p))
        if last is not None:
            count += len(last ^ now)
        last = now
    got.append(count / 512 / (1.5 * 2 / np.pi))
out["swaps_a_bubble_for_each_unit_of_shear"] = got
print("swaps a bubble for each unit of shear", got, f"{time.time()-t0:.0f} s")
json.dump(out, open(os.path.join(mv.OUT, "rest.json"), "w"), indent=1)
