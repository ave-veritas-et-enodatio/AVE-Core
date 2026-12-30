"""tiny cells that touch each other: filled levels of one electron-like kind in units of A/V a cell; area shares a_ij, unit directions; then the count 24*(E V/A)*6/pi for flat pyramids"""
import numpy as np
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def E(n,c,r):   # c: list i,j,share of the cell's area,(direction); equal rooms and areas
    M=np.zeros((2*n,2*n),complex)
    for i in range(n):M[2*i:2*i+2,2*i:2*i+2]=1j*r/2*np.eye(2)
    for i,j,a,u in c:
        h=a/2*(-1j*np.einsum('c,cab->ab',np.array(u,float)/np.linalg.norm(u),sig)-1j*r*np.eye(2));M[2*i:2*i+2,2*j:2*j+2]+=h
        h2=a/2*(1j*np.einsum('c,cab->ab',np.array(u,float)/np.linalg.norm(u),sig)-1j*r*np.eye(2));M[2*j:2*j+2,2*i:2*i+2]+=h2
    return np.linalg.svd(M,compute_uv=False).sum()/n
for r in(0,.3,.5,.812):
    one=E(1,[],r);two=E(2,[(0,1,.5,(0,0,1))],r)
    ring=max(E(n,[(k,(k+1)%n,.5,(np.cos(q),np.sin(q),0)) for k in range(n) for q in [0]],r) for n in(4,6,8,20))
    print('tie %.3f: one %.3f, two base to base %.3f, stack %.3f, bound %.3f | count for flat pyramids: %.1f %.1f, bound %.1f ; row x28: %.0f %.0f %.0f ; stack of wafers %.1f'%(r,one,two,ring,np.sqrt(1+r*r),*(24*6/np.pi*x for x in(one,two,np.sqrt(1+r*r))),*(672*6/np.pi*x for x in(one,two,np.sqrt(1+r*r))),24*2/np.pi*ring))
