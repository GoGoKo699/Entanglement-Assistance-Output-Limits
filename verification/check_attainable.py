"""Finite checks for the prescribed-rate constructions and conditional bound."""
from itertools import combinations, product

import numpy as np

from check_pairs import bkm, divergence, entropy
from check_spectra import X, Y, Z, kernel, pair_basis

rng = np.random.default_rng(50561219)


def close(a, b):
    np.testing.assert_allclose(a, b, atol=1e-11, rtol=1e-9)


def gaussian(*shape):
    return rng.normal(size=shape) + 1j*rng.normal(size=shape)


def tensor_sum(left, right):
    return sum(np.kron(a, b) for a, b in zip(left, right, strict=True))


def check_binary_equality(b):
    # The transpose-depolarizing channel on a maximally entangled input.
    identity = np.eye(b*b)
    swap = identity.reshape((b,)*4).swapaxes(0, 1).reshape(b*b, b*b)
    joint = (identity + swap)/(b*(b+1))
    outputs = b*np.einsum('aiaj->aij', joint.reshape((b,)*4))
    chi = entropy(outputs.mean(axis=0)) - np.mean([entropy(x) for x in outputs])
    info = 2*np.log(b) - entropy(joint)
    p = np.exp(info)/b
    close(p, 2/(b+1))
    close(chi, p*np.log(b*p) + (1-p)*np.log((1-p)*b/(b-1)))
    assert info**2 < 2*(b-1)*chi


def check_ppt(s, pairs, V, variances, J):
    """Check both relative Choi derivatives in output-first order."""
    b = len(s)
    _, D, d = V.shape
    assert np.linalg.norm(V.imag) > .1
    scale = np.repeat(np.sqrt(s), d+D)
    relative = (J / np.outer(scale, scale)).reshape(b, d+D, b, d+D)
    weights = np.sqrt(s.min()/variances)
    assert weights.max() <= 1
    for transpose in (False, True):
        blocks = np.zeros((b, D, b, d), complex)
        for (i, j), w, v in zip(pairs, weights, V):
            row, col = (i, j) if transpose else (j, i)
            blocks[row, :, col, :] = w*v
        B = blocks.reshape(b*D, b*d)
        norm = np.linalg.norm(B, 2)
        assert norm <= 8*np.sqrt(b)
        H = relative.swapaxes(0, 2) if transpose else relative
        close(H[:, :d, :, d:].reshape(b*d, b*D), np.sqrt(2/s.min())*B.T)
        close(H[:, :d, :, :d], 0)
        close(H[:, d:, :, d:], 0)
        close(np.linalg.eigvalsh(H.reshape(J.shape))[[0, -1]],
              np.array([-1, 1])*np.sqrt(2/s.min())*norm)


def phase_measurement(s, pairs, variances, A, t):
    u = np.array(list(product((1, -1, 1j, -1j), repeat=len(s))))
    z = np.array([u[:, i]*u[:, j].conj() for i, j in pairs]).T
    v = np.repeat(variances, 2)
    y = np.stack((z.real, z.imag), axis=2).reshape(len(u), -1)*np.sqrt(2*v)
    close(y.mean(axis=0), 0)
    close(y.T @ y / len(u), np.diag(v))
    effects = (np.eye(A.shape[1]) + t*np.einsum('xi,iab->xab', y/v, A))/len(u)
    psi = u*np.sqrt(s)
    return effects, psi[:, :, None]*psi[:, None, :].conj()


def gram(F, s):
    # Direct quadrature, with the column eigenvalue first in a(u,v).
    x, w = np.polynomial.legendre.leggauss(96)
    t = (x+1)/2
    u, v = s[None, :, None], s[:, None, None]
    table = ((1-t)*u/((1-t)*u+t*v)**2) @ w
    G = np.einsum('st,ist,jst->ij', table, F, F.conj())
    close(G.real, np.eye(len(F)))
    assert np.linalg.eigvalsh(G).min() > -1e-12
    assert G[0, 1].imag < 0  # The first pair has increasing eigenvalues.
    return G


def score(Y, W, G):
    inverse = np.linalg.pinv(W, hermitian=True)
    return np.einsum('ij,ist,tv,jsv->', G, Y, inverse, Y.conj()).real


