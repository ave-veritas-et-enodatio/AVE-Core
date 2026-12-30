"""If gravity's waves met a perfect mirror at r = R, how would the hole ring? (2026-12-30)
Regge-Wheeler equation, l = 2, no spin, units G = c = M = 1. The outgoing wave is followed along a turned path, so growing tones are caught.
Check on a known answer: with an open horizon in place of the mirror the tone must be 0.37367 - 0.08896 i.
Borrowed from known physics: Einstein's field outside the mirror. Taken for granted: the mirror stands still and nothing leaks through it.
Energy: the ringing starts with what the merger leaves in the field; with a perfect mirror all of it goes out, nothing goes in."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
L = 2
def V(r): return (1-2/r)*(L*(L+1)/r**2-6/r**3)
def rhs(r, y, w):                                   # y = psi, dpsi/dr, with dr* = dr/(1-2/r)
    f = 1-2/r; return np.array([y[1], (-2/r**2*y[1]*f-(w*w-V(r))*y[0])/f**2])
def outgoing(w, R):                                 # e^{i w r*} sum a_n r^-n far away, then inwards to R
    u = np.exp(-1j*np.angle(w)); S = 120/abs(w); r0 = R+S*u; a = [1+0j]
    for n in range(1, 14): a.append(1j/(2*w*n)*((L*(L+1)-n*(n-1))*a[n-1]+(2*(n*(n-2)-3)*a[n-2] if n > 1 else 0)))
    s0 = sum(c*r0**-n for n, c in enumerate(a)); s1 = sum(-n*c*r0**(-n-1) for n, c in enumerate(a))
    y0 = np.array([s0, 1j*w/(1-2/r0)*s0+s1])        # the common factor e^{i w r*} drops out
    return solve_ivp(lambda s, y: -u*rhs(R+(S-s)*u, y, w), (0, S), y0, method='DOP853', rtol=1e-9, atol=1e-12).y[:, -1]
def ingoing(w, R):                                  # (r-2)^(-2 i w) (1 + c1 (r-2)) close to the horizon, then outwards to R
    p = -2j*w; x = 1e-3
    def res(c1):
        g = lambda x: x**p*(1+c1*x); h = x*1e-3; f = 1-2/(2+x)
        d1 = (g(x+h)-g(x-h))/2/h; d2 = (g(x+h)-2*g(x)+g(x-h))/h/h
        return (f*f*d2+f*2/(2+x)**2*d1+(w*w-V(2+x))*g(x))/x**p
    c1 = res(0)/(res(0)-res(1)); y0 = np.array([1+c1*x, p/x*(1+c1*x)+c1])
    return solve_ivp(lambda r, y: rhs(r, y, w), (2+x, R), y0, method='DOP853', rtol=1e-9, atol=1e-12).y[:, -1]
def root(fun, w0):
    def g(v): z = fun(complex(*v)); return [z.real, z.imag]
    v, _, ok, _ = fsolve(g, [w0.real, w0.imag], full_output=True, xtol=1e-9); w = complex(*v); return w, ok == 1 and abs(fun(w)) < 1e-6
def open_hole(w): a, b = outgoing(w, 3.5), ingoing(w, 3.5); return (a[0]*b[1]-a[1]*b[0])/(abs(a[0]*b[1])+abs(a[1]*b[0]))
def mirror(R, k): return lambda w: (lambda y: y[k]/(abs(y[0])+abs(y[1])))(outgoing(w, R))
if __name__ == '__main__':
    w0, ok = root(open_hole, 0.37-0.09j); assert ok and abs(w0-(0.37367-0.08896j)) < 2e-5
    print('open horizon %.5f %.5f i, Q %.2f: agrees with the known tone' % (w0.real, w0.imag, -w0.real/2/w0.imag))
    for R in (7.0,):
        for k, name in ((0, 'reflection -1'), (1, 'reflection +1')):
            best = None
            for g in (0.14-0.16j, 0.22-0.07j, 0.3-0.1j, 0.35-0.2j, 0.1-0.1j):
                w, ok = root(mirror(R, k), g)
                if ok and w.real > 1e-3 and w.imag < 0 and (best is None or w.imag > best.imag): best = w
            print('mirror at %g GM/c2, %s: slowest tone %.4f %.4f i, %.2f of the open hole\'s pitch, Q %.2f' % (R, name, best.real, best.imag, best.real/w0.real, -best.real/2/best.imag))
