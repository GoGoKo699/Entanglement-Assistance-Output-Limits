"""Finite tests of the affine correction and the BKM and mixed-metric cross terms.
These tests use feasible measurements directly. No SDP solver is required.
"""
import numpy as np
from check_pairs import adj, iso, check_eq, check_le, entropy, bkm, divergence

rng = np.random.default_rng(43167)


def random_state(b, rank):
    u = iso(b, rank)
    p = rng.dirichlet(np.ones(rank))
    return (u*p) @ adj(u)


def check_measurement(xs, effects):
    # A convex hull of finitely many matrices is the output set of a cq channel.
    # Any faithful center in the hull works with the radius it certifies.
    center = np.mean(xs, axis=0)
    r = np.linalg.matrix_rank((xs-center).reshape(len(xs), -1), tol=1e-11)
    eta = max(divergence(x, center) for x in xs)
    b = len(center)
    check_eq(np.linalg.norm(sum(effects)-np.eye(b)), 0, 'POVM')
    p = np.einsum('kij,lji->lk', effects, xs).real
    q = p.mean(axis=0)
    m = p.max(axis=0)
    assert (q > 0).all() and (p.min() > -1e-12)
    dm = m*np.log(m/q)-m+q
    h = m-q
    w2 = np.divide(dm, h**2, out=1/(2*q), where=h > 1e-11)
    mat = (p-q)*np.sqrt(np.maximum(w2, 0))
    _, s, V = np.linalg.svd(mat, full_matrices=False)
    proj = np.sum(V[s > 1e-10]**2, axis=0)
    check_le(proj.sum(), r, 'span')
    check_le((mat*mat).sum(axis=1).max(), eta, 'DPI')
    check_le(np.max(dm-eta*proj), 0, 'coordinate envelope')
    check_le(np.maximum(m-2*q, 0).sum(), .8*r*eta, 'dual inequality')


def check_trace(mixed):
    # A noncommuting F tests the sign and normalization of the cross term.
    k, b = 4, 7
    p = rng.dirichlet(np.ones(k))
    state = iso(b*3, k).reshape(b, 3, k)*np.sqrt(p)
    w = np.einsum('bei,cej->ibjc', state, state.conj()).reshape(k*b, k*b)
    y = np.trace(w.reshape(k, b, k, b), axis1=0, axis2=2)
    sigma = random_state(b, b)
    f = .07*random_state(b, 3)
    tau = sigma+f
    mu, U = np.linalg.eigh(tau)
    s = adj(U) @ f @ U
    da = mu[:, None]-mu[None, :]
    dh = np.log(mu[:, None]/mu[None, :])
    weights = np.divide(dh, da, out=np.diag(1/mu), where=da != 0)
    if mixed:
        weights = (weights+2/(mu[:, None]+mu[None, :]))/2
    grad = U @ (s*weights) @ adj(U)
    ref = np.kron(np.diag(p), tau)
    orig = bkm(ref, w-np.kron(np.diag(p), sigma), mixed=mixed)
    shifted = bkm(ref, w-ref, mixed=mixed)
    check_eq(shifted, orig+bkm(tau, f, mixed=mixed)+2*np.trace((sigma-y) @ grad).real, 'cross term')
    check_le(shifted, orig+2*np.trace(f).real-bkm(tau, f, mixed=mixed), 'trace bound')
    check_le(entropy(np.diag(p))+entropy(y)-entropy(w), shifted, 'mutual information')


if __name__ == '__main__':
    count = 0
    for b, k in [(4, 3), (9, 4), (18, 3), (27, 6)]:
        for trial in range(5):
            xs = np.array([random_state(b, b if j == 0 else 1) for j in range(k)])
            obs = iso(b+5, b)
            check_measurement(xs, np.einsum('xi,xj->xij', obs.conj(), obs))
            _, U = np.linalg.eigh(xs[-1])
            check_measurement(xs, np.einsum('ix,jx->xij', U, U.conj()))
            count += 2
    for mixed in (False, True):
        for _ in range(25):
            check_trace(mixed)
    print(f'PASS: {count} affine projection tests and 50 noncommuting corrections')
