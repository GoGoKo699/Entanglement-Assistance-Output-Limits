"""Check a static qubit witness table using only rational and integer arithmetic.
No imports of the search code. Python 3.11+. Accepts python -OO.
"""
import gzip
import json
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, product
from math import factorial, isqrt
from pathlib import Path


def need(ok, why="uncertified inequality"):
    if not ok:
        raise ArithmeticError(why)

S = 2**200


def ceildiv(n, d):
    return -((-n)//d)


def scaled(q):
    n = q.numerator*S
    d = q.denominator
    return n//d, ceildiv(n, d)


def roots(q):
    t = isqrt(q.numerator*S*S//q.denominator)
    return F(t, S), F(t+1, S)

# 2 atanh(z) through degree 139, z <= 1/3. Tail < 1 unit.
need(2*F(1, 3)**141/(1-F(1, 9)) < F(1, S))


def log_small(q):
    need(1 <= q <= 2)
    a, b = scaled((q-1)/(q+1))
    a2, b2 = a*a//S, ceildiv(b*b, S)
    l = h = 0
    for j in range(139, 0, -2):
        l = 2*S//j+l*a2//S
        h = ceildiv(2*S, j)+ceildiv(h*b2, S)
    return l*a//S, ceildiv(h*b, S)+1

L2, U2 = log_small(F(2))


@cache
def logs(q):
    need(q > 0)
    if q == 1:
        return F(0), F(0)
    k = q.numerator.bit_length()-q.denominator.bit_length()
    z = q/F(2)**k
    if z < 1:
        z *= 2
        k -= 1
    l, h = log_small(z)
    return F(l+min(k*L2, k*U2), S), F(h+max(k*L2, k*U2), S)

# Horner sum through degree 42 for |q| <= 1/8, then repeated squaring.
need(2*F(1, 8)**43/factorial(43) < F(1, S))


@cache
def exps(q):
    if q < 0:
        l, h = exps(-q)
        return 1/h, 1/l
    k = 0
    while q > F(1, 8):
        q /= 2
        k += 1
    a, b = scaled(q)
    l = h = S
    for j in range(42, 0, -1):
        l = S+l*a//(S*j)
        h = S+ceildiv(h*b, S*j)
    h += 1
    for _ in range(k):
        l = l*l//S
        h = ceildiv(h*h, S)
    return F(l, S), F(h, S)


def divided(x, y):
    need(min(x, y) > 0)
    if x == y:
        return 1/x, 1/x
    if x < y:
        x, y = y, x
    return tuple(z/(x-y) for z in logs(x/y))


def support(A, B, v):
    # The tangent to this concave function majorizes its graph. Maximize
    # the tangent at the endpoints, using affine dependence on h.
    need(0 < v < 1 and min(A, B) > 0)
    m, n = v*A, (1-v)*B
    w = v*(1-v)
    values = []
    for H in divided(m, n):
        dH = (1/w-(A+B)*H)/(m-n) if m != n else -(A-B)/(2*m*m)
        k = H+2/(m+n)
        slope = (1-2*v)*k+w*(dH-2*(A-B)/(m+n)**2)
        values.extend([w*k-v*slope, w*k+(1-v)*slope])
    return max(values)


def increase(b, L):
    need(L > 0)
    lo, hi = logs((1-b)/b)
    need(lo >= 0)
    y = roots((hi/2)**2+L**2)[1]
    return logs((exps(y)[1]+exps(-y)[1])/(exps(lo/2)[0]+exps(-lo/2)[0]))[1]


def trace_terms(t):
    need(0 < t <= 1)
    u, U = logs(1+1/t**2)
    v, V = logs(1+t**2)
    need(t == 1 or t*u >= V/t)
    dr = F(0) if t == 1 else t*U-v/t
    def check(p, B):
        dp = B*t-p/t
        need(0 <= p < B and dp > 0 and B*v >= p*U)
        return dp, B*V-p*u
    return dr, check


def verify(row):
    region, method, a, b, l, h, x, y, *par = row
    tiny = region == 'tiny'
    need(0 < a < b <= F(1, 2) and 0 <= l < h)
    c, d = (l, h) if tiny else (l/b, min(F(2), h/a))
    need(0 <= c < d <= 2 and 0 <= x <= 1 <= y <= 1/a)
    for v in (x, y):
        if 0 < v < 1/a:
            need(v*logs(v)[0]+(1/a-v)*logs((1-a*v)/(1-a))[0] > d, "radius")
    p, B = a*x, 1-b*y
    H = divided(b, 1-b)[0]
    need(H > 0)
    g = F("5.07975") if tiny else F("5.0797593302")
    E = c*a
    if method in (('coherence', ) if tiny else ('weak', 'gibbs')):
        need(B > 0)
        if method == 'gibbs':
            L, = par
            need(l > 0 and h/a <= 2)
            inc = increase(b, L)
            need(inc >= 0)
            z = (g-1)*L**2*l/(l+inc)**2
        else:
            need(not par)
            z = (g-1)*H/4
        need(exps(-p*z)[1]+exps(-B*z)[1] <= 1, method)
        return
    need(E > 0)
    if method == 'metric':
        v, = par
        T = (x+y)/2
        need(T*b < 1)
        r = (support(T*a, 1-T*b, v) if tiny else
           support(T*a, 1-T*a, v)*(1-T*a)/(1-T*b))/H
        if T >= 1 and T*b <= 1-b:
            r = min(r, 1)
        need(1+E*((y-x)**2/(4*c*T*(1-T*b))+4*r) <= exps(g*E)[0], "metric")
    elif tiny and method == 'pinching':
        v, = par
        k = 8/H
        need(1+k/2+4*support(p+k*E, B, v)/H <= g, "pinching")
    elif tiny and method == 'trace':
        t, = par
        dr, check = trace_terms(t)
        dp, m = check(p, B)
        need(4*dr/H+2*m/roots(H*E)[0] <= (g-1)*dp, "trace")
    else:
        need(not tiny and method in ('boundary', 'tangent') and h/a <= 2)
        s, r, L, t = par
        need(s < 0 < r)
        inc = increase(b, L)
        dr, check = trace_terms(t)
        mid = (a+b)/2
        def pop(lam):
            k = exps(lam)[1]-1
            f = logs(1+k*mid)[1]
            return lambda u, e: (f+(u-mid)*k/(1+k*mid)+e)/lam
        P, Q = pop(s), pop(r)
        vertices = []
        for u, e in product((a, b), (l, h)):
            z = (e+inc)/(2*L)
            need(z > 0 and P(u, e) > 0)
            dp, m = check(P(u, e), 1-Q(u, e))
            vertices.append((e, z, dp, m))
        # Polarize (g-1)*eta*dp - 4*dr*z^2 - 2*z*(B*V-p*U).
        for (i, z, k, m), (j, w, o, n) in combinations_with_replacement(vertices, 2):
            need((g-1)*(i*o+j*k) >= 8*dr*z*w+2*(z*n+w*m), method)


def coverage(rows):
    # Two-dimensional discrete differences. Prefix sums recover multiplicity
    # everywhere on the half-open cells. Closed rectangles cover the closure.
    delta = Counter()
    def add(region, a, b, l, h, m):
        need(a < b and l < h)
        delta[region, a, l] += m
        delta[region, b, h] += m
        delta[region, a, h] -= m
        delta[region, b, l] -= m
    for region, method, a, b, l, h, *rest in rows:
        need(region in ('tiny', 'middle'))
        add(region, a, b, l, h, 1)
    add('tiny', F(1, 2**47), F('.01'), 0, 2, -1)
    add('middle', F('.01'), F('.49'), 0, F('.056634'), -1)
    add('middle', F('.49'), F('.5'), 0, F('.0565'), -1)
    need(not any(delta.values()), "coverage")


def must_fail(fn, data):
    try:
        fn(data)
    except ArithmeticError:
        return
    raise ArithmeticError("corruption was accepted")


if __name__ == '__main__':
    raw = json.loads(gzip.decompress(Path(__file__).with_name('witness.json.gz').read_bytes()))
    need(all(isinstance(s, str) for r in raw for s in r))
    rows = [[r[0], r[1], *map(F, r[2:])] for r in raw]
    coverage(rows)
    print("Exact signed-corner coverage passed", len(rows), flush=True)
    for i, row in enumerate(rows):
        try:
            verify(row)
        except Exception:
            print("Failed at row", i, raw[i])
            raise
    print("Passed", sorted(Counter((r[0], r[1]) for r in rows).items()))
    must_fail(coverage, rows[1:])
    must_fail(coverage, rows+[rows[-1]])
    trial = next(r for r in rows if r[1] == 'tangent')
    must_fail(verify, trial[:-1]+[F(0)])
    print("Rejected missing row, duplicate row and zero tangent parameter.")
