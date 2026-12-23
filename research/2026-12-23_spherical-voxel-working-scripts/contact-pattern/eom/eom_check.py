# Cross-checks for the equations-of-motion note (2026-12-23). Fixed tables only; nothing stepped in time.
import numpy as np, json, math
from br_dress import build
out={}
for L in (4,5):
    b=build(L); N=b['N']; tail=np.array(b['tail']); head=np.array(b['head']); K=np.asarray(b['R'].todense(),dtype=float)
    C=len(tail); D=np.zeros((N,C))
    D[tail,np.arange(C)]=1.0; D[head,np.arange(C)]=-1.0     # outward from the tail sphere
    rD=np.linalg.matrix_rank(D); rK=np.linalg.matrix_rank(K)
    out[str(L)]=dict(spheres=N,contacts=C,rings=int(K.shape[0]),max_abs_D_KT=float(np.abs(D@K.T).max()),
        rank_D=int(rD),rank_K=int(rK),contacts_minus_ranks=int(C-rD-rK),
        ring_len=sorted(set(np.abs(K).sum(1).astype(int).tolist())),rings_per_contact=sorted(set(np.abs(K).sum(0).astype(int).tolist())))
# constants of the bulk in the admitted reading
al=1/137.035999177
kap=1/(16*math.sqrt(2)*math.pi*al); h2rho=math.pi*al/math.sqrt(2)
out['units']=dict(kappa=kap,hbar2_over_rho=h2rho,product=kap*h2rho,one_over_32=1/32,g2=math.sqrt(h2rho/kap)*1.0,four_pi_alpha=4*math.pi*al,
   C_over_eps0_d=4*math.pi*al/h2rho, L_over_mu0_d=1/(4*math.pi*al*kap)*1.0, sqrt32=math.sqrt(32),
   Z0_from_alpha_ohm=4*math.pi*al*1.054571817e-34/1.602176634e-19**2)
json.dump(out,open('eom_check.json','w'),indent=1); print(json.dumps(out,indent=1))
