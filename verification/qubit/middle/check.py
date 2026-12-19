"""Rigorous middle region. Python 3.11 or newer. Every branch uses rational inequalities to accept a box."""
from functools import lru_cache
from collections import Counter
from pathlib import Path
import sys


if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from primitives import F, radius, hlow, phi, support, upper_exp, lower_exp, lower_log, upper_log
from primitives import enclose, Decimal
import math as m
from itertools import combinations_with_replacement
g = F('5.0797593302')
counts = Counter()
zero = F(0)


@lru_cache(None)
def slope(u, eta):
    # Proposal for the positive test strength lambda.
    U = float(u)
    E = float(eta)
    w = m.log((1-U)/U)/2
    a, b = 0., 3.
    for _ in range(42):
        L = (a+b)/2
        y = m.hypot(L, w)
        if L*L*m.tanh(y)/y - m.log(m.cosh(y)/m.cosh(w)) > E:
            b = L
        else: a = L
    return F(max(1, int(10**10*b)), 10**10)


@lru_cache(None)
def partition(b, L):
    # upper bound for log(cosh(hypot(w,L))/cosh(w)), w=log((1-b)/b)/2.
    wl, wh = (lower_log((1-b)/b)/2, upper_log((1-b)/b)/2) if b < F(1, 2) else (zero, zero)
    ymax = enclose(wh*wh+L*L, Decimal.sqrt, True)
    return upper_log((upper_exp(ymax)+upper_exp(-ymax))/(lower_exp(wl)+lower_exp(-wl)))


def metric(a, b, c, d, x, y):
    T = (x+y)/2
    if c <= 0 or T*b >= 1:
        return False
    r = phi(T*a)*(1-T*a)/(1-T*b)/hlow(b)
    if T >= 1 and T*b <= 1-b:
        r = min(r, 1)
    j = (y-x)**2/4/(c*T*(1-T*b))+4*r
    return 1+c*a*j <= lower_exp(g*c*a)


def fixed(a, b, l, h):
    # c=eta/u ranges from c0 to c1; eta ranges from l to h.
    c0, c1 = l/b, h/a
    if c0 >= 2:
        return 'high',
    x, y = radius(a, min(c1, F(2)))
    # c>=2 is covered separately; proposed tests only need to hold for c<=2.
    p = a*x
    q = b*y
    if q < 1:
        z = (g-1)*hlow(b)/4
        if upper_exp(-p*z)+upper_exp(-(1-q)*z) <= 1:
            return 'weak', x, y
    if c0 > F(3, 5) and metric(a, b, c0, c1, x, y):
        return 'metric', x, y, support((x+y)*a/2)[0]
    if l == 0 or c1 > 2:
        return
    # Stronger C via a fixed strength chosen at the least eta.
    L = slope(b, l)
    inc = partition(b, L)
    if q < 1:
        # log cosh(sqrt(w^2+v)) is concave in v. Rescale lambda by sqrt(eta/l).
        z = (g-1)*L**2*l/(l+inc)**2
        if upper_exp(-p*z)+upper_exp(-(1-q)*z) <= 1:
            return 'gibbs', x, y, L
    res = tangent(a, b, l, h)
    if res:
        return res[0], x, y, *res[1:]


def pop(u, e, down):
    # Global tangent for population. Approximate roots only propose test strengths.
    U = float(u)
    E = float(e)
    left, right = (0., U) if down else (U, 1.)
    for _ in range(42):
        t = (left+right)/2
        div = t*m.log(t/U)+(1-t)*m.log((1-t)/(1-U))
        if (div > E) == down:
            left = t
        else: right = t
    logodds = m.log(t*(1-U)/(U*(1-t)))
    lam = F(round(max(-40., min(40., logodds))*10**10), 10**10)
    if not (lam < 0 if down else lam > 0):
        raise ArithmeticError("invalid proposal")
    k = upper_exp(lam)-1
    v = upper_log(1+k*u)
    return lam, lambda s, r: (v+(s-u)*k/(1+k*u)+r)/lam


