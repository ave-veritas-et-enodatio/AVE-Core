# Grant's 12:36 question: does the vacuum's L and C rise or fall in a strong steady electric field?
# Heisenberg-Euler, lowest order: L = (E2-B2)/2 + k[(E2-B2)^2 + 7(E.B)^2], fields in units of 1.3e18 V/m
import math
a=1/137.035999
k=a/(90*math.pi)   # k*E^2 at the critical field, from L1 = a/(90 pi) E^2 (E/Ec)^2
print('k at 1.3e18 V/m',k)
print('charge stored per volt (steady), up by',4*k)
print('small signal along the field: C up by',12*k,' its L changes by',-4*k,' light slower by',4*k,' ohms change by',(-4*k-12*k)/2)
print('small signal across the field: C up by',4*k,' its L changes by',10*k,' light slower by',7*k,' ohms change by',(10*k-4*k)/2)
G=6.6743e-11;c=299792458.;M=1.98847e30;R=6.957e8
u=G*M/(R*c*c); print('at the Sun surface L and C each up by',2*u,'ohms by 0')
me=9.1093837e-31; ke=8.9875517923e9; e=1.602176634e-19
print('gravity over electric between two electrons',G*me*me/(ke*e*e))
