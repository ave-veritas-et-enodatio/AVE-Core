# Bill 3 after the check: the floor from arrival times, the links of the way out, and the two levels left over. Paper only.
import numpy as np
hbar=1.054571817e-34; c=2.99792458e8; eV=1.602176634e-19; hc=hbar*c
def digits(s): return np.log10(0.712*hc/s**4/22.8e9)
print("1. Rows tied to nearest neighbors: a wave along a row has the pace c(1-(ks)^2/8), so light of different colors would arrive at different times.")
# limit in print for a delay that goes as energy^2: dv/c = (3/2)(E/E2)^2
for E2 in (6.9e11,7.3e11):   # GeV
    s=np.sqrt(12)*hc/(E2*1e9*eV)
    print("   E2 > %.1e GeV: along a row s < %.2e m, digits %.1f; corner to corner (three times less late) s < %.2e m, digits %.1f"%(E2,s,digits(s),s*np.sqrt(3),digits(s*np.sqrt(3))))
print("   for comparison: widest rows that carry 3.7e15 eV: s = %.2e m, digits %.1f; 1e-31 m: %.1f; Planck length: %.1f"%(2*hc/(3.7e15*eV),digits(2*hc/(3.7e15*eV)),digits(1e-31),digits(1.616e-35)))
print("2. Hold of a lone proton goes as 1/s^2: 9e18 to 1.7e19 years at 68 suns and 1e-31 m.")
for T0 in (9e18,1.7e19):
    print("   at 1.1e-22 m: %.0f years. Three suns, as long as the universe is old: s < %.1e m, digits %.1f"%(T0*(1e-31/1.1e-22)**2,1e-31*np.sqrt(T0*(3/68)/1.38e10),digits(1e-31*np.sqrt(T0*(3/68)/1.38e10))))
print("3. Two levels left over with a flat top: noise of a part = top - B x volume (two kinds of light, half a quantum each)")
for top in (2.0,2.4,2.6): print("   top %.1f c/s: %.1e J a part at 1e-31 m, whatever the volume"%(top,top*hc/1e-31))
print("4. Where the flat part has to begin if m waves can meet at one place and no whole turn may go missing: below 2 pi/m =",[round(2*np.pi/m,2) for m in (3,4,6)])