def tangent(a, b, l, h):
    u = (a+b)/2
    e = (l+h)/2
    if e >= u:
        return
    down, P = pop(u, e, True)
    up, Q = pop(u, e, False)
    L = slope(b, e)
    inc = partition(b, L)
    def Z(r): return (r+inc)/(2*L)
    p = float(P(u, e))
    b0 = float(1-Q(u, e))
    w = float(Z(e))
    if p <= 0 or b0 <= p:
        return
    # Shape point is t=exp(x), with x<=0.
    disc = 4*w*w-b0*p
    t = (2*w+m.sqrt(max(0, disc)))/b0
    t = min(1., t)
    zlo, zhi = 0., 2./p
    for _ in range(44):
        z = (zlo+zhi)/2
        if m.exp(-p*z)+m.exp(-b0*z) > 1:
            zlo = z
        else: zhi = z
    tg = m.exp((p-b0)*zhi/2)
    if t < tg:
        t = tg
    corners = [(q, r) for q in (a, b) for r in (l, h)]
    data = [(P(q, r), 1-Q(q, r), Z(r), r) for q, r in corners]
    if min(min(p, b0) for p, b0, _, _ in data) <= 0:
        return
    def trial(t):
        t = F(round(t*10**11), 10**11)
        if not 0 < t <= 1:
            return False
        # r=H(t,1/t), r'=d/d(log t) r
        t2 = t*t
        ll, lh = lower_log(1+1/t2), upper_log(1+1/t2)
        rl, rh = lower_log(1+t2), upper_log(1+t2)
        R = t*lh+rh/t
        drlo = t*ll-rh/t
        drhi = t*lh-rl/t
        if t == 1:
            drlo = drhi = zero
        if drlo < 0:
            return False
        vectors = []
        for p, B, z, eta in data:
            d = B*t+p/t
            dp = B*t-p/t
            if not 0 < p < B or dp <= 0 or (t*ll+rl/t)*dp < drhi*d:
                return False
            vectors.append(((g-1)*eta-R*z, dp, z, 4*z-d))
        for (v, m1, z, d), (w, m2, y, f) in combinations_with_replacement(vectors, 2):
            h0 = z*f+y*d
            if v*m2+w*m1 < (drhi if h0 >= 0 else drlo)*h0:
                return False
        return t
    # If p,1-q vary, increase t slightly to ensure beta >=0 across the box.
    param = trial(t)
    if param:
        return 'tangent', down, up, L, param
    if t < 1:
        A = max(x[0] for x in data)
        B = min(x[1] for x in data)
        p = float(A)
        b0 = float(B)
        if b0 <= p:
            return
        zlo, zhi = 0., 2./p
        for _ in range(44):
            z = (zlo+zhi)/2
            if m.exp(-p*z)+m.exp(-b0*z) > 1:
                zlo = z
            else: zhi = z
        t = max(t, m.exp((p-b0)*zhi/2))
        param = trial(min(1., t+1e-8))
        if param:
            return 'boundary', down, up, L, param


def check(a, b, l, h, depth=0, emit=None):
    result = fixed(a, b, l, h)
    if result:
        method, *params = result
        counts[method] += 1
        if emit:
            emit('middle', method, a, b, l, h, *params)
        return depth
    if depth >= 56:
        raise ArithmeticError('failed', tuple(map(float, (a, b, l, h))))
    if (b-a)/a > (h-l)/max((h+l)/2, a/10):
        d = (a+b)/2
        return max(check(a, d, l, h, depth+1, emit), check(d, b, l, h, depth+1, emit))
    d = (l+h)/2
    return max(check(a, b, l, d, depth+1, emit), check(a, b, d, h, depth+1, emit))


def run(emit=None):
    counts.clear()
    for low, high, end in [('.01', '.02', '.056634'), ('.02', '.04', '.056634'), ('.04', '.08', '.056634'), ('.08', '.16', '.056634'), ('.16', '.32', '.056634'), ('.32', '.44', '.056634'), ('.44', '.48', '.056634'), ('.48', '.49', '.056634'), ('.49', '.5', '.0565')]:
        depth = check(F(low), F(high), F(0), F(end), emit=emit)
        print("PASS", low, high, end, depth, dict(counts), flush=True)


if __name__ == '__main__':
    run()
