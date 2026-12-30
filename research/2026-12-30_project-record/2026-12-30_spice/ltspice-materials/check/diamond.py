"""The four-port net (diamond): links and its six-rings, for light: C on each port, L round each ring"""
import numpy as np
from nets import bloch
def diamond(w=1.0):
    a=2*w; A=np.array([[0,.5,.5],[.5,0,.5],[.5,.5,0]])*a; inv=np.linalg.inv(A); d=np.array([.25,.25,.25])*a
    nb=[d, np.array([.25,-.25,-.25])*a, np.array([-.25,.25,-.25])*a, np.array([-.25,-.25,.25])*a]     # from node 0 to its four nodes 1
    links=[]
    for v in nb:
        R=np.rint((v-d)@inv).astype(int); links.append([0,1,tuple(int(x) for x in R),v,1.0])
    step=[(l,+1,tuple(links[l][2])) for l in range(4)]
    # walk: state (kind, cell). from 0 in R along l: to 1 in R+D. from 1 in R along l back: to 0 in R-D
    def go(s,l): k,R=s; D=links[l][2]; return (1,tuple(np.add(R,D))) if k==0 else (0,tuple(np.subtract(R,D)))
    loops=[]; seen=set()
    def walk(path,ls):
        if len(ls)==6:
            if path[-1]==path[0]:
                nodes=path[:-1]; key=min(tuple(sorted((k,)+tuple(int(z) for z in np.subtract(R,b)) for k,R in nodes)) for b in[R for k,R in nodes if k==0])
                if key not in seen:
                    seen.add(key); out=[]
                    for s,l in zip(nodes,ls):
                        k,R=s; out.append((l,1,tuple(int(z) for z in R)) if k==0 else (l,-1,tuple(int(z) for z in np.subtract(R,links[l][2]))))
                    loops.append((1.0,out))
            return
        for l in range(4):
            if ls and l==ls[-1]: continue
            n=go(path[-1],l)
            if n in path and not(len(ls)==5 and n==path[0]): continue
            walk(path+[n],ls+[l])
    walk([(0,(0,0,0))],[])
    V=abs(np.linalg.det(A)); T=sum(np.outer(l[3],l[3]) for l in links)/V; C=1/T[0,0]
    def area(ls):
        p=np.zeros(3); S=np.zeros(3)
        for l,s,R in ls: q=p+s*links[l][3]; S+=0.5*np.cross(p,q); p=q
        return S
    U=sum(np.outer(area(p[1]),area(p[1])) for p in loops)/V; L=U[0,0]
    for l in links: l[4]=C
    return dict(A=A,links=links,loops=[(L,p[1]) for p in loops],vol=V,n=2),T/T[0,0],U/U[0,0],C,L
if __name__=='__main__':
    net,T,U,C,L=diamond(); print('ports',len(net['links']),'rings',len(net['loops']),'C',C,'L',L,'even?',np.round(T,3).tolist(),np.round(U,3).tolist())
    for d in((1,0,0),(1,1,0),(1,1,1)):
        u=np.array(d)/np.linalg.norm(d)
        for cells in(40,):
            k=2*np.pi/cells*u; f=np.sqrt(np.abs(bloch(net,k)[0]))/(2*np.pi/cells); print(d,np.round(f,6),'lag',[(1-x)*1600 for x in f if .5<x<1.5])
