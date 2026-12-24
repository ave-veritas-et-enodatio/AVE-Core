"""Follow-on to b2: the space of clean links in the cube cell of diamond (turning two-step hop),
and what three-fold-symmetric single patterns give.  Fixed 12x12 matrices."""
import numpy as np, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from b2_diamond_cube_cell import H, Z, G, split, rates, action, contacts, pos
np.set_printoptions(precision=5, suppress=True, linewidth=180)
flat = lambda M: np.concatenate([M.real.ravel(), M.imag.ravel()])
def clean_space(mats):
    """combinations (left null space) whose level part and remainder vanish"""
    N = np.array([flat(V - split(V)[0]) for V in mats])
    u, s, vt = np.linalg.svd(N.T, full_matrices=True)       # N.T c = 0
    rank = int(np.sum(s > 1e-7))
    coeffs = vt[rank:]
    cl = [sum(c * V for c, V in zip(co, mats)) for co in coeffs]
    cl = [M for M in cl if np.abs(M).max() > 1e-7]
    d = int(np.sum(np.linalg.svd(np.array([flat(M) for M in cl]), compute_uv=False) > 1e-7)) if cl else 0
    return d, cl, coeffs
e16 = np.eye(16); e8 = np.eye(8)
cont = [action(strength=e16[c]) for c in range(16)]
lev = [action(level=e8[i]) for i in range(8)]
for name, mats in (("16 contact strengths", cont), ("8 sphere levels", lev), ("both together", cont + lev)):
    allr = int(np.sum(np.linalg.svd(np.array([flat(split(V)[0]) for V in mats]), compute_uv=False) > 1e-7))
    d, cl, co = clean_space(mats)
    print(f"{name:22s}: rest-rate parts {allr}, independent clean links {d}")
d, cl, co = clean_space(cont + lev)
# which patterns are the clean links?  print coefficient vectors (16 contacts by (A sphere, kind), 8 levels)
print("clean links as patterns (contacts A0:k0..k3, A1:.., A2:.., A3:.. | levels A0..A3 B0..B3):")
for c in co:
    if np.abs(sum(x * V for x, V in zip(c, cont + lev))).max() > 1e-7:
        print("  ", np.round(c[:16].reshape(4, 4), 3).tolist(), "|", np.round(c[16:], 3))
# do the clean links hold the copies equal?  and can they give three different rates?
rng = np.random.default_rng(1)
ex = []
for t in range(3000):
    w = rng.normal(size=len(cl))
    r = rates(sum(x * y for x, y in zip(w, cl)))
    ex.append(r)
ex = np.array(ex)
print("random mixtures of clean links: smallest/largest rate ratio ranges from", round((ex[:, 0] / ex[:, 2]).min(), 5), "to", round((ex[:, 0] / ex[:, 2]).max(), 5))
# rest-rate parts available (not nec. clean) from levels: period-doubling level patterns
print("\n-- three-fold symmetric single patterns (axis along the contact of kind 0 through A0) --")
PA = np.array([3, -1, -1, -1, 0, 0, 0, 0.0]); PB = np.array([0, 0, 0, 0, 3, -1, -1, -1.0])
K0 = np.array([1.0 if c[3] == 0 else 0 for c in contacts])
def rep(name, strength=None, level=None):
    V = action(strength=strength, level=level)
    R, L, rem = split(V)
    n = lambda M: np.sqrt(np.real(np.trace(M @ M.conj().T)))
    full = np.sort(np.abs(np.linalg.eigvalsh(V)))
    print(f"{name:58s} rest {n(R):.3f} level {n(L):.3f} rem {n(rem):.3f} | rates of rest part {np.round(rates(R), 4)} | all |levels| of the action {np.round(np.unique(np.round(full, 5)), 4)}")
rep("one A sphere in each cube cell differs (P_A)", level=PA)
rep("P_A + P_B (even under the contact's mid-point)", level=PA + PB)
rep("P_A - P_B (odd)", level=PA - PB)
rep("kind-0 contacts stronger", strength=K0)
rep("kind-0 contacts + 0.5 (P_A - P_B)", strength=K0, level=0.5 * (PA - PB))
rep("kind-0 contacts + 0.5 (P_A + P_B)", strength=K0, level=0.5 * (PA + PB))
# period-doubling contact patterns keeping the three-fold axis: the kind-0 contact at A0 alone; the three other contacts at A0; etc.
c_A0k0 = np.array([1.0 if (c[0] == 0 and c[3] == 0) else 0 for c in contacts])
rep("the single contact A0-B0 on the axis", strength=c_A0k0)
c_A0oth = np.array([1.0 if (c[0] == 0 and c[3] != 0) else 0 for c in contacts])
rep("the three other contacts at A0", strength=c_A0oth)
