"""Q1636: does the electron's own filled sea want its neighbors unlike?  Energy of all filled levels, per voxel, for the sponge
against one sign everywhere, at the same strength and on the same grid (that is, the same cut-off)."""
import numpy as np
from waves import sponge, grid, depth_in, SX, SY, SZ
def H(A, M, k):
    N = M.shape[0]; n = N**3; fr = np.fft.fftfreq(N, 1/N); B = 2*np.pi*np.linalg.inv(A).T
    G = np.stack(np.meshgrid(fr, fr, fr, indexing='ij'), -1).reshape(-1,3) @ B + k
    F = np.exp(-2j*np.pi*np.outer(np.arange(N), np.arange(N))/N)/np.sqrt(N); F3 = np.kron(np.kron(F, F), F)
    V = (F3*M.reshape(1,-1)) @ F3.conj().T
    S = sum(np.kron(q, np.diag(G[:,j])) for j, q in enumerate((SX, SY, SZ)))
    T = np.kron(np.eye(2), V); return np.block([[S, T],[T, -S]]), G
if __name__ == '__main__':
    for name, N in (('D',9),('K1',7),('D',7)):
        A, P, Q = sponge(name); X = grid(A, N); h = abs(np.linalg.det(A))**(1/3)/N; s = np.clip(2*depth_in(A, P, Q, X)/(1.5*h), -1, 1); nv = len(P)+len(Q)
        B = 2*np.pi*np.linalg.inv(A).T; k = np.array([.25,.25,.25]) @ B
        out = []
        for m in (1., 3., 6.):
            h4, G = H(A, m*s, k); e = np.linalg.eigvalsh(h4); sponge_sea = -np.abs(e).sum()/2/nv
            r = m*np.sqrt((s**2).mean()); one = -2*np.sqrt((G**2).sum(1) + r*r).sum()/nv                        # one sign, same mean square of the bias
            free = -2*np.sqrt((G**2).sum(1)).sum()/nv
            out.append(f"{m:g} depths: sponge {sponge_sea-free:+.3f}, one sign {one-free:+.3f}, sponge higher by {sponge_sea-one:+.3f}")
        print(f"sponge {name}, grid {N}^3 (cut-off about {np.pi/h:.0f} beats): energy of the sea against no bias, beats a voxel. " + "; ".join(out), flush=True)
