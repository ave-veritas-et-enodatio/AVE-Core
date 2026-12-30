import numpy as np, itertools
def shells():
    e = lambda n: np.eye(n); out = []
    s = np.sqrt(3)/2; out.append(('plane, squares', np.concatenate([e(2), -e(2)]))); out.append(('plane, hexagons', np.array([[np.cos(a), np.sin(a)] for a in np.arange(6)*np.pi/3])))
    out.append(('3, cubes (6 ports)', np.concatenate([e(3), -e(3)])))
    b = np.array(list(itertools.product((-1, 1), repeat=3)), float); out.append(('3, centered cubes (8)', b))
    def D(n): return np.array([v for v in itertools.product((-1, 0, 1), repeat=n) if sum(map(abs, v)) == 2], float)
    out.append(('3, stacked oranges (12)', D(3))); out.append(('4, cubes (8 ports)', np.concatenate([e(4), -e(4)]))); out.append(('4, D4 (24)', D(4))); out.append(('5, D5 (40)', D(5)))
    E8 = np.concatenate([D(8), np.array([v for v in itertools.product((-.5, .5), repeat=8) if sum(x < 0 for x in v) % 2 == 0])])
    E7 = E8[np.abs(E8@np.ones(8)) < 1e-9]; B = np.linalg.svd(np.ones((1, 8)))[2][1:]; out.append(('7, E7 (126)', E7@B.T))
    w = np.array([1, 1, 1, 1, 1, 1, 1, 1.]); u = np.zeros(8); u[6] = 1; u[7] = -1
    a, bb = np.ones(8)*.5, None
    r2 = E8[(np.abs(E8@np.array([0, 0, 0, 0, 0, 0, 1, 1.])) < 1e-9) & (np.abs(E8@np.array([0, 0, 0, 0, 0, 1, 1, 0.])) < 1e-9)]
    Q = np.linalg.svd(np.array([[0, 0, 0, 0, 0, 0, 1, 1.], [0, 0, 0, 0, 0, 1, 1, 0.]]))[2][2:]; out.append(('6, E6 (72)', r2@Q.T)); out.append(('8, E8 (240)', E8)); return out
