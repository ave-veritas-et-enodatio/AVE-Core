# T1, own sums 4: the weak label on every stage of one stack (doublet, left end light), none on a second one (single, right end light). Higgs grip h between them. 40 digits.
from mpmath import mp, matrix, mpf, svd_r
mp.dps=50
E0=1.9733e24; v=174.1e9/E0
def low(N,W,h,where,shift=0):
    # rows: right-type waves, columns: left-type waves. Block a = doublet stack, b = single stack
    A=matrix(2*N,2*N)
    for i in range(N):
        A[i,i]=mpf(W); A[N+i,N+i]=mpf(W)
        if i: A[i,i-1]=mpf(-1); A[N+i,N+i-1]=mpf(-1)
    # the left half of a sits at the last column, the right half of b at the first row
    for (r,c) in where: A[N+r,c]+=mpf(h)
    S=svd_r(A,compute_uv=False); return sorted([S[i] for i in range(2*N)])[:3]
N=30; W=.5
# Higgs grip put n stages away from the right half's end, straight at the left half's end
for nm,n in (("electron",18),("muon",10),("tau",6)):
    s=low(61,W,v,[(n,60)]); print(nm,"grip sits",n,"stages from the right half: lowest %s eV"%[mp.nstr(x*E0,4) for x in s])
s=low(61,W,0,[]); print("no Higgs, all stages: two pairs, each half tied to its own leftover partner:",[mp.nstr(x*E0,4) for x in s])
s=low(120,W,v,[(18,119)]); print("120 stages:",[mp.nstr(x*E0,4) for x in s])
print("how long must the stack be so that the ties to the leftovers don't spoil it (grip 18 stages from the end)?")
for N in (61,64,67,70,75,80):
    s=low(N,W,v,[(18,N-1)]); print("  N=%d: electron %s eV, leftover pair %s eV"%(N,mp.nstr(s[1]*E0,7),mp.nstr(s[0]*E0,3)))
s=low(80,W,v,[(10,79)]); print("  N=80, grip 10 stages off: muon %s eV, leftover %s"%(mp.nstr(s[1]*E0,5),mp.nstr(s[0]*E0,3)))
