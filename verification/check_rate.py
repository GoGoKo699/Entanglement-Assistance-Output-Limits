"""Finite checks of the logarithmic output bound in nats.

Both channel families have analytic Holevo radii. Purifications test individual
mutual informations, with exact assisted optima for the depolarizing family.
The scalar tests illustrate implications of the bound at higher precision.
"""
import mpmath as mp
import numpy as np


def entropy(state):
    eigen = np.linalg.eigvalsh(state)
    assert eigen.min() >= -1e-13
    positive = eigen[eigen > 0]
    return -positive @ np.log(positive)


def kernel(q):
    """Divided differences of log, including equal arguments."""
    gap = np.abs(np.subtract.outer(q, q))
    lo = np.minimum.outer(q, q)
    return np.divide(np.log1p(gap / lo), gap, out=1 / lo, where=gap > 0)


def metric(q, matrix):
    weights = kernel(q) / 2 + 1 / np.add.outer(q, q)
    return np.sum(weights * np.abs(matrix)**2)


def check_levels(output, u, eta):
    k = eta / 3
    c = 1 - 2*k
    tau = c*u + k
    p = output.diagonal().real
    first = 2*eta*u*(1-u) + k*k*(1-2*u)**2
    assert np.all((p-tau)**2 <= first + 1e-13)
    assert np.all(first <= 2*eta*tau*(1-tau) + 1e-13)
    ij = np.triu_indices(len(u), 1)
    budget = 1/kernel(u)[ij] + eta/4
    assert np.all(np.abs(output[ij])**2 <= eta*budget + 1e-13)
    assert np.all(c*budget <= 1/kernel(tau)[ij] + 1e-13)


def check_joint(omega, p, sigma, eta):
    """Compute the two marginals before removing unused dimensions."""
    n, m = len(p), len(sigma)
    blocks = omega.reshape(n, m, n, m)
    ref = np.trace(blocks, axis1=1, axis2=3)
    out = np.trace(blocks, axis1=0, axis2=2)
    np.testing.assert_allclose(ref, np.diag(p), atol=1e-13, rtol=0)
    info = entropy(ref) + entropy(out) - entropy(omega)
    active = sigma > 0
    b = int(active.sum())
    A = b**2 - 1
    bound = 2*np.log1p(A*eta)
    assert -2e-12 <= info <= bound + 2e-12
    if b == 1 or eta >= 1/(b+1):
        assert info <= 2*np.log(b) + 2e-12
        assert 2*np.log(b) <= bound + 2e-12
        return info

    # Shift only the effective output space. Zero Schmidt weights stay zero.
    c, d = 1 - 2*eta/3, (b-2)*eta/3
    tau = c*sigma + active*(eta/3)
    q = np.kron(p, tau)
    keep = q > 0
    assert keep.sum() == b * np.count_nonzero(p)
    assert np.linalg.norm(omega[~keep]) < 1e-13
    state, q = omega[np.ix_(keep, keep)], q[keep]
    mass = q.sum()
    norm = q / mass
    raw = metric(q, state - np.diag(q))
    scaled = metric(norm, state - np.diag(norm))
    div = -entropy(state) - state.diagonal().real @ np.log(norm)
    penalty = -entropy(out) - out.diagonal().real[active] @ np.log(tau[active] / mass)
    np.testing.assert_allclose([mass, div, 1 + scaled],
                               [1 + d, info + penalty, (1 + d) * (1 - d + raw)],
                               rtol=2e-12, atol=2e-13)
    diagonal = 2*eta*(b-mass)
    off_diagonal = 2*eta*b*(b-1)/c
    assert raw <= diagonal + off_diagonal + 2e-12
    assert diagonal + off_diagonal <= 2*A*eta/c + 2e-12
    assert (1+d)/c <= 1 + A*eta/2 + 1e-13
    chain = [info, div, np.log1p(scaled), np.log1p(2*A*eta*(1+d)/c - d*d),
             bound, 2*np.log1p(b*b*eta)]
    assert np.all(np.diff(chain) >= -2e-12), chain
    return info


