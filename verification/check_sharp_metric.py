"""Deterministic checks of the entropy bound and its complete amplification.

All logarithms are natural.  Q is diagonal in its own eigenbasis and need not
have trace one.  BKM and SLD denote quadratic forms, not their square roots.
The finite checks include negative controls for the proposed sharp constant.
"""

import mpmath as mp
import numpy as np


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def h(u, v):
    """High-precision logarithmic divided difference, including coincidence."""
    hi, lo = max(u, v), min(u, v)
    return 1 / u if u == v else mp.log1p((hi - lo) / lo) / (hi - lo)


def check_scalar():
    # Use odds to avoid evaluating q by a subtraction near p=1. Homogeneity
    # lets us take v=1. Reciprocal pairs include many cases with pu=qv.
    small = [mp.mpf(x) for x in ("1e-150", "1e-35", "1e-8", ".01", ".2", ".7")]
    small += [1 - mp.mpf(x) for x in ("1e-8", "1e-20", "1e-35")]
    grid = small + [mp.mpf(1)] + [1 / x for x in small]
    for odds in grid:
        p, q = odds / (1 + odds), 1 / (1 + odds)
        for u in grid:
            ratio = p * q * (h(p * u, q) + 2 / (p * u + q)) / h(u, mp.mpf(1))
            require(0 < ratio <= 1 + mp.mpf("1e-85"), (odds, u, ratio))
            if odds == u == 1:
                require(ratio == 1, "scalar equality")
    print(f"PASS: {len(grid)**2} high-precision Schmidt weight comparisons")


def pure_qubit(e, s):
    # Q=diag(e,1-e), P=|v><v| with v=(sqrt(s),i sqrt(1-s)).
    divergence = -s * mp.log(e) - (1 - s) * mp.log1p(-e)
    diagonal = (s - e)**2 / (e * (1 - e))
    bkm = diagonal + 2 * s * (1 - s) * h(e, 1 - e)
    sld = diagonal + 4 * s * (1 - s)
    return divergence, bkm, sld


def check_sharpness():
    # A convex weighting c BKM + (1-c) SLD is more generous for c<1/2
    # than reducing the BKM coefficient while freezing the SLD one at 1/2.
    # Even the more generous version must fail. No rounded floats here.
    c = mp.mpf("0.499999999999")
    for exponent in (2, 4, 8, 16, 32, 48):
        e = mp.mpf(10)**(-exponent)
        d, bkm, sld = pure_qubit(e, e * mp.sqrt(e))
        require(bkm > sld and d <= (bkm + sld) / 2, (exponent, d, bkm, sld))
    require(d > c * bkm + (1 - c) * sld, "smaller convex BKM weight survived")
    require(d > c * (bkm + sld), "smaller common coefficient survived")
    gap = mp.mpf(".5") - (d - sld) / (bkm - sld)
    require(0 < gap < mp.mpf("1e-24"), gap)
    print(f"PASS: noncommuting pure qubits reject {c}, limiting weight gap {mp.nstr(gap, 5)}")


def check_resolvent():
    # Independently integrate the log-determinant identity and the upper
    # layer integral for a rank-one P with [P,Q] != 0.  det(P+zI)=z(z+1).
    e, s = mp.mpf(".11"), mp.mpf(".023")
    d, bkm, sld = pure_qubit(e, s)

    def integrand(z):
        den = (z + e) * (z + 1 - e)
        logdet = mp.log(z * (z + 1) / den) if z < 1 else mp.log1p(-e * (1 - e) / den)
        return (s - e) * (1 - 2 * e) / den - logdet

    def layer(t):
        # (1-t)Q-P has trace -t and determinant -(1-t)w. Rationalize
        # its positive eigenvalue before multiplying by t/(1-t).
        w = e * (1 - s) + (1 - e) * s - (1 - t) * e * (1 - e)
        return 2 * t * w / (t + mp.sqrt(t*t + 4 * (1 - t) * w))

    integral = mp.quad(integrand, [0, 1, mp.inf])
    remainder_bound = mp.quad(layer, [0, 1])
    require(abs(integral - d) < mp.mpf("1e-45"), "log-determinant integral")
    require(0 < d - bkm / 2 <= remainder_bound <= sld / 2, "layer bound")
    print("PASS: singular endpoint log-determinant and positive-part integrals")


def kernel(q):
    # Evaluate equal arguments exactly and avoid subtracting nearly equal logs.
    hi = np.maximum.outer(q, q)
    lo = np.minimum.outer(q, q)
    return np.divide(np.log1p((hi - lo) / lo), hi - lo, out=1 / lo, where=hi != lo)


def forms(q, x):
    squared = np.abs(x)**2
    return np.sum(kernel(q) * squared), np.sum(2 * squared / np.add.outer(q, q))


