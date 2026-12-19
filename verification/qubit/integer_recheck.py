"""Re-run both rectangular covers with integer-only transcendental enclosures.
Same search proposals, independent bounds. No Decimal operations in accept tests.
"""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache

S = 1 << 192


def up(n, d):
    return -((-n)//d)


def scaled(x):
    n = x.numerator*S
    return n//x.denominator, up(n, x.denominator)


def mul(x, y):
    if min(x[0], y[0]) < 0:
        raise ArithmeticError('positive interval needed')
    return x[0]*y[0]//S, up(x[1]*y[1], S)


def log_mantissa(x):
    if not 1 <= x <= 2:
        raise ArithmeticError('bad mantissa')
    z = scaled((x-1)/(x+1))
    z2 = mul(z, z)
    power = z
    lo = hi = 0
    for k in range(1, 151, 2):
        lo += power[0]//k
        hi += up(power[1], k)
        power = mul(power, z2)
    # 2 * (1/3)^151 / (1-1/9) < 1/S.
    return 2*lo, 2*hi+1
ln2 = log_mantissa(F(2))


def log_bounds(x):
    if x <= 0:
        raise ArithmeticError('nonpositive log')
    k = x.numerator.bit_length()-x.denominator.bit_length()
    z = x/(F(2)**k)
    if z < 1:
        k -= 1
        z *= 2
    a, b = log_mantissa(z)
    return a+min(k*ln2[0], k*ln2[1]), b+max(k*ln2[0], k*ln2[1])


def exp_bounds(x):
    y = abs(x)
    k = 0
    while 2*y > 1:
        y /= 2
        k += 1
    z = scaled(y)
    lo = hi = S
    term = (S, S)
    for i in range(1, 61):
        a, b = mul(term, z)
        term = a//i, up(b, i)
        lo += term[0]
        hi += term[1]
    # Tail at 1/2 is at most 2 * (1/2)^61 / 61! < 1/S.
    hi += 1
    for _ in range(k):
        lo, hi = mul((lo, hi), (lo, hi))
    if x < 0:
        return S*S//hi, up(S*S, lo)
    return lo, hi


@lru_cache(maxsize=10000)
def bounds(x, name):
    if name == 'ln':
        return log_bounds(x)
    if name == 'exp':
        return exp_bounds(x)
    if name == 'sqrt':
        a = isqrt((x.numerator*S*S)//x.denominator)
        return a, a+1
    raise ArithmeticError('unknown function')


def enclose(x, fun, upper):
    return F(bounds(x, fun.__name__)[int(upper)], S)


if __name__ == '__main__':
    # Set the enclosure implementation before importing either search.
    import primitives
    primitives.enclose = enclose
    from tiny import certify
    from middle import check

    for module in (certify, check):
        print(module.__name__, 'integer enclosures', flush=True)
        module.run()
