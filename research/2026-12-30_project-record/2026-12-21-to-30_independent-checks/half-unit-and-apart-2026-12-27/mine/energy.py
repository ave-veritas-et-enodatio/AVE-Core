"""Part 5, 6 on Kelvin's foam, all waves (box of 16, 4^3 twists). Exclude: H=[[E,D],[D+,-E]] filled below; share: Bogoliubov. All ring signs plus. E = x - T."""
from share import *
F=net("kelvin",16,0,1); L=F["L"][:,None]*F["n"]; N=F["N"]; a,b=F["a"],F["b"]; side=ho.foam("kelvin",16)["side"]
def blocks(k,S,cp,cs):
    d=int(2*S+1); J=spin(S)/S if S else np.zeros((3,1,1)); ph=np.exp(1j*L@k)[:,None,None]; T=np.zeros((N,d,N,d),complex); D=T.copy(); B=F["t"][:,None,None]*np.eye(d)*ph
    np.add.at(T,(a,slice(None),b),B); np.add.at(T,(b,slice(None),a),B.conj().transpose(0,2,1)); P=cp*np.eye(d)[None]; V=np.einsum("ej,juv->euv",F["n"],J)
    np.add.at(D,(a,slice(None),b),F["g"][:,None,None]*(P+cs*V)*ph); np.add.at(D,(b,slice(None),a),F["g"][:,None,None]*(P-cs*V)*ph.conj()); return T.reshape(N*d,-1),D.reshape(N*d,-1),d
def twists(n): 
    q=(np.arange(n)+.5)/n*2*np.pi/side; return [np.array([x,y,z]) for x in q for y in q for z in q]
def exclude(S,cp,cs,x,n=2):
    e=np.zeros(4); low=9
    for k in twists(n):
        T,D,d=blocks(k,S,cp,cs); M=N*d; E=x*np.eye(M)-T; H=np.block([[E,D],[D.conj().T,-E]]); w,v=np.linalg.eigh(H); low=min(low,np.abs(w).min()); u=v[:,:M]; R=u@u.conj().T   # filled: electrons in upper, positrons holes in lower
        na=np.trace(R[:M,:M]).real; nb=M-np.trace(R[M:,M:]).real; st=-(np.trace(T@R[:M,:M])-np.trace(T@R[M:,M:])).real; pr=2*np.trace(D@R[M:,:M]).real; e+=np.array([w[:M].sum()+np.trace(E).real,x*(na+nb),st,pr])
    return e/N/n**3,low
def share(S,cp,cs,x,n=2):
    e=np.zeros(4); low=9
    for k in twists(n):
        T,D,d=blocks(k,S,cp,cs); M=N*d; E=x*np.eye(M)-T; H=np.block([[E,D],[D.conj().T,E]]); 
        try: K=np.linalg.cholesky(H+1e-13*np.eye(2*M)).conj().T
        except np.linalg.LinAlgError: return None,-1
        g=np.r_[np.ones(M),-np.ones(M)]; w,U=np.linalg.eigh((K*g)@K.conj().T); o=np.argsort(-w); w=w[o]; U=U[:,o]; low=min(low,np.abs(w).min()); P=np.linalg.solve(K,U*np.sqrt(np.abs(w)))  # columns: Bogoliubov vectors
        Q=P[:,M:]; R=Q@Q.conj().T      # R[aa] = <a+ a>^T part, R[bb]= <b b+>
        na=np.trace(R[:M,:M]).real; nb=np.trace(R[M:,M:]).real-M; st=-(np.trace(T@R[:M,:M])+np.trace(T@R[M:,M:])).real; pr=2*np.trace(D@R[M:,:M]).real; tot=np.abs(w[:M]).sum()/2+np.abs(w[M:]).sum()/2-np.trace(E).real
        e+=np.array([tot,x*(na+nb),st,pr])
    return e/N/n**3,low
if __name__=="__main__":
    print("each row: level, price, steps, pairs (a corner, pairs); lowest wave")
    for S in (.5,1.,1.5): e,l=exclude(S,0,1,3.); print("exclude, along, S",S,"price 3:",e.round(4),"sum of parts %.4f"%e[1:].sum(),"lowest %.4f"%l,flush=True)
    for S in (0,.5,1.): e,l=share(S,1,0,7.); print("share, plain, S",S,"price 7:",e.round(4),"sum of parts %.4f"%e[1:].sum(),"lowest %.4f"%l,flush=True)
    for S in (0,.5): e,l=exclude(S,1,0,3.); print("exclude, plain, S",S,"price 3:",e.round(4),"lowest %.4f"%l,flush=True)
    for nm,cs in (("in step on the seam",1),("quarter apart on the seam",1j)):
        for S in (.5,1.):
            e,l=exclude(S,1,cs,3.); print("exclude, both,",nm,"S",S,"price 3:",e.round(4),"lowest %.4f"%l,flush=True)
            for x in (7.,7.2,7.5,8.,9.):
                e,l=share(S,1,cs,x); print("   share, both,",nm,"S",S,"price",x,"gives way" if e is None else e.round(4),"lowest %.4f"%l,flush=True)
                if e is not None: break
