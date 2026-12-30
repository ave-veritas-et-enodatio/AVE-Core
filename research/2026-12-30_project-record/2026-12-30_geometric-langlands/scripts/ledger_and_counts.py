import math, itertools, numpy as np
h=6.62607015e-34; e=1.602176634e-19; c=299792458.; hb=h/2/math.pi; al=7.2973525643e-3; GeV=1.602176634e-10
print("== where our line sits")
print("1/(2 alpha) = %.4f ; h/e^2 = %.3f ohm ; light's line 2 alpha h/e^2 = %.3f ohm"%(1/(2*al),h/e**2,2*al*h/e**2))
print("electric strength x pole strength = %.4f x %.4f = %.6f"%(al,1/(4*al),al/(4*al)))
print("== own-dual points of one line, angle allowed: turns of whole numbers with |trace|<2")
best=0;cnt=0
R=range(-25,26)
for a in R:
    for b in R:
        for cc in R:
            if cc==0: continue
            if (1+b*cc)%a if a else (b*cc!=-1): continue
            for dd in ([ (1+b*cc)//a ] if a else R):
                if a*dd-b*cc!=1 or abs(a+dd)>=2: continue
                im=math.sqrt(4-(a+dd)**2)/(2*abs(cc)); cnt+=1; best=max(best,im)
print("  %d such swaps with entries up to 25: largest 1/(2 alpha) at an own-dual point = %.6f, so alpha is at least %.3f"%(cnt,best,1/(2*best)))
print("== several lines locked together, each its own dual (25,813 ohm each)")
mz=91.1876; amz=1/127.93; hbc=hb*c/GeV      # GeV m
per=22/6/(4*math.pi)                        # channels lost per e-fold above the Z, known particles (weak + hypercharge lines, borrowed law)
N0=1/(2*amz)
print("  known loads: %.2f channels up to the Z, then %.3f per factor of ten in size"%(1/(2*al)-N0,per*math.log(10)))
for d in (3.5e-29,1e-30,1e-31,1e-32,1e-33,1.616e-35): print("  voxel %.3g m: line's own count %.2f"%(d,N0-per*math.log(hbc/d/mz)))
print("  one whole step of the count moves the voxel's size by a factor %.0f"%math.exp(1/per))
print("  one own-dual line alone would need %.1f channels of load outside; known loads give 11.9 to 16.3, so %.1f to %.1f are missing"%(1/(2*al)-1,1/(2*al)-1-16.3,1/(2*al)-1-11.9))
print("== ledger at d = 1e-31 m")
d=1e-31; u=hb*c/d; print("  hbar c/d = %.3e J ; one charge unit's own field 0.8688 alpha hbar c/d = %.0f J ; one pole at rest 29.8 hbar c/d = %.2e J = %.2f kWh = %.2e GeV"%(u,0.8688*al*u,29.8*u,29.8*u/3.6e6,29.8*u/GeV))
print("  ratio pole/charge = %.0f = (1/(2 alpha))^2 = %.0f"%(29.8/(0.8688*al),(1/(2*al))**2))
print("== left-over step of each particle round a whole pole h/e, in degrees")
for n,q in (("neutrino",0),("electron",-1),("up",2/3),("down",-1/3)): print("  %-9s %6.1f"%(n,(q*360)%360))
print("== star-delta with switches: root of p^3-3p+1 =",[round(float(r.real),6) for r in np.roots([1,0,-3,1]) if 0<r.real<1],"; 2 sin(pi/18) = %.6f"%(2*math.sin(math.pi/18)))
print("== hand limit: 2 x 1.0e-16 x Planck length = %.2e m ; at 1e-31 m: %.1e"%(2e-16*1.616255e-35,2e-16*1.616255e-35/1e-31))
