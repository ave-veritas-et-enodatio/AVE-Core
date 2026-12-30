"""Very many kinds, a minus between all unlike ends at a corner: the half unit's four turns are four unit vectors v_a of overlap g, Majoranas G_a = v_a . gamma, and every kind sees the mean i G G on a seam.
Net of four ports, all ring signs + : strength s(phi) = mean over waves of the singular values of sum_a e^{ik r_a} v_a v_a^T, a quarter each. Then one kind = free ends with strength s."""
import numpy as np, sys
sys.path.insert(0,'/home/user/audit30/mine')
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex); isy=np.array([[0,1],[-1,0]],complex); tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/3**.5
def V(phi):
    g=(1+2*np.cos(phi))/3; al=(3*np.sqrt(max(0,1-g))+np.sqrt(max(0,1+3*g)))/4; be=al-np.sqrt(max(0,1-g)); return (al-be)*np.eye(4)+be*np.ones((4,4))
L=20; m=(np.stack(np.meshgrid(*[np.arange(L)]*3,indexing='ij'),-1).reshape(-1,3)+np.array([.5,.27,.71]))/L*2*np.pi
ph=np.c_[np.ones(len(m)),np.exp(1j*m)]     # r_a = 0 and three cell vectors
def s(phi):
    v=V(phi); M=np.einsum('ka,ab,ac->kbc',ph,v,v); w=np.linalg.svd(M,compute_uv=False); return w.sum(1).mean()/4,w.min()
def E(x,t=.75,eta=1):
    f=ph.sum(1); b=np.einsum('ka,aij->kij',ph,np.array([np.tensordot(n,sig,1)@isy for n in tet])); N=len(m); h=np.zeros((N,8,8),complex); I=np.eye(2)
    # order: eA eB | pA+ pB+
    for q,tt in ((0,-t),(4,eta*t)):
        h[:,q:q+2,q+2:q+4]+=tt*f[:,None,None]*I; h[:,q+2:q+4,q:q+2]+=tt*np.conj(f)[:,None,None]*I
    B=np.zeros((N,4,4),complex); B[:,0:2,2:4]=b; bm=np.einsum('ka,aij->kij',np.conj(ph),np.array([np.tensordot(n,sig,1)@isy for n in tet])); B[:,2:4,0:2]=-bm
    h[:,:4,4:]=B; h[:,4:,:4]=np.conj(np.swapaxes(B,1,2)); h+=np.diag([x]*4+[-x]*4)
    w=np.linalg.eigvalsh(h); return (np.where(w<0,w,0).sum(1).mean()+4*x)/2
if __name__=="__main__":
    print("one kind, exclusion, price 3, 6:",E(3.),E(6.))
    for d in (0.01,15,30,45,60,75,90,105,120,135,150,165,179.99):
        a,gap=s(np.radians(d)); print("phi %6.1f g %.3f strength %.4f smallest gap of the half units %.3f   level a kind at price 3 %.4f, at 6 %.4f"%(d,(1+2*np.cos(np.radians(d)))/3,a,gap,a*E(3/a),a*E(6/a)))