def check_support():
    # Trace down to a scalar. The first extension has only right support.
    W = np.diag([1., 0.])
    G = np.ones((1, 1))
    for Y, supported in [(np.array([[1., 0.], [2j, 0.]]), True), (np.eye(2)-W, False)]:
        assert np.allclose(Y @ W, Y) == supported
        mean = np.trace(Y)
        change = score(Y[None], W, G) - abs(mean)**2
        residual = score((Y-mean*W)[None], W, G)
        close([change, residual], [4, 4] if supported else [-1, 1])


def check_three_uses(s, A, F, J, t, alpha, G):
    b, n = len(s), A.shape[1]
    R = s.max()/s.min()
    assert 2*len(A)*t**2*R <= 1-alpha
    # Send the last register of an entangled input. Retain two untouched inputs.
    source = gaussian(n*n, n)
    source /= np.linalg.norm(source)
    channel = J.reshape(b, n, b, n)
    state = np.einsum('ai,sitj,cj->asct', source, channel, source.conj(), optimize=True)
    state = state.reshape(n, n, b, n, n, b)
    obs = np.concatenate(([np.eye(n)], A))
    moments = np.einsum('abicdj,kca,ldb->klij', state, obs, obs, optimize=True)
    W, Y, Z, Yij = moments[0, 0], moments[1:, 0], moments[0, 1:], moments[1:, 1:]
    predictor = Y @ np.linalg.inv(W)
    H = Yij - predictor[:, None] @ Z
    base = score(Y, W, G)
    assert base <= 1+1e-11
    total = 0
    for j in range(len(A)):
        flagged = residual = 0
        for sign in (-1, 1):
            Wflag = (W+sign*Z[j])/2
            Yflag = (Y+sign*Yij[:, j])/2
            close(Yflag - predictor @ Wflag, sign*H[:, j]/2)
            flagged += score(Yflag, Wflag, G)
            residual += score(sign*H[:, j]/2, Wflag, G)
        close(flagged-base, residual)
        cost = score(H[:, j], W, G)
        assert cost/2 <= residual+1e-11 and flagged <= 1+1e-11
        total += cost

    # Send the second input directly and compare with the predicted residuals.
    sent = np.einsum('abicdj,sbud->aiscju', state, channel, optimize=True)
    rows = np.einsum('aicj,kca->kij', sent.reshape(n, b*b, n, b*b), obs)
    Wnew, Ynew = rows[0], rows[1:]
    U = Ynew - np.kron(predictor, np.eye(b)) @ Wnew
    close(U, [t*tensor_sum(row, F) for row in H])
    after = score(Ynew, Wnew, G)
    close(after-base, score(U, Wnew, G))
    assert after-base <= t*t*R*total/(1-alpha)+1e-11 and after <= 1+1e-11
    Q = np.kron(Wnew, np.diag(s))
    signal = tensor_sum(Ynew, F)
    assert bkm(Q, signal) <= after+1e-11
    assert divergence(Q+t*signal, Q) <= t*t/(2*(1-alpha))


def check_signals(s, V, J, A, F, t, alpha):
    b, n = len(s), A.shape[1]
    m, D, d = V.shape
    aux = n//(d+D)
    # Singular values of [V_1 ... V_m] bound its action on every z tensor x.
    singular = np.linalg.svd(np.hstack(V), compute_uv=False)
    kappa = singular[-1]
    assert len(singular) == m*d and kappa > 0 and singular[0] <= 1+1e-12
    y = V[0, :, 0]/np.linalg.norm(V[0, :, 0])
    outputs = []
    for sign in (-1, 1):
        x = np.r_[np.eye(d)[0], sign*y]/np.sqrt(2)
        state = np.kron(np.outer(x, x.conj()), np.eye(aux)/aux)
        outputs.append(np.einsum('aibj,ij->ab', J.reshape(b, n, b, n), state))
    close(np.mean(outputs, axis=0), np.diag(s))
    chi = entropy(np.diag(s)) - np.mean([entropy(x) for x in outputs])
    assert kappa**2/(1+alpha) <= 2*chi/t**2 <= 1/(1-alpha)

    # The rectangular b=3 case includes p*s[0] = q*s[2].
    delta = b**-2 if aux > 1 else .25
    p, q = (1-delta)/d, delta/D
    weights = np.repeat(np.repeat([p, q], [d, D])/aux, aux)
    Q = np.diag(np.kron(s, weights))
    root = np.tile(np.sqrt(weights), b)
    joint = np.outer(root, root)*J
    signal = (joint-Q)/t
    blocks = signal.reshape(b, n, b, n)
    close(np.einsum('aibi->ab', blocks), 0)
    expected = 0
    for (i, j), v in zip(combinations(range(b), 2), V):
        term = 4*p*q*np.linalg.norm(v)**2*kernel(p*s[i], q*s[j])/kernel(s[i], s[j])
        metric = kernel(s[i]*weights[:, None], s[j]*weights[None, :])
        close(2*np.sum(metric*abs(blocks[i, :, j, :])**2), term)
        expected += term
    for a, f in zip(A[2*m:], F[2*m:]):
        close(bkm(Q, np.kron(f, np.sqrt(np.outer(weights, weights))*a.T)), 1)
        expected += 1
    close(bkm(Q, signal), expected)
    info = entropy(Q) - entropy(joint)
    assert expected/(1+alpha) <= 2*info/t**2 <= expected/(1-alpha)


