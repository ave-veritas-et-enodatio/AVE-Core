# If a charge and its opposite in one voxel are simply no charge, a pair of electrons made on a seam has to have its charges in two different voxels round that seam. Is the electron then light?
from check3 import *
import check3
def q2(k,P,r,g,along,same,other):          # pair strength with both charges in one voxel (same) and in two given different ones (other)
    M=P*np.eye(48,dtype=complex)
    for i,j,b,n,stay in S3:
        f=along/3+(1-along)*stay; h=same if stay else other
        M[2*j:2*j+2,2*i:2*i+2]+=np.exp(-1j*k@b)*(h*np.tensordot(n,sig,1)-r*f*I2)
    for i,j,b in wall: M[2*j:2*j+2,2*i:2*i+2]-=g*np.exp(-1j*k@b)*I2
    return M
sv2=lambda *a:np.linalg.svd(q2(*a),compute_uv=False)[::-1]
print("charge along with the half, steps r of a bare pair; pairs only with charges in two different voxels, each way w; all in pairs of a bare half")
for r,g in ((.75,0),(1.25,0),(1.5,0),(.75,.045),(.75,.3)):
    for w in (.3,.5,.6,.75,.85,1.,1.2):
        al=1. ; M=-q2(O,0.,r,g,al,0.,w); e_=np.linalg.eigvals(M); e_=np.sort(e_[abs(e_.imag)<1e-6].real)[::-1]
        if not len(e_): print("r %.2f g %.3f w %.2f never light"%(r,g,w)); continue
        P=e_[0]; v=[sv2(.02*np.array(d)/np.linalg.norm(d),P,r,g,al,0.,w)[0]/.02/hc for d in ((1,0,0),(1,1,0),(1,1,1))]; print("r %.2f g %.3f w %.2f: price %.3f, speed over light %s, next level %.2f"%(r,g,w,P,np.round(v,3),sv2(O,P,r,g,al,0.,w)[2]),flush=True)
