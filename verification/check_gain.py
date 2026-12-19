"""Diagnostics for separated levels, fixed-window rates and binary pinching."""
from math import log
import numpy as np
import mpmath as mp
mp.mp.dps = 80


def require(flag):
    if not flag:
        raise ArithmeticError("diagnostic mismatch")


def h(x, y): return mp.log(x/y)/(x-y) if x != y else 1/x


def j(x, y): return h(x, y)/2+1/(x+y)


def kernel_test():
    n = 0
    for ell in map(mp.mpf, [16, 17, 20, 25, 40, 80, 128, 200, 500, 1000, 10000]):
        u = mp.exp(-ell)
        for z in [-2*ell, -ell, -20, -5, 0, 1, 5, 10, ell/2, ell-1, ell, ell+1, ell*2]:
            p, q = mp.exp(z), mp.mpf(1)
            a = p*u
            H = (p+q)*h(u, 1)/2
            F = p*j(a, 1)
            g = (1-a+a*mp.log(a))/(1-a)**2 if a != 1 else mp.mpf('.5')
            response = p*(g/4+mp.sqrt(6*u)*(h(a, 1)-g))
            require(F+response <= (1-mp.mpf('.03')*mp.log(ell)/ell)*H)
            n += 1
    print('PASS separated-pair derivative inequalities', n)


def entropy_check():
    rng = np.random.default_rng(478780)
    def state(n):
        a = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
        w = a@a.conj().T
        return w/w.trace().real
    def ent(a):
        p = np.linalg.eigvalsh(a)
        p = p[p > 0]
        return -p@np.log(p)
    for n in range(2, 12):
        for _ in range(20):
            w = state(2*n)
            A = w[:n, :n]
            B = w[n:, n:]
            X = w[:n, n:]
            a, U = np.linalg.eigh(A)
            b, V = np.linalg.eigh(B)
            x = U.conj().T@X@V
            v = abs(x)**2/np.outer(a, b)
            H = lambda t: t*np.log(t)
            alt = np.sum(v*(H(a[:, None]+b[None, :])-H(a[:, None])-H(b[None, :])))
            require(ent(A)+ent(B)-ent(w) <= alt+1e-10)
            norm = np.linalg.svd(X, compute_uv=False).sum()
            require(np.sum(v*np.sqrt(np.outer(a, b))) <= norm+1e-10)
    print('PASS binary pinching and trace estimates', 200)


def rate_check():
    for b in (3, 8, 16, 32, 100, 1000):
        A = B = mp.mpf(40)
        z = A*b*b
        p = z/(1+z)
        spacing = B*b*(1+mp.log(b))**2
        score = b-1
        for k in range(1, b):
            x = mp.exp(-k*spacing)
            score += 4*(b-k)*p*(1-x)/(1-z*x)*(1-mp.log(z)/(k*spacing))
        err = 1/(A*b*b)
        require((2*b+1)*(b-1)-score*(1-err)/(1+err) < 6/A+4*(mp.log(A)+2)/B)
    print('PASS geometric construction at six dimensions')
    print('Qubit gain', mp.nstr(mp.log(mp.mpf(4)/3)/(5*mp.log(2)/3-mp.log(3)), 35))
kernel_test()
entropy_check()
rate_check()
