#!/usr/bin/env python3
"""
toy5_wave.py  --  a classical "two-hand" wave with a rest frequency, on a line of sites.

Standalone numpy. No AVE engine code. Expectations were written down BEFORE this script
(toy5_expectations.txt). Run one part at a time:

    python3 toy5_wave.py relation    frequency relation, three-dimensional form, stop band
    python3 toy5_wave.py push        push test on a packet: from rest, at speed, long push
    python3 toy5_wave.py moving      the moving packet's carrier and ripple; contraction of a held pattern

THE TOY
  i d(psi_n)/dt = -(1/2)(psi_{n+1} + psi_{n-1}) + mu_n (-1)^n psi_n - F n psi_n
  one complex number per site, sites one grain apart, hop 1/2, so the wave speed c = 1.
  mu = rest frequency (the alternating mismatch).  F = steady uniform push.  L = c/mu = the wave's own length.
  "Energy" is energy per unit of norm (= frequency for a classical wave of this kind).
  Wave number q is measured from the quarter-zone point k = pi/2.
  The two "hands" are the parts of the wave near k = pi/2 (moving one way when mu = 0) and near
  k = 3 pi/2 (moving the other way); the alternating term is the only thing that joins them.

Nothing here uses a quantum rule: no exclusion, no spin, no whole charge, no filled levels.
"""
import sys
import json
import time
import numpy as np

PI = np.pi
OUT = {}


# ----------------------------------------------------------------------------------------------
# algebra of the line
# ----------------------------------------------------------------------------------------------
def E_of(q, mu):
    return np.sqrt(mu * mu + np.sin(q) ** 2)


def v_of(q, mu):
    return np.sin(q) * np.cos(q) / E_of(q, mu)


def Epp_of(q, mu):
    E = E_of(q, mu)
    return np.cos(2 * q) / E - (np.sin(q) * np.cos(q)) ** 2 / E ** 3


def spinor(q, mu):
    """upper-branch pair (a, b) for the block [[sin q, mu], [mu, -sin q]]"""
    th = np.arctan2(mu, np.sin(q))
    return np.cos(th / 2), np.sin(th / 2)


