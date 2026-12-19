"""Shared scalar bounds for both rectangle searches. Python >=3.11.
All accepting tests use Fractions and outward Decimal ln, exp enclosures.
Binary-float searches choose proposed test points only.
"""
from fractions import Fraction as F
from decimal import Decimal, getcontext, ROUND_HALF_EVEN
from functools import lru_cache
from math import log, log1p
getcontext().prec = 66
getcontext().rounding = ROUND_HALF_EVEN


def enclose(x, fun, upper):
    """ln and exp are correctly rounded to nearest, and increasing."""
    z = Decimal(x.numerator)/Decimal(x.denominator)
    if upper:
        return F(fun(z.next_plus()).next_plus())
    return F(fun(z.next_minus()).next_minus())


def lower_log(x): return enclose(x, Decimal.ln, False)


def upper_log(x): return enclose(x, Decimal.ln, True)


def lower_exp(x): return enclose(x, Decimal.exp, False)


def upper_exp(x): return enclose(x, Decimal.exp, True)


@lru_cache(None)
def radius(a, d):
    """Enclose p/u over the cell by testing D_Ber(ax||a)/a>d outside."""
    u = float(a)
    def above(x):
        return x*log(x)+(1/u-x)*log1p(u*(1-x)/(1-u)) > float(d)
    def certified(x):
        return x*lower_log(x)+(1/a-x)*lower_log((1-a*x)/(1-a)) > d
    lo, hi = 0., 1.
    for _ in range(48):
        x = (lo+hi)/2
        if above(x):
            lo = x
        else: hi = x
    unit = 10**9
    x = max(F(0), F(int(lo*unit)-1, unit))
    if x and not certified(x):
        x = F(0)
    lo, hi = 1., min(4., 1/u)
    for _ in range(48):
        y = (lo+hi)/2
        if above(y):
            hi = y
        else: lo = y
    y = min(1/a, F(int(hi*unit)+2, unit))
    if y < 1/a and not certified(y):
        y = 1/a
    if not (0 <= x <= 1 <= y <= 1/a):
        raise ArithmeticError("invalid radius proposal")
    return x, y


def h(u, v, upper):
    if u == v:
        return 1/u
    if u < v:
        u, v = v, u
    return (upper_log(u/v) if upper else lower_log(u/v))/(u-v)


@lru_cache(None)
def hlow(b): return h(b, 1-b, False)


@lru_cache(None)
def support(t):
    """Return the search point and a certified upper bound from two secants."""
    tau = float(t)
    def val(x):
        u = x*tau
        v = (1-x)*(1-tau)
        L = 2/(u+v) if u == v else log1p((u-v)/v)/(u-v) if abs(u-v) < v/10 else log(u/v)/(u-v)
        return x*(1-x)*(L+2/(u+v))
    a, b = 0., 1.
    for _ in range(68):
        c, d = (2*a+b)/3, (a+2*b)/3
        if val(c) <= val(d):
            a = c
        else: b = d
    e = F(1, 10**8)
    p = F(int((a+b)/2*10**10), 10**10)
    if not e < p < 1-e:
        raise ArithmeticError('invalid proposal')
    def exact(x, upper):
        u = x*t
        v = (1-x)*(1-t)
        return x*(1-x)*(h(u, v, upper)+2/(u+v))
    top = exact(p, True)
    return p, top+max(F(0), p*(top-exact(p+e, False))/e, (1-p)*(top-exact(p-e, False))/e)


def phi(t):
    return support(t)[1]
