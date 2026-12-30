# In the checkerboard sponge the four waves at zero: how much of each is truly left or right?
# Gamma5 here = +1 on the first two parts (right), -1 on the last two (left). Its size inside the four zero waves
# says how pure they are. Also checked: speed of the long wave at the same strengths.
import sys; sys.argv=['x','30']
exec(open('/home/user/work/checkerboard_sponge.py').read().split("def low(k,m0")[0])
d=np.sqrt(3)/4
g5=np.concatenate([np.ones(2*N),-np.ones(2*N)])
def zero(m0):
    w,V=np.linalg.eigh(H(np.zeros(3),m0))
    o=np.argsort(np.abs(w))[:4]
    Z=V[:,o]; return w[o],np.linalg.eigvalsh(Z.conj().T@(g5[:,None]*Z)), Z
def speed(m0,q=1e-3):
    w=np.linalg.eigvalsh(H(np.array([q,0,0]),m0)); return np.sort(np.abs(w))[0]/q
for m0d in (0.1,0.3,1.,2.,3.,6.,10.):
    m0=m0d/d
    w,g,Z=zero(m0)
    # share of level^2 : tiny strengths should give 1-g ~ c*m0^2
    print(f'level x spacing {m0d:5.1f}: four rates {np.round(np.abs(w).max(),9)}  true left/right content {np.round(g,4)}  speed over v {speed(m0):.4f}  (1-|g|)/x^2 {(1-abs(g).max())/m0d**2:.4f} (1-speed)/x^2 {(1-speed(m0))/m0d**2:.4f}')
