# one rule for beat and step ("hold on to the last beat as to a neighbor"): closed formulas only
import math
# real beats: sin^2(w/2)=sum sin^2(ki/2); worst wave k=(pi,pi,pi): right side 3 > 1, so w is complex
for d in(1,2,3): 
    g=2*math.acosh(math.sqrt(d)); print('real beats, equal grips,',d,'directions: worst wave grows by a factor',round(math.exp(g),2),'a beat; steps a beat allowed',round(1/math.sqrt(d),3))
# time as a fourth row in the sum computers do: sinh^2(E/2)=sum sin^2(ki/2)+ (m/2)^2 : speed for long waves = dE/dk
def E(k,m,xi=1.0): return 2*math.asinh(math.sqrt(xi*xi*(math.sin(k/2)**2)+m*m/4))
for k in(0.1,0.01,0.001): print('fourth row: light pace',E(k,0)/k,' heavy wave (E^2-m0^2)/k^2',(E(k,0.01)**2-E(0,0.01)**2)/k**2)
