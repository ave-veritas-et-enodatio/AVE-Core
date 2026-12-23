"""Derivation 4, run part: standalone time-stepped calculation of the gear medium with marked-point springs (not the engine).
Rigid spheres on srs with centres held; orientation R_i, angular velocity w_i; velocity Verlet with the exact rotation for the
orientation step. Model, wall, cases and pass tests are those of research/2026-12-21_derivation-04-turning-lock-run_prereg.md.
Units d = k_t = I = 1. Imports only the net geometry of derivation 1 (d1.py).
usage: python3 d4r.py <case> [key=value ...]   prints one JSON line per case."""
import numpy as np, itertools, sys, json, time
from math import sqrt, pi, cos, sin
from d1 import net, bonds

def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
def rot(m, al):
    m = np.array(m, float)/np.linalg.norm(m); K = skew(m); return np.eye(3) + sin(al)*K + (1 - cos(al))*(K @ K)

class Block:
    def __init__(self, L):
        A8, B8 = net('srs8'); bl = bonds(A8, B8); self.L = L; self.side = L*A8[0, 0]
        con = [(a, b, v) for (a, b, v) in bl if a < b]; assert len(con) == 12
        cells = list(itertools.product(range(L), repeat=3)); idx = {(s, c): n for n, (s, c) in enumerate((s, c) for c in cells for s in range(8))}
        self.NS = len(idx); Ainv = np.linalg.inv(A8); ci, cj, nv = [], [], []
        self.pos = np.array([B8[s] + np.array(c) @ A8 for c in cells for s in range(8)])
        for c in cells:
            for (a, b, v) in con:
                off = np.rint((v - (B8[b] - B8[a])) @ Ainv).astype(int)
                ci.append(idx[(a, c)]); cj.append(idx[(b, tuple((np.array(c) + off) % L))]); nv.append(v)
        self.ci, self.cj, self.nv = np.array(ci), np.array(cj), np.array(nv); self.NC = len(ci)
        slots = [[] for _ in range(self.NS)]
        for c in range(self.NC): slots[self.ci[c]].append(c); slots[self.cj[c]].append(self.NC + c)
        assert all(len(s) == 3 for s in slots); self.idx3 = np.array(slots)
        self.nbr = [[] for _ in range(self.NS)]                       # (neighbour, unit vector pointing to it, contact number)
        for c in range(self.NC):
            self.nbr[self.ci[c]].append((self.cj[c], self.nv[c], c)); self.nbr[self.cj[c]].append((self.ci[c], -self.nv[c], c))
    def dist_from(self, x0):
        dvec = self.pos - x0; dvec -= self.side*np.rint(dvec/self.side); return np.linalg.norm(dvec, axis=1)
    def torques(self, R, full):
        ai = np.einsum('cab,cb->ca', R[self.ci], self.nv); aj = np.einsum('cab,cb->ca', R[self.cj], self.nv)
        s = self.nv - 0.5*(ai + aj)
        if not full: s = s - self.nv*np.sum(self.nv*s, axis=1)[:, None]
        T = np.concatenate([0.5*np.cross(ai, s), 0.5*np.cross(aj, s)])
        return T[self.idx3].sum(axis=1), 0.5*np.sum(s*s, axis=1)
    def ring_through(self, start=0):
        found = []
        def walk(path, disp):
            if found: return
            i = path[-1]
            for (j, n, c) in self.nbr[i]:
                if found: return
                if len(path) == 10:
                    if j == path[0] and np.linalg.norm(disp + n) < 1e-9: found.append(list(path))
                    continue
                if j in path: continue
                walk(path + [j], disp + n)
        walk([start], np.zeros(3)); r = found[0]
        out = []; pts = [self.pos[r[0]].copy()]
        for t, i in enumerate(r):
            o = [n for (j, n, c) in self.nbr[i] if j not in (r[t - 1], r[(t + 1) % 10])]; assert len(o) == 1; out.append(o[0])
            if t < 9: pts.append(pts[-1] + [n for (j, n, c) in self.nbr[i] if j == r[t + 1]][0])
        M = np.zeros((10, 10))
        for a, i in enumerate(r):
            Dii = sum(0.25*(np.eye(3) - np.outer(n, n)) for (j, n, c) in self.nbr[i])
            for b, j in enumerate(r):
                if a == b: M[a, b] = out[a] @ Dii @ out[b]
                else:
                    for (jj, n, c) in self.nbr[i]:
                        if jj == j: M[a, b] = out[a] @ (0.25*(np.eye(3) - np.outer(n, n))) @ out[b]
        w, V = np.linalg.eigh(M); pat = {}
        for target in (0.25, 0.5):
            q = [q for q in range(10) if abs(w[q] - target) < 1e-9]; assert len(q) == 1; v = V[:, q[0]]; pat[target] = np.sign(v)*1.0; assert np.allclose(np.abs(v), np.abs(v[0]))
        return r, np.array(out), pat, np.mean(pts, axis=0)