def check_channel(b, signed):
    pairs = list(combinations(range(b), 2))
    m = len(pairs)
    s = 3.**np.arange(b)
    s /= s.sum()
    if signed:
        V = np.eye(m)[:, :, None]
    else:
        matrix = gaussian(3*m, m*m)
        V = (matrix/np.linalg.norm(matrix, 2)).reshape(3*m, m, m).transpose(1, 0, 2)
    _, D, d = V.shape
    A, F = [], []
    for (i, j), v in zip(pairs, V):
        L = np.zeros((d+D, d+D), complex)
        L[d:, :d] = v
        A.extend([L+L.conj().T, -1j*(L-L.conj().T)])
        F.extend(pair_basis(s, i, j))
    if signed:
        # The b=3,4 cases use two or three Pauli generators on one qubit.
        A = [np.kron(a, np.eye(2)) for a in A]
        frame, _ = np.linalg.qr(np.sqrt(s)[:, None], mode='complete')
        for col, gamma in zip(frame.T[1:], (X, Y, Z)):
            a = np.kron(np.diag([1]+[-1]*m), gamma)
            close(a @ a, np.eye(len(a)))
            for old in A:
                close(a @ old + old @ a, 0)
            A.append(a)
            F.append(np.diag(col*np.sqrt(s)))
    A, F = np.array(A), np.array(F)
    n, count = A.shape[1], len(A)
    assert count == (b*b-1 if signed else 2*m)
    alpha = .25
    t = alpha*s.min()/count if signed else alpha/(8*np.sqrt(2*b/s.min()))
    derivative = tensor_sum(F, A.swapaxes(1, 2))
    J = np.kron(np.diag(s), np.eye(n)) + t*derivative
    choi = J.reshape(b, n, b, n)
    close(np.einsum('aiaj->ij', choi), np.eye(n))
    # The replacer Choi matrix is diagonal in output-first order.
    inverse_root = np.repeat(1/np.sqrt(s), n)
    for matrix in (J, choi.swapaxes(0, 2).reshape(J.shape)):
        close(matrix, matrix.conj().T)
        assert np.linalg.eigvalsh(matrix).min() >= (1-alpha)*s.min()-1e-12
        relative = inverse_root[:, None]*matrix*inverse_root[None, :]
        low, high = np.linalg.eigvalsh(relative)[[0, -1]]
        assert low >= 1-alpha-1e-12 and high <= 1+alpha+1e-12
    if signed:
        effects = [(np.eye(n)+r*a)/(2*count) for a in A for r in (-1, 1)]
        states = [np.diag(s)+r*count*t*f for f in F for r in (-1, 1)]
    else:
        variances = np.array([s[i]*s[j]*kernel(s[i], s[j]) for i, j in pairs])
        check_ppt(s, pairs, V, variances, derivative)
        effects, states = phase_measurement(s, pairs, variances, A, t)
    close(sum(effects), np.eye(n))
    close(np.trace(states, axis1=1, axis2=2), 1)
    assert np.linalg.eigvalsh(effects).min() >= -1e-12
    assert np.linalg.eigvalsh(states).min() >= -1e-12
    close(tensor_sum(states, [e.T for e in effects]), J)

    check_signals(s, V, J, A, F, t, alpha)
    G = gram(F, s)
    for _ in range(6):
        check_three_uses(s, A, F, J, t, alpha, G)


if __name__ == '__main__':
    check_support()
    for b in (2, 3, 4):
        check_binary_equality(b)
    for b, signed in ((2, False), (3, False), (3, True), (4, True)):
        check_channel(b, signed)
    print('PASS: binary equality, two rectangular and two signed Clifford channels, 24 three-use tests.')
