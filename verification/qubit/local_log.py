"""Verify the 130 local intervals by enclosing exact logarithmic formulas.
All operations on bounds after the logarithms use exact rational arithmetic.
"""
from replay import F, logs, need
from functools import cache


@cache
def a(x):
    l, r = logs((1+x)/(1-x))
    return l/2, r/2


@cache
def f(x):
    return tuple(((1+x)*u+(1-x)*v)/2 for u, v in zip(logs(1+x), logs(1-x)))


@cache
def T(x):
    low, high = a(x)
    return x/high, x/low

s = F(1, 3)
v = F(1, 20)
rl, rh = [2*x for x in logs(F(2))]
gl, gh = logs(F(4, 3))
hl, hh = gl/f(s)[1]-1, gh/f(s)[0]-1
al, ah = 2*hl*a(s)[0]-rh, 2*hh*a(s)[1]-rl

need(F('0.0565') < f(s)[0] < f(s)[1] < F('0.056634'))
need(hl > F('4.0797593302') and 1 < al < ah < F(3, 2) and rl > F('1.38'))
need(logs(F(51, 49))[1] < 2*v)
left, right = F(27, 100), F(2, 5)
need(f(left)[1] < F('.04')-v*v/2 and f(right)[0] > F('.075')+v*v/2)
need(f(F(1, 2))[0]-v/2 > F('.075'))
need(T(right)[0] > F('.944') and T(right)[0]/(1+v*v/(4*left)) > F('.94'))
need(hl/(1-left**2) > 3*ah)
need((1-left**2)/2-T(right)[0]/2+v*v/8 < 0)
for m in [F('.94'), F(1)]:
    need(m-m*m/(2*(1-F('.45')**2))-F(1, 2) > -F('.13'))


def check(l, b):
    L = l-v*v/2
    ml = T(b)[0]/(1+v*v/(4*a(L)[0]))
    mh = T(L)[1]
    need(1-L**2 < ml <= mh)
    J = ml-ml**2/(2*(1-L**2))-T(b)[0]/2+v*v/8
    need(J < 0)
    C = J/a(b)[1]
    need(C < 0)
    X2 = (mh*v)**2/((1-b)**2-(mh*v)**2)
    need(0 < X2 < F(1, 100))
    D = 2-rh-X2/6+al*(1-b)
    need(D > 0)
    E = al*C+(ah*mh*(1+F('.17')*X2))**2/(2*D)
    need(E > 0)
    y = max(l, min(s, b))
    if y == s:
        baseline = 0
    else:
        baseline = hl*f(y)[0]-y*(rh+max(al*(3*y-1), ah*(3*y-1)))/2
    correction = (1-T(l)[1])/2-v*v/12
    need(baseline >= 0 and correction > 0)
    lb = baseline/v**2+hl*correction-b*E/2
    need(lb > F(1, 2000))
    return lb


def down(x, n=15):
    return str(int(x*10**n)//10**n)+'.'+str(int(x*10**n)%10**n).zfill(n)


if __name__ == '__main__':
    rows = [(check(F(i, 1000), F(i+1, 1000)), i) for i in range(270, 400)]
    val, i = min(rows)
    print('PASS', len(rows), 'local intervals with log bounds.')
    print('Least certified lower bound rounded down', down(val), 'on', F(i, 1000), F(i+1, 1000))
    print('Optimum lies between', down(1+hl, 18), 'and', down(1+hh+F(1, 10**18), 18))