def check_coherence():
    """For qubit input X the output diagonal is sigma and entry 01 is g X_01.

    The four effects v v* / 4 with v = (1,z) prepare states with entry 01
    equal to g conj(z). Positivity follows from g² <= sigma_0 sigma_1.
    Every input satisfies |X_01| <= 1/2. Entropy of the only varying 2x2
    block decreases with this modulus, so D(output || sigma) is largest at
    1/2. Two opposite balanced inputs attain that radius with mean sigma.
    Thus we have chi exactly, and C = chi by entanglement breaking.
    """
    rng = np.random.default_rng(9107)
    count = 0
    for weights in ([1, 5], [2, 31, 1], [1, 1000, 3, 5]):
        sigma = np.r_[weights, 0.] / sum(weights)  # unused output level
        for strength in (.2, .7, 1.):
            g = strength * np.sqrt(sigma[0]*sigma[1])
            edge = np.diag(sigma)
            edge[0, 1] = edge[1, 0] = g / 2
            eta = entropy(np.diag(sigma)) - entropy(edge)
            assert 0 < eta < 1/len(sigma)
            check_levels(edge[:-1, :-1], sigma[:-1], eta)
            for r in (1., .999, .71, .5):
                p = np.array([r, 1-r, 0.])  # unused reference level
                basis = np.linalg.qr(rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)))[0]
                psi = np.sqrt(p[:, None]) * np.vstack((basis, [0, 0]))
                omega = np.zeros((3*len(sigma),)*2, complex)
                for z in (1, -1, 1j, -1j):
                    v = psi @ np.array([1, z]).conj() / 2
                    prep = np.diag(sigma.astype(complex))
                    prep[0, 1], prep[1, 0] = g*np.conj(z), g*z
                    omega += np.kron(np.outer(v, v.conj()), prep)
                q = np.diag(np.kron(p, sigma))
                # Independently apply the formula for the channel on entry 01.
                transition = np.zeros_like(edge)
                transition[0, 1] = g
                change = np.kron(np.outer(psi[:, 0], psi[:, 1].conj()), transition)
                np.testing.assert_allclose(omega, q + change + change.conj().T, atol=1e-13)
                assert np.linalg.norm(omega @ q - q @ omega) > 1e-9
                check_joint(omega, p, sigma, eta)
                count += 1
    print(f"PASS: {count} noncommuting joint states with exact radii and padded supports")


def check_depolarizing():
    # A uniform orthogonal alphabet attains the common pure-output radius.
    # The normalized Choi state attains the assisted optimum by covariance.
    for b in (2, 3, 6):
        uniform = np.ones(b) / b
        vector = np.eye(b).ravel() / np.sqrt(b)
        for t in (-1/(b*b-1), 0., .12, 1.):
            omega = (1-t)*np.eye(b*b)/(b*b) + t*np.outer(vector, vector)
            edge = np.diag((1-t)*uniform + t*np.eye(b)[0])
            eta = np.log(b) - entropy(edge) if t else 0.
            if eta < 1/(b+1):
                check_levels(edge, uniform, eta)
            info = check_joint(omega, uniform, uniform, eta)
            spectrum = (1-t)*np.ones(b*b)/(b*b)
            spectrum[0] += t
            np.testing.assert_allclose(info, 2*np.log(b)-entropy(np.diag(spectrum)), atol=1e-13)
    check_joint(np.diag([.7, 0, .3, 0]), np.array([.7, .3]), np.array([1., 0.]), 0.)
    print("PASS: 12 depolarizing optima and a rank-one replacer")


def check_profile():
    # r = chi/C and y = b² C are scalar parameters. Check the switch to
    # 2 log b on both sides of its threshold, including near-coincidence.
    count = 0
    tiny = mp.mpf("1e-40")
    for b in (2, 3, 1000, 10**26):
        A = b*b - 1
        threshold = mp.mpf(1)/(b+1)
        for r in (mp.mpf(".7"), mp.mpf(1)):
            slope = 2*r*A/(b*b)
            previous = slope
            for eta in (tiny/(b*b), mp.mpf(".01")/(b*b), mp.mpf(".1")/(b*b),
                        threshold*(1-tiny), threshold, threshold*(1+tiny)):
                bound = 2*mp.log1p(A*eta)
                if eta < threshold:
                    c, d = 1-2*eta/3, (b-2)*eta/3
                    normalized = mp.log1p(2*A*eta*(1+d)/c - d*d)
                    assert normalized < bound < 2*mp.log(b)
                else:
                    assert 2*mp.log(b) <= bound
                y = b*b*eta/r
                assert bound < 2*mp.log1p(b*b*eta) <= 2*mp.log1p(y)
                assert 0 < bound/y < previous
                previous = bound/y
                # Using the upper bound for C_E gives the smallest deficit
                # allowed by this bound. Larger deficits weaken the test.
                delta = 2 - bound/y
                assert delta >= y/(1+y)
                if delta < 1:
                    assert y <= delta/(1-delta)
                if y < 2*tiny:
                    assert 0 < slope - bound/y < y
                count += 1
    print(f"PASS: {count} rate, threshold and deficit tests at {mp.mp.dps} digits")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization to enable all checks")
    check_coherence()
    check_depolarizing()
    with mp.workdps(120):
        check_profile()
