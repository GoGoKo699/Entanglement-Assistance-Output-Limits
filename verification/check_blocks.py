"""Finite block tests for the conditioning argument and entropy bounds.

T_t is the qubit depolarizing channel. Its t0 = 1/3 endpoint has a rank-one
measure-and-prepare realization in the Pauli bases. Ensembles here have one
letter, so the reference-output divergence difference is mutual information.
The large-block and dimension-asymptotic statements use analytic proofs.
"""
from itertools import product, combinations
import numpy as np
from check_pairs import adj, herm, entropy, check_le, check_eq
from check_spectra import X, Y, Z, I, tensor, kernel

rng = np.random.default_rng(51903)
pauli = [X, Y, Z]
bra = np.vstack([np.linalg.eigh(A)[1].conj().T for A in pauli])/np.sqrt(3)
ln2 = np.log(2)


def sample(k, rank):
    z = rng.normal(size=(k, rank))+1j*rng.normal(size=(k, rank))
    rho = z @ adj(z)
    return rho/np.trace(rho).real


def root(rho):
    w, u = np.linalg.eigh(herm(rho))
    return (u*np.sqrt(np.maximum(w, 0))) @ adj(u)


def apply(rho, op):
    # Local linear action by conjugation.
    return op @ rho @ adj(op)


def operators(n, i):
    return [tensor([I]*i+[a]+[I]*(n-i-1)) for a in pauli]


def retain(state, dims, axes):
    rest = [x for x in range(len(dims)) if x not in axes]
    idx = list(axes)+rest
    k = int(np.prod([dims[x] for x in axes]))
    m = len(state)//k
    state = state.reshape(dims+dims).transpose(idx+[len(dims)+j for j in idx])
    return np.trace(state.reshape(k, m, k, m), axis1=1, axis2=3)


def process(state, n, sites, t):
    dims = [len(state)//(2**n)]+[2]*n
    value = state.copy()
    for i in sites:
        axes = [0]+[j+1 for j in range(n) if j != i]
        reduced = retain(value, dims, axes)
        idx = list(range(n+1))
        idx.insert(i+1, idx.pop(-1))
        newdims = [dims[j] for j in axes]+[2]
        base = np.kron(reduced, I/2).reshape(newdims*2).transpose(idx+[j+n+1 for j in idx])
        value = t*value+(1-t)*base.reshape(value.shape)
    return value


def curvature(rho, gens):
    w, u = np.linalg.eigh(herm(rho))
    mask = w > 1e-12
    w, u = w[mask], u[:, mask]
    weight = np.outer(w, w)*kernel(w[:, None], w[None, :])
    return sum((weight*abs(adj(u) @ g @ u)**2).sum() for g in gens)


def trial(n, rank, t):
    d = 2**n
    rho = sample(d, rank)
    # Rows are input indices, columns label the purifying reference.
    vec = root(rho).T.reshape(-1)
    state = np.outer(vec, vec.conj())
    s0 = entropy(rho)
    full = process(state, n, range(n), t)
    exact = s0+n*ln2-entropy(full)
    prev, terms = 0., []
    for i in range(n):
        joint = retain(full, [d]+[2]*n, range(i+2))
        dr = s0+(i+1)*ln2-entropy(joint)
        terms.append(dr-prev)
        prev = dr
    check_eq(sum(terms), exact, 'divergence chain rule')
    upper = np.zeros(n)
    padded = 0.
    reveal = 3*abs(t)
    for mask in product([False, True], repeat=n):
        keep = [i for i in range(n) if not mask[i]]
        m = sum(mask)
        prob = reveal**m*(1-reveal)**(n-m)
        cost = mass = score = 0.
        for outcomes in product(range(6), repeat=m):
            it = iter(outcomes)
            M = tensor([bra[next(it)] if yes else I for yes in mask])
            cond = apply(rho, M)
            w = np.trace(cond).real
            if w < 1e-15:
                continue
            cond /= w
            mass += w
            cost += w*entropy(cond)
            ps = root(cond).T.reshape(-1)
            joint = np.outer(ps, ps.conj())
            for j, i in enumerate(keep):
                q = retain(joint, [2**len(keep)]+[2]*len(keep), [0, j+1])
                local = process(q, 1, [0], t)
                divergence = entropy(cond)+ln2-entropy(local)
                upper[i] += prob*w*divergence/(1-reveal)
                B = curvature(cond, operators(len(keep), j))
                check_le(B, 3, 'site moment')
                check_le(B/(1+3*abs(t)), 2*divergence/t**2, 'local lower')
                check_le(2*divergence/t**2, B/(1-3*abs(t)), 'local upper')
                score += w*B
        check_eq(mass, 1., 'refined measurement')
        check_le(cost, s0, 'conditional entropy budget')
        check_le(score+m, 3*n, 'padded score')
        padded += prob*(score+m)
    check_le(max(np.array(terms)-upper), 0, 'all chain terms after revealing records')
    check_le(2*exact/t**2, (padded-n*reveal)/((1-reveal)*(1-3*abs(t))), 'joint bound')
    # Ordinary output penalty bounds.
    out = retain(full, [d]+[2]*n, list(range(1, n+1)))
    pen = sum(ln2-entropy(retain(out, [2]*n, [j])) for j in range(n))
    check_le(pen, n*ln2-entropy(out), 'penalty')


def clifford_test(r):
    k = r//2
    gammas = [tensor([Z]*i+[s]+[I]*(k-i-1)) for i in range(k) for s in [X, Y]]
    if r%2:
        gammas.append(tensor([Z]*k))
    for rank in (1, 2, 2**k):
        rho = sample(2**k, rank)
        phi = root(rho)
        corr = lambda g: np.trace(phi @ g @ phi @ g).real
        B = curvature(rho, gammas)
        c = np.mean([corr(g) for g in gammas])
        check_le(B/r, c, 'canonical purification')
        pair = np.mean([corr(1j*g @ h) for g, h in combinations(gammas, 2)])
        check_le((r*c*c-1)/(r-1), pair, 'averaged pair correlation')
        for j, g in enumerate(gammas):
            check_le(sum(np.trace(rho @ (1j*g @ h)).real**2 for l, h in enumerate(gammas) if j != l),
                     1, 'bias bound')
        check_le((r//4)/2*max(0, (r*c*c-1)/(r-1)-2/r)**2, entropy(rho), 'Clifford cost')
        f = abs(np.trace(phi))**2/len(phi)
        check_le(f*np.log(len(phi))-ln2, entropy(rho), 'entangled projection test')


if __name__ == '__main__':
    cases = 0
    for n in (2, 3):
        for rank in (1, 2, 2**n):
            for t in (0.04, -0.017):
                trial(n, rank, t)
                cases += 1
    for r in (4, 5, 8, 9, 12, 13):
        clifford_test(r)
    print(f'PASS: {cases} complete block conditioning tests and 18 entropy tests')
