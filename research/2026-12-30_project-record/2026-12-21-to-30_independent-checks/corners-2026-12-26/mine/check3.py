# Own table for (V,v) with the charge going along, by itself, or both; pairs with both charges in one voxel (apart=0) or shared (apart=1). Phase carried by the CHARGE's voxel (author: by the half).
from kel import *
hc=4/3*s
vox0=[np.zeros(3)]+B
def cell():
    out=[]
    for i,j in seam:                                   # charge in 0, half i->j ; new voxel b (0 or one that holds both corners)
        for b in vox0:
            a=near(corner[i]-b); c=near(corner[j]-b)
            if a and c: out.append((i,c[0],b,(corner[j]-corner[i])/s,not b.any()))
    return out
S3=cell(); assert len(S3)==3*72
# seams of the fourth kind: half leaves V's skin along the seam that V does not have; charge must change voxel
S4=[]
for i in range(24):
    dv=-sum(corner[j]-corner[i] for a,j in seam if a==i)
    for b in B:
        c=near(corner[i]+dv-b)
        if c and not near(corner[i]+dv): S4.append((i,c[0],b,dv/s,bool(near(corner[i]-b))))
def q(k,P,r,g,along=0.,apart=0.,fourth=0.):
    M=P*np.eye(48,dtype=complex)
    for i,j,b,n,stay in S3:
        f=along/3+(1-along)*stay; h=apart/3+(1-apart)*stay
        M[2*j:2*j+2,2*i:2*i+2]+=np.exp(-1j*k@b)*(h*np.tensordot(n,sig,1)-r*f*I2)
    for i,j,b in wall: M[2*j:2*j+2,2*i:2*i+2]-=g*np.exp(-1j*k@b)*I2
    return M
sv=lambda *a:np.linalg.svd(q(*a),compute_uv=False)[::-1]
O=np.zeros(3)
def light(r,g,al,ap):
    M=-(q(O,0.,r,g,al,ap)); w=np.linalg.eigvals(M); w=np.sort(w[abs(w.imag)<1e-6].real)[::-1]; return w[0] if len(w) else None
if __name__=="__main__":
    print("fourth-seam places a corner of V has",len(S4)/24)
    for r in (.5,.6,.75): 
        Es=np.linspace(0,4,801); print("charge still, r",r,"least level at any price %.4f"%min(sv(O,E,r,0.)[0] for E in Es))
    rng=np.random.default_rng(4)
    for r,g,al,ap in ((.75,0,1,0),(.75,.362,0,0),(.75,.6,0,0),(.75,3.,0,0),(.75,.3,1,0),(.75,0,1,1),(.75,.1,1,1),(.75,.6,0,1),(.6,0,1,0),(.75,0,.9,0),(.75,0,.7,0),(.75,0,.74,0)):
        P=light(r,g,al,ap)
        if P is None: print(r,g,al,ap,"never light"); continue
        v=[sv(.02*np.array(d)/np.linalg.norm(d),P,r,g,al,ap)[0]/.02/hc for d in ((1,0,0),(1,1,0),(1,1,1),(2,1,0))]; pair=1/np.mean(v); top=0; low=9
        for _ in range(40):
            n=rng.normal(size=3);n/=np.linalg.norm(n); k0=rng.uniform(-6,6,3)*(rng.random()<.6); h=1e-3
            for t in np.linspace(.05,2*np.pi,25):
                k=k0+t*n; a=sv(k,P,r,g,al,ap)[0]; top=max(top,np.linalg.norm([(sv(k+h*e,P,r,g,al,ap)[0]-sv(k-h*e,P,r,g,al,ap)[0])/2/h for e in np.eye(3)])/hc*pair)
        print("r %.2f wall %.3f along %.2f apart %.0f: price %.3f own pairs, speed %s, own pairs %.3f, so price %.2f, wall step %.2f, next level %.2f, fastest %.4f"%(r,g,al,ap,P,np.round(v,4),pair,P*pair,g*pair,sv(O,P,r,g,al,ap)[2]*pair,top),"| hand %.3f"%((4*r+np.sqrt(25*r*r-9))/3) if al==1 and ap==0 and g==0 and 25*r*r>=9 else "",flush=True)
