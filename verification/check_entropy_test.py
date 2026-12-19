"""Floating-point stress tests of the positive entropy test, derivative and commutator.
These experiments do not enter the proofs. Python 3.11+, NumPy.
"""
import numpy as np
rng = np.random.default_rng(20261219)


def need(test, msg):
    if not test:
        raise ArithmeticError(msg)


def matrix(n, k):
    return rng.normal(size=(n, k))+1j*rng.normal(size=(n, k))


def state(n, k):
    A = matrix(n, k)
    B = A@A.conj().T
    return B/np.trace(B).real


def fun(H, f):
    w, u = np.linalg.eigh(H)
    return (u*f(w))@u.conj().T


def tr(A):
    return np.trace(A).real


def bkm(Q, X):
    w, U = np.linalg.eigh(Q)
    B = U.conj().T@X@U
    def h(a, b):
        if abs(b-a) <= 1e-9*a:
            return 2/(a+b)
        return np.log(a/b)/(a-b)
    return sum(abs(B[i, j])**2*h(a, b) for i, a in enumerate(w) for j, b in enumerate(w))
grid, weights = np.polynomial.legendre.leggauss(96)


def integrated(X, Q):
    # Split at every change of inertia of X-tQ.
    inv = fun(Q, lambda w: w**(-.5))
    w = np.linalg.eigvalsh(inv@X@inv)
    points = sorted({0., *(x for x in w if x > 0)})
    F = 0.
    A = np.zeros_like(X)
    for l, r in zip(points, points[1:]):
        for a, b in zip(grid, weights):
            t = l+(r-l)*(a+1)/2
            d = b*(r-l)/2
            v, U = np.linalg.eigh(X-t*Q)
            V = U[:, v > 0]
            F += d*v[v > 0].sum()
            A += 2*t*d*(V@V.conj().T)
    return 2*F, A


def entropy_test():
    results = []
    for n in range(2, 8):
        I = np.eye(n)
        for rank in (1, n//2+1, n):
            for scale in (.7, 1., 1.3):
                P = state(n, rank)
                Q = scale*(.5*state(n, n)+.5*I/n)
                X = P-Q
                D = state(n, n)
                need(np.linalg.norm(X@Q-Q@X) > 1e-10, "commuting sample")
                m, A = integrated(-X, Q)
                p, _ = integrated(X, Q)
                K = bkm(Q, X)
                diff = abs(m+p-K)
                need(np.linalg.eigvalsh(A).max() <= 1+1e-10, "A outside unit ball")
                Y = I-fun(I-A, lambda u:np.sqrt(np.maximum(0, u)))
                spec = np.linalg.eigvalsh(P)
                spec = spec[spec > 1e-13]
                ext = spec@np.log(spec)-tr(P@fun(Q, np.log))-tr(X)
                slack = K/2-tr(X@Y)-tr(Q@Y@Y)/2-ext
                # Centered difference of the BKM form holding X fixed.
                eps = 1.e-5
                cost = (bkm(Q-eps*D, X)-bkm(Q+eps*D, X))/(2*eps)
                ordering = min(tr(D@Y), tr(D@(A-Y)), cost-tr(D@A))
                results.append((diff, slack, ordering))
    rows = np.array(results)
    print("Noncommuting cases", len(rows), "including pure and deficient-rank states")
    print("Maximum absolute integral identity discrepancy %.3g" % max(rows[:, 0]))
    print("Minimum entropy slack %.6g" % min(rows[:, 1]))
    print("Minimum derivative chain slack %.6g" % min(rows[:, 2]))
    need(max(rows[:, 0]) < 1e-7 and min(rows[:, 1]) > -1e-7 and min(rows[:, 2]) > -1e-7, "stress test failed")


def blocks():
    errors = []
    for n in (2, 3, 6, 9):
        for r in (2, 4, 7):
            rho = state(r, r)
            sr = fun(rho, np.sqrt)
            G = state(r, r)
            C = G@sr-sr@G
            d = rng.uniform(1, 2, n)
            S = np.kron(np.diag(np.sqrt(d)), sr)
            U = np.kron(np.eye(n), G)
            W = matrix(n*r, n*r)
            W = (W+W.conj().T)/2
            J = U@S-S@U
            observed = np.linalg.norm(W@J)**2
            formula = sum(d[t]*np.linalg.norm(W[s*r:(s+1)*r, t*r:(t+1)*r]@C)**2
                        for s in range(n) for t in range(n))
            errors.append(abs(observed-formula)/formula)
            need(np.linalg.norm(fun(W, lambda x:np.maximum(x, 0))@J)**2 <= formula+1e-8, "positive part")
    print("Block identities", len(errors), "maximum relative discrepancy %.3g" % max(errors))
    need(max(errors) < 1.e-10, "block formula")


if __name__ == '__main__':
    entropy_test()
    blocks()
