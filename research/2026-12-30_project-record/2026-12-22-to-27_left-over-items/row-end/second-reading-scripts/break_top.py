import numpy as np
import kelvin_vacuum as V

def top(q, k, heads=None):
    k = np.atleast_2d(k)
    if heads is None:
        st, pa = V.blocks(*q, k, False)
        stm, _ = V.blocks(*q, -k, False)
    else:
        import heads_core as H
        st, pa = H.blocks(*heads, *q, k)
        stm, _ = H.blocks(*heads, *q, -k)
    M = np.block([[st, pa], [pa.conj().transpose(0, 2, 1), stm.transpose(0, 2, 1)]])
    return np.linalg.eigvalsh(M)[:, -1]

