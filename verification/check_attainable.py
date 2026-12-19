"""Small, independent checks on the identities in science/attainable-rates.md, using NumPy."""
from itertools import combinations
import numpy as np

rng = np.random.default_rng(50561219)


def close(a, b):
    np.testing.assert_allclose(a, b, atol=1e-9, rtol=1e-9)


def opnormh(x):
    return np.abs(np.linalg.eigvalsh(x)).max()


def modes(m):
    for j in range(m):
        mask = 1 << j
        c = np.zeros((2**m, 2**m))
        for k in range(2**m):
            if k & mask:
                c[k ^ mask, k] = (-1)**((k & (mask-1)).bit_count())
        yield c


def h(u, v):
    if abs(u-v) <= 1e-10*(u+v):
        return 2/(u+v)
    return np.log(u/v)/(u-v)


def basis(v):
    b = len(v)
    result = []
    for s, d in combinations(range(b), 2):
        e = np.zeros((b, b))
        e[s, d] = 1 / np.sqrt(2*h(v[s], v[d]))
        result += [e+e.T, 1j*(e-e.T)]
    q, _ = np.linalg.qr(np.sqrt(v)[:, None], mode='complete')
    result.extend(np.diag(x*np.sqrt(v)) for x in q.T[1:])
    return np.array(result)


def random_state(n):
    y = rng.normal(size=(n, 2))+1j*rng.normal(size=(n, 2))
    z = y@y.conj().T
    return z/np.trace(z)


def gram(F, v):
    # Direct quadrature of a(u,v)
    x, w = np.polynomial.legendre.leggauss(96)
    t = (x+1)/2
    def a(u, v):
        return ((1-t)*u/((1-t)*u+t*v)**2 @ w)/2
    tab = np.array([[a(vj, vi) for vj in v] for vi in v])
    G = 2*np.einsum('st,ist,jst->ij', tab, F, F.conj())
    close(G.real, np.eye(len(F)))
    assert np.linalg.eigvalsh(G).min() > -1e-12
    return G


def score(Y, W, G):
    return np.einsum('ij,ist,tv,jsv->', G, Y, np.linalg.inv(W), Y.conj()).real


def K_diag(tau, X):
    v, u = np.linalg.eigh(tau)
    m = u.conj().T @ X @ u
    return sum(h(a, b)*abs(m[i, j])**2 for i, a in enumerate(v) for j, b in enumerate(v))


def entropy(z):
    v = np.linalg.eigvalsh(z)
    return -v @ np.log(v)


def run():
    for b in [2, 3]:
        c = list(modes(b*b))
        A = np.block([c[s*b:(s+1)*b] for s in range(b)])
        nsq = opnormh(A@A.T)
        print('flat CAR matrix, b, squared norm, bound', b, nsq, 2*b-1)
        assert nsq <= 2*b-1+1e-9
        v = np.arange(1, b+1)**2
        v = v / v.sum()
        F = basis(v)
        gam = np.array([a+a.T for a in modes(b*b-1)])
        D = F/np.sqrt(v[:, None]*v[None, :])
        norm = opnormh(sum(np.kron(x, a) for x, a in zip(D, gam)))
        bound = (2*np.sqrt(2*b-1)+1)/np.sqrt(v.min())
        print('relative Choi, b, norm, bound', b, norm, bound)
        assert norm <= bound+1e-9
        gram(F, v)
    n = 8
    for q in [.09, .2, .34, .49]:
        v = np.array([q, 1-q])
        s = np.diag(v)
        F = basis(v)
        G = gram(F, v)
        gam = np.array([a+a.T for a in modes(3)])
        p = .73
        H = 1j*gam[0]@gam[1]
        rho = (np.eye(n)+(2*p-1)*H)/n
        e, u = np.linalg.eigh(rho)
        V = sum(np.kron(np.sqrt(e[:, None]*e[None, :])*(u.conj().T@a@u).T, x) for a, x in zip(gam, F))
        expected = 1+4*p*(1-p)*h(p*v[0], (1-p)*v[1])/h(v[0], v[1])
        close(K_diag(np.kron(np.diag(e), s), V), expected)
        t = .025
        alpha = (2*np.sqrt(3)+1)*t/np.sqrt(q)
        assert alpha < 1 and 6*t*t*v[1]/q <= 1-alpha
        Q = np.kron(np.diag(e), s)
        assisted = entropy(Q)-entropy(Q+t*V)
        assert .5*t*t*expected/(1+alpha) <= assisted <= .5*t*t*expected/(1-alpha)
        for _ in range(6):
            # A,C,prior output B, with B from a third channel use
            source = random_state(n**3).reshape(n*n, n, n*n, n)
            state = np.kron(np.einsum('aibi->ab', source), s)
            for a, x in zip(gam, F):
                state += t*np.kron(np.einsum('aibj,ji->ab', source, a), x)
            state = state.reshape(n, n, 2, n, n, 2)
            W = np.einsum('abiabj->ij', state)
            Y = np.einsum('abicbj,kca->kij', state, gam)
            Z = np.einsum('abiadj,kdb->kij', state, gam)
            Yij = np.einsum('abicdj,kca,ldb->klij', state, gam, gam)
            residual = Yij-np.einsum('aij,jk,bkl->abil', Y, np.linalg.inv(W), Z)
            base = score(Y, W, G)
            assert base <= 1+1e-10
            for j in range(3):
                pred = 0
                flagged = 0
                for sign in [-1, 1]:
                    Wflag = (W+sign*Z[j])/2
                    Yflag = (Y+sign*Yij[:, j])/2
                    flagged += score(Yflag, Wflag, G)
                    pred += score(sign*residual[:, j]/2, Wflag, G)
                close(flagged-base, pred)
                assert .5*score(residual[:, j], W, G) <= pred+1e-10 <= 1-base+2e-10
            Wnew = np.kron(W, s)+t*sum(np.kron(z, x) for z, x in zip(Z, F))
            Ynew = np.array([np.kron(y, s)+t*sum(np.kron(z, x) for z, x in zip(row, F)) for y, row in zip(Y, Yij)])
            U = np.array([t*sum(np.kron(z, x) for z, x in zip(row, F)) for row in residual])
            next_score = score(Ynew, Wnew, G)
            close(next_score-base, score(U, Wnew, G))
            assert next_score-base <= 6*t*t*(v[1]/q)/(1-alpha)*(1-base)+1e-10
            total = sum(np.kron(y, x) for y, x in zip(Ynew, F))
            assert K_diag(np.kron(Wnew, s), total) <= next_score+1e-10
    print('PASS: four assisted scores and 24 three-use tests, including flag residuals and the complex Gram bound.')


if __name__ == '__main__':
    run()
