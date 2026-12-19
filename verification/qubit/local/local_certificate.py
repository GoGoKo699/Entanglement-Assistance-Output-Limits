"""Exact rational certificate for the symmetric neighborhood.
No transcendental library functions or floating-point comparisons are used.
"""
from fractions import Fraction as F
from functools import lru_cache


def require(test):
    if not test:
        raise ArithmeticError("uncertified inequality")

S = F(1, 3)
v = F(1, 20)
N = 24


@lru_cache(None)
def a(x):
    return sum(x**(2*k+1)/(2*k+1) for k in range(N))


def ahi(x):
    return a(x)+x**(2*N+1)/((2*N+1)*(1-x*x))


@lru_cache(None)
def f(x):
    return sum(x**(2*k)/(2*k*(2*k-1)) for k in range(1, N+1))


def fhi(x):
    return f(x)+x**(2*N+2)/((2*N+2)*(2*N+1)*(1-x*x))


def tmin(x):
    return x/ahi(x)


def tmax(x):
    return x/a(x)


def upper(x, scale=10**16):
    return F(-((-x*scale)//1), scale)


def lower(x, scale=10**16):
    return F((x*scale)//1, scale)

R0 = lower(4*a(S))
R1 = upper(4*ahi(S))
h0 = lower(2*a(F(1, 7))/fhi(S)-1)
h1 = upper(2*ahi(F(1, 7))/f(S)-1)
alpha0 = lower(2*h0*a(S)-R1)
alpha1 = upper(2*h1*ahi(S)-R0)

require(h0 > F("4.0797593302") and R0 > F("1.38") and 1 < alpha0 < alpha1 < F(3, 2))
require(F(".0565") < f(S) < fhi(S) < F(".056634"))
require(h0/(1-F(27, 100)**2) > 3*alpha1)
require(fhi(F(27, 100)) < F(4, 100)-v*v/2 and f(F(2, 5)) > F(75, 1000)+v*v/2)
require(f(F(1, 2))-v/2 > F(75, 1000))
require(tmin(F(2, 5)) > F(944, 1000))
require(tmin(F(2, 5))/(1+v*v/(4*F(27, 100))) > F(94, 100))


def baseline(s):
    coeff = alpha1 if 3*s >= 1 else alpha0
    return h0*f(s)-s*(R1+coeff*(3*s-1))/2


def bound(l, r):
    L = l-v*v/2
    lo = lower(tmin(r)/(1+v*v/(4*a(L))))
    hi = upper(tmax(L))
    require(lo > 1-L*L)
    J = lo-lo**2/(2*(1-L*L))-tmin(r)/2+v*v/8
    require(J < 0)
    cn = upper(J/ahi(r))
    X2 = (hi*v)**2/((1-r)**2-(hi*v)**2)
    require(cn <= 0 and 0 < X2 < F(1, 100))
    den = 2-R1-X2/6+alpha0*(1-r)
    require(den > 0)
    B = alpha1*hi*(1+F(17, 100)*X2)
    E = alpha0*cn+B**2/(2*den)
    require(E > 0 and (1-tmax(l))/2-v*v/12 > 0)
    base = 0 if l <= S <= r else baseline(r if r < S else l)
    require(base >= 0)
    deficit = base/v**2+h0*((1-tmax(l))/2-v*v/12)-r*E/2
    require(deficit > F(1, 2000))
    return lower(deficit, 10**9)


if __name__ == "__main__":
    cert = min((bound(F(i, 1000), F(i+1, 1000)), i) for i in range(270, 400))
    print("PASS 130 rational intervals; minimum certified coefficient", cert[0], "at left endpoint", F(cert[1], 1000))
