"""Numerical checks for the Schmidt-pair capacity bound. Run with Python and NumPy.

All entropies are in nats.  Every lower bound on the one-use Holevo
quantity in this test is evaluated on an explicit input ensemble.
The test is a consistency check, not a proof or a capacity optimizer.
"""
from itertools import combinations
import numpy as np

RNG = np.random.default_rng(118023)
TOL = 3e-9


def adj(x):
    return x.conj().T


def herm(x):
    return (x + adj(x)) / 2


def iso(n, k):
    z = RNG.standard_normal((n, k)) + 1j * RNG.standard_normal((n, k))
    return np.linalg.qr(z, mode="reduced")[0]


def check_le(lhs, rhs, label):
    if not (np.isfinite(lhs) and np.isfinite(rhs) and
            lhs <= rhs + TOL * (1 + abs(rhs))):
        raise AssertionError(f"{label}: {lhs:.13g} > {rhs:.13g}")


def check_eq(lhs, rhs, label):
    check_le(abs(lhs - rhs), 0, label)


def entropy(x):
    w = np.linalg.eigvalsh(herm(x))
    check_le(0, w.min(), "state positivity")
    w = w[w > 0]
    return -np.dot(w, np.log(w))


def in_support(x, tau):
    vals, u = np.linalg.eigh(herm(tau))
    check_le(0, vals.min(), "reference positivity")
    keep = vals > 1e-13 * vals.max()
    vals, u = vals[keep], u[:, keep]
    y = adj(u) @ x @ u
    check_le(np.linalg.norm(x - u @ y @ adj(u)), 0, "support containment")
    return vals, y


def divergence(x, tau):
    vals, y = in_support(x, tau)
    return -entropy(x) - np.dot(y.diagonal().real, np.log(vals))


def bkm(tau, x, *, mixed=False):
    w, z = in_support(x, tau)
    lo = np.minimum.outer(w, w)
    hi = np.maximum.outer(w, w)
    v = (hi - lo) / lo
    weights = np.divide(np.log1p(v), v, out=np.ones_like(v), where=v > 0) / lo
    if mixed:
        weights = (weights + 2/(lo+hi))/2
    return np.sum(weights * np.abs(z)**2)


def binary(m, z):
    """Holevo information for equiprobable outputs m+z and m-z."""
    j = entropy(m) - (entropy(m + z) + entropy(m - z)) / 2
    check_le(bkm(m, z), 2*j, "symmetric BKM inequality")
    return j


def trial(kraus, p):
    # A random Schmidt basis, including k smaller than the input dimension.
    _, b, a = kraus.shape
    k = len(p)
    basis = iso(a, k)
    v = kraus @ basis
    block = np.einsum("ebi,ecj->ijbc", v, v.conj())
    out = block[np.arange(k), np.arange(k)]
    mean = np.einsum("i,ibc->bc", p, out)
    amp = np.sqrt(p)[None, None, :] * v
    pure_rows = amp.transpose(0, 2, 1).reshape(len(v), k*b)
    omega = pure_rows.T @ pure_rows.conj()
    delta = np.zeros_like(omega)
    for i in range(k):
        sel = slice(i*b, (i+1)*b)
        delta[sel, sel] = p[i]*out[i]
    ref = np.diag(p)
    info = entropy(ref) + entropy(mean) - entropy(omega)
    basis_holevo = entropy(mean) - np.dot(p, [entropy(x) for x in out])
    coherence = divergence(omega, delta)
    whole = bkm(delta, omega - delta)
    check_eq(info, basis_holevo + coherence, "dephasing split")
    check_le(coherence, whole, "global BKM inequality")
    pair_sum = 0.0
    weight_sum = 0.0
    chi_lower = max(basis_holevo, 0.0)
    for i, j in combinations(range(k), 2):
        weight = p[i] + p[j]
        q = p[[i, j]] / weight
        ix = np.r_[i*b:(i+1)*b, j*b:(j+1)*b]
        w = omega[np.ix_(ix, ix)] / weight
        d = delta[np.ix_(ix, ix)] / weight
        pair_k = bkm(d, w - d)
        pair_d = divergence(w, d)
        check_eq(binary(d, w-d), pair_d, "pair phase-flip identity")
        check_le(pair_k, 2*pair_d, "pair BKM lower bound")
        pair_sum += weight*pair_k
        weight_sum += weight
        x = block[i, j]
        m = (out[i] + out[j])/2
        # Inputs are the two basis states, and their real and imaginary
        # equal superpositions with both signs.
        z = (out[i] - out[j])/2
        witness = max(binary(m, z), binary(m, herm(x)),
                      binary(m, herm(1j*x)), 0.0)
        chi_lower = max(chi_lower, witness)
        check_le(bkm(m, x), 4*witness, "phase ensembles")
        product = np.kron(np.diag(q), m)
        pair_info = entropy(np.diag(q)) + entropy(q[0]*out[i] + q[1]*out[j]) - entropy(w)
        pair_upper = bkm(product, w - product)
        check_le(pair_d, pair_info, "pair coherence versus mutual information")
        check_le(pair_info, pair_upper, "pair product-reference upper bound")
        check_le(pair_upper, (2 + 8*max(q))*witness, "pair block estimate")
        mixed = bkm(product, w - product, mixed=True)
        check_le(pair_info, mixed, "pair averaged metric")
        check_le(mixed, bkm(m,z) + bkm(m,x), "combined off-diagonal weight")
        check_le(mixed, 6*witness, "pair information")
        check_le(pair_k, 12*witness, "pair constant")
    check_eq(weight_sum, k - 1, "pair weight sum")
    check_eq(pair_sum, whole, "pair BKM decomposition")
    check_le(info, (1 + 12*(k-1))*chi_lower, "final bound")
    return k*(k-1)//2


def main():
    trials = pairs = 0
    # (input, output, environment, Schmidt rank). Environment 1 gives
    # isometries. Several other cases have singular conditional outputs.
    for a, b, e, k in [(2, 2, 1, 2), (2, 31, 16, 2), (3, 17, 2, 3),
                       (4, 6, 1, 4), (5, 2, 7, 5), (7, 4, 5, 4),
                       (6, 3, 4, 1), (4, 13, 14, 4)]:
        for repeat in range(4):
            kraus = iso(e*b, a).reshape(e, b, a)
            if repeat == 0:
                p = np.ones(k)
            elif repeat == 1:
                p = np.geomspace(1, 1e-4, k)
            else:
                p = RNG.uniform(0.01, 1, k)
            pairs += trial(kraus, p/p.sum())
            trials += 1
    # An exactly constant channel with a rank-one output.
    kraus = np.zeros((3, 9, 3), dtype=complex)
    kraus[:, 0, :] = np.eye(3)
    pairs += trial(kraus, np.array([0.55, 0.4, 0.05]))
    trials += 1
    print(f"PASS: {trials} channel/input tests, {pairs} normalized Schmidt pairs")


if __name__ == "__main__":
    main()
