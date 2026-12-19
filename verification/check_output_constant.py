"""Finite checks for the global output estimate and the leading examples."""
import numpy as np

from check_spectra import kernel


def check_le(left, right, label):
    left, right = np.broadcast_arrays(left, right)
    tol = 2e-12 * (1 + np.abs(right))
    if not np.all(left <= right + tol):
        raise AssertionError((label, np.max(left - right)))


def check_state(sigma, eigenvalues, vectors):
    """Check the Gibbs test at D(x||sigma) and the new shift at weak signal."""
    x = (vectors * eigenvalues) @ vectors.conj().T
    p = x.diagonal().real
    eta = eigenvalues @ np.log(eigenvalues) - p @ np.log(sigma)
    i, j = np.triu_indices(len(sigma), 1)
    u, v, z = sigma[i], sigma[j], np.abs(x[i, j])
    mean = 1 / kernel(u, v)
    y = z / mean
    lam = np.arcsinh(y)
    w = np.log(u / v) / 2
    delta = np.sqrt(u*v) * (np.cosh(np.hypot(w, lam)) - np.cosh(w))
    check_le(delta, mean * (np.cosh(lam) - 1), "hyperbolic comparison")
    check_le(2 * (lam*z - delta), eta, "Gibbs test")
    check_le(2 * mean * (np.hypot(1, y) - 1), eta, "inverse estimate")
    check_le(z**2, eta * mean + eta**2 / 4, "off-diagonal")

    # Convexity certifies radius t*eta for the mixture. Use a sufficiently
    # small t to test both binary outcomes even with very skewed references.
    t = min(.5, .8 / ((len(sigma) + 1) * eta))
    radius = t * eta
    k = radius / 3
    c = 1 - 2*k
    tau = c*sigma + k
    delta = t * (p - sigma)
    midpoint = sigma + delta/3
    check_le(delta**2, 2*radius*midpoint*(1-midpoint), "binary Jensen")
    square = (sigma + delta - tau)**2
    first = 2*radius*sigma*(1-sigma) + k*k*(1-2*sigma)**2
    check_le(square, first - 2*radius*delta**2/9, "diagonal")
    check_le(first, 2*radius*tau*(1-tau), "both diagonal outcomes")
    shifted = 1 / kernel(tau[i], tau[j])
    check_le((t*z)**2, radius * (mean + radius/4), "mixed output")
    check_le(c*(mean+radius/4), shifted, "shifted mean")

    # J_sigma(x) = 1 + J_sigma(x - sigma), for normalized states.
    a, b = sigma[:, None], sigma[None, :]
    gram = (kernel(a, b) + 2 / (a + b)) / 2
    total = np.sum(gram * np.abs(x)**2)
    pieces = np.abs(vectors)**2 * eigenvalues
    diagonal = np.sum(pieces * (gram @ pieces))
    check_le(1 + eta, diagonal, "rank-one Gram bound")
    check_le(diagonal, total, "positive cross terms")
    check_le(eta, np.log(total), "normalized logarithmic bound")
    return len(z)


def check_geometric(b):
    # Group the pairs by distance. Use log ratios to avoid underflow in
    # the smallest eigenvalues of the normalized geometric spectrum.
    m = b * (b - 1) // 2
    p, q = 1 - 1/b, 1/(b*m)
    distance = np.arange(1, b)
    log_x = -distance * np.log(b)**2
    log_z = np.log(p/q)
    assert np.all(log_z + log_x < 0)
    terms = 4*p * np.expm1(log_x) / np.expm1(log_x + log_z) * (1 + log_z/log_x)
    score = terms @ (b - distance)
    certified = score * (1 - 1/b) / (1 + 1/b)
    check_le(4*m*p * (1 - 3/np.log(b)) * (1 - 1/b)/(1 + 1/b),
             certified, "finite strength lower bound")
    check_le(score, 4*m, "pair supremum")
    return certified / b**2


if __name__ == "__main__":
    rng = np.random.default_rng(485225)
    pairs = count = 0
    for b in (2, 3, 5, 10, 16):
        for rank in sorted({1, b//2, b}):
            for trial in range(24):
                sigma = np.exp(rng.uniform(-16, 0, b))
                if trial % 4 == 0:
                    sigma[:] = 1
                sigma /= sigma.sum()
                eigenvalues = rng.dirichlet(np.ones(rank))
                shape = (b, rank)
                vectors = np.linalg.qr(rng.normal(size=shape)
                                       + 1j*rng.normal(size=shape))[0]
                pairs += check_state(sigma, eigenvalues, vectors)
                count += 1
    print(f"PASS: {count} states, {pairs} two-level tests and mixed Gram bounds")
    samples = [check_geometric(b) for b in (32, 64, 128, 512, 4096, 65536)]
    assert np.all(np.diff(samples) > 0) and samples[-1] > 1.99
    print("PASS: geometric spectra at six sizes including b = 65536")
