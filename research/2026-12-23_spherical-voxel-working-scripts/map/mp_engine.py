"""Q1004, Q1005: AVE-Core's four-port wave engine against the map. The engine is not run and not imported.
Its rule is written again from src/ave/core/k4_tlm.py: S = 1/2 - delta (:76), ports (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1) in grid
steps dx (:113-117), A = all even, B = all odd places (:236-238), clock dt = dx/(c sqrt 2) (:195-197)."""
import json
from collections import deque
import numpy as np
from mp_lib import dirs, slope

P = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
S = 0.5 * np.ones((4, 4)) - np.eye(4)
dt = 1 / np.sqrt(2)                                                     # dx = c = 1
out = {}


def levels(k):
    ph = np.exp(-1j * P @ k)
    U = np.zeros((8, 8), complex)
    U[:4, 4:] = np.diag(ph.conj()) @ S                                  # B sends to A
    U[4:, :4] = np.diag(ph) @ S                                         # A sends to B
    return np.sort(-np.angle(np.linalg.eigvals(U)))


# long waves: phase and packet speed in many directions
dd = np.vstack([dirs(300, 4), [[1, 0, 0]], [[1, 1, 1] / np.sqrt(3)], [[1, 1, 0] / np.sqrt(2)]])
for kd in (1e-3, 0.05, 2 * np.pi / 10):
    v = []
    for u in dd:
        l = levels(kd * u); f = l[l > 1e-9 + 0.2 * kd]
        f = f[f < 2 * kd] if kd < 0.5 else np.array([f.min()])
        v.append([len(f), f.min() / kd / dt])
    v = np.array(v)
    out[f'long_wave_k_dx_{kd:.4g}'] = dict(running_waves=[int(v[:, 0].min()), int(v[:, 0].max())], speed_over_c=[float(v[:, 1].min()), float(v[:, 1].max())],
                                            along_cube_axis=float(v[-3, 1]), along_a_contact=float(v[-2, 1]), along_a_face_diagonal=float(v[-1, 1]))
out['speed_with_the_clock_dx_over_c'] = [float(q * dt) for q in out['long_wave_k_dx_0.001']['speed_over_c']]
out['at_rest_or_flat'] = [float(x) for x in levels(np.array([0.3, 0.2, 0.1]))]

# sharp front: farthest reach by any path, checked by walking the net outward
def front(u):
    p = P @ u
    return (p.max() - p.min()) / 2 / dt
out['front_over_c'] = dict(cube_axis=front(np.array([1, 0, 0])), contact=front(np.array([1, 1, 1]) / np.sqrt(3)), face_diagonal=front(np.array([1, 1, 0]) / np.sqrt(2)))
seen = {(0, 0, 0): 0}; q = deque([(0, 0, 0)]); H = 40
while q:
    a = q.popleft(); n = seen[a]
    if n == H:
        continue
    sg = 1 if n % 2 == 0 else -1
    for p in P.astype(int):
        b = (a[0] + sg * p[0], a[1] + sg * p[1], a[2] + sg * p[2])
        if b not in seen:
            seen[b] = n + 1; q.append(b)
pts = np.array(list(seen))
out['front_by_walking_40_hops'] = {nm: float((pts @ np.array(u, float)).max() / np.linalg.norm(u) / H / dt) for nm, u in (('cube_axis', (1, 0, 0)), ('contact', (1, 1, 1)), ('face_diagonal', (1, 1, 0)))}

# the three speeds on record
rec = dict(cube_axis=(1.4505, 40.0), diagonal_T2=(1.6330, 30 / np.sqrt(3)), diagonal_raw=(1.3608, 30 / np.sqrt(3)))
out['record'] = {}
for nm, (v, dist) in rec.items():
    steps = dist / v / dt
    u = 'cube_axis' if nm == 'cube_axis' else 'contact'
    out['record'][nm] = dict(recorded=v, distance_in_dx=dist, steps=steps, nearest_whole=int(round(steps)), speed_from_whole_steps=dist / round(steps) / dt,
                             steps_for_the_long_wave=dist, steps_for_the_front=dist / (out['front_over_c'][u] * dt))

# one grid, how many nets
n = 16
i, j, k = np.indices((n, n, n))
A = (i % 2 == 0) & (j % 2 == 0) & (k % 2 == 0); B = (i % 2 == 1) & (j % 2 == 1) & (k % 2 == 1)
act = A | B; left = act.copy(); comps = []
while left.any():
    s = tuple(int(x) for x in np.argwhere(left)[0]); left[s] = False; dq = deque([s]); c = 1
    while dq:
        a = dq.popleft(); sg = 1 if A[a] else -1
        for p in P.astype(int):
            b = tuple(int(x) for x in (np.array(a) + sg * p) % n)
            if left[b]:
                left[b] = False; dq.append(b); c += 1
    comps.append(c)
out['grid'] = dict(places=n ** 3, in_use=int(act.sum()), separate_nets=len(comps), sizes=comps)
json.dump(out, open('out/engine.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
