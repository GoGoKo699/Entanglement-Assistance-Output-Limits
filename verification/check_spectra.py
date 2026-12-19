"""Numerical checks of the spectral and small-budget weak-signal witnesses.

Run with Python 3, NumPy and mpmath. The checks illustrate finite
instances. They do not establish a converse or a limit over dimensions.
"""
from itertools import combinations
import math
import mpmath as mp
import numpy as np

I, X, Y, Z = (np.eye(2), np.array([[0, 1], [1, 0]]),
              np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))


def kernel(x, y):
    """Divided difference of log, evaluated also on the diagonal."""
    x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float))
    lo, d = np.minimum(x, y), np.abs(x - y)
    return np.divide(np.log1p(d / lo), d, out=np.array(1.0 / lo), where=d != 0)


def optimizer(u, v):
    def value(p):
        return p * (1 - p) * kernel(p*u, (1-p)*v) / kernel(u, v)
    # The objective is concave as an integral of weighted harmonic means.
    left, right = 0., 1.
    for _ in range(80):
        a, b = (2*left+right)/3, (left+2*right)/3
        if value(a) < value(b):
            left = a
        else:
            right = b
    p = (left+right)/2
    f = value(p)
    assert .5 - 1e-12 <= f <= 1.0 + 1e-12
    assert value(np.linspace(.0001, .9999, 10001)).max() <= f + 1e-12
    return p, f


def tensor(items):
    out = np.ones((1, 1))
    for item in items:
        out = np.kron(out, item)
    return out


def pair_basis(s, i, j):
    e = np.zeros((len(s), len(s)))
    e[i, j] = 1 / math.sqrt(2 * kernel(s[i], s[j]))
    return e + e.T, 1j * (e - e.T)


def joint_curvature(s, weights, obs, out):
    """Direct Hessian on the whole reference-output matrix, for radius one."""
    b, a = len(s), len(weights)
    assert len(obs) == len(out)
    assert min(weights) > 0 and min(s) > 0
    np.testing.assert_allclose([sum(weights), sum(s)], 1)
    f = np.asarray(out).reshape(len(out), -1)
    metric = kernel(s[:, None], s[None, :]).ravel()
    np.testing.assert_allclose((f.conj()*metric) @ f.T, np.eye(len(out)), atol=1e-12)
    np.testing.assert_allclose([np.trace(h) for h in out], 0, atol=1e-12)
    d = np.zeros((a*b, a*b), complex)
    root = np.sqrt(np.outer(weights, weights))
    for h, g in zip(obs, out):
        assert np.allclose(h, h.conj().T) and np.allclose(g, g.conj().T)
        d += np.kron(root * h.T, g)
    marginal = np.trace(d.reshape(a, b, a, b), axis1=0, axis2=2)
    np.testing.assert_allclose(marginal, 0, atol=1e-12)
    mu = np.kron(weights, s)
    return np.sum(kernel(mu[:, None], mu[None, :]) * np.abs(d)**2)


def check_clifford(spec):
    s = np.array(spec, float) / sum(spec)
    b = len(s)
    m = b*(b-1)//2
    # The extra qubit when b=2 keeps the single diagonal generator traceless.
    k = max(1, (b-1)//2)
    obs, out, factors = [], [], []
    predicted = b - 1
    for e, (i, j) in enumerate(combinations(range(b), 2)):
        p, f = optimizer(s[i], s[j])
        factors.append(np.array([p, 1-p]))
        predicted += 4*f
        for h in (X, -Y):
            obs.append(tensor([Z]*e + [h] + [I]*(m+k-1-e)))
        out.extend(pair_basis(s, i, j))
    frame, _ = np.linalg.qr(np.sqrt(s)[:, None], mode="complete")
    for l, col in enumerate(frame[:, 1:].T):
        e = m + l//2
        if l == 2*k:
            obs.append(tensor([Z]*(m+k)))
        else:
            obs.append(tensor([Z]*e + [(X, Y)[l % 2]] + [I]*(m+k-1-e)))
        out.append(np.diag(np.sqrt(s)*col))
    weights = tensor(factors + [np.ones(2**k)/2**k]).ravel()
    # For these tensor Pauli matrices the square of each normalized real
    # combination is the identity. Check a generic combination explicitly.
    z = np.random.default_rng(7).normal(size=len(obs))
    h = sum(x*a for x, a in zip(z, obs))
    np.testing.assert_allclose(h @ h, (z@z)*np.eye(len(weights)), atol=1e-12)
    direct = joint_curvature(s, weights, obs, out)
    np.testing.assert_allclose(direct, predicted, rtol=2e-12)
    if min(s) == max(s):
        np.testing.assert_allclose(direct, b*b-1, rtol=2e-12)
    else:
        assert b*b - 1 < direct < 2*b*b - b - 1
    print(f"Clifford  b={b}  a={len(weights):3}  spectrum weights {spec}  G={direct:.9f}")


def check_star(b):
    assert b >= 4 and b % 2 == 0
    n = b//2
    m = n*n
    mp.mp.dps = 75
    x, t = mp.mpf(b)**-6, mp.mpf(b)**-10
    v = 1 / (n*(1+x))
    u = x*v
    p = 1 - mp.mpf(1)/b
    q = (1-p)/m
    h = mp.log(v/u)/(v-u)
    alpha = 2*m*t/u
    assert alpha <= mp.mpf(1)/(2*b)
    gain = 4*m*p*q*mp.log(q*v/(p*u))/((q*v-p*u)*h)
    assert gain >= 2*m*p
    if b <= 12:  # Limit the dense reference-output matrix size.
        s = np.array([float(u)]*n+[float(v)]*n)
        weights = np.array([float(p)]+[float(q)]*m)
        obs, out = [], []
        for e in range(m):
            w = np.zeros((m+1, m+1))
            w[0, e+1] = 1
            obs.extend((w+w.T, 1j*(w-w.T)))
            out.extend(pair_basis(s, e//n, n+e%n))
        np.testing.assert_allclose(joint_curvature(s, weights, obs, out),
                                   float(gain), rtol=2e-12)
    # At finite t the joint perturbation splits into n identical star blocks.
    # Unchanged eigenvalues cancel from the entropy difference. Compare the
    # exact witness information against the universal ordinary-rate upper bound.
    block = mp.diag([p*u]+[q*v]*n)
    for i in range(1, n+1):
        block[0, i] = block[i, 0] = t*mp.sqrt(2*p*q/h)
    eig = mp.eigsy(block, eigvals_only=True)
    assert min(eig) > 0
    f = lambda z: z*mp.log(z)
    info = n*(sum(map(f, eig))-f(p*u)-n*f(q*v))
    base = t*t/2
    assert gain/(1+alpha) <= info/base <= gain/(1-alpha)
    certified = info/(base/(1-alpha))
    assert certified >= 2*m*p*(1-alpha)/(1+alpha)
    cost = -p*mp.log(p, 2) - m*q*mp.log(q, 2)
    print(f"Star      b={b}  a={m+1:3}  ebits={float(cost):.7f}  "
          f"G_witness={float(gain):.7f}  finite lower bound ~ {float(certified):.6f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization to enable all checks")
    for spectrum in ([1, 1], [1, 31], [1, 4, 49], [1, 1, 3, 100]):
        check_clifford(spectrum)
    for b in (4, 8, 12, 32, 64):
        check_star(b)