# ----------------------------------------------------------------------------------------------
# a packet on a ring of N sites, held as its two parts (a_j, b_j) for each q_j
#   psi_n = sum_j [ a_j e^{i k_j n} + b_j e^{i (k_j + pi) n} ],  k_j = 2 pi j / N in [0, pi),  q_j = k_j - pi/2
# A steady push F is put in exactly as a steady drift of every wave number: q_j -> q_j + F t.
# ----------------------------------------------------------------------------------------------
class Packet:
    def __init__(self, N, mu, q0, w, nc):
        assert N % 4 == 0 and nc % 2 == 0
        self.N, self.mu = N, mu
        j = np.arange(N // 2)
        self.k1 = 2 * PI * j / N
        self.q = self.k1 - PI / 2
        g = np.exp(-((self.q - q0) ** 2) * w * w)
        g = g / np.sqrt(np.sum(g * g))
        a0, b0 = spinor(self.q, mu)
        ph = np.exp(-1j * self.k1 * nc)
        self.a = (g * a0 * ph).astype(complex)
        self.b = (g * b0 * ph).astype(complex)
        self.wts = g * g                     # weights over q at the start
        self.shift = 0.0                     # F t so far
        self.n = np.arange(N)

    # --- quantities ---
    def density(self):
        hat = np.concatenate([self.a, self.b])
        psi = np.fft.ifft(hat) * np.sqrt(self.N)
        return np.abs(psi) ** 2

    def centre_and_spread(self):
        d = self.density()
        s = d.sum()
        X = (self.n * d).sum() / s
        var = (((self.n - X) ** 2) * d).sum() / s
        return X, np.sqrt(var), s

    def energy(self):
        """energy of motion plus rest term per unit norm (the push's own potential is left out)"""
        eps = np.sin(self.q + self.shift)
        num = np.sum(eps * (np.abs(self.a) ** 2 - np.abs(self.b) ** 2)
                     + 2 * self.mu * np.real(np.conj(self.a) * self.b))
        return num / np.sum(np.abs(self.a) ** 2 + np.abs(self.b) ** 2)

    def lower_share(self):
        a0, b0 = spinor(self.q + self.shift, self.mu)
        low = -b0 * self.a + a0 * self.b
        return np.sum(np.abs(low) ** 2) / np.sum(np.abs(self.a) ** 2 + np.abs(self.b) ** 2)

    def envelope_a(self):
        """the k ~ pi/2 part alone, with the lattice carrier e^{i pi n / 2} taken off"""
        hat = np.concatenate([self.a, np.zeros_like(self.b)])
        A = np.fft.ifft(hat) * np.sqrt(self.N)
        return A * np.exp(-1j * (PI / 2) * self.n)

    # --- evolution ---
    def step(self, dt, F=0.0):
        qm = self.q + self.shift + 0.5 * F * dt
        eps = np.sin(qm)
        E = np.sqrt(eps * eps + self.mu ** 2)
        c, s = np.cos(E * dt), np.sin(E * dt) / E
        a, b = self.a, self.b
        self.a = (c - 1j * s * eps) * a - 1j * s * self.mu * b
        self.b = -1j * s * self.mu * a + (c + 1j * s * eps) * b
        self.shift += F * dt


def weighted(f, pk):
    return float(np.sum(pk.wts * f))


# ----------------------------------------------------------------------------------------------
# real-space stepper (used where mu changes from place to place): split step, exactly norm keeping
# ----------------------------------------------------------------------------------------------
class Chain:
    def __init__(self, N, mu_n, dt):
        self.N, self.dt = N, dt
        self.n = np.arange(N)
        self.k = 2 * PI * np.fft.fftfreq(N)
        self.hop = -np.cos(self.k)
        self.V = mu_n * (1 - 2 * (self.n % 2))
        self.eT = np.exp(-1j * self.hop * dt)
        self.eV = np.exp(-1j * self.V * dt / 2)

    def step(self, psi):
        psi = self.eV * psi
        psi = np.fft.ifft(self.eT * np.fft.fft(psi))
        return self.eV * psi

    def energy(self, psi):
        hat = np.fft.fft(psi)
        kin = np.sum(self.hop * np.abs(hat) ** 2) / self.N
        return float((kin + np.sum(self.V * np.abs(psi) ** 2)) / np.sum(np.abs(psi) ** 2))


def packet_psi(N, mu, q0, w, nc):
    pk = Packet(N, mu, q0, w, nc)
    hat = np.concatenate([pk.a, pk.b])
    return np.fft.ifft(hat) * np.sqrt(N), pk


def banner(s):
    print("\n" + "=" * 100)
    print(s)
    print("=" * 100)


def verdict(ok):
    return "as expected" if ok else "NOT as expected"


# ==============================================================================================
# PART 1: relation
# ==============================================================================================
def part_relation():
    res = {}
    banner("R0. The frequency relation on the line (algebra): w^2 = mu^2 + sin^2(q)\n"
           "    against the smooth-medium form w^2 = mu^2 + c^2 q^2.  q in radians per grain.")
    print("       q    wavelength (grains) | q term kept (sin^2 q / q^2) | speed of the rest-free wave, cos q | below c by")
    rows = []
    for q in [0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0, PI / 2]:
        kept = (np.sin(q) / q) ** 2
        rows.append([q, 2 * PI / q, kept, np.cos(q)])
        print(f"   {q:6.3f}   {2*PI/q:10.1f}        |   {kept:10.6f}               |   {np.cos(q):10.6f}                     | {1-np.cos(q):.2e}")
    res["R0"] = rows

    # ---------------- R1: time-stepped free packets against the algebra ----------------
    banner("R1. Time-stepped free packets (real-space stepper) against the algebra.\n"
           "    mu = 0.05, packet width 400 grains, 16384 sites, step 0.05, run 600.\n"
           "    Frequency = rate of the phase of <start|now>; group speed = slope of the centre's position.\n"
           "    'algebra' = the same quantity summed over the packet's own wave numbers.")
    mu, w, N, dt, T = 0.05, 400.0, 16384, 0.05, 600.0
    print("       q0   | frequency: stepped, algebra, differ by | group speed: stepped, algebra, differ by | norm kept | energy kept")
    rows, ok_all = [], True
    for q0 in [0.0, 0.05, 0.1, 0.3, 0.8]:
        nc = 4096
        psi, pk = packet_psi(N, mu, q0, w, nc)
        ch = Chain(N, np.full(N, mu), dt)
        psi0 = psi.copy()
        E0 = ch.energy(psi)
        steps = int(round(T / dt))
        ts, Xs, phs = [], [], []
        for it in range(steps + 1):
            if it % 40 == 0:
                d = np.abs(psi) ** 2
                Xs.append((ch.n * d).sum() / d.sum())
                phs.append(np.vdot(psi0, psi))
                ts.append(it * dt)
            if it < steps:
                psi = ch.step(psi)
        ts, Xs, phs = np.array(ts), np.array(Xs), np.array(phs)
        vg = np.polyfit(ts, Xs, 1)[0]
        # frequency from the early phase rate of the overlap (short against 1/spread)
        m = ts <= 60.0
        om = -np.polyfit(ts[m], np.unwrap(np.angle(phs[m])), 1)[0]
        om_alg = weighted(E_of(pk.q, mu), pk)
        vg_alg = weighted(v_of(pk.q, mu), pk)
        nrm = abs(np.sum(np.abs(psi) ** 2) - 1.0)
        dE = abs(ch.energy(psi) - E0) / abs(E0)
        e1 = abs(om / om_alg - 1)
        e2 = abs(vg - vg_alg) / max(abs(vg_alg), 1e-3)
        ok = e1 < 1e-3 and e2 < 1e-3
        ok_all &= ok
        rows.append(dict(q0=q0, om=om, om_alg=om_alg, vg=vg, vg_alg=vg_alg, norm_err=nrm, energy_err=dE))
        print(f"   {q0:6.2f}   |  {om:.6f}  {om_alg:.6f}  {e1:.1e}        |  {vg:+.6f}  {vg_alg:+.6f}  {e2:.1e}        | {nrm:.1e}  | {dE:.1e}")
    print(f"   T1 (agree to 0.1 per cent): {verdict(ok_all)}")
    res["R1"] = dict(rows=rows, T1=bool(ok_all))

    # ---------------- R2: three dimensions (algebra, 8-site cell) ----------------
    banner("R2. Three-dimensional form (algebra only): cubic net, hops 1/2 with staggered signs, rest term\n"
           "    mu (-1)^(x+y+z).  Eigenvalues of the 8-site repeating unit at wave vector k.")
    mu = 0.05

    def bloch(k):
        H = np.zeros((8, 8), complex)
        idx = lambda x, y, z: (x % 2) + 2 * (y % 2) + 4 * (z % 2)
        for x in (0, 1):
            for y in (0, 1):
                for z in (0, 1):
                    s = idx(x, y, z)
                    H[s, s] += mu * (-1) ** (x + y + z)
                    eta = [1.0, (-1.0) ** x, (-1.0) ** (x + y)]
                    for i, (dx, dy, dz) in enumerate([(1, 0, 0), (0, 1, 0), (0, 0, 1)]):
                        s2 = idx(x + dx, y + dy, z + dz)
                        # (H psi)_r contains -(1/2) eta_i(r) psi_{r+i}; with psi_r = u_s e^{i k.r}
                        H[s, s2] += -0.5 * eta[i] * np.exp(1j * k[i])
                        H[s2, s] += -0.5 * eta[i] * np.exp(-1j * k[i])
        return H

    kP = np.array([PI / 2, PI / 2, PI / 2])
    ev0 = np.linalg.eigvalsh(bloch(kP))
    print(f"   at the meeting point k = (pi/2, pi/2, pi/2): eigenvalues {np.round(ev0, 9).tolist()}")
    print(f"   (expected: four at -mu = {-mu}, four at +mu = {mu})")
    worst = 0.0
    rng = np.random.default_rng(20261222)
    for _ in range(2000):
        q = rng.uniform(-PI / 2, PI / 2, 3)
        ev = np.linalg.eigvalsh(bloch(kP + q))
        Eexp = np.sqrt(mu * mu + np.sum(np.sin(q) ** 2))
        worst = max(worst, np.max(np.abs(np.abs(ev) - Eexp)))
    print(f"   2,000 random wave vectors: largest gap between |eigenvalue| and sqrt(mu^2 + sin^2 qx + sin^2 qy + sin^2 qz): {worst:.1e}")
    # is the meeting point the only one?  scan the reduced zone for the smallest |eigenvalue| with mu = 0
    mu_keep, mu = mu, 0.0
    g = np.linspace(-PI / 2, PI / 2, 25)[:-1]
    zeros = 0
    for qx in g:
        for qy in g:
            for qz in g:
                if np.min(np.abs(np.linalg.eigvalsh(bloch(kP + np.array([qx, qy, qz]))))) < 1e-9:
                    zeros += 1
    mu = mu_keep
    print(f"   with mu = 0, points of a 24^3 grid over the reduced zone where the two sets of levels meet: {zeros}")
    print("     |q|   | speed sqrt(w^2 - mu^2)/|q| along (100), (110), (111) | largest difference")
    rows = []
    for qq in [0.02, 0.05, 0.1, 0.2, 0.5]:
        sp = []
        for dirn in [(1, 0, 0), (1, 1, 0), (1, 1, 1)]:
            u = np.array(dirn, float)
            u /= np.linalg.norm(u)
            ev = np.linalg.eigvalsh(bloch(kP + qq * u))
            sp.append(np.sqrt(np.max(ev) ** 2 - mu * mu) / qq)
        diff = (max(sp) - min(sp)) / np.mean(sp)
        rows.append([qq] + sp + [diff])
        print(f"   {qq:6.2f}  |   {sp[0]:.6f}   {sp[1]:.6f}   {sp[2]:.6f}                 | {100*diff:.4f} per cent")
    ok = (worst < 1e-9) and (zeros == 1) and (rows[1][4] < 1e-3) and np.allclose(sorted(ev0), [-mu_keep] * 4 + [mu_keep] * 4, atol=1e-9)
    print(f"   T2: {verdict(ok)}")
    res["R2"] = dict(at_meeting_point=ev0.tolist(), worst=worst, meeting_points=zeros, speeds=rows, T2=bool(ok))

    # ---------------- R3: stop band ----------------
    banner("R3. Stop band. Incoming side has rest frequency mu1 = 0.02 (own length 50 grains); beyond site 8192 the\n"
           "    rest frequency is mu2 = 0.1 (own length 10). A packet 200 grains wide is sent at the wall.\n"
           "    'exact matching' = the reflected share from matching the waves on the two sites at the step,\n"
           "    averaged over the packet's own wave numbers. 16384 sites, step 0.05.")
    mu1, mu2, N, dt, w = 0.02, 0.1, 16384, 0.05, 200.0
    n0 = N // 2

    def lattice_R(q1):
        E = E_of(q1, mu1)

        def mode(q, mu_, eps):
            # value on sites -1 and 0 of (a + (-1)^n b) e^{i (pi/2 + q) n}, with (E - eps) a = mu b
            a, b = 1.0 + 0j, (E - eps) / mu_
            nrm = np.sqrt(abs(a) ** 2 + abs(b) ** 2)
            a, b = a / nrm, b / nrm
            return np.array([(a - b) * np.exp(-1j * (PI / 2 + q)), (a + b)])

        inc = mode(q1, mu1, np.sin(q1))
        ref = mode(-q1, mu1, -np.sin(q1))
        if E > mu2:
            q2 = np.arcsin(np.sqrt(E * E - mu2 * mu2))
            tr = mode(q2, mu2, np.sin(q2))
        else:
            kap = np.arcsinh(np.sqrt(mu2 * mu2 - E * E))
            tr = mode(1j * kap, mu2, 1j * np.sinh(kap))
        M = np.array([[ref[0], -tr[0]], [ref[1], -tr[1]]])
        r, t = np.linalg.solve(M, -inc)
        return abs(r) ** 2

    def cont_R(wf):
        r1 = (wf - np.sqrt(wf * wf - mu1 * mu1)) / mu1
        if wf <= mu2:
            return 1.0
        r2 = (wf - np.sqrt(wf * wf - mu2 * mu2)) / mu2
        return ((r2 - r1) / (1 - r1 * r2)) ** 2

    print("   frequency | reflected share: stepped, exact matching, smooth-medium formula | tail depth in the wall (grains): measured, expected | norm kept")
    rows, ok_all = [], True
    for wf in [0.03, 0.06, 0.09, 0.12, 0.2, 0.4]:
        q0 = float(np.arcsin(np.sqrt(wf * wf - mu1 * mu1)))
        nc = n0 - 1400
        psi, pk = packet_psi(N, mu1, q0, w, nc)
        mu_n = np.where(np.arange(N) >= n0, mu2, mu1).astype(float)
        ch = Chain(N, mu_n, dt)
        v0 = weighted(v_of(pk.q, mu1), pk)
        T = (2 * 1400 + 500) / v0
        steps = int(round(T / dt))
        best_in, best_psi = 0.0, None
        for it in range(steps):
            psi = ch.step(psi)
            if it % 200 == 0:
                inside = float(np.sum(np.abs(psi[n0:n0 + 4000]) ** 2))
                if inside > best_in:
                    best_in, best_psi = inside, psi.copy()
        d = np.abs(psi) ** 2
        refl = float(d[n0 - 6000:n0].sum())
        Rm = float(np.sum(pk.wts[pk.wts > 1e-14] * np.array([lattice_R(q) for q in pk.q[pk.wts > 1e-14]])))
        Rc = cont_R(wf)
        depth_m = depth_e = float("nan")
        if wf < mu2:
            kap = np.arcsinh(np.sqrt(mu2 * mu2 - weighted(E_of(pk.q, mu1), pk) ** 2))
            depth_e = 1 / kap
            dd = np.abs(best_psi) ** 2
            pairs = dd[n0:n0 + 400].reshape(-1, 2).sum(axis=1)
            x = np.arange(len(pairs)) * 2.0
            m = (x >= 2) & (x <= 6 * depth_e)
            slope = np.polyfit(x[m], np.log(pairs[m]), 1)[0]
            depth_m = -2.0 / slope
            ok = refl >= 0.999 and abs(depth_m / depth_e - 1) < 0.05
        else:
            ok = abs(refl - Rc) < 0.02
        ok_all &= ok
        nrm = abs(d.sum() - 1.0)
        rows.append(dict(w=wf, refl=refl, R_match=Rm, R_cont=Rc, depth_meas=depth_m, depth_exp=depth_e, norm_err=nrm))
        dm = "   -   " if np.isnan(depth_m) else f"{depth_m:7.2f}"
        de = "   -   " if np.isnan(depth_e) else f"{depth_e:7.2f}"
        print(f"     {wf:5.2f}   |   {100*refl:8.4f}%   {100*Rm:8.4f}%   {100*Rc:8.4f}%                  |   {dm}   {de}                        | {nrm:.1e}")
    print(f"   T3: {verdict(ok_all)}")
    res["R3"] = dict(rows=rows, T3=bool(ok_all))
    return res


# ==============================================================================================
# PART 2: push
# ==============================================================================================
def run_push(pk, F, T, dt, every):
    ts, Xs, sig, low, en = [], [], [], [], []
    steps = int(round(T / dt))
    for it in range(steps + 1):
        if it % every == 0:
            X, s, nrm = pk.centre_and_spread()
            ts.append(it * dt)
            Xs.append(X)
            sig.append(s)
            low.append(pk.lower_share())
            en.append(pk.energy())
        if it < steps:
            pk.step(dt, F)
    return np.array(ts), np.array(Xs), np.array(sig), np.array(low), np.array(en)


def part_push():
    res = {}
    # ---------------- P1: push from rest ----------------
    banner("P1. Push from rest. A packet of width w sits at rest; a steady uniform push F acts for 2,000 time units,\n"
           "    with F chosen so the packet reaches only 2 per cent of c. a = acceleration of its centre.\n"
           "    ratio = (F/a) c^2 / E, with E the packet's own energy.  1 means inertia = energy / c^2.\n"
           "    'own wave numbers' = the same ratio summed from the frequency relation over the packet's wave numbers.\n"
           "    'leading' = 1 + L^2/(4 w^2).  L = the wave's own length c/mu.")
    print("      L     w/L     w   | ratio: measured, own wave numbers, leading | energy / rest energy | norm kept | lower branch")
    rows, ok_all = [], True
    for L in [5.0, 20.0, 80.0]:
        mu = 1.0 / L
        for wl in [0.5, 1, 2, 4, 8, 16]:
            w = wl * L
            N = int(2 ** np.ceil(np.log2(16 * w + 3000)))
            N = max(N, 4096)
            pk = Packet(N, mu, 0.0, w, N // 2)
            T, dt = 2000.0, 1.0
            F = 0.02 * mu / T
            E0 = pk.energy()
            ts, Xs, sig, low, en = run_push(pk, F, T, dt, 20)
            c = np.polyfit(ts, Xs, 4)
            a = 2 * c[2]
            ratio = (F / a) / E0
            Eavg = weighted(E_of(pk.q, mu), pk)
            Epp = weighted(Epp_of(pk.q, mu), pk)
            r_own = 1.0 / (Epp * Eavg)
            r_lead = 1 + L * L / (4 * w * w)
            nrm = abs(pk.centre_and_spread()[2] - 1.0)
            if L >= 20:
                if wl >= 4:
                    ok = abs(ratio - r_lead) < 0.003
                else:
                    ok = ratio > 1 and abs(ratio / r_own - 1) < 0.01
                ok_all &= ok
                flag = "" if ok else "   <-- outside"
            else:
                flag = "   (reported, not judged)"
            rows.append(dict(L=L, w=w, ratio=ratio, r_own=r_own, r_lead=r_lead, E_over_rest=E0 / mu,
                             norm_err=nrm, lower=float(low.max())))
            print(f"   {L:5.0f}  {wl:5.1f}  {w:6.0f} |   {ratio:9.5f}   {r_own:9.5f}   {r_lead:9.5f}         |   {E0/mu:9.5f}        | {nrm:.1e}  | {low.max():.1e}{flag}")
    print(f"   T4: {verdict(ok_all)}")
    res["P1"] = dict(rows=rows, T4=bool(ok_all))

    # ---------------- P2: push at speed ----------------
    banner("P2. Push at speed. mu = 0.01 (own length 100 grains), packet width 1,600, already moving.\n"
           "    gamma = energy / rest energy.  A small steady push F = 5e-8 acts along the motion for 4,000.\n"
           "    ratio = (F/a) / (gamma^3 mu / c^2): 1 means the inertia along the motion is gamma^3 times the rest inertia.\n"
           "    The grain is expected to show near gamma = sqrt(L/d) = 10.")
    mu, w, N, F, T, dt = 0.01, 1600.0, 65536, 5e-8, 4000.0, 2.0
    print("    gamma | speed/c | q (rad/grain) | ratio: measured, own wave numbers | below c: measured, smooth medium 1/(2 gamma^2) | norm kept")
    rows, ok_all = [], True
    for gam in [1.5, 3.0, 6.0, 10.0]:
        q0 = float(np.arcsin(mu * np.sqrt(gam * gam - 1)))
        pk = Packet(N, mu, q0, w, N // 4)
        E0 = pk.energy()
        ts, Xs, sig, low, en = run_push(pk, F, T, dt, 40)
        c = np.polyfit(ts, Xs, 4)
        a, v0 = 2 * c[2], c[3]
        g_meas = E0 / mu
        ratio = (F / a) / (g_meas ** 3 * mu)
        r_own = (1.0 / weighted(Epp_of(pk.q, mu), pk)) / (g_meas ** 3 * mu)
        nrm = abs(pk.centre_and_spread()[2] - 1.0)
        if gam <= 3:
            ok = abs(ratio - 1) < 0.02
        elif gam == 6:
            ok = abs(ratio - 1.21) < 0.04
        else:
            ok = abs(ratio) > 10
        ok_all &= ok
        rows.append(dict(gamma=g_meas, v=v0, q=q0, ratio=ratio, r_own=r_own, norm_err=nrm))
        print(f"   {g_meas:6.3f} | {v0:.6f} |   {q0:.5f}     |   {ratio:12.4f}   {r_own:12.4f}       |   {1-v0:.3e}     {1/(2*g_meas**2):.3e}                  | {nrm:.1e}")
    print(f"   T5: {verdict(ok_all)}")
    res["P2"] = dict(rows=rows, T5=bool(ok_all))

    # ---------------- P3: long push from rest ----------------
    banner("P3. Long push from rest. mu = 0.05 (own length 20), width 80, F = mu^2/20, pushed for 1.2 x pi/(2F).\n"
           "    Speed of the packet's centre against the smooth-medium law v = p c / sqrt(mu^2 + p^2 c^2), p = F t,\n"
           "    and against the line's own relation.")
    mu, w, N = 0.05, 80.0, 32768
    F = mu * mu / 20
    T = 1.2 * PI / (2 * F)
    dt = 0.5
    pk = Packet(N, mu, 0.0, w, N // 8)
    ts, Xs, sig, low, en = run_push(pk, F, T, dt, 100)
    v = np.gradient(Xs, ts)
    p = F * ts
    v_cont = p / np.sqrt(mu * mu + p * p)
    v_line = v_of(p, mu)
    print("      time     p = F t   | speed: measured, line's relation, smooth medium | energy / rest energy | lower branch")
    for tt in [200, 500, 1000, 2000, 3000, 5000, 8000, 10000, 12000, 12566, 13500, 15000]:
        i = int(np.argmin(np.abs(ts - tt)))
        print(f"   {ts[i]:8.0f}   {p[i]:8.4f}  |   {v[i]:+.5f}   {v_line[i]:+.5f}   {v_cont[i]:+.5f}          |   {en[i]/mu:9.4f}        | {low[i]:.1e}")
    i_max = int(np.argmax(v))
    t_turn = float(np.interp(0.0, -v[i_max:], ts[i_max:]))
    nrm = abs(pk.centre_and_spread()[2] - 1.0)
    print(f"   highest speed reached: {v.max():.5f} c at t = {ts[i_max]:.0f} (p = {p[i_max]:.4f}); the line's relation gives 0.95125 at p = 0.2199")
    print(f"   speed back to zero at t = {t_turn:.0f}; pi/(2F) = {PI/(2*F):.0f}; speed afterwards: {v[-1]:+.4f}")
    print(f"   largest share on the lower branch: {low.max():.2e};  norm kept to {nrm:.1e}")
    ok = (v.max() <= 1.0) and abs(v.max() / 0.95125 - 1) < 0.005 and abs(t_turn - PI / (2 * F)) < 0.01 * PI / (2 * F) \
        and v[-1] < 0 and low.max() < 0.01
    print(f"   T6: {verdict(ok)}")
    res["P3"] = dict(vmax=float(v.max()), t_vmax=float(ts[i_max]), t_turn=t_turn, t_turn_expected=PI / (2 * F),
                     v_end=float(v[-1]), lower_max=float(low.max()), T6=bool(ok),
                     table=[[float(ts[i]), float(v[i]), float(v_line[i]), float(v_cont[i])] for i in range(0, len(ts), 10)])

    # ---------------- P4: a free packet pushed to gamma = 3: does its spread shrink? ----------------
    banner("P4. A free packet pushed from rest to gamma = 3. mu = 0.01, width 400, F = 2.5e-6.\n"
           "    A free packet is not held together, so no contraction is expected: its spread should grow about 1.5 times.\n"
           "    A length contraction would make it 0.33 times.")
    mu, w, N, F = 0.01, 400.0, 65536, 2.5e-6
    T = mu * np.sqrt(8.0) / F
    pk = Packet(N, mu, 0.0, w, N // 8)
    ts, Xs, sig, low, en = run_push(pk, F, T, 2.0, 50)
    dq = pk.q[pk.wts > 1e-14]
    ww = pk.wts[pk.wts > 1e-14]
    dx = (E_of(dq + F * T, mu) - E_of(dq, mu)) / F
    xm = np.sum(ww * dx)
    sig_pred = np.sqrt(sig[0] ** 2 + np.sum(ww * (dx - xm) ** 2))
    g_end = en[-1] / mu
    ratio = sig[-1] / sig[0]
    print(f"   energy / rest energy at the end: {g_end:.4f}")
    print(f"   spread at the start {sig[0]:.1f} grains, at the end {sig[-1]:.1f}: ratio {ratio:.3f}")
    print(f"   expected from the packet's own wave numbers: {sig_pred/sig[0]:.3f};  a length contraction would give {1/g_end:.3f}")
    ok = 1.4 <= ratio <= 1.7
    print(f"   T9: {verdict(ok)}")
    res["P4"] = dict(gamma_end=float(g_end), ratio=float(ratio), predicted=float(sig_pred / sig[0]), T9=bool(ok))
    return res


# ==============================================================================================
# PART 3: moving
# ==============================================================================================
def part_moving():
    res = {}
    # ---------------- M1: carrier and ripple of a free moving packet ----------------
    banner("M1. A free moving packet. mu = 0.01 (own length 100), width 800. Its motion is followed for 2,000.\n"
           "    v = measured speed of its centre.  'carrier rate' = rate of its phase read at its own centre as it moves.\n"
           "    'ripple' = wave number of the pattern at its centre (de Broglie's wave number).\n"
           "    Expected: carrier rate = mu sqrt(1 - v^2/c^2);  ripple = mu v / (c^2 sqrt(1 - v^2/c^2)).")
    mu, w, N = 0.01, 800.0, 65536
    print("    gamma |  speed/c  | carrier rate / mu: measured, sqrt(1 - v^2) | ripple: measured, expected | wavelength of the ripple (grains)")
    rows, ok_all = [], True
    for gam in [1.0, 1.5, 2.0, 3.0]:
        q0 = float(np.arcsin(mu * np.sqrt(gam * gam - 1))) if gam > 1 else 0.0
        pk = Packet(N, mu, q0, w, N // 4)
        E = E_of(pk.q, mu)
        a0, b0 = pk.a.copy(), pk.b.copy()
        ts = np.arange(0.0, 2000.0 + 1e-9, 5.0)
        Xs, ph, rip = [], [], []
        for t in ts:
            pk.a, pk.b = a0 * np.exp(-1j * E * t), b0 * np.exp(-1j * E * t)
            X = pk.centre_and_spread()[0]
            B = pk.envelope_a()
            i0 = int(np.floor(X))
            f = X - i0
            val = (1 - f) * B[i0] + f * B[i0 + 1]
            Xs.append(X)
            ph.append(np.angle(val))
            rip.append(np.angle(B[i0 + 1] * np.conj(B[i0])))
        Xs, ph, rip = np.array(Xs), np.unwrap(np.array(ph)), np.array(rip)
        v = np.polyfit(ts, Xs, 1)[0]
        rate = -np.polyfit(ts, ph, 1)[0]
        ripm = float(np.mean(rip))
        s = np.sqrt(1 - v * v)
        rate_e = mu * s
        rip_e = mu * v / s
        if gam == 1.0:
            ok = abs(rate / mu - 1) < 1e-3
        else:
            ok = abs(rate / rate_e - 1) < 0.01 and abs(ripm / rip_e - 1) < 0.01
        ok_all &= ok
        rows.append(dict(gamma=gam, v=v, rate_over_mu=rate / mu, expected=s, ripple=ripm, ripple_expected=rip_e))
        lam = "    -   " if ripm < 1e-9 else f"{2*PI/ripm:8.1f}"
        print(f"   {gam:5.1f}  | {v:.6f}  |   {rate/mu:.6f}   {s:.6f}                 |  {ripm:.6f}  {rip_e:.6f}       | {lam}")
    print(f"   T7: {verdict(ok_all)}")
    res["M1"] = dict(rows=rows, T7=bool(ok_all))

    # ---------------- M2: contraction of a held pattern ----------------
    banner("M2. Contraction needs something that is held together. The same kind of wave in its real, second-order\n"
           "    form (a line of angles, neighbour stiffness 1, inertia 1, restoring term w0^2 sin(angle), w0 = 0.05)\n"
           "    has small waves w^2 = w0^2 + c^2 k^2 and one self-held large pattern, the kink, 20 grains wide at rest.\n"
           "    A steady uniform torque of size f = 5e-5 pushes the kink (force 2 pi f). 8,192 sites, leapfrog, step 0.1.\n"
           "    (First pass of this part had a sign error of mine: the torque pushed the kink off the near end of the\n"
           "    line. The sign of the torque is the only change; that first output is kept as toy5_moving_output_first_pass.txt.)\n"
           "    width = 2 / (steepest slope).  'inertia from the push' = 2 pi f t sqrt(1 - v^2) / v; rest energy / c^2 = 8 w0 = 0.4.")
    N, w0, fsize, dt = 8192, 0.05, 5e-5, 0.1
    f = -fsize                     # a rising kink is pushed toward larger n by a negative torque
    th0 = np.arcsin(f / w0 ** 2)
    n = np.arange(N, dtype=float)
    ncen = 1500.0
    th = th0 + 4 * np.arctan(np.exp((n - ncen) * w0))
    om = np.zeros(N)

    def force(th):
        lap = np.empty_like(th)
        lap[1:-1] = th[2:] - 2 * th[1:-1] + th[:-2]
        lap[0] = th[1] - th[0]
        lap[-1] = th[-2] - th[-1]
        return lap - w0 ** 2 * np.sin(th) + f

    def measure(th):
        d = np.diff(th)
        i = int(np.argmax(d))
        y0, y1, y2 = d[i - 1], d[i], d[i + 1]
        den = (y0 - 2 * y1 + y2)
        off = 0.5 * (y0 - y2) / den if den != 0 else 0.0
        peak = y1 - 0.25 * (y0 - y2) * off
        # position: where the angle passes pi above the lower side
        tgt = th0 + PI
        jx = int(np.searchsorted(th, tgt))
        X = (jx - 1) + (tgt - th[jx - 1]) / (th[jx] - th[jx - 1])
        return X, 2.0 / peak

    def energy(th, om):
        d = np.diff(th)
        return 0.5 * np.sum(om ** 2) + 0.5 * np.sum(d ** 2) + w0 ** 2 * np.sum(1 - np.cos(th))

    T = 4000.0
    steps = int(round(T / dt))
    ts, Xs, Ws = [], [], []
    F0 = force(th)
    for it in range(steps + 1):
        if it % 20 == 0:
            X, W = measure(th)
            ts.append(it * dt)
            Xs.append(X)
            Ws.append(W)
        if it < steps:
            om += 0.5 * dt * F0
            th += dt * om
            F0 = force(th)
            om += 0.5 * dt * F0
    ts, Xs, Ws = np.array(ts), np.array(Xs), np.array(Ws)
    # speed by a centred difference over +-10 time units, widths averaged over the same window
    h = 5
    v = (Xs[2 * h:] - Xs[:-2 * h]) / (ts[2 * h:] - ts[:-2 * h])
    tc = ts[h:-h]
    Wc = np.convolve(Ws, np.ones(2 * h + 1) / (2 * h + 1), mode="valid")
    W_rest = Ws[0]
    print(f"   width at rest, measured on the grid: {W_rest:.3f} grains (smooth-medium value 20)")
    print("     speed/c | width / rest width: measured, sqrt(1 - v^2/c^2), differ by | inertia from the push | time")
    rows, ok_all = [], True
    for vt in [0.2, 0.4, 0.6, 0.8, 0.9, 0.95]:
        idx = np.where(v >= vt)[0]
        if len(idx) == 0:
            print(f"     {vt:5.2f}   | not reached")
            continue
        i = int(idx[0])
        vv = v[i]
        wr = Wc[i] / W_rest
        ex = np.sqrt(1 - vv * vv)
        M = 2 * PI * fsize * tc[i] * ex / vv
        okw = abs(wr / ex - 1) < 0.03 if vt <= 0.9 else True
        okm = abs(M / (8 * w0) - 1) < 0.02 if vt <= 0.8 else True
        ok_all &= (okw and okm)
        rows.append(dict(v=float(vv), width_ratio=float(wr), expected=float(ex), inertia=float(M), t=float(tc[i])))
        note = "" if vt <= 0.9 else "   (reported, not judged)"
        print(f"     {vv:.4f}  |   {wr:.4f}   {ex:.4f}   {100*(wr/ex-1):+.2f} per cent           |   {M:.4f}            | {tc[i]:6.0f}{note}")
    print(f"   highest speed reached by t = {T:.0f}: {v.max():.4f} c (never above c: {bool(v.max() < 1.0)})")
    print(f"   T8: {verdict(ok_all)}")
    res["M2"] = dict(rest_width=float(W_rest), rows=rows, vmax=float(v.max()), T8=bool(ok_all))
    return res


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else ""
    t0 = time.time()
    if part == "relation":
        OUT = part_relation()
    elif part == "push":
        OUT = part_push()
    elif part == "moving":
        OUT = part_moving()
    else:
        print(__doc__)
        sys.exit(0)
    dtm = time.time() - t0
    print(f"\nrun time {dtm:.0f} s")
    OUT["run_time_s"] = dtm
    with open(f"toy5_{part}_results.json", "w") as fh:
        json.dump(OUT, fh, indent=1, default=float)
