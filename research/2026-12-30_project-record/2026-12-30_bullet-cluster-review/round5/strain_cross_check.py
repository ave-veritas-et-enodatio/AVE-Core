# cross-check of the strain's price and of what the visible matter can pay, with plain formulas and SI numbers, nothing taken from my programs
import numpy as np
G=6.6743e-11; Ms=1.98841e30; kpc=3.0856776e19; c=2.99792458e8
# a round halo, pull v^2/r with a core of 40 kpc, cut at 800 kpc: M(r)= (v^2/G)(r - rc atan(r/rc)), projected weight in 250 kpc set to 8.7e13
rc,edge=40.,800.
r=np.linspace(.05,edge,200001); m=r-rc*np.arctan(r/rc); rho=np.gradient(m,r)/(4*np.pi*r*r)
R=250.; ins=r<=R; o=r>R
proj=np.trapezoid(4*np.pi*r[ins]**2*rho[ins],r[ins])+np.trapezoid(4*np.pi*r[o]**2*rho[o]*(1-np.sqrt(1-(R/r[o])**2)),r[o])
for W in (8.7e13,2.3e14):
    k=W/proj; M=k*m; v=np.sqrt(G*k*Ms/kpc)/1e3
    g=G*M*Ms/(r*kpc)**2; dr=(r[1]-r[0])*kpc
    u=np.cumsum(g*g/(8*np.pi*G)*4*np.pi*(r*kpc)**2)*dr
    phi=np.cumsum(g)*dr
    print(f"W {W:.1e}: flat speed {v:.0f} km/s, weight inside 250 kpc (ball) {np.interp(250,r,M):.2e}, inside 800 {M[-1]:.2e}; Newton's price {np.interp(250,r,u):.2e} (250), {u[-1]:.2e} (800)")
    for tag,L in (("2.7e12 gas core 60 + 1.45e12 stars spread 180",[(2.7e12,60.),(1.45e12,180.)]),("plus 1.7e13 of gas, core 120, beta .65 to 1200",None)):
        if L: 
            E=N=0
            for M0,a in L:
                q=np.linspace(.5,800,8000); men=M0*q**3/(q*q+a*a)**1.5; dm=np.diff(men); qm=.5*(q[1:]+q[:-1]); E+=(dm*Ms*(phi[-1]-np.interp(qm,r,phi))).sum(); N+=dm.sum()
        else:
            q=np.linspace(.5,1200,12000); d=(1+(q/120)**2)**(-1.5*.65)*q*q; men=np.concatenate([[0],np.cumsum(.5*(d[1:]+d[:-1])*np.diff(q))]); men*=1.7e13/men[-1]; w=q<=800; dm=np.diff(men[w]); qm=.5*(q[w][1:]+q[w][:-1]); E+=(dm*Ms*(phi[-1]-np.interp(qm,r,phi))).sum(); N+=dm.sum()
        print(f"    {tag}: {N:.2e} suns, {E:.2e} J")
    # from farther out, if the pull went on as 1/r
    for R0 in (2000.,4000.): print(f"    falling in from {R0:.0f} instead of 800 kpc adds {N*Ms*(v*1e3)**2*np.log(R0/800):.1e} J; the strain out there costs another {(v*1e3)**4/(2*G)*(R0-800)*kpc:.1e} J")
print("AVE's own over Newton's, as written:", .5/7*49*8*np.pi, " with 4 pi taken out:", .5/7*49*8*np.pi/(4*np.pi), " if the source carries no 4 pi:", .5/7*(7/(4*np.pi))**2*8*np.pi)
