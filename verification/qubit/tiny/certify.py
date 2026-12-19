"""Rational box certificate for qubit centers 2^-47 <= u <= 1/100; Python >=3.11.
All accepting tests use Fractions and outward Decimal ln, exp enclosures.
Binary-float searches choose proposed test points only.
"""
from math import sqrt
from collections import Counter
from pathlib import Path
import sys


if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from primitives import F, radius, hlow, phi, support, upper_exp, lower_exp, lower_log, upper_log

g = F(507975, 100000)
counts = Counter()


def kernel(A, B):
    """max_v 2 v(1-v) j(v A,(1-v)B) for arbitrary fixed positive A,B."""
    return phi(A/(A+B))/(A+B)


def tangent(p, B, H, eta0):
    """Tangent to r(x)=H_binary(exp(x), exp(-x)), d(x)=B exp(x)+p exp(-x).
    The radius W is bounded by eta/H throughout. We test at eta0<=eta.
    Only t=exp(x) is proposed in binary floating point.
    """
    W0 = float(eta0/H)
    disc = 4*W0-float(p*B)
    if disc <= 0:
        return False
    proposal = (2*sqrt(W0)+sqrt(disc))/float(B)
    t = F(proposal)
    if not (0 < t <= 1 and B*t*t > p):
        return False
    Uhi = upper_log(1+1/t**2)
    Ulo = lower_log(1+1/t**2)
    Vhi = upper_log(1+t**2)
    Vlo = lower_log(1+t**2)
    if t*t*Ulo < Vhi or B*Vlo < p*Uhi:
        return False
    alpha = (t*Uhi-Vlo/t)/(B*t-p/t)
    beta = 2*(B*Vhi-p*Ulo)/(B*t-p/t)
    margin = (g-1)*H-4*alpha
    return t if margin >= 0 and margin**2*eta0 >= beta**2*H else None


def test(a, b, c, d):
    x, y = radius(a, d)
    p = a*x
    B = 1-b*y
    H = hlow(b)
    if not (H > 0 and B > 0):
        raise ArithmeticError('invalid box')
    z = (g-1)/4*H
    if upper_exp(-p*z)+upper_exp(-B*z) <= 1:
        return 'coherence', x, y
    if c == 0:
        return None
    eta0 = c*a
    T = (x+y)/2
    if T*b >= 1:
        raise ArithmeticError('invalid midpoint')
    if b <= F(1, 2**14):
        k = 8/H
        if 1+k/2+4*kernel(p+k*eta0, B)/H <= g:
            return 'pinching', x, y, support((p+k*eta0)/(p+k*eta0+B))[0]
    if b >= F(1, 2**14):
        t = tangent(p, B, H, eta0)
        if t:
            return 'trace', x, y, t
    r = kernel(T*a, 1-T*b)/H
    if T >= 1 and T*b <= 1-b:
        r = min(r, 1)
    j = (y-x)**2/4/(c*T*(1-T*b))+4*r
    if 1+eta0*j <= lower_exp(g*eta0):
        return 'metric', x, y, support(T*a/(T*a+1-T*b))[0]
    return None


def check(a, b, c, d, n=0, emit=None):
    result = test(a, b, c, d)
    if result:
        method, *params = result
        counts[method] += 1
        if emit:
            emit('tiny', method, a, b, c, d, *params)
        return n
    if n >= 50:
        raise ArithmeticError('inconclusive', a, b, c, d)
    if (b-a)/a > (d-c)*F(3, 2):
        m = (a+b)/2
        return max(check(a, m, c, d, n+1, emit), check(m, b, c, d, n+1, emit))
    m = (c+d)/2
    return max(check(a, b, c, m, n+1, emit), check(a, b, m, d, n+1, emit))


def run(emit=None):
    counts.clear()
    depth = max(check(F(1, 2**i), min(F(1, 2**(i-1)), F(1, 100)), F(0), F(2), emit=emit) for i in range(7, 48))
    print('PASS', g, dict(counts), 'maximum depth', depth)


if __name__ == '__main__':
    run()