def expm_rot(v):
    th = np.linalg.norm(v, axis=1); k = v/np.where(th < 1e-12, 1.0, th)[:, None]; c = np.cos(th); s = np.sin(th)
    E = np.zeros((len(v), 3, 3)); kk = k[:, :, None]*k[:, None, :]
    E += (1 - c)[:, None, None]*kk
    E[:, 0, 0] += c; E[:, 1, 1] += c; E[:, 2, 2] += c
    E[:, 0, 1] -= s*k[:, 2]; E[:, 0, 2] += s*k[:, 1]; E[:, 1, 0] += s*k[:, 2]; E[:, 1, 2] -= s*k[:, 0]; E[:, 2, 0] -= s*k[:, 1]; E[:, 2, 1] += s*k[:, 0]
    return E

def run(kind, full, param, L=4, dt=0.01, wall=True, hold_others=False, turns=300, tmax=4000.0, periods=None, which=0.25, period=None, every=None):
    B = Block(L); NS = B.NS; R = np.tile(np.eye(3), (NS, 1, 1)); w = np.zeros((NS, 3)); free = np.ones(NS, bool)
    rs, rf = (3.5, 5.5) if L == 4 else (2.6, 4.1)
    out = dict(kind=kind, full=bool(full), param=param, L=L, dt=dt, wall=bool(wall), spheres=NS)
    if kind in ('T', 'S'):
        i0 = 0; ns = [n for (j, n, c) in B.nbr[i0]]; m = np.cross(ns[0], ns[1]); m /= np.linalg.norm(m)
        w[i0] = sqrt(2*param)*m; obj_s = np.array([i0]); obj_c = np.array([c for (j, n, c) in B.nbr[i0]]); centre = B.pos[i0]
        if hold_others: free[:] = False; free[i0] = True
    else:
        r, axes, pat, centre = B.ring_through(0); sg = pat[which]
        for t, i in enumerate(r): R[i] = rot(axes[t], param*sg[t])
        obj_s = np.array(r); obj_c = np.array(sorted({c for i in r for (j, n, c) in B.nbr[i]})); assert len(obj_c) == 20
        outside = np.array(sorted(set(range(NS)) - set(r))); T0 = 2*pi/sqrt(which)
    dist = B.dist_from(centre); g = np.where(dist > rs, 0.5*np.clip((dist - rs)/(rf - rs), 0, 1)**2, 0.0) if wall else np.zeros(NS)
    fac = np.exp(-g*dt); near = dist <= 2.5; near_c = near[B.ci] & near[B.cj]
    out['undamped_spheres'] = int((g == 0).sum())
    tau, Vc = B.torques(R, full); absorbed = 0.0
    def e_obj(): return 0.5*np.sum(w[obj_s]**2) + Vc[obj_c].sum()
    def e_tot(): return 0.5*np.sum(w*w) + Vc.sum()
    E0 = e_obj(); Etot0 = e_tot(); out['E_start'] = E0
    t = 0.0; phi = 0.0; nturn = 0; tilt_max = 0.0; rec = []; etot_dev = 0.0; last_t = 0.0
    per_sum = 0.0; per_n = 0; per_idx = 0; per_mean = []; off_axis = 0.0; out_turn = 0.0; stopped = None; step = 0
    nper = periods if periods is not None else None; drift = []
    while True:
        if kind in ('T',): rate_before = w[i0] @ m
        w += 0.5*dt*tau; w *= free[:, None]
        R = np.matmul(expm_rot(dt*w), R)
        tau, Vc = B.torques(R, full)
        w += 0.5*dt*tau; w *= free[:, None]
        if wall:
            k0 = 0.5*np.sum(w*w); w *= fac[:, None]; absorbed += k0 - 0.5*np.sum(w*w)
        t += dt; step += 1
        if step % 20 == 0: etot_dev = max(etot_dev, abs(e_tot() + absorbed - Etot0))
        if kind == 'T':
            rate = w[i0] @ m; dphi = 0.5*dt*(rate_before + rate); phi_new = phi + dphi
            tilt_max = max(tilt_max, float(np.arccos(np.clip((R[i0] @ m) @ m, -1, 1))))
            if int(phi_new//(2*pi)) > nturn:
                nturn = int(phi_new//(2*pi)); tc = t - dt*(phi_new - 2*pi*nturn)/dphi
                if nturn in (1, 2, 3, 5, 10, 20, 50, 100, 150, 200, 250, 300) or hold_others or (every and nturn % every == 0):
                    bm = R[i0] @ m                                    # finer print of the same tip angle (arccos cannot resolve below 1.5e-8)
                    rec.append(dict(turn=nturn, t=round(tc, 4), E_obj=e_obj(), E_near=0.5*np.sum(w[near]**2) + Vc[near_c].sum(), absorbed=absorbed, tilt_max=tilt_max, rate_last=2*pi/(tc - last_t) if nturn > 1 else None,
                                    tilt_now=float(np.arctan2(np.linalg.norm(np.cross(bm, m)), bm @ m))))
                last_t = tc
            phi = phi_new
            if rate < 0 and stopped is None: stopped = dict(t=round(t, 3), turns_completed=nturn); break
            if nturn >= turns or t >= tmax: break
        else:
            per_sum += e_obj(); per_n += 1
            if kind == 'R' and step % 10 == 0:
                off_axis = max(off_axis, float(np.arccos(np.clip(np.einsum('ab,ab->a', np.einsum('tab,tb->ta', R[obj_s], axes), axes), -1, 1)).max()))
                if step % 50 == 0: out_turn = max(out_turn, float(np.arccos(np.clip((np.trace(R[outside], axis1=1, axis2=2) - 1)/2, -1, 1)).max()))
            Tper = T0 if kind == 'R' else period
            if t >= (per_idx + 1)*Tper:
                per_idx += 1; per_mean.append(per_sum/per_n); per_sum = 0.0; per_n = 0; drift.append((off_axis, out_turn))
                if per_idx >= nper: break
    out.update(t_end=round(t, 3), steps=step, absorbed=absorbed, etot_dev_rel=etot_dev/Etot0, orth_err=float(np.abs(np.einsum('nab,ncb->nac', R, R) - np.eye(3)).max()))
    if kind == 'T': out.update(turns=nturn, stopped=stopped, tilt_max=tilt_max, records=rec, mean_rate=2*pi*nturn/last_t if nturn else None)
    else:
        sel = [1, 2, 5, 10, 20, 50, 100, 150, 200]
        out.update(periods=per_idx, period_means={k: per_mean[k - 1] for k in sel if k <= per_idx}, E_end_inst=e_obj())
        if kind == 'R': out.update(off_axis_max=off_axis, outside_turn_max=out_turn, which=which, period_means_all=[float(f'{x:.6e}') for x in per_mean],
                                   drift_by_period={k: drift[k - 1] for k in sel if k <= per_idx})   # print only: every period's mean, and the two largest turns so far
    return out

if __name__ == '__main__':
    kind = sys.argv[1]; kw = {}
    for a in sys.argv[2:]:
        k, v = a.split('='); kw[k] = (v == 'True') if v in ('True', 'False') else (int(v) if v.lstrip('-').isdigit() else float(v))
    full = kw.pop('full'); param = kw.pop('param')
    if 'periods' in kw: kw['periods'] = int(kw['periods'])
    t0 = time.time(); o = run(kind, full, param, **kw); o['wall_seconds'] = round(time.time() - t0, 1)
    print(json.dumps(o))