def gaussian(rng, shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def check_matrices(rng):
    count = 0
    for n in (2, 3, 5, 8):
        for rank in sorted({0, 1, n - 1, n}):
            for case in range(12):
                q = np.exp(rng.uniform(-8, 2, n))
                if case % 3 == 0:
                    q[:2] = q[0]
                lam = np.exp(rng.uniform(-7, 1, rank))
                if case % 2 and rank:
                    q /= q.sum()
                    lam /= lam.sum()
                u = np.linalg.qr(gaussian(rng, (n, n)))[0][:, :rank]
                p = (u * lam) @ u.conj().T
                # The nonzero eigenvalues are known, avoiding a numerical log
                # of a spurious tiny eigenvalue at a singular endpoint.
                d = lam @ np.log(lam) - p.diagonal().real @ np.log(q) + q.sum() - lam.sum()
                bkm, sld = forms(q, p - np.diag(q))
                tol = 5e-12 * max(q.sum(), lam.sum(), bkm)
                require(-tol <= d <= (bkm + sld) / 2 + tol, (n, rank, case, d, bkm, sld))
                if not rank:
                    np.testing.assert_allclose([bkm, sld], d, rtol=1e-13)
                count += 1
    print(f"PASS: {count} extended entropy bounds including unequal traces and zero P")


def output_basis(mu):
    # Diagonal part via a weighted QR. Each off-diagonal unit is paired
    # with its adjoint to give two Hermitian directions.
    b = len(mu)
    raw = np.vstack((np.eye(b - 1), -np.ones(b - 1)))
    root = np.sqrt(mu)[:, None]
    diagonals = root * np.linalg.qr(raw / root)[0]
    basis = [np.diag(v) for v in diagonals.T]
    weights = kernel(mu)
    for j in range(b):
        for k in range(j):
            unit = np.zeros((b, b))
            unit[j, k] = 1 / np.sqrt(2 * weights[j, k])
            basis.extend([unit + unit.T, 1j * (unit - unit.T)])
    return np.array(basis)


def joint_forms(p, mu, operators, basis):
    root = np.diag(np.sqrt(p))
    x = sum(np.kron(root @ z.T @ root, v) for z, v in zip(operators, basis))
    return forms(np.kron(p, mu), x)


def check_directed_pair():
    # X and Y in the last two coordinates make a single directed transition.
    # Dropping the Schmidt transpose reverses it and fails this check.
    operators = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]])]
    p = np.array([0.9, 0.1])
    mu = np.array([1e-6, 1 - 1e-6])
    bkm, sld = joint_forms(p, mu, operators, output_basis(mu)[-2:])
    with mp.workdps(60):
        u, v = map(mp.mpf, mu.tolist())
        a, b = map(mp.mpf, p.tolist())
        scale = 4 * a * b / h(u, v)
        expected = [float(scale * h(a * u, b * v)), float(2 * scale / (a * u + b * v))]
    np.testing.assert_allclose([bkm, sld], expected, rtol=1e-13)
    require((bkm + sld) / 2 < 2 < bkm, "BKM alone should exceed the second moment")
    print("PASS: directed qubit transition distinguishes the mixed metric from BKM alone")


def check_amplification(rng):
    count = 0
    for a, b in ((2, 2), (5, 3), (8, 4)):
        for rank in sorted({1, a - 1, a}):
            for case in range(8):
                p = np.exp(rng.uniform(-10, 0, rank))
                mu = np.exp(rng.uniform(-9, 0, b))
                if case == 0:
                    p[:] = mu[:] = 1
                p /= p.sum()
                mu /= mu.sum()
                basis = output_basis(mu)
                r = len(basis) if case % 2 == 0 else 2
                mix = np.linalg.qr(rng.normal(size=(len(basis), r)))[0]
                f = np.einsum("ij,ist->jst", mix, basis)
                gram = np.einsum("ist,jst,st->ij", f.conj(), f, kernel(mu))
                np.testing.assert_allclose(gram, np.eye(r), atol=1e-12, rtol=0)
                np.testing.assert_allclose(np.trace(f, axis1=1, axis2=2), 0, atol=1e-12)
                g = gaussian(rng, (r, a, a))
                h_full = (g + g.conj().transpose(0, 2, 1)) / 2
                u = np.linalg.qr(gaussian(rng, (a, rank)))[0]
                h_small = u.conj().T @ h_full @ u
                bkm, sld = joint_forms(p, mu, h_small, f)
                metric = (bkm + sld) / 2
                compressed = np.sum(p * np.abs(h_small)**2)
                full = np.sum(p * np.abs(h_full @ u)**2)
                cap = np.sum(np.max(np.abs(np.linalg.eigvalsh(h_full)), axis=1)**2)
                steps = [metric, compressed, full, cap]
                require(np.all(np.diff(steps) >= -2e-11 * cap), (a, b, rank, case, steps))
                if rank < a:
                    require(compressed < full, "strict support compression")
                if case == 0:
                    np.testing.assert_allclose(metric, compressed, rtol=1e-12)
                count += 1
    print(f"PASS: {count} amplified metrics in rotated BKM-orthonormal output bases")


if __name__ == "__main__":
    with mp.workdps(130):
        check_scalar()
        check_sharpness()
    with mp.workdps(60):
        check_resolvent()
    random = np.random.default_rng(20261219)
    check_matrices(random)
    check_directed_pair()
    check_amplification(random)
